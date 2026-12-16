# DrQY/VideoMAEv2_TikTok

## Resumen

VideoMAEv2_TikTok es un repositorio de pesos preentrenados y ajustados de VideoMAE V2 (Video Masked Autoencoder with Dual Masking) para clasificación de acciones en vídeo, desarrollado por Yang Qian y colaboradores en el marco del proyecto Hashtag2Action (ICCV 2025 Workshops). El modelo se preentrena de forma auto-supervisada sobre 283,582 clips de TikTok recuperados mediante 386 hashtags, y se ofrece en dos variantes de backbone: ViT-B y ViT-G, ambas con parche de 16x16 y resolución 224.

El problema que resuelve es el reconocimiento de acciones humanas en vídeos cortos de plataformas sociales, un dominio con distribución muy distinta a los datasets clásicos (Kinetics-400, Something-Something V2). La relevancia actual radica en que demuestra que el preentrenamiento auto-supervisado con datos no etiquetados de TikTok transfiere bien a benchmarks estándar: el ViT-G ajustado alcanza un 85,5% de Top-1 en Kinetics-400 y un 99,1% en UCF101.

El repositorio incluye checkpoints preentrenados (para iniciar nuevas tareas) y checkpoints ajustados en Kinetics-400, con pesos en formato PyTorch `.pth`. La licencia es MIT y el tamaño total del repositorio es de 28,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VideoMAE V2 (ViT con dual masking, patch 16x16, resolución 224) |
| Parametros totales | No disponible de forma explícita (backbones ViT-B y ViT-G) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por vídeo; clips de 16 frames en la configuración estándar de VideoMAE V2, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en `.pth`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | No disponible (modelo de visión, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` |

## Arquitectura y entrenamiento

VideoMAE V2 es un Video Masked Autoencoder con dual masking: se enmascaran tanto parches espaciales como tokens temporales, y el modelo reconstruye las partes ocultas del vídeo. Esta estrategia permite escalar el preentrenamiento a modelos grandes (ViT-G) con una fracción reducida de los tokens visibles, lo que reduce el coste computacional frente a enfoques que procesan el vídeo completo.

El preentrenamiento de este repositorio se realizó desde cero sobre 283,582 clips de TikTok obtenidos a partir de 386 hashtags, con filtrado de clips y verificación de frames muestreados para asegurar la presencia de personas. Posteriormente, cada backbone se ajustó por separado en Kinetics-400 y Something-Something V2; para UCF101 y HMDB51 se partió de los checkpoints de Kinetics-400. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo discriminativo de clasificación.

## Capacidades

- Clasificación de acciones en vídeo (video-classification) sobre clips cortos.
- Extracción de representaciones de vídeo mediante los backbones preentrenados ViT-B y ViT-G, útiles para transfer learning a nuevas tareas.
- Ajuste fino supervisado sobre datasets de reconocimiento de acciones (Kinetics-400, Something-Something V2, UCF101, HMDB51).
- Preentrenamiento auto-supervisado reutilizable: los checkpoints `pretrain_*` permiten iniciar tareas nuevas sin partir de cero.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual y discriminativo.
- No dispone de capacidades multilingües ni de procesamiento de audio.

## Casos de uso

- Moderación y etiquetado de contenido en plataformas de vídeo corto: el modelo clasifica acciones humanas en clips de TikTok, lo que permite etiquetar automáticamente grandes volúmenes de vídeo generado por usuarios sin depender de anotación manual.
- Búsqueda y recomendación por acción: usar las representaciones del backbone para indexar clips según la acción realizada y alimentar sistemas de recuperación o recomendación semántica.
- Investigación en aprendizaje auto-supervisado de vídeo: los checkpoints preentrenados sirven como punto de partida para estudiar transferencia desde datos no etiquetados de redes sociales a benchmarks académicos.
- Análisis de comportamiento en estudios sociales o de salud pública: clasificar acciones en vídeos públicos de TikTok para estudios observacionales, respetando los requisitos éticos y de privacidad indicados por los autores.
- Detección de acciones en pipelines de vigilancia o análisis deportivo: el ViT-G ajustado en Kinetics-400 (85,5% Top-1) es adecuado para reconocer las 400 clases de acciones estándar en vídeo no editado.
- Generación de datasets etiquetados a bajo coste: usar el modelo ajustado para preetiquetar clips y reducir el esfuerzo de anotación humana en la construcción de nuevos corpus de acciones.
- Benchmarking de modelos de vídeo: servir como referencia reproducible (ViT-B y ViT-G, con y sin ajuste) para comparar arquitecturas de video masked autoencoding.

## Benchmarks y rendimiento

Resultados de Top-1 accuracy publicados en la model card:

| Dataset | ViT-B | ViT-G |
|---|---:|---:|
| Kinetics-400 | 81,1% | 85,5% |
| Something-Something V2 | 69,2% | 74,3% |
| UCF101 | 97,5% | 99,1% |
| HMDB51 | 83,9% | 86,1% |

Los ajustes en Kinetics-400 y Something-Something V2 se hicieron por separado para cada backbone; UCF101 y HMDB51 parten de los checkpoints de Kinetics-400. No se han publicado en la información disponible resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un ViT-B con patch 16 y resolución 224 en clips de 16 frames suele requerir del orden de 2-4 GB en FP16, y un ViT-G del orden de 8-16 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del backbone ViT-G, se espera que requiera GPU de gama alta (A100, H100 o RTX 4090) para ajuste fino; el ViT-B podría caber en GPUs de consumo.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: los pesos están en `.pth` de PyTorch y el código de referencia es el repositorio oficial VideoMAE V2 (OpenGVLab). No se publican versiones GGUF, ONNX ni integraciones con vLLM, llama.cpp u Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de una comparativa con otros modelos de reconocimiento de acciones (por ejemplo, variantes de VideoMAE, TimeSformer o MViT) más allá de los propios resultados de ViT-B frente a ViT-G. Los datos disponibles permiten comparar únicamente las dos variantes del propio repositorio:

| Modelo | Backbone | Kinetics-400 Top-1 | Something-Something V2 Top-1 | Licencia |
|---|---|---:|---:|---|
| VideoMAEv2_TikTok ViT-B | ViT-B | 81,1% | 69,2% | MIT |
| VideoMAEv2_TikTok ViT-G | ViT-G | 85,5% | 74,3% | MIT |

## Limitaciones y advertencias

- Sesgos conocidos: el preentrenamiento procede de vídeos públicos de TikTok seleccionados por hashtags, por lo que hereda los sesgos de contenido, demografía y distribución de esa plataforma.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en acciones ambiguas o fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni audio; los hashtags solo se usaron para recuperar vídeos, no como entrada del modelo.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero los autores indican que el uso debe respetar los requisitos aplicables de datasets, plataforma, privacidad y ética de investigación, y que la publicación no implica respaldo del contenido original de la plataforma.
- Caveats para producción: el repositorio pesa 28,9 GB y los pesos están en `.pth`, sin cuantizaciones ni formatos de despliegue optimizados publicados; el modelo es discriminativo y no genera texto, por lo que no debe tratarse como un modelo de lenguaje.
- La información sobre número exacto de parámetros, VRAM y requisitos de hardware no está disponible en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/DrQY/VideoMAEv2_TikTok
- Proyecto Hashtag2Action: https://yangqiantwx.github.io/hashtag2action/
- Paper ICCV 2025 Workshops: https://openaccess.thecvf.com/content/ICCV2025W/SVU/papers/Qian_Hashtag2Action_Data_Engineering_and_Self-Supervised_Pre-Training_for_Action_Recognition_in_ICCVW_2025_paper.pdf
- Código VideoMAE V2: https://github.com/OpenGVLab/VideoMAEv2
- arXiv VideoMAE V2: https://arxiv.org/abs/2303.16727
- arXiv versión anterior (2024): https://arxiv.org/abs/2402.08875
- DOI: https://doi.org/10.57967/hf/3179
