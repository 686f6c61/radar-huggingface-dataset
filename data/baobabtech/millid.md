# baobabtech/millid

## Resumen

MillID (MultiLingual Language IDentifier) es una familia de modelos de identificacion de idioma desarrollada por baobabtech, un proyecto con sello europeo (region: eu). El repositorio `baobabtech/millid` actua como punto de entrada y leaderboard de la familia, que comprende tres variantes: tiny v1.5 (2.9M parametros), medium v1 (115M) y large v1.5 (192.6M). El modelo resuelve la tarea de clasificacion de texto para determinar el idioma de un fragmento, cubriendo 1.641 etiquetas linguisticas, una cobertura muy superior a la de fastText (218 idiomas) y cercana a GlotLID (mas de 2.000).

La relevancia de MillID radica en su relacion calidad-tamano: la variante tiny, con solo 2.9M de parametros, alcanza un macro F1 de 0.9554 en el conjunto de test completo (1.621 idiomas), frente a 0.9755 de GlotLID con 1.7 GB de pesos. La variante large (192.6M) llega a 0.9646. Los modelos estan pensados para ejecutarse en Python y JavaScript sin servidor, lo que facilita su integracion en pipelines de filtrado de datos y clasificacion en el navegador.

La licencia Apache 2.0 y el formato PyTorch lo hacen adecuado tanto para investigacion como para uso comercial. El proyecto incluye un dataset publico (`baobabtech/millid-dataset`) con los splits de entrenamiento y test, lo que permite reproducir y auditar los resultados del leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto, libreria PyTorch) |
| Parametros totales | 2.9M (tiny v1.5) / 115.0M (medium v1) / 192.6M (large v1.5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 1.641 etiquetas linguisticas |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors no confirmado) |

## Arquitectura y entrenamiento

No se detalla en la model card la arquitectura interna de los modelos (tipo de encoder, numero de capas, dimension oculta) ni el numero exacto de tokens de entrenamiento. La informacion disponible indica que se trata de clasificadores de texto entrenados sobre el dataset `baobabtech/millid-dataset`, cuyos pasajes provienen de FinePDFs y FineWeb-2. El conjunto de test contiene pasajes de documentos nunca vistos en entrenamiento, y el dataset publico mantiene los mismos splits con un test un 1.3% mas pequeno (se retiene una pequena proporcion de pasajes).

Un aspecto tecnico destacable es la evaluacion por etiquetas: los modelos externos (GlotLID y fastText) se restringen al conjunto de etiquetas de MillID para una comparacion justa, y las etiquetas de fastText se mapean a la ortografia de MillID (Han simplificado y tradicional como `Hani`, `pes`/`prs` como `fas`, `est` como `ekk`, `tgl` como `fil`). La metrica principal es macro F1, con cada idioma ponderado por igual. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, dado que es un modelo de clasificacion y no generativo.

## Capacidades

- Identificacion de idioma sobre texto, con 1.641 etiquetas linguisticas posibles.
- Clasificacion de texto multilingue (pipeline `text-classification`).
- Inferencia en Python y en JavaScript sin necesidad de servidor, segun el repositorio del proyecto.
- Evaluacion con Top-1, Top-3, macro precision, macro recall y macro F1 por idioma.
- Cobertura de idiomas de bajos recursos: alcanza F1 >= 0.9 en 1.478 de sus 1.621 idiomas (variante large) y 1.446 (variante tiny).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, al ser un modelo exclusivamente de clasificacion.

## Casos de uso

- Filtrado de corpus multilingues: clasificar pasajes de datasets como FineWeb-2 o FinePDFs por idioma antes de entrenar modelos mayores, usando la variante tiny (2.9M) para procesar grandes volumenes con bajo coste computacional.
- Enrutamiento linguistico en pipelines de NLP: detectar el idioma de una consulta para dirigirla al modelo o al recurso adecuado (traduccion, tokenizador, modelo especifico de idioma).
- Moderacion y analisis de contenido en plataformas: etiquetar automaticamente el idioma de comentarios o publicaciones para aplicar politicas por region o idioma.
- Clasificacion en el navegador: al disponer de ejecucion en JavaScript sin servidor, la variante tiny puede integrarse en aplicaciones web para detectar el idioma de entrada del usuario en tiempo real.
- Investigacion en linguistica computacional: usar el dataset publico y los modelos para estudiar el rendimiento de identificadores de idioma en lenguas de bajos recursos, con splits reproducibles.
- Preprocesamiento de datos para entrenamiento: limpiar y balancear corpus multilingues, asegurando la composicion linguistica del dataset antes de entrenar modelos generativos.
- Deteccion de idioma en sistemas de atencion al cliente: identificar el idioma del mensaje entrante para activar respuestas o agentes en el idioma correcto con cobertura amplia de lenguas.

## Benchmarks y rendimiento

Datos del leaderboard publicado en la model card. Macro F1 por conjunto de evaluacion:

| Conjunto | Idiomas | tiny v1.5 | medium v1 | large v1.5 | GlotLID | fastText |
|---|---|---|---|---|---|---|
| `test` | 1.621 | 0.9554 | 0.9576 | 0.9646 | 0.9755 | 0.0659 |
| `test-common` | 213 | 0.9513 | 0.9527 | 0.9594 | 0.9846 | 0.9173 |
| `udhr` | 358 | 0.8764 | 0.8780 | 0.8812 | 0.8873 | 0.3499 |
| `udhr-common` | 170 | 0.9513 | 0.9480 | 0.9529 | 0.9659 | 0.9329 |
| `udhr-all` | 429 | 0.7149 | 0.7184 | 0.7201 | 0.7245 | 0.2797 |

Resultados detallados en `test` (todos los idiomas, documentos no vistos):

| Sistema | Tamano | Top-1 | Top-3 | Macro P | Macro R | Macro F1 | F1 >= 0.9 |
|---|---|---|---|---|---|---|---|
| GlotLID | 1.7 GB | 0.9783 | 0.9978 | 0.9778 | 0.9765 | 0.9755 | 1.490 |
| large v1.5 | 192.6M | 0.9674 | 0.9924 | 0.9655 | 0.9663 | 0.9646 | 1.478 |
| medium v1 | 115.0M | 0.9616 | 0.9910 | 0.9564 | 0.9614 | 0.9576 | 1.451 |
| tiny v1.5 | 2.9M | 0.9587 | 0.9890 | 0.9550 | 0.9588 | 0.9554 | 1.446 |
| fastText | 1.2 GB | 0.2515 | 0.2611 | 0.0521 | 0.1209 | 0.0659 | 26 |

En `test-common` (213 idiomas que los tres sistemas conocen), large v1.5 obtiene macro F1 de 0.9594 frente a 0.9846 de GlotLID y 0.9173 de fastText. La model card advierte de un sesgo a favor de GlotLID: los pasajes de FinePDFs y FineWeb-2 fueron etiquetados por GlotLID, y GlotLID se entreno con UDHR, lo que favorece sus puntuaciones en ambos conjuntos.

## Requisitos de hardware

- VRAM estimada: la variante tiny (2.9M) requiere apenas unos MB de memoria; medium (115M) y large (192.6M) son manejables en cualquier GPU consumer con 2-4 GB de VRAM en FP32.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o RTX 4090 son mas que suficientes. La familia esta disenada para ser ligera.
- Cabe en GPU consumer: si, todas las variantes, incluidas GPUs de gama baja e incluso CPU.
- Opciones de despliegue: PyTorch en Python y ejecucion en JavaScript sin servidor (segun el repositorio del proyecto). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano reducido sugiere inferencia muy rapida.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Macro F1 (`test`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MillID large v1.5 | 192.6M | 1.641 | 0.9646 | Apache 2.0 | Hugging Face |
| MillID tiny v1.5 | 2.9M | 1.641 | 0.9554 | Apache 2.0 | Hugging Face |
| GlotLID | 1.7 GB | >2.000 | 0.9755 | no disponible en la informacion | Hugging Face |
| fastText (NLLB) | 1.2 GB | 218 | 0.0659 (restringido a etiquetas MillID) | no disponible en la informacion | Hugging Face |

MillID ofrece una relacion calidad-tamano notable: tiny v1.5 logra un macro F1 de 0.9554 con 2.9M de parametros, frente a 0.9755 de GlotLID con 1.7 GB. En el subconjunto `test-common`, fastText se acerca (0.9173) pero con mucha menor cobertura linguistica (218 idiomas frente a 1.641).

## Limitaciones y advertencias

- Sesgo de evaluacion: los pasajes de FinePDFs y FineWeb-2 fueron etiquetados por GlotLID, y GlotLID se entreno con UDHR, lo que favorece a GlotLID en los benchmarks presentados.
- Rendimiento desigual por idioma: el macro F1 en `udhr-all` cae a 0.7201 (large v1.5), indicando dificultades en idiomas de UDHR fuera del conjunto conocido o de bajos recursos.
- Cobertura limitada frente a GlotLID: 1.641 etiquetas frente a mas de 2.000 de GlotLID.
- fastText queda muy penalizado cuando se restringe a las etiquetas de MillID (macro F1 0.0659 en `test`), lo que refleja su menor cobertura, no necesariamente su calidad en los idiomas que conoce.
- No es un modelo generativo: no soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No se documentan sesgos especificos, riesgos de alucinacion (no aplica a clasificacion) ni limitaciones de contexto o idioma mas alla de las indicadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del dataset subyacente (`baobabtech/millid-dataset`) para produccion.
- El repositorio `baobabtech/millid` registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente o de baja adopcion; conviene validar su robustez en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baobabtech/millid
- Variante tiny v1.5: https://huggingface.co/baobabtech/millid-tiny-v1.5
- Variante medium v1: https://huggingface.co/baobabtech/millid-medium-v1
- Variante large v1.5: https://huggingface.co/baobabtech/millid-large-v1.5
- Dataset: https://huggingface.co/datasets/baobabtech/millid-dataset
- Codigo y ejecucion en Python/JavaScript: https://github.com/baobab-tech/millid
- GlotLID (modelo comparado): https://huggingface.co/cis-lmu/glotlid
- fastText language identification (modelo comparado): https://huggingface.co/facebook/fasttext-language-identification
