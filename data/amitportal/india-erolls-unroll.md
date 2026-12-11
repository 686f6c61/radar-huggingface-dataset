# amitportal/india-erolls-unroll

## Resumen

`india-erolls-unroll` es un conjunto de modelos compactos en formato ONNX orientados al parseo estructurado de los censos electorales (electoral rolls) de la Comision Electoral de la India (ECI). Lo desarrolla Amit Kumar (usuario `amitportal`) y se distribuye bajo licencia Apache-2.0. No es un modelo de lenguaje generativo, sino una suite de reconocimiento visual (CTC/CRNN), etiquetado de entidades (NER) y asignacion de roles sobre plantillas de documento, disenada para extraer datos de las portadas de colegios electorales (Page-1 covers) y de las paginas de electores.

El problema que resuelve es concreto: los PDF e imagenes de censos electorales indios tienen una estructura repetitiva pero variable por estado e idioma, y los OCR genericos fallan en preservar la asignacion de campos. Esta suite aborda el problema con un parser de lattice elastico consciente de la estructura nativa, que combina modelos visuales por idioma (ingles, hindi y guyaratí), packs de n-gramas para desambiguar nombres de colegios y modelos NER entrenados sobre AI4Bharat Naamapadam.

Su relevancia practica esta en la eficiencia: todos los modelos de inferencia activos corren en un solo hilo de CPU, sin GPU ni API de LLM, a aproximadamente 0,4 segundos por pagina de portada y con una huella de unos 4 MB por idioma. El conjunto completo de packs pesa unos 16,2 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN + CTC (visual); n-gramas de estado; BIO Viterbi (NER); self-attention multi-cabeza de 17 roles (cover assignment) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de reconocimiento por campo, no secuenciales de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX ya compactos; tamaños de 0,85 MB a 4,1 MB por modelo) |
| Idiomas soportados | en, hi, gu |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (modelos visuales); JSON gzip (NER y n-gramas); PyTorch `.pt` (cover assignment); PNG/JSON (profiles) |

## Arquitectura y entrenamiento

La suite combina varias piezas. Los modelos visuales son CRNN con cabeza CTC: `unroll_eng_ctc_v1` incorpora una entrada `field_role` (reconocimiento condicionado por rol de campo) para lectura multilinea de casillas de elector en ingles; los otros cuatro CRNN (`job3_r3_ekd15x0`, `j4r2b_sa_q0`, `j5r2_s4x0`, `lang-guj_r9_b_half_x0`) son lectores de portada y casillas en ingles, hindi y guyaratí, redistribuidos desde `s1d-labs/eci-rolls`. El parser de lattice elastico usa perfiles de literales fijos (prototipos PNG normalizados por escala) para enlazar el texto boilerplate sin OCR.

El entrenamiento y ajuste se apoya en dos fuentes de datos declaradas: AI4Bharat Naamapadam (100.000 frases para los taggers NER en hindi y guyaratí) y el dataset `amitportal/india-erolls-gujarat-2024-covers`. Los modelos de asignacion de portada son redes de self-attention multi-cabeza con 17 roles, en dos variantes (`joint_supervised.pt` y `joint_adversarial.pt`, esta ultima con un `PageCritic` Gumbel-Softmax adversarial). Los packs de idioma de colegio son n-gramas comprimidos de diez estados (Bihar, Delhi, Gujarat, Maharashtra, UP en latin y devanagari) para reranking de beam search CTC.

## Capacidades

- Reconocimiento OCR de texto multilinea en casillas de elector (ingles) con cabeza CTC condicionada por rol de campo.
- Lectura de portadas de colegio electoral (Page-1) en ingles, hindi y guyaratí.
- Reranking de vocabulario abierto para nombres y direcciones de colegios mediante n-gramas por estado.
- Etiquetado de entidades BIO (PER, LOC, ORG) en hindi y guyaratí con decodificacion Viterbi.
- Asignacion de roles de campo sobre la plantilla de portada mediante atencion multi-cabeza (17 roles).
- Enlace de boilerplate sin OCR mediante perfiles de literales fijos normalizados por escala.
- Ejecucion offline en un hilo de CPU, sin GPU ni API externa.
- Extraccion de salida estructurada en JSONL.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un pipeline de parseo de documentos.

## Casos de uso

