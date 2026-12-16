# Dry56/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado en Hugging Face bajo el identificador `Dry56/DeepSeek-V4.1-Flash`, con licencia MIT y pipeline `image-text-to-text`. La model card lo describe como un modelo de 552B parámetros de backbone con soporte de contextos de hasta un millón de tokens, capaz de procesar imágenes y texto de forma nativa y de generar texto de manera autorregresiva.

Su principal aportación técnica es la compresión del KV cache: mediante una arquitectura Causal Encoder-Decoder (CED), atención dispersa CSA2 con modos estáticos Full/Reindex/Reuse, caché principal en FP4 (formato E2M1) e indexador jerárquico disperso, el modelo reduce el KV cache global a unos 890 bytes por token, aproximadamente una cuarta parte del de DeepSeek-V4-Flash. Además, activa solo 8B parámetros por token durante el prefill y 16B durante el decode, lo que reduce el coste en cargas de trabajo con muchas entradas, como los flujos agénticos.

El repositorio ocupa 510,3 GB y se distribuye en formato safetensors con cuantización de 8 bits y FP8 según las etiquetas. La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED): Transformer de 40 capas (20 de encoder causal + 20 de decoder), MoE con 1 experto compartido y 384 expertos enrutados por capa, activando 6 expertos enrutados por token |
| Parametros totales | 552B de backbone; 196B adicionales en Engram conditional memory (memoria condicional de acceso disperso) |
| Parametros activos | 8B por token en prefill; 16B por token en decode |
| Longitud de contexto | Hasta 1M tokens (entrenamiento con atención dispersa a 64K y extensión a 1M a partir de 34T tokens) |
| Tipos de cuantizacion | FP8 y 8-bit (según etiquetas del repo); KV cache principal en FP4 (E2M1, una escala E4M3 por cada 16 canales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Causal Encoder-Decoder en la que el KV cache global del decoder se proyecta desde los estados ocultos finales del encoder, en lugar de derivarse de los estados ocultos de cada capa del decoder. Esto permite activar solo 8B parámetros por token en prefill y 16B en decode. La técnica SWA Bounded Replay reconstruye los estados KV de ventana deslizante ausentes replicando únicamente los últimos n_win tokens, lo que evita persistir el KV de SWA en SSD y reduce el KV cache persistente a aproximadamente 1/8 del de DeepSeek-V4-Flash.

La atención dispersa CSA2 asigna a cada capa uno de tres modos estáticos (Full, Reindex o Reuse) para compartir el KV principal y el K del indexador entre capas y reutilizar índices Top-K de atención dispersa. En el decoder, un indexador jerárquico disperso restringe las capas de indexación posteriores a un conjunto de candidatos construido por la primera capa en modo Full, acotando el coste del indexador con independencia de la longitud del contexto. Todo ello, junto con el KV cache principal en FP4, deja el KV cache global en 890 bytes por token. Otros componentes son Single-Pass mHC (mezcla de flujo residual revisada con kernel Mega-mHC), Engram conditional memory (196B parámetros de acceso disperso por búsqueda basada en tokens) y decodificación especulativa DSpark (generación de borradores semiautoregresiva con verificación programada por confianza).

En el plano multimodal, un encoder de visión DeepSeek-ViT entrenado desde cero con 2D-RoPE y reducción de resolución 3×3 pixel-unshuffle, junto con un proyector MLP de dos capas, convierte las imágenes en embeddings visuales que se procesan conjuntamente con los embeddings de texto desde el inicio del preentrenamiento. El modelo se entrenó desde cero sobre un corpus multimodal de 45T tokens. El postentrenamiento sigue el paradigma estándar SFT → RL → destilación on-policy (OPD), sin modificaciones algorítmicas, con mejoras centradas en la síntesis automática a gran escala de tareas y entornos agénticos. Soporta un ajuste de esfuerzo de razonamiento continuamente controlable (entero de 1 a 100) que intercambia coste de inferencia por precisión.

## Capacidades

- Generación de texto autorregresiva y razonamiento con esfuerzo de razonamiento controlable (entero 1–100).
- Procesamiento nativo de imágenes y texto (pipeline image-text-to-text) con encoder DeepSeek-ViT y proyector MLP.
- Contextos de hasta 1M tokens, adecuado para entradas extensas y cargas agénticas con muchas entradas.
- Decodificación especulativa DSpark para acelerar la generación.
- Capacidades agénticas: el postentrenamiento incluye síntesis automática de tareas y entornos de agente, con escalado progresivo de datos, tareas y rollouts.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no listados).
- Modo de razonamiento continuo (1–100) para ajustar el coste de inferencia frente a la precisión.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1M tokens y a un KV cache de 890 bytes por token, lo que abarata mantener historiales extensos en memoria.
- Procesamiento de documentos extensos con imágenes: al aceptar entradas de texto e imagen de forma nativa, puede analizar informes, contratos o manuales con figuras y tablas en una sola pasada de hasta 1M tokens.
- Flujos agénticos con muchas entradas: la activación de solo 8B parámetros por token en prefill reduce el coste de escenarios con prompts largos, como agentes que leen repositorios, logs o bases de conocimiento antes de actuar.
- Generación de código y asistencia al desarrollador: con razonamiento controlable (1–100) y contexto de 1M tokens, puede trabajar sobre repositorios completos y ajustar el coste de inferencia según la dificultad de la tarea.
- Análisis de imágenes en producción: el encoder DeepSeek-ViT permite tareas de comprensión visual (descripción, extracción de información, preguntas sobre imágenes) integradas en el mismo pipeline que el texto.
- Razonamiento matemático y técnico con presupuesto ajustable: el ajuste de esfuerzo de razonamiento permite asignar más cómputo a problemas difíciles y menos a consultas simples.
- Despliegue con cuantización FP8/8-bit: las etiquetas del repo indican pesos en FP8 y 8-bit, lo que facilita servir el modelo en infraestructura con memoria reducida frente a precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de "Evaluation Results" para el modelo base, pero los datos numéricos no están incluidos en la información proporcionada; tampoco se incluyen cifras concretas de los gráficos de rendimiento agéntico ni de la reducción de KV cache más allá de las ratios citadas (aproximadamente 4× y 437× de reducción frente a DeepSeek-V4-Flash y DeepSeek-V1, respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 510,3 GB en safetensors; el tamaño de pesos en memoria no debe inferirse del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es transformers; no se documentan opciones de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible. La model card cita mejoras de eficiencia (8B activos en prefill, 16B en decode, KV cache de 890 bytes por token y decodificación especulativa DSpark), pero sin cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV cache por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B backbone + 196B Engram; 8B/16B activos (prefill/decode) | Hasta 1M tokens | 890 bytes (FP4) | MIT | Hugging Face (repo `Dry56/DeepSeek-V4.1-Flash`) |
| DeepSeek-V4-Flash | No disponible | No disponible | Aproximadamente 4× mayor que V4.1-Flash | No disponible | No disponible |
| DeepSeek-V1 | No disponible | No disponible | Aproximadamente 437× mayor que V4.1-Flash | No disponible | No disponible |

Los datos de DeepSeek-V4-Flash y DeepSeek-V1 proceden únicamente de las ratios de reducción de KV cache citadas en la model card; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible de forma explícita; como modelo generativo autorregresivo, es aplicable el riesgo general de alucinación, pero no se documentan evaluaciones al respecto.
- Limitaciones de contexto o idioma: el contexto máximo es de 1M tokens; los idiomas soportados no están listados.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantía; no se documentan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor listado es `Dry56`, no la organización `deepseek-ai`; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- El tamaño del repo (510,3 GB) implica requisitos de almacenamiento considerables y descargas muy largas.
- No se documentan opciones de despliegue eficiente (vLLM, llama.cpp, Ollama, TGI) ni cifras de latencia o throughput, lo que dificulta planificar producción.
- La model card no incluye resultados numéricos de benchmarks, por lo que el rendimiento real no puede verificarse con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Dry56/DeepSeek-V4.1-Flash
- Informe técnico (enlace citado en la model card): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
