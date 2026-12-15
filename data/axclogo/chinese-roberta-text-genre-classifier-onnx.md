# AxcLogo/chinese-roberta-text-genre-classifier-onnx

## Resumen

El modelo `chinese-roberta-text-genre-classifier-onnx` es un clasificador de genero textual en chino de siete clases desarrollado por el usuario AxcLogo. Su proposito no es identificar el tema de un texto, sino su tipo de contenido: relato en primera persona, noticia, consejo divulgativo, comunicado oficial, anuncio publicitario, discusion o contenido invalido. Se apoya en `hfl/minirbt-h288`, un modelo BERT de 6 capas y 288 dimensiones ocultas (12 millones de parametros) destilado a partir de un profesor de 12 capas `hfl/chinese-roberta-wwm-ext` afinado en la misma tarea.

El modelo se distribuye como ONNX cuantizado dinamicamente a INT8, con un peso de aproximadamente 10,2 MB y un rendimiento declarado de unas 100 clasificaciones por segundo en un solo nucleo de CPU. Esta orientacion a entornos de bajos recursos (edge, CPU mononucleo, sin dependencia de PyTorch ni Transformers) lo hace relevante para tareas de pre-filtrado y triaje de contenido generado por usuarios a gran escala, donde el coste por inferencia y la latencia importan mas que la maxima precision posible.

La ficha se basa en la informacion publicada en la model card y en los metadatos del repositorio de Hugging Face. No se dispone de informacion sobre el proceso de anotacion de datos, el tamano exacto del conjunto de entrenamiento ni resultados de benchmarks frente a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (6 capas, 8 cabezas de atencion, hidden size 288, FFN 1152) |
| Parametros totales | 12 millones (modelo base `hfl/minirbt-h288`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (cabeza y cola del texto) |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime `onnxruntime`), safetensors en el repositorio |
| Tarea | Clasificacion de genero textual en 7 clases |
| Vocabulario | 9.232 tokens WordPiece (podado desde 21.128) |
| Tamano del modelo | ~10,2 MB (repo completo 0,6 GB) |
| Runtime | ONNX Runtime `CPUExecutionProvider` |
| Dependencias | `onnxruntime`, `tokenizers`, `numpy` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura BERT estandar de 6 capas con 288 dimensiones ocultas y 8 cabezas de atencion, correspondiente al checkpoint `hfl/minirbt-h288` (revision `dc4eebb`). Fue obtenido mediante destilacion de conocimiento a partir de un profesor `hfl/chinese-roberta-wwm-ext` de 12 capas afinado tambien en la tarea de clasificacion de genero textual. La destilacion combina tres senales: divergencia KL sobre etiquetas suaves con temperatura T=2, entropia cruzada sobre etiquetas duras y error cuadratico medio sobre estados ocultos intermedios, aplicadas sobre datos etiquetados, texto no etiquetado del dominio y variantes aumentadas.

Tras la destilacion, el vocabulario se podo de 21.128 a 9.232 tokens WordPiece observados en el corpus del dominio; los caracteres no vistos se mapean a `[UNK]`. El modelo se exporto a ONNX y se cuantizo dinamicamente a INT8, lo que reduce el tamano a unos 10,2 MB. Segun el autor, la precision iguala a la de la version previa de 12 capas con una decima parte del tamano y unas 8 veces mas velocidad en CPU mononucleo. El preprocesado colapsa espacios en blanco y conserva cabeza y cola del texto hasta 256 tokens.

## Capacidades

- Clasificacion de texto chino en siete clases: `experience`, `news`, `tip`, `statement`, `ad`, `discussion` e `invalid`.
- Regla de desempate determinista por prioridad: `invalid` → `statement` → `news` → `experience` → `ad` → `tip` → `discussion`.
- Salida con etiqueta, puntuacion de confianza y distribucion de probabilidad sobre las siete clases.
- Metodo `classify_post` para concatenar titulo y cuerpo de una publicacion; los comentarios se clasifican de forma independiente.
- Procesamiento de textos cortos y medianos hasta 256 tokens.
- Ejecucion en CPU mononucleo con ONNX Runtime; opcion de `threads=2` para duplicar el rendimiento en equipos multinucleo.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es un clasificador discriminativo.

