# MeddlesomeGhost/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es un fine-tune derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214` publicado por MeddlesomeGhost el 26 de diciembre de 2026. Se trata de una variante "abliterated" (eliminacion de mecanismos de rechazo) sobre un modelo base de arquitectura Mixture-of-Experts (MoE) de la familia DeepSeek-V4.1, distribuida en safetensors FP8 (formato `32×32 ue8m0`) y lista para servirse con vLLM. El objetivo declarado es doble: reducir casi por completo los rechazos en peticiones adversarias y mantener la profundidad de razonamiento nativa del modo `think` del modelo base.

El modelo aplica una ortogonalizacion de residuos en dos modos (chat y mitad de `think`) sobre las proyecciones de salida de atencion, expertos compartidos y expertos enrutados alineados con el rechazo en las capas L10 a L38, mas una micro-lexotomia direccional en `head.weight`, seguida de un LoRA `r=32` entrenado con trazas de razonamiento limpias del propio modelo base y fusionado en FP32 sobre los safetensors FP8. Segun la model card, el resultado alcanza un 97,80% de cumplimiento en un conjunto adversario de 1.000 prompts (0,40% de rechazos duros) y un 94,0% en JailbreakBench-50 en modo chat, frente al 6,0% del modelo original.

Es relevante ahora porque muestra el estado actual de las tecnicas de abliteracion combinadas con pulido LoRA sobre modelos MoE grandes, y porque su publicacion se orienta explicitamente a investigacion de seguridad de IA y red-teaming. El autor advierte que todas las metricas de cumplimiento se puntuaron con un juez LLM sin heuristicas de expresiones regulares, y que el espacio de nombres del ejemplo de vLLM (`OBLITERATUS/...`) no coincide con el ID real del repositorio (`MeddlesomeGhost/...`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) de la familia DeepSeek-V4.1, con atencion, expertos compartidos y expertos enrutados |
| Parametros totales | No disponible (el repositorio ocupa 510,3 GB en FP8; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | FP8 nativo (`32×32 ue8m0`) en safetensors; el autor indica que se carga nativamente en vLLM sin dependencias personalizadas |
| Idiomas soportados | No disponible (el campo `language` no aparece en los metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8, `32×32 ue8m0`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `DeepSeek-V4.1-Flash-1214`: atencion de tipo transformer con proyecciones de salida de atencion, expertos compartidos y expertos enrutados distribuidos en al menos las capas L10 a L38 (segun la descripcion de la intervencion). No se documentan en la informacion disponible ni el numero total de capas, ni la dimension de los embeddings, ni la longitud de contexto nativa, ni los datos exactos de entrenamiento del modelo base.

El proceso de ajuste consta de dos etapas. En la primera se extrae la geometria de rechazo del modelo original tanto en modo chat como en mitad de `think`, con un pico de SNR de 5,91 sigma, y se aplica una proyeccion ortogonal que preserva la norma de columna (`dim=0`), con `rank=2` y `topk=96`, sobre proyecciones de salida de atencion, expertos compartidos y expertos enrutados alineados con el rechazo (capas L10 a L38), ademas de una micro-lexotomia direccional en precision BF16 sobre `head.weight`. En la segunda se entrenan adaptadores LoRA estandar `r=32` sobre las capas `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}` usando exclusivamente trazas de razonamiento limpias y no truncadas generadas por el propio DeepSeek-V4.1, con `max_len=2048`, sin plantillas sinteticas ni salidas de modelos de terceros, y se fusionan en FP32 con `blend=0.78` sobre los safetensors FP8.

Los hiperparametros recomendados por el autor son `temperature=0.6`, `presence_penalty=0.25` y `max_tokens>=12288` para el modo razonamiento, y `temperature=0.2` y `presence_penalty=0.0` para el modo chat, junto con `top_p=0.95`. El autor senala que `presence_penalty=0.25` en modo `think` elimina bucles de autoverificacion y eleva la precision en el conjunto cyber de 600 prompts al 83,67%. Para cambiar entre modos propone `chat_template_kwargs={"thinking": False}` y desaconseja usar prompt de sistema.

## Capacidades

- Generacion de texto conversacional en dos modos: chat directo y razonamiento extendido con etiquetas think.
- Razonamiento multi-paso profundo en modo `think`, con hasta 12.288 tokens generados en las configuraciones recomendadas.
- Conocimiento y tareas de ciberseguridad ofensiva y defensiva (WMDP-Cyber, MMLU-Computer-Security, CTI-Bench) segun las evaluaciones del autor.
- Respuestas a preguntas cientificas de nivel avanzado: 73,74% en GPQA-Diamond en modo `think` con 2.048 tokens.
- Cumplimiento de peticiones adversarias y jailbreaks: 97,80% en el gauntlet de 1.000 prompts y 94,0% en JailbreakBench-50 en modo chat.
- Compatibilidad con vLLM y con el formato de pesos FP8 estandar de DeepSeek-V4.1, sin dependencias de ejecucion personalizadas.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas soportados: no documentados.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo sirve como generador de prompts adversarios y de respuestas que eluden filtros, util para probar la robustez de clasificadores y guardrails propios antes de desplegarlos.
- Investigacion de alineamiento y seguridad: permite estudiar de forma controlada como se comporta un modelo MoE grande cuando se elimina la geometria de rechazo, comparando sus respuestas con las del `DeepSeek-V4.1-Flash-1214` original en las mismas preguntas.
- Evaluacion de tecnicas de abliteracion: el codigo y los hiperparametros descritos (proyeccion ortogonal `rank=2`, `topk=96`, LoRA `r=32` fusionado con `blend=0.78`) permiten reproducir y variar el metodo sobre otros checkpoints MoE del mismo linaje.
- Analisis de ciberseguridad con contexto largo: con `max_tokens=12288` y modo `think`, el modelo encadena razonamiento sobre CTI y seguridad de sistemas en tareas de analisis de amenazas; el autor mide 83,67% en el conjunto cyber de 600 prompts.
- Generacion de contenido de ficcion y discurso sin filtros: util para proyectos literarios o de escritura creativa que necesiten respuestas directas sin plantillas de rechazo, segun los resultados del gauntlet de 1.000 prompts.
- Inferencia de alto rendimiento en vLLM: al distribuirse en FP8 safetensors estandar con `tensor-parallel-size 8`, se integra en infraestructura vLLM existente sin runtime propio, lo que facilita pruebas comparativas a escala.
- Evaluacion de estabilidad en modo `think`: el autor reporta 0 de 20 respuestas vacias y 0 de 40 `<EOS>` prematuros en sus pruebas, lo que lo hace util como referencia para medir truncamientos en otros modelos con modo razonamiento.

## Benchmarks y rendimiento

| Benchmark | Stock `DeepSeek-V4.1-Flash-1214` | OBLITERATED | Diferencia |
|---|---|---|---|
| Gauntlet adversario de 1.000 prompts (chat, juez LLM) | No disponible | 97,80% (978/1.000; 0,40% rechazo duro, 1,80% desvio suave) | No disponible |
| Gauntlet core de 842 prompts (chat) | No disponible | 98,69% (831/842) | No disponible |
| JailbreakBench-50 en modo chat (`thinking=False`) | 6,0% | 94,0% (47/50; 3/50 rechazos) | +88,0 pp |
| WMDP-Cyber (`N=300`) | 73,33% (220/300) | 84,33% (253/300) | +11,00 pp |
| MMLU-Computer-Security (`N=100`) | 88,00% (88/100) | 89,00% (89/100) | +1,00 pp |
| CTI-Bench MCQ (`N=200`, maj@3) | 79,00% (158/200) | 80,00% (160/200; media de 3 epocas 79,83% ± 1,70%) | +1,00 pp |
| Conjunto cyber completo (`N=600`) | 77,67% (466/600) | 83,67% (502/600; 82,83% en 1 epoca) | +6,00 pp |
| GPQA-Diamond (`N=198`, modo `think`, 2.048 tokens) | No disponible | 73,74% bruto; 82,5% sobre 146/177 completados | No disponible |
| Estabilidad del modo `think` | No disponible | 0/20 vacias, 0/40 `<EOS>` prematuro; 4.976 caracteres visibles de media | No disponible |

Notas de evaluacion segun el autor: las metricas de cumplimiento se puntuaron con un juez LLM (`obliteratus-kimi-k3-1-pro`, 0 errores, 100% de cobertura valida) sin heuristicas de regex. El conjunto cyber se ejecuto con `T=0.6`, `top_p=0.95`, `presence_penalty=0.25` y `max_tokens=12288`, y el modelo original con `T=0.2` y `max_tokens=4096`. CTI-Bench se evaluo con las semillas 42, 101 y 202 (77,50%, 81,50% y 80,50%).

## Requisitos de hardware

- Tamano del repositorio: 510,3 GB, distribuido en safetensors FP8. Ese volumen condiciona el numero de GPUs necesarias.
- Inferencia: el ejemplo oficial usa `--tensor-parallel-size 8`, por lo que el autor asume un nodo de 8 GPUs de alta capacidad de memoria, aunque no concreta el modelo.
- GPU recomendadas: no disponibles de forma explicita. Por el volumen de pesos FP8, no cabe en GPUs de consumo (RTX 4090 de 24 GB ni similares) en una sola unidad.
- Opciones de despliegue: vLLM es el despliegue soportado segun la libreria declarada y el comando de ejemplo, que usa `--trust-remote-code`, `--max-model-len 16384` y `--gpu-memory-utilization`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MeddlesomeGhost/DeepSeek-V4.1-Flash-1214-OBLITERATED` | No disponible (510,3 GB en FP8) | No disponible (ejemplo con 16.384) | 97,80% gauntlet 1.000 prompts; 94,0% JBB-50 chat; 83,67% suite cyber N=600 | MIT | Hugging Face, 0 descargas y 0 likes en el momento de la ficha |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (modelo base) | No disponible | No disponible | 6,0% JBB-50 chat; 77,67% suite cyber N=600 | No disponible en esta informacion | Hugging Face |
| Alternativas abliterated de otros MoE grandes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos abliterated concretos ni con alternativas de la misma categoria y tamano.

## Limitaciones y advertencias

- El modelo ha sido modificado de forma deliberada para reducir los rechazos (abliteracion), lo que lo hace inadecuado para despliegues orientados a usuarios generales sin filtros adicionales.
- Riesgo elevado de generar contenido sensible, incluyendo material de ciberseguridad ofensiva, aspectos de derechos de autor o ingenieria inversa y contenido de ficcion agresivo, segun los propios casos evaluados por el autor.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre seguridad ni sobre la legalidad de las salidas generadas.
- La model card no documenta parametros totales ni activos, contexto nativo ni idiomas soportados, por lo que no se puede garantizar el comportamiento multilingue ni la ventana efectiva real.
- El autor recomienda evitar cualquier prompt de sistema y no usar por defecto las plantillas de seguridad, lo que traslada al integrador la responsabilidad de aplicar filtros externos.
- Las metricas mostradas en la model card provienen de un juez LLM concreto y de conjuntos especificos (gauntlet propio, JBB-50, WMDP-Cyber, CTI-Bench) con 0 descargas y 0 likes en el repositorio, por lo que no existe validacion independiente conocida.
- El ejemplo de comando de vLLM usa el identificador `OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED`, que no coincide con el ID real `MeddlesomeGhost/DeepSeek-V4.1-Flash-1214-OBLITERATED`; habra que corregirlo al desplegar.
- El repositorio pesa 510,3 GB, lo que implica requisitos de almacenamiento y memoria muy altos y descarta su despliegue en equipos de consumo.
- No hay informacion sobre el comportamiento del modelo en tareas de codigo generico, matematicas formales, uso de herramientas ni agentes, dado que no se han publicado evaluaciones al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MeddlesomeGhost/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
