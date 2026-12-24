# beileng/rewrite-grm-logic1-lora

## Resumen

`rewrite-grm-logic1-lora` es un adaptador LoRA para `Qwen/Qwen4-35B-A3B` entrenado por el usuario beileng como modelo de recompensa generativo por pares (Pairwise GenRM) para la tarea de reescritura de novelas en chino con el objetivo de eliminar el llamado "sabor a IA". El modelo recibe un texto original y dos candidatos de reescritura (A y B), analiza las diferencias por párrafos dentro de etiquetas think y emite una de cuatro sentencias: `[[A++]]`, `[[A+]]`, `[[B+]]` o `[[B++]]`.

Su función principal es servir como reward model en el bucle de aprendizaje por refuerzo en línea BRPO del sistema `rewrite4-flash`, y también para filtrado automático de candidatos en lotes. La variante `logic` prioriza la detección de errores lógicos y factuales (causalidad invertida, contradicciones de personaje o ambientación, errores de pronombres y roles, saltos temporales o de objetos entre párrafos, errores gramaticales evidentes y copia literal de fragmentos del original) frente al estilo, que queda como criterio secundario.

El repositorio contiene únicamente los pesos del adaptador (unos 464 MB, 0,5 GB de repo), no un modelo mergeado: para inferencia directa el autor recomienda usar sus variantes `rewrite-grm-logic1-fp8` o `rewrite-grm-logic1-bf16`. Es relevante ahora porque documenta un caso poco habitual de GRM en producción con LoRA sobre expertos enrutados de un MoE, con repositorio de dataset y reporte técnico adjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con adaptadores LoRA PEFT en 10 tipos de capas lineales y LoRA 3D adicional en los `down_proj` de los expertos enrutados |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35B, arquitectura MoE) |
| Parametros activos | No disponible |
| Longitud de contexto | 16384 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 16384`) |
| Tipos de cuantizacion | No especificado en la model card; el autor recomienda FP8 o BF16 para inferencia |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 (los términos concretos de la licencia se remiten a la normativa oficial de Qwen) |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (LoRA PEFT) y `experts_down_lora.safetensors` (LoRA 3D de expertos) |

Detalles del adaptador: `alpha = 2 × r` en todas las capas; `r = 12` para `q_proj`, `in_proj_qkv`, `in_proj_z`, `shared_gate` y `shared_up`; `r = 16` para `k_proj`, `v_proj`, `o_proj` y `out_proj`; `r = 24` para `shared_down`. El LoRA de expertos cubre 40 capas × 256 expertos con `r = 8`, `alpha = 16` y factor de escala 2,0, con formas `[256, 8, 512]` y `[256, 2048, 8]`.

## Arquitectura y entrenamiento

El adaptador se monta sobre el MoE `Qwen/Qwen4-35B-A3B` mediante dos componentes. El primero es un LoRA PEFT estándar sobre 10 tipos de capas lineales, con rangos diferenciados según el tipo de capa (`q_proj`, `in_proj_qkv`, `in_proj_z`, `shared_gate` y `shared_up` con r=12; `k_proj`, `v_proj`, `o_proj` y `out_proj` con r=16; `shared_down` con r=24) y `alpha = 2 × r` en todos los casos. El segundo es un LoRA 3D propio sobre los `down_proj` de los 256 expertos enrutados de cada una de las 40 capas, con r=8, alpha=16 y una regla de fusión manual `W_down[e] += 2.0 * (B[e] @ A[e])`. Esta segunda parte no la carga PEFT de forma directa, lo que obliga a una fusión ad hoc antes de servir el modelo.

El entrenamiento se realizó con el dataset `beileng/rewrite-grm-logic-v1` y se documenta, junto con las curvas de validación, los datos de evaluación en dos dominios y la receta de RL, en el `TECHNICAL_REPORT.md` del repositorio. El repositorio incluye además un directorio `svd_analysis/` con diagnóstico espectral tras el entrenamiento y un `val_metrics.jsonl` con el registro de validación. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Evaluación comparativa por pares de dos candidatos de reescritura frente a un texto original, con salida de una de cuatro etiquetas (`[[A++]]`, `[[A+]]`, `[[B+]]`, `[[B++]]`).
- Análisis previo estructurado por párrafos dentro de etiquetas think antes de emitir la sentencia.
- Detección prioritaria de errores lógicos: causalidad invertida, contradicciones de personaje o de ambientación, confusión de pronombres y roles, saltos de tiempo o de objetos entre párrafos, errores gramaticales evidentes y copia literal extensa del original.
- Evaluación secundaria de estilo y naturalidad de la prosa en chino.
- Ingesta de una vista previa con métricas JEV (`{{JEV_OVERVIEW}}`, medias y solapamiento de los dos candidatos) junto a los tres textos.
- Uso como reward model en bucles de RL en línea (BRPO) y en filtrado automático por lotes.
- Flujo de doble comprobación bidireccional documentado: ejecutar `(A, B)` con temperatura 0, y solo en caso de sentencia `+` repetir con `(B, A)`; si ambas coinciden se acepta, si discrepan se anula como empate.
- Capacidad de trabajar con dos plantillas de dominio (literario general y dominio periférico) suministradas en el repositorio.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente general.

## Casos de uso

- Modelo de recompensa en RL en línea con BRPO: se integra en el bucle de entrenamiento de `rewrite4-flash` puntuando pares de candidatos generados por la política, tal como describe la model card.
- Filtrado automático de candidatos de reescritura: en una tubería que genere N reescrituras por capítulo, se evalúan pares con temperatura 0 y doble comprobación para descartar las candidatas con errores lógicos antes de pasar a revisión editorial.
- Detección de defectos de coherencia en reescrituras de larga duración: con 16384 tokens de contexto puede comparar capítulos o fragmentos extensos y detectar incoherencias de personajes, cronología o utilería entre párrafos.
- Control de calidad en plataformas de publicación serializada: uso como audición previa de original frente a versión reescrita, con salida cuantizada en cuatro niveles que sirve de umbral de aceptación.
- Investigación sobre reward models generativos de dominio específico: el repositorio, el dataset y el reporte técnico permiten reproducir y comparar el efecto del LoRA 3D en expertos enrutados frente a un LoRA estándar.
- Reentrenamiento y diagnóstico de pesos: al ser un LoRA separado (aproximadamente 464 MB), resulta adecuado como punto de partida para ajustes finos posteriores y para análisis espectrales (incluye `svd_analysis/`).
- Generación de datos de preferencia etiquetados: en un corpus de pares original/candidato, el modelo puede producir etiquetas de preferencia con justificación textual para entrenar otros modelos de recompensa o de polaco de reescritura.
- Auditoría de reescritura en editoriales locales de idioma chino sin salida a la nube: el modelo base de 35B con adaptador puede desplegarse en infraestructura propia si hay GPU suficiente.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información proporcionada. La model card menciona evaluación en dos dominios, curvas de validación y un `val_metrics.jsonl`, pero los valores concretos están en el `TECHNICAL_REPORT.md` del repositorio y no aparecen en la información recibida.

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa aproximadamente 464 MB (0,5 GB de repositorio), pero la inferencia requiere cargar el modelo base `Qwen/Qwen4-35B-A3B` fusionado con el adaptador.
- VRAM estimada para el modelo base fusionado: no disponible en la model card. Con un modelo MoE de 35B, la memoria necesaria depende de si todos los expertos se mantienen en memoria; las variantes del autor son FP8 y BF16, lo que se traduce en requisitos sensiblemente distintos entre ambas.
- GPUs recomendadas: no specifiedas por el autor; el ejemplo de despliegue recomienda vLLM, lo que implica GPUs de centro de datos tipo A100 o H100 para FP8/BF16 dados los 35B de parámetros totales.
- Cabida en GPU de consumo: no confirmado. El modelo base de 35B con expertos es previsiblemente inviable en GPUs de consumo de 24 GB sin cuantización agresiva, y el repositorio no ofrece variantes GGUF ni cuantizaciones de 4 bits.
- Opciones de despliegue: el autor recomienda servir las variantes fusionadas con vLLM (`vllm serve beileng/rewrite-grm-logic1-fp8 --served-model-name grm --max-model-len 16384 --language-model-only --trust-remote-code --reasoning-parser qwen4`). El repositorio es un adaptador PEFT que debe fusionarse manualmente, incluido el LoRA 3D de expertos, antes de usar PEFT estándar.
- Latencia y throughput: no disponibles. La model card recomienda `temperature = 0` (decodificación codiciosa) y doble comprobación bidireccional en casos con sentencia `+`, lo que implica al menos dos llamadas por par en el peor caso.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de parámetros de modelos competidores en la información disponible, por lo que la comparativa cuantitativa no está disponible. A nivel estructural, el modelo se sitúa en la categoría de reward models generativos por pares especializados en chino, y sus alternativas directas son las variantes del propio autor:

| Modelo | Formato | Uso previsto | Licencia |
|---|---|---|---|
| `beileng/rewrite-grm-logic1-lora` | LoRA PEFT + LoRA 3D de expertos | Reentrenamiento, diagnóstico, fusión personalizada | Apache-2.0 |
| `beileng/rewrite-grm-logic1-fp8` | Peso fusionado en FP8 | Inferencia directa con vLLM | Apache-2.0 |
| `beileng/rewrite-grm-logic1-bf16` | Peso fusionado en BF16 | Inferencia directa con vLLM | Apache-2.0 |

## Limitaciones y advertencias

- Es un modelo específico de dominio y de idioma: solo soporta chino y está entrenado para pares de reescritura de novela china; fuera de ese uso no hay garantías de comportamiento.
- No es un modelo de propósito general: su salida está restringida a cuatro etiquetas de juicio de prefencia precedidas de un análisis; no debe usarse como generador de texto ni como asistente de conversación.
- Posible sesgo de posición: la model card documenta un sesgo posicional leve y recomienda doble comprobación bidireccional cuando la sentencia es `+`, por lo que un uso de una sola llamada puede ser sesgado.
- Al ser un adaptador LoRA que depende de expertos enrutados, no se puede cargar con PEFT estándar: exige fusión manual según la fórmula `W_down[e] += 2.0 * (B[e] @ A[e])`; un intento de carga incompleto produce un comportamiento silenciosamente incorrecto.
- No se dispone de benchmarks públicos ni de datos de alucinación; al tratarse de un modelo de juicio, existe riesgo de falsos positivos y negativos, especialmente en la frontera entre `+` y `++`.
- No hay variantes cuantizadas (GGUF, AWQ, GPTQ) en el repositorio; la ejecución en GPUs de consumo no está soportada de forma documentada.
- Restricción de licencia: el adaptador se publica como Apache-2.0, pero la model card remite la licencia final a las condiciones oficiales de Qwen; verifica la licencia del modelo base antes de uso comercial.
- El autor declara que el modelo es solo para investigación y prohíbe usarlo para generación ilegal o que viola normas.
- Advertencia de estabilidad en el ecosistema: la API PEFT y algunas capas específicas de las variantes expert pueden exigir `--trust-remote-code` en vLLM; conviene fijar la versión del runtime en producción.
- El repositorio se ha actualizado en fechas recientes y no tiene descargas ni likes registrados; el soporte comunitario y la documentación de terceros son mínimos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/beileng/rewrite-grm-logic1-lora
- Informe técnico: https://huggingface.co/beileng/rewrite-grm-logic1-lora/blob/main/TECHNICAL_REPORT.md
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-grm-logic-v1
- Variante FP8: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Variante BF16: https://huggingface.co/beileng/rewrite-grm-logic1-bf16
- Colección rewrite-GRM: https://huggingface.co/collections/beileng/rewrite-grm-6b22a9981cdddcb78f414536
- Modelo base (referencia en la model card): `Qwen/Qwen4-35B-A3B`