## Casos de uso

- Triaje de contenido generado por usuarios en plataformas sociales: clasificar publicaciones y comentarios antes de un analisis tematico permite separar relatos personales de noticias o anuncios y priorizar el enrutado.
- Deteccion de spam y publicidad encubierta: la clase `ad` permite filtrar promociones y generacion de leads en formularios y comentarios con un coste de inferencia muy bajo.
- Moderacion y filtrado de contenido: la clase `invalid` identifica placeholders, nombres sueltos, emojis o texto corrupto, y puede usarse como primer filtro antes de modelos mas costosos.
- Verificacion de fuentes y noticias: distinguir `news` de `experience` ayuda a enrutar contenidos hacia verificacion editorial o hacia canales de atencion al usuario.
- Procesamiento de formularios y reclamaciones: clasificar envios entrantes como relato de experiencia, comunicado o discusion permite asignarlos a colas de atencion adecuadas sin modelos generativos.
- Despliegue en edge o entornos sin GPU: con 10,2 MB y ejecucion en CPU mononucleo, es adecuado para gateways, dispositivos embebidos o servicios con presupuesto de memoria y latencia muy ajustado.
- Pre-filtrado en pipelines de analisis de opinion: al eliminar anuncios y contenido invalido antes de un analizador de sentimiento o de topicos se reduce el volumen procesado por modelos mas grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (held-out, time split) | 0,863 |
| F1 (clase `experience`) | 0,948 |
| F1 (clase `news`) | 0,868 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones frente a terceros ni para el resto de clases.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta pensado para ejecucion en CPU.
- GPU recomendadas: no disponibles; el runtime declarado es ONNX Runtime `CPUExecutionProvider`.
- Cabe en GPU consumer: no aplica; el uso previsto es CPU, incluido CPU mononucleo.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`; el repositorio incluye `inference.py` y `requirements.txt` con `onnxruntime`, `tokenizers` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: unas 100 clasificaciones por segundo en un solo nucleo de CPU; con `threads=2` se aproximadamente duplica en equipos multinucleo.
- Latencia estimada: no disponible de forma explicita, aunque a 100 textos por segundo en un nucleo corresponde un orden de 10 ms por texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `chinese-roberta-text-genre-classifier-onnx` (este) | 12 M (INT8, ~10,2 MB) | 256 tokens | Apache 2.0 | ONNX, CPU mononucleo, 7 clases |
| `hfl/minirbt-h288` | 12 M | 512 tokens (BERT estandar) | Apache 2.0 | Modelo base sin afinado para esta tarea |
| `hfl/chinese-roberta-wwm-ext` | ~102 M | 512 tokens | Apache 2.0 | Profesor de 12 capas; mayor coste y tamano |
| Version previa de 12 capas del mismo autor | no disponible | no disponible | no disponible | El autor indica que la version ONNX iguala su precision con 1/10 del tamano y ~8x velocidad |

No se dispone de datos de benchmarks comparativos frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; no se declara cobertura de otros idiomas.
- La ventana de 256 tokens implica truncado en textos largos, conservando solo cabeza y cola.
- El vocabulario podado a 9.232 tokens provoca que caracteres fuera del dominio se mapeen a `[UNK]`, lo que puede degradar la clasificacion en textos con jerga o dominios no vistos.
- La regla de desempate por prioridad puede asignar una clase dominante cuando un texto encaja en varias, lo que puede no coincidir con la intencion del usuario.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en textos ambiguos o muy cortos.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a texto adversarial.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el rendimiento en el dominio concreto antes de produccion.
- El autor indica que el profesor afinado no se distribuye, por lo que no es posible reproducir la destilacion a partir de los artefactos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/AxcLogo/chinese-roberta-text-genre-classifier-onnx
- Modelo base: https://huggingface.co/hfl/minirbt-h288
- Profesor: https://huggingface.co/hfl/chinese-roberta-wwm-ext
- Documentacion en chino: README_zh-CN.md (referenciado en la model card, sin URL directa disponible)
