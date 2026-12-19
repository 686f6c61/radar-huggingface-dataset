# krotreaksmey/date_conversion

## Resumen

`krotreaksmey/date_conversion` es un modelo seq2seq de tipo encoder-decoder con celdas GRU, desarrollado por el usuario de Hugging Face krotreaksmey, que convierte cadenas de fecha en lenguaje natural (por ejemplo, "12 de marzo de 2024" en formato ingles) a una representacion estandarizada de ocho digitos `YYYYMMDD`. No es un modelo de lenguaje generativo: es un conversor de cadenas de caracteres a cadenas de digitos, entrenado desde cero sobre un conjunto de 12.000 muestras sinteticas o semi-sinteticas.

Arquitectonicamente es muy pequeno: un encoder GRU de una capa con `input_size=39` y `hidden_size=100`, un decoder GRU de una capa con `input_size=10` y `hidden_size=100` que genera 8 pasos autorregresivos, y una capa lineal final de 100 a 10. El total de parametros es de 76.910, lo que lo hace ejecutable en CPU en milisegundos y con un peso en disco del orden de unos cientos de kilobytes.

Su relevancia es limitada pero concreta: sirve como ejemplo didactico de pipeline seq2seq completo en PyTorch (vocabulario, padding, teacher forcing, evaluacion por exactitud de fecha) y como utilidad de normalizacion de fechas en un dominio muy acotado. No compite con modelos de lenguaje generales ni tiene capacidades de razonamiento, codigo o conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder seq2seq con GRU (1 capa encoder, 1 capa decoder) + capa lineal de salida |
| Parametros totales | 76.910 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto: entrada fija de 18 caracteres (`max_len=18`), salida fija de 8 digitos |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch `state_dict` en precision de entrenamiento) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `state_dict` (`best_date_seq2seq.pt`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de traduccion secuencia a secuencia. La entrada se normaliza a minusculas, se recorta o rellena a 18 caracteres y se mapea a un vocabulario de 39 clases: digitos `0-9` (indices 0-9), letras `a-z` (indices 10-35), espacio (36), coma (37) y token `<PAD>` (38). El encoder GRU produce un estado oculto de dimension 100 (`h_encoder` con forma `(1, B, 100)`) que inicializa el decoder. El decoder GRU recibe como entrada el token de salida anterior (vocabulario de 10 clases, digitos 0-9) y genera 8 pasos autorregresivos, cada uno proyectado mediante una capa lineal `100 -> 10` para producir la distribucion sobre el siguiente digito. La salida es siempre una fecha de 8 digitos en formato `YYYYMMDD`.

El entrenamiento se realizo sobre 12.000 muestras del fichero `date_data (1).txt`, con pares `YYYYMMDD#raw_date`, cubriendo anos entre 500 y 2030, con particion 80/10/10 (entrenamiento, validacion y test). Se uso el optimizador Adam con `lr=3e-3`, funcion de perdida `CrossEntropyLoss`, `batch_size=128`, `teacher_forcing_ratio=0.5` y 30 epocas. No se menciona uso de RLHF, DPO ni tecnicas de alineacion; es un entrenamiento supervisado puro de traduccion de secuencias. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion ni mecanismos hibridos.

## Capacidades

- Conversion de cadenas de fecha en lenguaje natural a formato `YYYYMMDD` de 8 digitos.
- Procesamiento de texto en minusculas con caracteres del conjunto `0-9`, `a-z`, espacio y coma.
- Generacion de salida de longitud fija (8 digitos) mediante decodificacion autorregresiva con 8 pasos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (`en`); no hay soporte documentado de otros idiomas.
- No dispone de modo de razonamiento (thinking), vision, audio ni otras modalidades.
- No es un modelo conversacional: no mantiene contexto entre llamadas ni genera texto libre.

## Casos de uso

- Normalizacion de fechas en pipelines de ingestion de datos: el modelo convierte cadenas heterogeneas de fecha en un campo `YYYYMMDD` canonico antes de insertarlas en una base de datos o en un data lake, siempre que las entradas cumplan el formato de entrenamiento (minusculas, caracteres del vocabulario, anos entre 500 y 2030).
- Limpieza de formularios y registros historicos: util para procesar campos de fecha escritos a mano en ingles (por ejemplo, "march 12 2024") y homogeneizarlos a un formato de 8 digitos apto para comparaciones lexicograficas y ordenacion.
- Prototipado y docencia de seq2seq en PyTorch: el modelo y su codigo de carga (`best_date_seq2seq.pt` con `torch.load` y `weights_only=True`) sirven como ejemplo minimo y reproducible de encoder-decoder GRU con teacher forcing, util en cursos y talleres.
- Prueba de concepto de extraccion de entidades temporales: dentro de un pipeline mayor, puede actuar como componente especializado de parseo de fechas cuando se dispone de un extractor previo que aislle la subcadena de fecha.
- Validacion de datos sinteticos: al estar entrenado sobre un dataset generado con anos 500-2030, puede usarse para comprobar la consistencia de generadores de fechas en tareas de aumentacion de datos.
- Benchmark interno de modelos ligeros: su tamano (76.910 parametros) y su coste de inferencia en CPU permiten usarlo como linea base para comparar alternativas de parseo de fechas basadas en reglas o en modelos mas grandes.
- Integracion en entornos con recursos muy limitados: al caber en CPU y ocupar menos de 1 MB, es apto para dispositivos embebidos o funciones serverless donde no se puede desplegar un LLM.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los de evaluacion sobre el conjunto de test:

| Metrica | Valor |
|---|---|
| Test loss | 0.0017 |
| Test character accuracy | 100.00% |
| Test exact date accuracy | 100.00% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores corresponden al conjunto de test interno del propio autor (10% de las 12.000 muestras, es decir, aproximadamente 1.200 ejemplos) y no deben interpretarse como rendimiento general fuera de la distribucion de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (76.910 parametros en precision de entrenamiento); el modelo cabe holgadamente en cualquier GPU o CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso una GPU integrada es suficiente; en la practica la inferencia en CPU es la opcion natural.
- Cabe en consumer GPU: si, en cualquier modelo, incluidos los de gama baja y las GPU integradas.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje con formato GGUF ni safetensors. El despliegue se realiza cargando el `state_dict` en PyTorch (`torch.load("best_date_seq2seq.pt", map_location="cpu", weights_only=True)`) y ejecutando el modelo en modo `eval()`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la longitud fija de 8 pasos de decodificacion, se espera una latencia del orden de milisegundos por muestra en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, este modelo se situa en la categoria de conversores seq2seq especializados de muy bajo parametraje, frente a los cuales no hay comparativa publicada:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krotreaksmey/date_conversion | 76.910 | Entrada fija de 18 caracteres | Conversion de fechas a `YYYYMMDD` | No disponible | Hugging Face |
| Alternativas seq2seq ligeras | No disponible | No disponible | No disponible | No disponible | No disponible |
| Parseadores basados en reglas (por ejemplo, `dateutil`) | No aplica | No aplica | Conversion de fechas | Variable | Amplia |

No se han identificado en la informacion disponible modelos comparables concretos con los que establecer una comparativa numerica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado sobre un dataset propio de 12.000 muestras y su comportamiento fuera de esa distribucion no esta caracterizado.
- Riesgo de alucinacion: el modelo no genera texto libre, pero puede producir fechas incorrectas cuando la entrada cae fuera de la distribucion de entrenamiento, sin senal de incertidumbre.
- Limitaciones de contexto e idioma: solo ingles; entrada limitada a 18 caracteres; anos fuera del rango 500-2030 (por ejemplo, `0001`, `3000` o anos de dos digitos como `85`) pueden producir salidas erroneas; formatos no vistos (por ejemplo, `YYYY mon DD` o sufijos ordinales como `7th`) no estan soportados.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para produccion: los caracteres fuera del vocabulario (`0-9`, `a-z`, espacio y coma) provocan un `KeyError` durante la codificacion, por lo que es imprescindible una etapa de saneamiento previa; el modelo no incluye tokenizador ni pipeline de Hugging Face (`pipeline: no disponible`), y el codigo de instanciacion de las clases `Encoder`, `Decoder` y `DateSeq2Seq` no esta incluido en el repositorio, solo referenciado como "definido en el notebook"; el repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere que el checkpoint puede no estar subido o es extremadamente pequeno, y conviene verificarlo antes de usarlo; las metricas del 100% de exactitud proceden del propio conjunto de test del autor y no han sido validadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/krotreaksmey/date_conversion
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