- Digitalizacion de censos electorales: procesar lotes de PDF o imagenes de portadas ECI y extraer campos estructurados en JSONL, aprovechando los ~0,4 s por pagina en CPU.
- Extraccion de datos de colegios electorales: usar los packs de n-gramas por estado para desambiguar nombres y direcciones de colegios en ingles, hindi y guyaratí.
- Enriquecimiento de bases de datos electorales: aplicar los taggers NER en hindi y guyaratí para poblar campos de persona, localidad y organizacion a partir del texto reconocido.
- Verificacion de identidad de electores: la asignacion de roles de portada (17 roles) permite mapear cada valor a su campo correcto, reduciendo errores de desplazamiento de columnas.
- Despliegue en entornos sin GPU: el footprint de ~4 MB por idioma y la ejecucion en un hilo de CPU permiten correr la suite en servidores modestos, portatiles o entornos aislados.
- Auditoria y control de calidad documental: comparar la salida estructurada con los perfiles de literales fijos para detectar paginas mal escaneadas o plantillas no reconocidas.
- Procesamiento por lotes a escala estatal: el modelo guyaratí se ha desplegado sobre 48.211 portadas de Gujarat 2024, lo que da una referencia de viabilidad para volumenes grandes.

## Benchmarks y rendimiento

| Tarea / modelo | Metrica | Resultado |
|---|---|---|
| `unroll_eng_ctc_v1` (campos de elector, 16.705 campos Delhi held-out) | Exactitud exacta | 83,61% -> 87,76% |
| `unroll_eng_ctc_v1` (mismos campos) | Ediciones de codepoint | -42,1% |
| NER hindi (`hi-ner-v1`) | F1 PER / LOC / ORG | 78,36 / 68,01 / 54,48 |
| NER guyaratí (`gu-ner-v1`) | F1 PER / LOC / ORG | 77,71 / 63,26 / 43,97 |
| Cover assignment (`joint_adversarial.pt`) | Recuperacion de PIN en retos | 9/9 |
| Inferencia de portada | Tiempo por pagina (1 hilo CPU) | ~0,4 s |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia corre en CPU.
- CPU: un solo hilo es suficiente para los modelos activos.
- GPU recomendadas: no aplica (no se usa GPU).
- Cabe en cualquier consumer GPU o incluso en CPU de gama baja; el conjunto completo pesa unos 16,2 MB.
- Opciones de despliegue: `onnxruntime` (libreria declarada) y el CLI `unroll` del repositorio de GitHub (`pip install git+https://github.com/amitportal/india-erolls-unroll.git`), con descarga verificada por SHA-256 contra `manifest.json`.
- Latencia: aproximadamente 0,4 s por pagina de portada en un hilo de CPU. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| `india-erolls-unroll` | Suite OCR/NER/parseo ONNX | en, hi, gu | Apache-2.0 | Especifico para censos electorales ECI |
| `s1d-labs/eci-rolls` | CRNN ONNX (modelos base) | en, hi, gu | no disponible | Base visual redistribuida en esta suite |
| OCR genericos (p. ej. Tesseract, PaddleOCR) | OCR general | multi | Apache-2.0 / otras | No preservan asignacion de campos ni estructura de portada |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada; la comparativa se limita a la naturaleza y el alcance de cada solucion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona ni soporta tool calling o agentes.
- Cobertura linguistica limitada a ingles, hindi y guyaratí; otros idiomas o estados indios no estan cubiertos por los packs incluidos.
- Los resultados de NER en guyaratí son notablemente inferiores a los de hindi (F1 ORG 43,97 frente a 54,48), lo que limita su uso en ese idioma para entidades de organizacion.
- Depende de la estructura de plantilla ECI; documentos con maquetacion distinta pueden no enlazarse correctamente con los perfiles de literales fijos.
- Riesgo de errores de reconocimiento en escaneos de baja calidad; la exactitud exacta reportada es del 87,76% en el conjunto de validacion, no del 100%.
- Parte de los modelos base se redistribuyen desde `s1d-labs/eci-rolls`; conviene verificar la licencia de ese repositorio para uso comercial, ya que en la informacion disponible figura como "no disponible".
- Los packs NER se entrenaron sobre AI4Bharat Naamapadam (CC-BY-4.0 / CC0); revisar las obligaciones de atribucion en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere un paquete distribuido principalmente via GitHub y no via Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/amitportal/india-erolls-unroll
- Repositorio GitHub: https://github.com/amitportal/india-erolls-unroll
- Modelos base upstream: `s1d-labs/eci-rolls` (repositorio publico citado en la model card)
- Dataset NER: https://huggingface.co/datasets/ai4bharat/naamapadam
- Dataset de portadas: `amitportal/india-erolls-gujarat-2024-covers` (referenciado en la model card)
