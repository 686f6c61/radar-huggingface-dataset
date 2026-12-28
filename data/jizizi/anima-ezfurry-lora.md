# jizizi/Anima-EZFurry-LoRA

## Resumen

Anima EZFurry LoRA es un adaptador LoRA de generación de imágenes texto-a-imagen (text-to-image) entrenado sobre el modelo base circlestone-labs/Anima (Anima Base v1.0). Lo publica el usuario jizizi en Hugging Face y está orientado a la generación de ilustraciones de animales antropomórficos (furry). El repositorio contiene 50 checkpoints independientes procedentes de una única ejecución de entrenamiento; cada archivo safetensors es un adaptador autónomo para el mismo modelo base y debe cargarse de uno en uno en un flujo compatible con Anima.

El adaptador se entrenó con rango 32 y alpha 32 (más AdaLN de rango 16), 8 imágenes por lote con acumulación de gradientes en 2 pasos, y 242 actualizaciones del optimizador por época hasta un total de 12.100 actualizaciones. Es un recurso de ajuste estilístico y temático, no un modelo autónomo: no incluye imágenes del dataset, previsualizaciones, estado del optimizador ni el modelo base.

Su relevancia es limitada por ahora: cero descargas y cero likes en el momento de la ficha, licencia no especificada y metadatos del dataset eliminados. Resulta útil únicamente para quienes ya trabajan con Anima y quieran añadir un sesgo hacia ilustración furry, asumiendo la ausencia de información sobre calidad visual, licencia y composición de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusión texto-a-imagen circlestone-labs/Anima; rango 32, alpha 32, AdaLN rango 16 |
| Parametros totales | No disponible (adaptador LoRA; el repo ocupa 5,5 GB con 50 checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (las etiquetas de caption del entrenamiento eran mixtas, en etiquetas e lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un transformer completo. El entrenamiento se aplicó sobre Anima Base v1.0 con rango 32, alpha 32 y un adaptador AdaLN de rango 16. Cada uno de los 50 checkpoints publicados corresponde a una época distinta de la misma ejecución y es autónomo respecto a los demás: el flujo debe cargar un único checkpoint cada vez.

Los datos de entrenamiento son 3.872 imágenes por época, con captions mixtos (etiquetas y lenguaje natural). El optimizador fue Prodigy con decaimiento coseno y una ratio de learning rate mínimo de 0,2, con 242 actualizaciones por época y 12.100 actualizaciones totales, usando tamaño de lote 8 y dos pasos de acumulación de gradientes. El repositorio incluye la configuración de entrenamiento sin rutas específicas de máquina (config/train.toml), una curva de pérdida por época (analysis/loss.csv) y estadísticas de pesos por checkpoint (analysis/weight_analysis.csv). El propio autor advierte de que una pérdida de entrenamiento menor no implica mejor calidad visual. La metadata del dataset y los recuentos de etiquetas se eliminaron de los archivos públicos, aunque el contenido de los tensores permanece sin cambios.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada estilísticamente hacia ilustración de animales antropomórficos (furry).
- Aplicación como adaptador sobre circlestone-labs/Anima, combinable con el modelo base en flujos Compatibles con Anima.
- Selección entre 50 checkpoints (épocas E1 a E50) para ajustar el grado de sobreentrenamiento estilístico.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada/salida más allá de la generación de imagen.
- No se documenta soporte multilingüe específico.
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Generación de arte conceptual furry: cargar un checkpoint concreto (por ejemplo E50) sobre Anima Base v1.0 y usar prompts descriptivos para producir bocetos de personajes antropomórficos en un flujo de ilustración personal o editorial.
- Exploración de variantes estilísticas entre épocas: como hay 50 checkpoints de la misma ejecución, se pueden comparar E20 frente a E50 para elegir el grado de adherencia al estilo frente a la flexibilidad del modelo base.
- Creación de iconos y avatares temáticos: el adaptador puede emplearse en pipelines de generación masiva de retratos de personajes antropomórficos, aunque la falta de datos de licencia impide su uso comercial sin revisión previa.
- Prototipado de personajes para juegos o cómics indie: servir como base de iteración rápida en una dirección artística concreta antes de encargar arte final.
- Estudio comparativo de adaptadores LoRA: el repositorio incluye loss.csv y weight_analysis.csv con estadísticas de cada checkpoint, útil como caso de análisis reproductible de entrenamiento (rango, optimizador, actualizaciones).
- Dataset de referencia metodológica: config/train.toml documenta una receta completa de LoRA (Prodigy, coseno con ratio mínimo 0,2, lote 8 con acumulación 2) sin rutas privadas, aprovechable para estudiar hiperparámetros de adaptadores en modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye la curva de pérdida de entrenamiento (analysis/loss.csv) y estadísticas de pesos (analysis/weight_analysis.csv), que no constituyen mediciones de calidad visual ni de rendimiento comparativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende por completo del modelo base Anima, cuyos requisitos no se detallan; el adaptador LoRA añade una sobrecarga mínima respecto al base.
- GPU recomendadas: no disponibles. Al cargar un adaptador sobre un modelo de difusión, normalmente se requiere GPU con memoria suficiente para el modelo base, pero no se especifican requisitos concretos en la ficha.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: cualquier flujo compatible con Anima; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jizizi/Anima-EZFurry-LoRA | LoRA texto-a-imagen (furry) | circlestone-labs/Anima | No aplica | No disponible | Hugging Face (0 descargas, 0 likes) |
| circlestone-labs/Anima (Anima Base v1.0) | Modelo base de difusión texto-a-imagen | — | No disponible | No disponible | Hugging Face |
| Otros LoRA furry sobre modelos de difusión | LoRA texto-a-imagen | Diversos | No aplica | No disponible | no disponible (no se proporcionan referencias) |

No se dispone de datos de parámetros, rendimiento ni licencia de los modelos comparables a partir de la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin contactar con el autor.
- Metadata del dataset eliminada: se desconoce la composición real de las 3.872 imágenes por época y los recuentos de etiquetas, lo que impide auditar sesgos o contenido.
- Riesgo de alucinación: como modelo generativo de imágenes, puede producir anatomía incorrecta, artefactos y atributos incoherentes con el prompt.
- Sesgo derivado del dataset: el adaptador empuja explícitamente hacia ilustración de animales antropomórficos; fuera de ese dominio puede degradar la fidelidad respecto al modelo base.
- Advertencia del propio autor: una pérdida de entrenamiento menor no implica mejor calidad visual; los 50 checkpoints no son apilables entre sí, hay que cargar uno cada vez.
- No se incluyen imágenes de ejemplo, previsualizaciones ni estado del optimizador; la evaluación visual queda por completo en manos del usuario.
- El repositorio no incluye el modelo base: es un adaptador dependiente de circlestone-labs/Anima, del que no se detallan requisitos ni licencia.
- Uso en producción no recomendado sin validar previamente licencia, calidad y cumplimiento legal del dataset oculto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jizizi/Anima-EZFurry-LoRA
- Repositorio de archivos (checkpoints): https://huggingface.co/jizizi/Anima-EZFurry-LoRA/tree/main/checkpoints
- Checkpoint E50: https://huggingface.co/jizizi/Anima-EZFurry-LoRA/blob/main/checkpoints/EZFurry-E50.safetensors
- Checksums SHA-256: https://huggingface.co/jizizi/Anima-EZFurry-LoRA/blob/main/SHA256SUMS
- Configuración de entrenamiento: https://huggingface.co/jizizi/Anima-EZFurry-LoRA/blob/main/config/train.toml
- Curva de pérdida: https://huggingface.co/jizizi/Anima-EZFurry-LoRA/blob/main/analysis/loss.csv
- Estadísticas de pesos: https://huggingface.co/jizizi/Anima-EZFurry-LoRA/blob/main/analysis/weight_analysis.csv
- Modelo base: https://huggingface.co/circlestone-labs/Anima
