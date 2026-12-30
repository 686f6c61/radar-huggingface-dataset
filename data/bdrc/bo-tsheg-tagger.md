# BDRC/Bo-Tsheg-Tagger

## Resumen

Bo-Tsheg-Tagger es un modelo pequeño de etiquetado de tsheg (la marca de separación de sílabas del tibetano, ་) desarrollado por el Buddhist Digital Resource Center (BDRC). Su tarea es concreta: dado un texto tibetano, decidir delante de qué letras debe aparecer un tsheg, sin modificar nunca las letras en sí. Resuelve el error más frecuente de la corrección post-OCR en tibetano, que es el tsheg perdido (ལསོགས་པ en lugar de ལ་སོགས་པ) o añadido de forma indebida (སོ་གས་པ en lugar de སོགས་པ).

El modelo no es un LLM generativo, sino una red neuronal recursiva bidireccional (BiGRU) de 1,8 millones de parámetros que opera sobre secuencias de letras. Se distribuye en formato ONNX para inferencia en CPU y se integra como pasada opcional del corrector ortográfico BoOrtho, complementando al modelo de lenguaje BoKenlm-syl-heldout. Está licenciado como CC0-1.0 y entrenado sobre 388 millones de letras del corpus abierto BoCorpus.

Su relevancia ahora es práctica más que de frontera: permite recuperar automáticamente entre el 47% y el 85% de los tshegs perdidos en OCR real de ediciones en xilografía del Tengyur, con un coste de cómputo mínimo y sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU bidireccional, 2 capas de 256 unidades por dirección, con embeddings de letra (96) y de marca (32) |
| Parametros totales | 1,8 millones (1.8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencia de 256 letras por pasada (longitud de entrenamiento); no se declara ventana máxima en inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (bo) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX (`model.onnx`, para CPU) y PyTorch (`model.pt`, tupla `(256, 2, state_dict)`) |

## Arquitectura y entrenamiento

El modelo es una red GRU bidireccional de 2 capas con 256 unidades en cada dirección, alimentada por dos embeddings: uno de 96 dimensiones para la letra (en NFD, donde las vocales y las letras subscritas cuentan como letras; 0 es padding y 1 es letra desconocida) y otro de 32 dimensiones para la marca que precede a la letra (0 nada, 1 tsheg o espacio, 2 cualquier otra marca, 3 padding). La salida es un log-odds de la probabilidad de tsheg delante de cada letra, significativo únicamente delante de una letra base (ཀ a ཬ, ༀ) sin otra marca previa.

Se entrenó durante 12.000 pasos con lotes de 512 pasajes de 256 letras, sobre 388 millones de letras de BoCorpus (Ecorpus abierto de tibetano de OpenPecha, `openpecha/BoCorpus`). La augmentación de datos es específica del problema: en cada pasaje se eliminaban tshegs (entre el 0,1% y el 10%, a veces el 70%) o se añadían, y se sustituían algunas letras por otras que los modelos de OCR tienden a confundir. No se menciona entrenamiento con RLHF ni DPO; no aplica para un modelo de etiquetado de secuencia.

## Capacidades

- Predicción de la posición del tsheg delante de letras base en texto tibetano en NFD, sin alterar las letras.
- Corrección y sugerencia de corrección de errores de tsheg en salida de OCR (Google Vision, Yigdzin, BDRC OCR app v1).
- Integración con el corrector BoOrtho como pasada opcional (`tsheg`), en dos modos: solo sugerencias (`fix_tshegs(text)`) o corrección segura para OCR (`fix_tshegs(text, from_ocr=True)`).
- Complemento del modelo de lenguaje BoKenlm-syl-heldout para la fase de corrección ortográfica.
- Inferencia sobre CPU mediante ONNX y, alternativamente, uso de los pesos PyTorch.
- No tiene capacidades de generación de texto, razonamiento, código, matemáticas ni visión; no soporta tool calling ni agentes.
- Capacidad multilingüe: únicamente tibetano (bo); no deja intacto lo que no es una sílaba tibetana (por ejemplo, sánscrito), que se delega a BoOrtho.

## Casos de uso

- Limpieza post-OCR de ediciones del Tengyur en xilografía: el modelo devuelve las posiciones perdidas de tsheg (entre el 70% y el 85% de las ausencias en modo seguro según el motor de OCR) y elimina extravíos antes de almacenar los textos digitalizados.
- Normalización de corpus para entrenamiento de LLM tibetanos: reducir el porcentaje de sílabas mal segmentadas (en Google Vision, del 43,6% al 33,1% en modo sugerencia) mejora la calidad de los datos antes de compilar datasets.
- Edición asistida de libros modernos tibetanos: con `fix_tshegs(text)` sin modo OCR, el modelo ofrece únicamente sugerencias que un humano revisa, adecuado para textos impresos con tipos modernos.
- Integración en la plataforma BUDA: aplicación del pase de tsheg sobre documentos recién importados antes de indexarlos, con el modo seguro activado cuando la fuente es OCR.
- Procesado de colecciones de manuscritos: con modo sugerencia obligatorio, dado que los escribas pueden escribir ལསོགས་པ o ཡིགེ de forma intencional; se usa como ayuda de anotación, no como corrección automática.
- Comparativa de motores de OCR tibetanos: al medir sílabas mal segmentadas antes y después del pase, el modelo funciona como componente de un banco de evaluación reproducible para decidir qué motor usar en un proyecto de digitalización.
- Validación sánscrito-tibetano en textos mixtos: el modelo no propone cortes donde no hay sílaba tibetana, de modo que la cadena de BoOrtho puede aislarlo y evitar falsos positivos en sánscrito transliterado.

## Benchmarks y rendimiento

Evaluación con la pasada de BoOrtho sobre OCR real de xilografías del Tengyur, con tres motores y contra textos limpios de las mismas ediciones. Cada pasaje de las obras evaluadas se excluyó previamente de los textos de entrenamiento. Solo se cuentan los cambios de los que el pase está seguro.

| Motor | Tshegs perdidos recuperados | Tshegs extra eliminados | Posiciones correctas dañadas | Sílabas incorrectas (antes → después) |
|---|---|---|---|---|
| Google Vision | 70% de 141.037 | 52% de 25.583 | 1.119 | 43,6% → 34,4% |
| Yigdzin | 47% de 4.122 | 25% de 3.948 | 78 | 10,1% → 9,9% |
| BDRC OCR app, v1 | 58% de 8.794 | 20% de 5.350 | 1.467 | 22,6% → 21,9% |

En modo sugerencia (cambios menos seguros que BoOrtho no aplica automáticamente):

| Motor | Tshegs perdidos recuperados | Tshegs extra eliminados | Posiciones correctas dañadas | Sílabas incorrectas (antes → después) |
|---|---|---|---|---|
| Google Vision | 85% | 62% | 2.911 | 43,6% → 33,1% |
| Yigdzin | 53% | 33% | 243 | 10,1% → 9,8% |
| BDRC OCR app, v1 | 69% | 26% | 2.713 | 22,6% → 21,8% |

Matiz declarado por el autor: el modelo de lenguaje ha leído estas obras, así que su aportación no se ha probado en texto nuevo. El modelo por sí solo, sin BoKenlm y sin los límites de BoOrtho, reduce las sílabas incorrectas al 32,7%, 9,9% y 21,8% respectivamente.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo pesa 1,8M de parámetros (del orden de 7 MB en fp32), por lo que puede ejecutarse en CPU sin GPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU sirve para la inferencia ONNX. No se han publicado cifras de latencia ni throughput.
- Cabe en cualquier GPU de consumo (incluidas RTX 4090, RTX 3060 o GPUs integradas), pero el uso previsto es en CPU.
- Opciones de despliegue: ONNX Runtime (formato principal, `model.onnx`), PyTorch con `model.pt`, o a través de la librería `boortho` (repositorio `buda-base/BoOrtho`). No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje generativo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BDRC/Bo-Tsheg-Tagger | BiGRU bidireccional | 1,8M | 256 letras por pasada | Decidir posicion de tsheg | CC0-1.0 | Hugging Face (ONNX + PyTorch) |
| BDRC/BoKenlm-syl-heldout | Modelo de lenguaje (n-grama/KenLM) | no disponible | no disponible | Correccion ortografica tibetana | no disponible | Hugging Face |
| BoOrtho | Corrector ortografico | no disponible | no disponible | Correccion de texto tibetano | no disponible | GitHub (buda-base/BoOrtho) |

No se dispone en la informacion de otros modelos de etiquetado de tsheg comparables. BoKenlm-syl-heldout y BoOrtho no son alternativas directas, sino componentes con los que Bo-Tsheg-Tagger se combina en el pipeline de correccion.

## Limitaciones y advertencias

- Manuscritos: los escribas escriben a veces ལསོགས་པ o ཡིགེ de manera intencionada; el modelo los "corrige", así que en manuscritos sus cambios deben tomarse solo como sugerencias.
- Preferencia por la forma habitual: aprende lo que es frecuente en BoCorpus, de modo que ante variantes de edición (པའམ frente a པ་འམ, ཀྱིས frente a ཀྱི་ས) prefiere la forma más común, aunque la alternativa sea válida en una edición concreta.
- Sánscrito: la segmentación del sánscrito suele ser incorrecta; BoOrtho deja sin tocar lo que no es sílaba tibetana, pero el modelo por sí solo no discrimina.
- Longitud de entrada: el modelo está entrenado para pasajes de 256 letras; se pide darle páginas completas, porque al final de una sola línea puede cortar la última sílaba.
- Evaluación sesgada: BoKenlm-syl-heldout ha visto las obras empleadas en la evaluación, por lo que la métrica completa del pipeline no es una prueba limpia en texto nuevo; el resultado aislado del tagger sí lo es.
- Licencia: CC0-1.0, sin restricciones para uso comercial ni requisito de atribución.
- Riesgo de alucinación: no aplica en sentido generativo (el modelo no produce texto libre), pero puede insertar o eliminar tshegs en posiciones plausibles estadísticamente y erróneas para un documento concreto, razón por la cual existe el modo sugerencia.
- Calidad del OCR: la medición solo cuenta posiciones donde las letras circundantes se leyeron correctamente, por lo que los errores de segmentación en OCR de baja calidad permanecen.
- No disponible: no hay datos de cuantización, latencia, throughput ni benchmarks estándar (MMLU, HumanEval, GSM8K) porque no corresponde a un modelo de lenguaje generativo.

## Enlaces

- Hugging Face: https://huggingface.co/BDRC/Bo-Tsheg-Tagger
- Modelo de lenguaje asociado: https://huggingface.co/BDRC/BoKenlm-syl-heldout
- Repositorio BoOrtho: https://github.com/buda-base/BoOrtho
- Corpus de entrenamiento: https://huggingface.co/datasets/openpecha/BoCorpus
- Buddhist Digital Resource Center: https://www.bdrc.io/
- Buddhist Digital Archives (BUDA): https://www.bdrc.io/buda-archive/
- Biblioteca BDRC: https://library.bdrc.io/show/bdr:PR1CTC10
