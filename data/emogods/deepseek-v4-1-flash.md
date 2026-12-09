# emogods/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de mezcla de expertos (MoE) publicado en Hugging Face bajo el identificador `emogods/DeepSeek-V4.1-Flash`, con un total de 763.205.315.794 parámetros según los pesos en safetensors. La model card lo describe como un modelo de 552B parámetros de espina dorsal con arquitectura Causal Encoder-Decoder (CED) de 40 capas y soporte de contextos de hasta un millón de tokens, capaz de procesar imágenes y texto de forma nativa y de generar texto de manera autorregresiva.

Su propuesta central es la eficiencia en cargas de trabajo con mucho input (agénticas): activa unos 8B parámetros por token durante la fase de prefill y unos 16B durante la decodificación, y reduce la caché KV global a unos 890 bytes por token mediante Compressed Sparse Attention 2 (CSA2) y caché KV principal en FP4. Incorpora además componentes como Engram conditional memory (196B parámetros de acceso disperso) y decodificación especulativa DSpark.

El modelo se entrena desde cero sobre un corpus multimodal de 45T tokens y sigue un pipeline de post-entrenamiento SFT → RL → destilación on-policy, con un ajuste de esfuerzo de razonamiento continuo (entero de 1 a 100). Es relevante ahora porque ataca el cuello de botella de memoria de la caché KV en despliegues agénticos de contexto largo, un factor que limita el coste de inferencia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED): transformer de 40 capas (20 de encoder causal + 20 de decoder), MoE con atención dispersa CSA2 |
| Parametros totales | 763.205.315.794 (dato real de safetensors); la model card indica 552B de espina dorsal más 196B de Engram conditional memory |
| Parametros activos | 8B por token en prefill; 16B por token en decode |
| Longitud de contexto | Hasta 1.000.000 tokens (entrenamiento con atención dispersa a 64K y extensión a 1M a los 34T tokens) |
| Tipos de cuantizacion | Pesos publicados en 8-bit / FP8; caché KV principal en FP4 (formato E2M1 con una escala E4M3 por cada 16 canales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura CED separa el modelo en un encoder causal de 20 capas y un decoder de 20 capas. La innovación clave es que la caché KV global del decoder se proyecta desde los estados ocultos finales del encoder, en lugar de derivarse de los estados de cada capa del decoder; esto permite activar solo 8B parámetros por token en prefill y 16B en decode. La técnica SWA Bounded Replay reconstruye los estados KV de ventana deslizante que faltan replicando únicamente los *n*_win tokens más recientes, lo que evita persistir esa caché en SSD y reduce la huella KV persistente a aproximadamente 1/8 de la de DeepSeek-V4-Flash.

CSA2 asigna a cada capa de atención uno de tres modos estáticos (Full, Reindex o Reuse) para compartir la KV principal y la K del indexador entre capas y reutilizar los índices Top-K de atención dispersa. En el decoder, un indexador disperso jerárquico restringe las capas de indexación posteriores a un conjunto de candidatos construido por la primera capa en modo Full, acotando el coste del indexador con independencia de la longitud de contexto. Cada capa MoE usa 1 experto compartido y 384 expertos enrutados, activando 6 expertos enrutados por token. El componente multimodal lo forman un encoder visual DeepSeek-ViT (entrenado desde cero con 2D-RoPE y downsampling pixel-unshuffle 3×3) y un proyector MLP de dos capas que convierte las imágenes en embeddings visuales procesados conjuntamente con el texto desde el inicio del preentrenamiento.

El preentrenamiento se realiza desde cero sobre 45T tokens multimodales. El post-entrenamiento sigue el paradigma SFT → RL → destilación on-policy sin modificaciones algorítmicas; los cambios sustantivos están en el pipeline de datos, con síntesis automática a gran escala de tareas y entornos agénticos y escalado progresivo de datos, tareas y rollouts.

## Capacidades

- Generación de texto autorregresiva y razonamiento con esfuerzo controlable mediante un ajuste entero de 1 a 100 que intercambia coste de inferencia por precisión.
- Procesamiento nativo de imágenes y texto (pipeline image-text-to-text), con embeddings visuales integrados desde el preentrenamiento.
- Capacidades agénticas: la model card menciona síntesis automática de tareas y entornos agénticos en el post-entrenamiento y evalúa el modelo en benchmarks agénticos.
- Decodificación especulativa DSpark con generación de borradores semiautorregresiva y verificación programada por confianza.
- Memoria condicional Engram de 196B parámetros con acceso disperso mediante lookup basado en tokens.
- Soporte de contextos de hasta 1M tokens, orientado a cargas con mucho input.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de contexto largo: el modelo puede mantener conversaciones y planes de varios pasos sobre ventanas de hasta 1M tokens con una caché KV de unos 890 bytes por token, lo que abarata el coste de memoria en sesiones agénticas prolongadas.
- Procesamiento de documentos extensos con imágenes: informes, contratos o expedientes con figuras y tablas se pueden pasar completos al modelo gracias a la entrada multimodal y al contexto de 1M tokens, evitando pipelines de troceado.
- Asistencia técnica sobre repositorios de código: la ventana larga permite incluir grandes porciones de un repositorio junto con la pregunta, y el modo de razonamiento controlable permite subir el esfuerzo en consultas complejas y bajarlo en las triviales.
- Automatización de atención al cliente multi-turno: la arquitectura CED con prefill barato (8B activos por token) favorece escenarios donde el input crece mucho y la salida es corta, típico de conversaciones con historial largo.
- Análisis de imágenes en flujos de trabajo documentales: digitalización y extracción de información de capturas, diagramas o formularios combinando el encoder DeepSeek-ViT con el decoder de texto.
- Investigación sobre eficiencia de inferencia: el modelo sirve como referencia para estudiar compresión de caché KV (CSA2, FP4, SWA Bounded Replay) y decodificación especulativa en despliegues de producción.
- Evaluación comparativa de modelos MoE multimodales: útil para reproducir los benchmarks agénticos reportados por el autor y contrastar el coste por token frente a generaciones anteriores de DeepSeek.

## Benchmarks y rendimiento

La model card incluye una sección de resultados de evaluación con gráficas de rendimiento agéntico y una tabla de modelos base, pero los valores numéricos no están presentes en la información proporcionada (el texto se interrumpe antes de los datos). No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 510,3 GB con pesos en 8-bit/FP8, por lo que se necesita al menos ese orden de magnitud de memoria agregada; con cuantizaciones adicionales no disponibles en la información, la huella sería menor.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el despliegue requiere múltiples aceleradores de centro de datos (clase A100/H100) o particionado entre varias GPU.
- ¿Cabe en GPU de consumo? No con los pesos publicados; no se dispone de datos sobre variantes cuantizadas a 4-bit que pudieran cambiar esta conclusión.
- Opciones de despliegue: la librería declarada es transformers; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card destaca la reducción de caché KV (890 bytes por token, aproximadamente 1/4 de DeepSeek-V4-Flash y 437 veces menos que DeepSeek-V1) como principal ventaja de coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B espina dorsal + 196B Engram (763B en safetensors) | 1M tokens | MIT | Caché KV de 890 bytes/token; 8B activos en prefill, 16B en decode |
| DeepSeek-V4-Flash | No disponible | No disponible | No disponible | Referencia de la model card: caché KV aproximadamente 4 veces mayor |
| DeepSeek-V1 | No disponible | No disponible | No disponible | Referencia de la model card: caché KV aproximadamente 437 veces mayor |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; como modelo generativo de gran escala, es esperable, pero no hay datos concretos.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad fuera de los idiomas del corpus de entrenamiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene verificar el texto completo de la licencia en el repositorio.
- El repositorio es una publicación de un tercero (`emogods`) con 0 descargas y 0 likes; no se confirma que sea una publicación oficial de DeepSeek AI, por lo que la procedencia de los pesos debe validarse antes de usarlos en producción.
- El tamaño del repo (510,3 GB) y la falta de datos sobre cuantizaciones adicionales limitan el despliegue a infraestructura grande.
- La model card está incompleta en la sección de evaluación, así que no hay evidencia numérica publicada de rendimiento en esta fuente.
- El ajuste de esfuerzo de razonamiento (1-100) implica que un valor mal configurado puede degradar la precisión o disparar el coste.

## Enlaces

- Hugging Face: https://huggingface.co/emogods/DeepSeek-V4.1-Flash
- Página oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
- Informe técnico (referenciado en la model card): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
