# Darkseds/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado por el usuario Darkseds en Hugging Face bajo licencia MIT, con un backbone de 552B parametros y soporte de contextos de hasta un millon de tokens. Procesa nativamente imagenes y texto, y genera texto de forma autorregresiva. El repositorio contiene 763.205.315.794 parametros totales segun los datos reales de safetensors, lo que incluye el backbone de 552B mas el modulo de memoria condicional Engram de 196B parametros.

La innovacion central del modelo es la compresion agresiva de la cache KV: mediante la arquitectura Causal Encoder-Decoder (CED), Compressed Sparse Attention 2 (CSA2) y cache FP4 en formato E2M1, reduce la huella de cache KV global a unos 890 bytes por token, aproximadamente una cuarta parte de la de DeepSeek-V4-Flash y 437 veces menor que la de DeepSeek-V1. Esto lo hace especialmente adecuado para cargas de trabajo agenticas con entradas muy largas.

El modelo se entrena desde cero sobre un corpus multimodal de 45 billones de tokens, con atencion dispersa entrenada a 64K de longitud de secuencia y contexto extendido a 1M a partir de los 34 billones de tokens. El post-entrenamiento sigue el paradigma SFT, RL y destilacion on-policy (OPD), con sintesis automatizada a gran escala de tareas y entornos agenticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED), transformer de 40 capas (20 encoder causal + 20 decoder), MoE con 1 experto compartido y 384 expertos enrutados por capa |
| Parametros totales | 763.205.315.794 (552B backbone + 196B Engram) |
| Parametros activos | 8B por token en prefill, 16B por token en decode; 6 expertos enrutados activados por token |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | FP8 y 8-bit (segun tags); cache KV principal en FP4 (formato E2M1 con escala E4M3 por cada 16 canales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DeepSeek-V4.1-Flash emplea una arquitectura Causal Encoder-Decoder en la que la cache KV global del decoder se proyecta desde los estados ocultos finales del encoder, en lugar de derivarse de los estados ocultos de cada capa del decoder. Esto permite activar solo 8B parametros por token durante el prefill y 16B durante el decode. La tecnica SWA Bounded Replay reconstruye los estados KV de ventana deslizante ausentes replicando unicamente los ultimos n_win tokens, evitando persistir la cache SWA en SSD y reduciendo la huella persistente de cache KV a aproximadamente 1/8 de la de DeepSeek-V4-Flash.

La atencion usa Compressed Sparse Attention 2 (CSA2), que asigna a cada capa de atencion uno de tres modos estaticos (Full, Reindex o Reuse) para compartir la KV principal y la K del indexador entre capas y reutilizar los indices de atencion dispersa Top-K. En el decoder, un indexador disperso jerarquico restringe las capas de indexacion posteriores a un conjunto de candidatos construido por la primera capa en modo Full, acotando el coste del indexador con independencia de la longitud de contexto. Otros componentes incluyen Single-Pass mHC (mezcla del flujo residual con kernel Mega-mHC), memoria condicional Engram (196B parametros accedidos de forma dispersa mediante lookup por token) y decodificacion especulativa DSpark (generacion de borradores semiautorregresiva con verificacion programada por confianza).

El entrenamiento se realiza desde cero sobre 45 billones de tokens multimodales, con atencion dispersa entrenada a 64K de secuencia y extension de contexto a 1M a partir de los 34 billones de tokens. El post-entrenamiento sigue SFT, RL y destilacion on-policy sin modificaciones algoritmicas, con cambios sustanciales en el pipeline de datos: sintesis automatizada a gran escala de tareas y entornos agenticos con escalado progresivo de datos, tareas y rollouts. El modulo multimodal combina un encoder de vision DeepSeek-ViT (entrenado desde cero con 2D-RoPE y downsampling 3x3 pixel-unshuffle) y un proyector MLP de dos capas que convierte imagenes en embeddings visuales procesados conjuntamente con el texto desde el inicio del pre-entrenamiento.

## Capacidades

- Generacion de texto autorregresiva y razonamiento de multiples pasos.
- Procesamiento nativo de imagenes y texto (pipeline image-text-to-text).
- Razonamiento con esfuerzo controlable de forma continua mediante un ajuste entero de 1 a 100 que intercambia coste de inferencia por precision.
- Capacidades agenticas: el post-entrenamiento incluye sintesis automatizada de tareas y entornos agenticos.
- Soporte de contextos de hasta un millon de tokens, adecuado para tareas con entradas masivas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens junto con sus figuras y tablas escaneadas gracias a la ventana de 1M tokens y al encoder de vision integrado.
- Agentes autonomos de larga duracion: el coste reducido de cache KV (890 bytes por token) y la activacion de solo 8B parametros en prefill permiten mantener sesiones agenticas con historial largo sin agotar memoria.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, con contexto persistente durante toda la sesion.
- Generacion y revision de codigo en pipelines: con contexto de 1M tokens puede ingerir repositorios completos y mantener coherencia entre ficheros; la compatibilidad con endpoints y el formato safetensors facilitan su integracion.
- Extraccion de informacion de archivadores digitales: procesamiento conjunto de texto e imagenes de documentos para poblar bases de datos estructuradas, aprovechando el modo de razonamiento ajustable para equilibrar coste y precision.
- Investigacion multimodal a gran escala: analisis de corpus cientificos con figuras, tablas y texto largo, donde la ventana de 1M tokens permite tratar articulos completos sin fragmentacion.
- Despliegue en entornos con memoria limitada: la compresion de cache KV a 1/4 respecto a DeepSeek-V4-Flash hace viable servir contextos largos en infraestructura con menos memoria por GPU.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona una evaluacion de modelos base en un framework interno con criterio de equivalencia para puntuaciones dentro de 0.3, y referencia figuras de rendimiento agentico, pero no incluye los valores numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Con 763.205.315.794 parametros totales, en FP8 se requieren aproximadamente 763 GB solo para pesos; en cuantizaciones de 4 bits, alrededor de 380 GB.
- La cache KV es notablemente ligera (890 bytes por token), por lo que un contexto de 1M tokens ocupa aproximadamente 890 MB de cache KV global, un dato favorable frente a modelos comparables.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, se requiere infraestructura multinodo con GPUs de centro de datos (A100, H100 o superiores); no cabe en GPUs de consumo.
- No cabe en GPUs de consumo (RTX 4090, etc.) con los pesos completos.
- Opciones de despliegue: la libreria indicada es transformers; los tags mencionan endpoints_compatible. No se detallan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Cache KV por token | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 763B (552B backbone + 196B Engram) | 8B prefill / 16B decode | 1M | ~890 bytes | MIT |
| DeepSeek-V4-Flash | No disponible | No disponible | No disponible | ~4x mayor que V4.1-Flash | No disponible |
| DeepSeek-V1 | No disponible | No disponible | No disponible | ~437x mayor que V4.1-Flash | No disponible |

Los datos de DeepSeek-V4-Flash y DeepSeek-V1 provienen de las comparaciones incluidas en la model card; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene 763B parametros totales, lo que exige infraestructura de centro de datos y descarta su uso en hardware de consumo.
- El repositorio tiene 510,3 GB, lo que implica costes significativos de almacenamiento y transferencia.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible verificar empiricamente su rendimiento frente a alternativas.
- El autor del repositorio es Darkseds, no el equipo oficial de DeepSeek AI, aunque la model card referencia enlaces oficiales de DeepSeek; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en produccion.
- Los idiomas soportados no estan documentados, lo que impide garantizar calidad multilingue.
- No se documenta el soporte de tool calling ni de modo thinking, capacidades relevantes para despliegues agenticos.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el modelo; conviene revisar los terminos del repositorio antes de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Darkseds/DeepSeek-V4.1-Flash
- Informe tecnico (referenciado en la model card): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Sitio oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
