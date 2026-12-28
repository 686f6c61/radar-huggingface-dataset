# ambuj1/medical-paper-sorter-0.6b-frugl

## Resumen

medical-paper-sorter-0.6b-frugl es un ajuste fino (finetune) del modelo Qwen/Qwen3-0.6B, publicado por el usuario ambuj1 en Hugging Face bajo licencia Apache 2.0. Su proposito es clasificar articulos biomedicos a partir de titulo y resumen en una de cinco categorias de diseno de estudio: ensayo aleatorizado, revision sistematica, caso clinico, estudio observacional o revision. El problema que resuelve es el cribado (screening) inicial de literatura para revisiones sistematicas, una tarea repetitiva y costosa que tradicionalmente requiere revision manual o modelos de gran tamano.

El modelo tiene 596.049.920 parametros (0,6 mil millones) y se distribuye en formato safetensors y GGUF (una cuantizacion de 4 bits de 341 MB y un fichero f16 de 1,2 GB segun la model card). Segun el autor, acierta 473 de 500 articulos de PubMed de 2019 (94,6%), la misma cifra que Claude Opus con un prompt equivalente, frente a 221 de 500 (44,2%) del Qwen3-0.6B sin ajustar. Es relevante porque demuestra que un ajuste fino con LoRA de rango 16 sobre una GPU T4 gratuita de Kaggle puede igualar a un modelo frontera en una tarea de clasificacion acotada, ejecutandose en local sin coste por llamada y sin enviar datos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, ajuste fino con LoRA de rango 16 fusionado en los pesos) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en f16 (1,2 GB) y cuantizacion de 4 bits (341 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros. El ajuste se realizo con LoRA de rango 16 durante 474 pasos, en 3 horas y 11 minutos sobre una unica GPU T4 gratuita de Kaggle usando frugl 0.5.10; la actualizacion LoRA se fusiono en los pesos finales, de modo que el artefacto publicado es un modelo denso estandar de 0,6B compatible con transformers. No se indica si hubo RLHF, DPO u otra fase de alineamiento posterior.

Los datos de entrenamiento son 5.051 articulos de PubMed publicados entre 2014 y 2017, etiquetados con el tipo de publicacion oficial de PubMed y sin respuestas generadas por otro modelo de IA. El conjunto de prueba son 500 articulos de 2019 (100 por cada una de las cinco categorias), en ingles, indexados manualmente y con una unica etiqueta de tipo de estudio; el autor indica que ningun articulo de prueba comparte mas del 60% de sus palabras con uno de entrenamiento. Los titulos y resumenes se obtuvieron via la API publica de NCBI y no se incluyen en el repositorio.

## Capacidades

- Clasificacion de articulos biomedicos en cinco categorias: randomized trial, systematic review, case report, observational study y review.
- Generacion de texto conversacional compatible con la API de chat de transformers y con la interfaz OpenAI mediante `frugl serve`.
- Procesamiento por lotes de ficheros con un articulo por linea.
- Ejecucion local sin conexion y sin coste por llamada.
- Cuantizacion a 4 bits para inferencia en navegador y en portatiles.
- Reentrenamiento por parte del usuario con datos propios en CSV (columnas `text` y `label`) usando la herramienta frugl.
- No dispone de tool calling, capacidades de agente, vision ni audio documentadas.

## Casos de uso

- Cribado inicial de revisiones sistematicas: el investigador pasa lotes de titulos y resumenes obtenidos de PubMed y filtra automaticamente los ensayos aleatorizados y las revisiones sistematicas, reduciendo el volumen que debe revisar manualmente antes de la doble lectura.
- Automatizacion de bibliotecas vivas: un script recoge periodicamente articulos nuevos de una consulta PubMed y clasifica cada uno para decidir si entra en la revision; la ejecucion local evita costes por token y problemas de privacidad.
- Priorizacion en unidades de documentacion clinica: clasificar resumenes de estudios que llegan a un servicio de biblioteca hospitalaria para orientarlos a ensayos, casos o revisiones sin intervencion humana inicial.
- Formacion y docencia en metodologia de investigacion: demostrar en el aula como un modelo de 0,6B entrenado en pocas horas diferencia disenos de estudio a partir de un resumen.
- Integracion en pipelines de datos cientificos: etiquetar articulos que alimentan un indice interno o un almacen de conocimiento, usando el GGUF f16 con Ollama o el formato safetensors con transformers.
- Prueba de concepto de ajuste fino reproducible: el autor documenta el flujo completo (CSV de entrenamiento, entrenamiento, evaluacion) para replicar el metodo con otras etiquetas o dominios.
- Clasificacion en entornos de recursos limitados: el fichero de 4 bits (341 MB) permite ejecutar el modelo en un navegador o en un portatil sin GPU dedicada, con 0,27 segundos por articulo en la GPU de un MacBook Air segun la model card.

## Benchmarks y rendimiento

| Evaluacion (500 articulos PubMed 2019) | Aciertos | Porcentaje |
|---|---|---|
| medical-paper-sorter-0.6b-frugl | 473 / 500 | 94,6% |
| Claude Opus (con prompt explicativo) | 473 / 500 | 94,6% |
| Qwen3-0.6B sin ajuste (mismo prompt) | 221 / 500 | 44,2% |
| Busqueda por palabras clave como "randomized" | 418 / 500 | 83,6% |
| medical-paper-sorter 4 bits (navegador) | 474 / 500 | 94,8% |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni en benchmarks generales; el unico dato de rendimiento disponible es la evaluacion especifica descrita. El autor advierte que no existe clase "otra categoria": un articulo de un sexto tipo recibe igualmente una de las cinco etiquetas.

## Requisitos de hardware

- Inferencia en CPU: viable con el GGUF f16 (1,2 GB) o el fichero de 4 bits (341 MB); el autor indica una mejora de unas siete veces en velocidad en Linux tras instalar libopenblas.
- Inferencia en GPU: el autor reporta 0,27 segundos por articulo en la GPU de un MacBook Air con frugl.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se requiere A100, H100 ni RTX 4090.
- Despliegue: transformers (pipeline de text-generation), frugl (`frugl chat`, `frugl serve` con API compatible con OpenAI), Ollama (via Modelfile y GGUF f16) y text-generation-inference segun las etiquetas del repositorio.
- Tamano del repositorio: 2,7 GB (incluye pesos safetensors y GGUF).
- Latencia en navegador con el modelo de 4 bits: la mitad de los articulos en 0,6 segundos o menos en Chrome sobre un MacBook Air.
- Throughput y VRAM exactos no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medical-paper-sorter-0.6b-frugl | 0,6B | no disponible | 473/500 (94,6%) | Apache 2.0 | Hugging Face, GGUF, Ollama, frugl |
| Claude Opus | no disponible | no disponible | 473/500 (94,6%) | propietaria | API comercial |
| Qwen3-0.6B (base) | 0,6B | no disponible | 221/500 (44,2%) | Apache 2.0 | Hugging Face |

No se ha encontrado en la informacion disponible una comparativa con otros clasificadores biomedicales especificos.

## Limitaciones y advertencias

- Solo procesa texto en ingles; no hay soporte multilingue documentado.
- Entrenado en articulos de PubMed de 2014-2017 y evaluado en 2019: puede degradarse con terminologia o tipos de publicacion mas recientes.
- No dispone de clase de rechazo: cualquier entrada se asigna a una de las cinco categorias, incluidas entradas que no son articulos o son de otro diseno.
- No juzga la calidad metodologica del estudio ni constituye consejo medico; el autor lo advierte de forma explicita.
- Riesgo de alucinacion en el sentido de errores de clasificacion, no en respuestas inventadas: es una tarea cerrada de etiquetado.
- La licencia Apache 2.0 permite uso comercial y modificacion, con atribucion; los articulos de entrenamiento pertenecen a sus editores y no se redistribuyen en el repositorio.
- El rendimiento reportado se obtuvo con un prompt de sistema que enumera las cinco etiquetas; sin ese prompt o con otra formulacion el acierto puede variar.
- El autor indica que la evaluacion se realizo con una unica consulta por articulo y temperatura 0; no hay validacion cruzada ni intervalos de confianza publicados.
- Sin resultados de benchmarks generales, no se recomienda como modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambuj1/medical-paper-sorter-0.6b-frugl
- Demo en navegador: https://huggingface.co/spaces/ambuj1/medical-paper-sorter
- Herramienta frugl: https://github.com/ambujone/frugl
- Tool foster: https://ollama.com/download
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
