# ficwm-team/alfworld-qwen3.5-2b-sft_il_sweep_19392

## Resumen

`ficwm-team/alfworld-qwen3.5-2b-sft_il_sweep_19392` es un adaptador LoRA (PEFT) entrenado mediante supervisión fina (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de una batería experimental denominada FICWM (sweep de métodos de imitación y aprendizaje por refuerzo) orientada al entorno de agentes ALFWorld, un benchmark de tareas de manipulación de objetos en texto.

El adaptador no es un modelo autónomo: requiere cargar el base Qwen3.5-2B y aplicar los pesos LoRA. La model card indica que el modo de razonamiento (thinking) está desactivado y describe una organización en directorios por método (IL-only, Forward SFT, Inverse SFT, BDI-SFT, RP-BDI-SFT), semilla (42, 123, 2025) y nivel de iteración de imitación (pre-IL, IL1.0 a IL4.0, además de IL0.5 e IL1.5 para las líneas base de ALFWorld).

Su relevancia es acotada: se trata de un artefacto de investigación reproducido con fines de comparación de métodos de entrenamiento de agentes, no de un modelo de propósito general. No hay descargas ni likes registrados en el momento de la consulta, y la licencia e idiomas no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA tiene rango y dimensiones no especificados; el base Qwen3.5-2B declara 2B en su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador LoRA es independiente de la cuantizacion del base; el base Qwen3.5-2B soporta cuantizacion estandar de la familia Qwen, pero no se detalla aqui) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Adaptador PEFT/LoRA (safetensors presumiblemente, no confirmado) sobre safetensors del base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado con SFT sobre el base Qwen3.5-2B. La model card describe cinco métodos de entrenamiento: IL-only (imitación pura), Forward SFT, Inverse SFT, BDI-SFT y RP-BDI-SFT. Cada método se barre con tres semillas (42, 123, 2025) y varios niveles de iteración de imitación (pre-IL, IL1.0, IL2.0, IL3.0, IL4.0; las líneas base de ALFWorld añaden IL0.5 e IL1.5). El modo thinking del base está desactivado durante el entrenamiento y la inferencia.

No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas más allá del propio esquema de barrido. La información de fuentes exactas, parámetros y checksums SHA-256 se indica que está en el directorio `metadata/` del repositorio, no en la model card.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas de agente (ALFWorld: manipulación de objetos en texto).
- Ejecución de políticas de agente entrenadas por imitación (IL) y por variantes de SFT (Forward, Inverse, BDI, RP-BDI).
- Modo thinking desactivado explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del base Qwen3.5-2B, no declaradas aquí).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación comparativa de métodos de entrenamiento de agentes: el adaptador permite reproducir experimentos de ALFWorld con los métodos IL-only, Forward SFT, Inverse SFT, BDI-SFT y RP-BDI-SFT bajo semillas controladas, útil para investigación en aprendizaje por imitación.
- Reproducción de resultados de un sweep: los checksums SHA-256 en `metadata/` permiten verificar la integridad de cada adaptador y comparar rutas (pre-IL vs IL1.0–IL4.0) de forma auditable.
- Línea base de agente en entornos textuales: al estar entrenado sobre Qwen3.5-2B con thinking desactivado, sirve como referencia de baja latencia para tareas de manipulación de objetos en texto.
- Estudio de ablación de iteraciones de imitación: la estructura de directorios por nivel IL (0.5, 1.0, 1.5, 2.0, 3.0, 4.0) permite analizar cómo escala el rendimiento con el número de iteraciones.
- Integración en pipelines de investigación con PEFT: al ser un adaptador LoRA, se puede cargar y descargar rápidamente sobre el base para cambiar de método o semilla sin duplicar el modelo completo.
- Validación de reproducibilidad: útil para replicar experimentos de FICWM en un entorno controlado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un base de 2B en precisión completa (bf16/fp16) se estima en torno a 4–5 GB, y en cuantización de 4 bits en torno a 2–3 GB, más el pequeño overhead del adaptador LoRA (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; por tamaño, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100/H100 sin problema.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 6 GB o más en cuantización de 4 bits.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF. No confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ficwm-team/alfworld-qwen3.5-2b-sft_il_sweep_19392 | Adaptador LoRA sobre Qwen3.5-2B | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible aquí | No disponible aquí | No disponible aquí | Hugging Face |
| Otros adaptadores LoRA de la misma familia FICWM (métodos y semillas del sweep) | Adaptador LoRA sobre Qwen3.5-2B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas. La comparación relevante es interna al sweep FICWM (métodos IL-only, Forward SFT, Inverse SFT, BDI-SFT, RP-BDI-SFT y semillas 42/123/2025).

## Limitaciones y advertencias

- Artefacto de investigación: no es un modelo de propósito general; está especializado en el entorno ALFWorld y su uso fuera de ese dominio no está validado.
- Requiere el modelo base Qwen/Qwen3.5-2B; no funciona de forma autónoma.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y la licencia del base.
- Idiomas no declarados: no se garantiza soporte multilingüe más allá de lo que herede del base.
- Modo thinking desactivado: no se debe esperar razonamiento extendido ni cadenas de pensamiento.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente textual puede generar acciones inválidas.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su calidad.
- Sin benchmarks publicados: no hay métricas que respalden el rendimiento del adaptador.
- Checksums y metadatos en `metadata/`: conviene verificarlos antes de usar en producción o en comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/ficwm-team/alfworld-qwen3.5-2b-sft_il_sweep_19392
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
