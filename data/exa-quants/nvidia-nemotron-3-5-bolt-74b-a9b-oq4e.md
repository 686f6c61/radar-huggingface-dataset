# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e es una cuantizacion de 4 bits del modelo NVIDIA Nemotron 3.5 Bolt 74B-A9B, realizada por el usuario exa-quants mediante la herramienta oMLX v0.8.6rc2 con el esquema oQ4e (precision mixta calibrada con imatrix). El modelo original es un vision-language model de NVIDIA orientado a razonamiento, chat, codigo y tareas de agente, con arquitectura hibrida Mamba-2/Transformer de tipo MoE (74B parametros totales, 9B activos) y una ventana de contexto de 256K tokens que acepta texto, imagen y video.

La relevancia de esta ficha radica en que ofrece una version cuantizada de 46,2 GB en disco (43,02 GiB) que conserva intacta la torre de vision (C-RADIO v4-H) y su proyector en BF16, lo que permite ejecutar un modelo de 74B con capacidades multimodales en entornos con memoria unificada o VRAM limitada, usando el runtime MLX de Apple. El modelo base se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2/Transformer MoE (nemotron_h_omni) |
| Parametros totales | 74,89B |
| Parametros activos | 9B (9 expertos activos por token de 13.824 enrutados) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 4-bit affine (expertos enrutados), 5-8 bit affine (resto), BF16 (routers, normas, torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba-2 (40 capas con mixers SSM) y capas de atencion Transformer (8 capas), organizadas en un esquema de mezcla de expertos (MoE) con 240 a 496 expertos enrutados por capa, 13.824 en total y 9 activos por token, ademas de un experto compartido de 1,76B parametros. La torre de vision es C-RADIO v4-H con su proyector, que procesa imagen y video junto con texto.

La cuantizacion oQ4e aplicada por exa-quants utiliza precision mixta calibrada con imatrix sobre el dataset `oqe_code_multilingual` (128 muestras x 512 tokens). Solo los expertos enrutados (66,14B) se reducen a 4 bits; los mixers Mamba-2 (4,39B) se mantienen a 6 bits (18 de 80 proyecciones a 8 bits), el experto compartido (1,76B) a 8 bits, las proyecciones latentes MoE y atencion (0,62B) a 5-8 bits, y los embeddings y cabeza de salida (1,07B) a 6-8 bits. Los routers, normas y la torre de vision permanecen en BF16. El resultado son 4,93 bits por peso de media. No se dispone de datos sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento por defecto (modo thinking activado, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`).
- Procesamiento multimodal de entrada: texto, imagen y video (pipeline image-text-to-text).
- Generacion de codigo y tareas de programacion.
- Soporte para tareas de agente y razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante el drafter LiLiCorr de NVIDIA (disponible en formato MLX, requiere soporte del motor).
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en un entorno MLX sobre Apple Silicon, aprovechando sus 9B parametros activos para mantener latencia baja pese al tamano total de 74B.
- Analisis de documentos con imagenes: al conservar la torre de vision C-RADIO v4-H en BF16, puede extraer informacion de capturas, diagramas o PDF renderizados y responder preguntas sobre ellos con contexto de hasta 256K tokens.
- Agentes autonomos multi-paso: su ventana de 256K tokens y el modo thinking permiten mantener trazas largas de razonamiento y llamadas a herramientas en flujos de agente.
- Procesamiento de video para resumen o QA: la entrada de video junto con texto permite generar descripciones, resumenes o respuestas sobre clips.
- Chat conversacional de contexto largo: conversaciones multi-turno con historial extenso gracias a los 256K tokens de contexto.
- Despliegue en estaciones de trabajo Apple Silicon: al estar en formato MLX y ocupar 43,02 GiB, es adecuado para equipos con memoria unificada de 64 GB o superior, sin necesidad de GPUs NVIDIA.
- Razonamiento tecnico con modo thinking desactivable: para aplicaciones donde la latencia importa mas que la profundidad de razonamiento, se puede desactivar el modo thinking por peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 46,2 GB (43,02 GiB) en disco; se recomienda al menos 48 GB de memoria unificada o VRAM para cargar los pesos, y 64 GB para margen de contexto y cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M2 Ultra, M3 Max, M4 Max, M4 Ultra), al ser un formato MLX.
- Cabe en consumer GPU: no en GPUs NVIDIA consumer de 24 GB; si en configuraciones Apple Silicon de gama alta.
- Opciones de despliegue: oMLX (runtime nativo para este formato), con soporte opcional de decodificacion especulativa LiLiCorr. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e (este) | 74,89B (9B activos) | 256K | OpenMDW-1.1 | MLX safetensors, 4-bit | Hugging Face (exa-quants) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74,89B (9B activos) | 256K | OpenMDW-1.1 | BF16 safetensors | Hugging Face (nvidia) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e | 74,89B (9B activos) | 256K | OpenMDW-1.1 | MLX safetensors, 8-bit | Hugging Face (exa-quants) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e | 74,89B (9B activos) | 256K | OpenMDW-1.1 | MLX safetensors, 2-bit | Hugging Face (exa-quants) |

El rendimiento comparativo en benchmarks no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, puede generar contenido incorrecto, especialmente con cuantizacion agresiva de 4 bits en los expertos.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto maximo es de 256K tokens.
- Restricciones de licencia: OpenMDW-1.1 heredada del modelo original; debe revisarse el texto de la licencia para uso comercial.
- Caveats para produccion: el formato MLX solo es compatible con el runtime oMLX en Apple Silicon; no hay soporte documentado para vLLM, llama.cpp u otros motores. La cuantizacion de 4 bits en los expertos enrutados puede degradar la precision en tareas sensibles. El modelo razona por defecto (modo thinking), lo que incrementa la latencia si no se desactiva. La decodificacion especulativa requiere un motor con soporte LiLiCorr.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Version oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e
- Version oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e
- Version oQ2e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e
- Drafter LiLiCorr en MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Herramienta oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
