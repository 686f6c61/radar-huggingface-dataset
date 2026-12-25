# ambuj1/medical-paper-sorter-0.6b-frugl

## Resumen

`ambuj1/medical-paper-sorter-0.6b-frugl` es un ajuste fino (LoRA fusionado) de Qwen/Qwen3-0.6B, publicado por el usuario ambuj1, especializado en clasificar articulos biomedicos de PubMed en cinco categorias de diseno de estudio: ensayo aleatorizado, revision sistematica, caso clinico, estudio observacional y revision. El modelo recibe un titulo y un resumen y devuelve una de esas cinco etiquetas como texto, lo que permite usarlo como clasificador mediante generacion condicionada.

Con 596 millones de parametros y un archivo GGUF de aproximadamente 1,2 GB, el modelo esta pensado para ejecutarse en local (portatiles Mac, Linux con OpenBLAS, Ollama) sin enviar datos a la nube. El autor reporta un 94,6% de acierto (473 de 500 articulos) en un conjunto de prueba de PubMed de 2019, igualando el resultado declarado de Claude Opus con prompt y muy por encima del 44,2% del Qwen3-0.6B base con el mismo prompt.

Su relevancia practica esta en el cribado inicial de revisiones sistematicas: clasificar cientos de referencias recuperadas de PubMed antes de la lectura manual, con coste nulo por llamada y privacidad total. El modelo se distribuye bajo licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA de rango 16 fusionado en los pesos |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | GGUF F16 (archivo `medical-paper-sorter-0.6b-f16.gguf`); otros formatos no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF (Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de 0,6B de parametros, y aplica un ajuste fino supervisado con LoRA de rango 16. El entrenamiento consistio en 474 pasos durante 3 horas y 11 minutos sobre una GPU T4 gratuita de Kaggle, usando frugl 0.5.10. El adaptador LoRA se fusiono posteriormente en los pesos base, por lo que el repositorio contiene un modelo completo listo para inferencia, no un adaptador separado.

Los datos de entrenamiento son 5.051 articulos de PubMed publicados entre 2014 y 2017, etiquetados con los tipos de publicacion oficiales de PubMed (no con respuestas generadas por otro modelo de IA). El conjunto de prueba son 500 articulos de 2019 (100 por categoria), filtrados para incluir solo articulos en ingles, indexados manualmente y con exactamente una de las cinco categorias. El autor indica que ningun articulo de prueba comparte mas del 60% de sus palabras con un articulo de entrenamiento, y que no se uso RLHF ni DPO. La tarea se plantea como generacion de texto condicionada por un prompt de sistema que enumera las cinco etiquetas posibles.

## Capacidades

- Clasificacion de articulos biomedicos en cinco categorias: ensayo aleatorizado, revision sistematica, caso clinico, estudio observacional y revision.
- Generacion de texto conversacional heredada de Qwen3-0.6B, con soporte de chat multi-turno mediante plantilla de conversacion.
- Procesamiento de titulo y resumen como entrada en una sola llamada, con respuesta de una etiqueta.
- Ejecucion local en CPU (Mac, Linux) y GPU (MacBook Air, T4), con soporte de API compatible con OpenAI mediante `frugl serve`.
- Integracion con Ollama mediante el Modelfile incluido en el repositorio.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido (etiquetas think) documentados en la informacion disponible.

## Casos de uso

- Cribado inicial de revisiones sistematicas: clasificar cientos de referencias recuperadas de PubMed en las cinco categorias antes de la lectura manual, reduciendo el tiempo de seleccion de estudios elegibles. El modelo procesa cada titulo y resumen en una llamada de 0,27 segundos en un MacBook Air.
- Filtrado previo en pipelines de revision rapida: ante una busqueda bibliografica de cientos o miles de registros, clasificar automaticamente y descartar las categorias no relevantes (por ejemplo, descartar casos clinicos si solo interesan ensayos aleatorizados) antes de la extraccion manual.
- Clasificacion de evidencia en repositorios institucionales: etiquetar articulos de una biblioteca biomedica local por tipo de estudio para construir indices navegables sin enviar datos a servicios externos.
- Analisis de tendencias de diseno de estudio: procesar un corpus anual de PubMed y contar la distribucion de tipos de estudio para estudios bibliometricos o de politica cientifica.
- Integracion en herramientas de gestion de referencias: clasificar automaticamente entradas nuevas de una biblioteca Zotero o similar mediante la API compatible con OpenAI que expone `frugl serve` en local.
- Prototipado de clasificadores biomedicos personalizados: el flujo `frugl new papers.csv --job labels` permite reentrenar el modelo con un CSV de textos y etiquetas propias para otras taxonomias (por ejemplo, tipo de intervencion o area clinica) partiendo de Qwen3-0.6B.
- Uso en entornos con restricciones de privacidad: al ejecutarse en local sin salida de red, es adecuado para clasificar articulos o datos derivados en entornos hospitalarios o de investigacion con requisitos de confidencialidad.

## Benchmarks y rendimiento

| Conjunto: 500 articulos PubMed 2019 (100 por categoria) | Acierto |
|---|---|
| Este modelo (medical-paper-sorter-0.6b-frugl) | 473 / 500 (94,6%) |
| Claude Opus (prompt con descripcion de cada categoria) | 473 / 500 (94,6%) |
| Qwen3-0.6B base (mismo prompt) | 221 / 500 (44,2%) |
| Busqueda por palabras clave (p. ej. "randomized") | 418 / 500 (83,6%) |

Notas del autor sobre el benchmark: el modelo aprendio de 5.051 articulos etiquetados con los tipos de publicacion de PubMed, sin respuestas de otro modelo de IA; Claude Opus solo recibio el prompt y no vio las etiquetas de entrenamiento. Un articulo de una sexta categoria no contemplada recibe igualmente una de las cinco etiquetas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en cuantizacion F16 (tamano del archivo GGUF); en CPU se ejecuta con frugl y OpenBLAS en Linux.
- GPU recomendadas: el autor reporta ejecucion en la GPU de un MacBook Air (0,27 segundos por articulo) y entrenamiento en una T4 de Kaggle; no se especifican requisitos minimos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, dado el tamano de 0,6B parametros y el archivo F16 de 1,2 GB; cualquier GPU con 2 GB o mas de VRAM deberia ser suficiente, aunque no se documentan pruebas concretas.
- Opciones de despliegue: frugl (CLI, `frugl chat`, `frugl serve` con API compatible con OpenAI), Ollama (Modelfile incluido), transformers (`pipeline("text-generation")`) y text-generation-inference (segun los tags del repositorio).
- Latencia y throughput estimados: 0,27 segundos por articulo en la GPU de un MacBook Air; en Linux con `libopenblas-dev` las respuestas son aproximadamente siete veces mas rapidas que sin esa libreria; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medical-paper-sorter-0.6b-frugl | 0,6B | No disponible | 94,6% (473/500) | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-0.6B base | 0,6B | No disponible | 44,2% (221/500) con el mismo prompt | Apache 2.0 | Hugging Face |
| Claude Opus (via API) | No disponible | No disponible | 94,6% (473/500) con prompt | Propietaria | API de Anthropic, coste 1,94 USD por 500 articulos a precio de lista |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados de otros clasificadores biomedicos (por ejemplo, modelos BERT especializados en PubMed) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre cinco categorias de estudio; un articulo de otra categoria (por ejemplo, metanalisis o guia clinica) recibira igualmente una de las cinco etiquetas, sin indicar incertidumbre.
- El modelo clasifica el tipo de estudio pero no evalua la calidad metodologica ni la validez del estudio, y no constituye consejo medico.
- Entrenado exclusivamente con articulos en ingles de PubMed (2014-2017); el rendimiento en otros idiomas, en textos no biomedicos o en literatura posterior a 2019 no esta documentado.
- Riesgo de alucinacion en generacion libre: fuera de la tarea de clasificacion, el modelo hereda las limitaciones de Qwen3-0.6B y puede generar texto incorrecto; para clasificar conviene usar temperatura 0 y el prompt de sistema con las cinco etiquetas.
- El ajuste se realizo con 474 pasos sobre 5.051 articulos, un volumen reducido; el rendimiento puede degradarse en subdominios alejados de PubMed (por ejemplo, literatura gris o preprints).
- Los datos de entrenamiento (titulos y resumenes de PubMed) pertenecen a sus editoriales y no se incluyen en el repositorio; el modelo se distribuye bajo Apache 2.0, pero el uso comercial de los datos subyacentes queda sujeto a las condiciones de NCBI y de los editores.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a entradas adversariales o mal formateadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambuj1/medical-paper-sorter-0.6b-frugl
- Repositorio frugl: https://github.com/ambujone/frugl
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Descarga de Ollama: https://ollama.com/download
- Archivo GGUF: https://huggingface.co/ambuj1/medical-paper-sorter-0.6b-frugl/resolve/main/medical-paper-sorter-0.6b-f16.gguf
