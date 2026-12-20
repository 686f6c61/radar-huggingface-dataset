# jamescaden/DudZ-Kestrel-One

## Resumen

DudZ Kestrel One Compact 0.2.1 es un modelo multimodal empaquetado en un unico fichero de 3,873 GB con extension `.dudz`, desarrollado por el autor independiente jamescaden (DudZ). No es un modelo monolitico al uso: es un contenedor que agrupa un backbone compartido de lenguaje y vision derivado de LFM3-VL-2B, un proyector, ayudas para tareas de tipo "worksheet" y dos adaptadores de texto entrenados por separado, junto con especialistas cuantizados en Q4 derivados de la familia Qwen2.5-Math para matematicas y programacion. El sistema enruta cada paso de una consulta hacia el especialista local adecuado, y el usuario puede forzar esa eleccion.

El modelo resuelve un problema de despliegue: ofrece en una sola descarga capacidades de texto, vision (hasta dos imagenes por consulta), matematicas, codigo y generacion de imagenes de 512x512, con inferencia local sin dependencia de un modelo base externo ni de un segundo checkpoint. Esta orientado a ejecucion on-device en Windows x64 con CUDA, Linux x86-64 y ARM64, macOS/Apple Silicon (compilacion local), iOS y Android mediante interfaces Swift y Java/JNI, y DGX Spark.

Su relevancia es limitada pero concreta: es un artefacto experimental de autor unico, con 0 descargas y 0 likes en el momento de la consulta, publicado en diciembre de 2026, con licencia propia de componentes y verificacion criptografica de integridad mediante SHA-256 y firma autofirmada. La documentacion declara explicitamente que muchas plataformas estan pendientes de pruebas fisicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone multimodal lenguaje-vision derivado de LFM3-VL-2B con proyector; adaptadores de texto separados y especialistas Q4 derivados de Qwen2.5-Math para matematicas y codigo; enrutado por especialistas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 en los especialistas de matematicas y programacion; el resto de componentes no se detalla |
| Idiomas soportados | Ingles (unico idioma declarado y probado) |
| Licencia | `dudz-kestrel-one-component-terms` (licencia de componentes propia, enlazada en el repositorio) |
| Formato de pesos | Contenedor propietario `.dudz` (3.872.947.583 bytes), con manifiesto de 30 entradas; no usa safetensors ni GGUF |
| Tamano del repositorio | 3,9 GB |
| Libreria | `dudz-kestrel` |
| Pipeline | `image-text-to-text` |
| Huella SHA-256 | `43d683fe7ab790ead3b89cb1538fd74af6d0740fb839802d0773c49a5225f936` |

## Arquitectura y entrenamiento

La arquitectura combina un backbone compartido de lenguaje y vision derivado de LFM3-VL-2B con un proyector multimodal, ayudas especificas para tareas de tipo hoja de ejercicios ("worksheet aids") y dos adaptadores de texto entrenados de forma independiente. Sobre esa base se incorporan especialistas cuantizados en Q4 derivados de la familia Qwen2.5-Math, uno orientado a matematicas y otro a programacion. El modelo no ejecuta un unico forward pass: selecciona un especialista local para cada paso de la tarea, con posibilidad de sobrescribir esa seleccion por parte del usuario.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El autor describe el contenedor `dudz/1` y la libreria `dudz-kestrel` como propios, con un lector estandar de biblioteca estandar (`inspect_dudz.py`) para listar el directorio del fichero y verificar su integridad sin ejecutar el modelo.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento matematico y resolucion de problemas aritmeticos, incluidos calculos con descuentos y comparaciones numericas.
- Generacion de codigo, con un ejemplo documentado de funcion Python `solve(price, discount, thursday, saturday)` que devuelve el coste total en peniques.
- Comprension de imagenes: lectura de precios, graficos y tablas; admite hasta dos imagenes por consulta.
- Generacion de imagenes de 512x512 mediante el componente Draw, opcional y con PyTorch CUDA.
- Enrutado entre especialistas por paso, con anulacion manual de la eleccion.
- Ejecucion local on-device tras la instalacion inicial, con inferencia sobre ficheros locales.
- Interfaces moviles: Swift para iOS y Java/JNI para Android.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico mas alla del enrutado entre especialistas.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Resolucion de hojas de ejercicios con imagenes: el modelo lee hasta dos imagenes (por ejemplo, una etiqueta de precio y un grafico de visitas), extrae los datos y encadena el especialista de matematicas con el de programacion para producir el resultado y la funcion que lo calcula. Es adecuado porque el enrutado por pasos permite combinar vision, calculo y codigo en una sola consulta.
- Generacion de funciones Python a partir de un enunciado en lenguaje natural: en el ejemplo documentado, el modelo escribio una funcion que devolvio 163.200 peniques para 24 unidades a 68 libras, y la funcion paso el caso grabado y ocho casos adicionales en una prueba aislada. Encaja en tareas de automatizacion de calculos sencillos con validacion posterior.
- Extraccion de datos de graficos y tablas en documentos: la lectura de un grafico de visitas (18 frente a 42) y de un descuento del 15 por ciento sobre 80 libras demuestra capacidad para digitalizar informacion visual estructurada.
- Creacion de imagenes 512x512 en local: el componente Draw permite generar ilustraciones sin servicios externos, util en entornos con requisitos de privacidad o sin conectividad.
- Despliegue en aplicaciones moviles: las interfaces Swift y Java/JNI permiten integrar el modelo en apps iOS y Android para consultas de texto y vision en el dispositivo, aunque el rendimiento en telefono no esta medido.
- Procesamiento offline en estaciones de trabajo Linux o Windows: el lector portable y la CLI (`one_cli.py`) permiten ejecutar consultas verificadas con `--verify` sobre el fichero `.dudz`, adecuado para entornos air-gapped donde se requiere verificar la integridad del artefacto antes de usarlo.
- Verificacion de integridad de artefactos en cadena de suministro: el repositorio incluye `SHA256SUMS`, firma `.sig`, certificado publico `DudZ.cer` y el script `inspect_dudz.py`, lo que permite auditar el fichero antes de cargarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un ejemplo cualitativo (lectura de 80 libras, 15 por ciento de descuento, 18 frente a 42 visitas; resultado 24 x 68 = 1.632 libras y funcion que devuelve 163.200 peniques, con nueve casos de prueba superados) y remite a `BENCHMARKS.md` y `results/questions.json`, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero de pesos ocupa 3,873 GB; el autor indica que el setup inicial descarga unos 426 MB de dependencias CUDA.
- GPU recomendadas: no se especifican modelos concretos. Se menciona compatibilidad con NVIDIA CUDA en Windows x64 (driver reciente compatible con CUDA 13.5) y CUDA opcional en Linux.
- Cabe en GPU consumer: no confirmado. El autor no publica requisitos de VRAM ni resultados en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: lector propio `dudz-kestrel` con CLI (`one_cli.py`, `run.py`), aplicacion de escritorio (`kestrel_window.py`), lector portable para Linux x86-64 y ARM64, compilacion local en macOS/Apple Silicon, interfaces Swift y Java/JNI para iOS y Android, y archive portable para DGX Spark. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.dudz` es propietario.
- Latencia y throughput: no disponibles. El autor indica que el rendimiento en telefono, memoria, bateria y temperaturas no se ha medido, y que las pruebas en Mac fisico con Metal y en DGX Spark estan pendientes.
- Entorno de Python: 3.13 en Windows y 3.10 o superior en Linux. Para Draw se uso PyTorch 2.13.0+cu130.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ Kestrel One Compact 0.2.1 | no disponible | no disponible | Texto, vision, matematicas, codigo, generacion de imagen 512x512, on-device | Terminos de componentes propios | Repositorio HF con 0 descargas y 0 likes |
| LFM3-VL-2B (LiquidAI) | 2B (segun nombre) | no disponible | Vision-lenguaje | no disponible en la informacion | Modelo base del que deriva el backbone |
| Qwen2.5-Math | no disponible | no disponible | Matematicas y codigo | no disponible en la informacion | Familia de la que derivan los especialistas Q4 |

La comparativa es limitada porque la informacion proporcionada solo identifica a LFM3-VL-2B y a la familia Qwen2.5-Math como origenes de componentes, sin datos de rendimiento ni de licencia de esos modelos. No hay datos publicados que permitan comparar Kestrel One con alternativas de su misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. El unico idioma declarado y probado es el ingles, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion: no se evalua ni se cuantifica en la documentacion. Los unicos resultados son cualitativos y sobre un caso concreto.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide planificar tareas de documento largo.
- Restricciones de licencia: la licencia `dudz-kestrel-one-component-terms` es propia y el autor pide revisar los terminos antes de usar el modelo. No se aclara si permite uso comercial; debe consultarse el fichero LICENSE del repositorio.
- Formato propietario: los pesos solo se cargan con la libreria `dudz-kestrel`, lo que impide usar el ecosistema habitual (vLLM, llama.cpp, Ollama, TGI) y ata el despliegue al lector del autor.
- Verificacion de integridad: la firma SHA256SUMS esta autofirmada por DudZ con certificado propio, por lo que la confianza depende del autor y no de una autoridad certificadora externa.
- Madurez: el modelo tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia (20 de diciembre de 2026), y el autor declara explicitamente que faltan pruebas fisicas en Mac con Metal, en DGX Spark y en telefonos (rendimiento, memoria, bateria y temperaturas sin medir).
- Dependencias: el setup inicial descarga software y unos 426 MB de dependencias CUDA, por lo que la primera ejecucion no es completamente offline.
- Cobertura funcional: no se documenta tool calling, function calling, modo thinking ni soporte de audio; el enrutado entre especialistas es el unico mecanismo de composicion descrito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jamescaden/DudZ-Kestrel-One
- Descarga del modelo: https://huggingface.co/jamescaden/DudZ-Kestrel-One/resolve/main/DudZ-Kestrel-One-Compact-0.2.1.dudz?download=true
- Lector Windows: https://huggingface.co/jamescaden/DudZ-Kestrel-One/resolve/main/Kestrel-One-Windows-0.2.1.zip?download=true
- Lector portable Linux/macOS: https://huggingface.co/jamescaden/DudZ-Kestrel-One/resolve/main/Kestrel-One-Reader-0.2.1.tar.gz?download=true
- Lista de hashes: https://huggingface.co/jamescaden/DudZ-Kestrel-One/resolve/main/SHA256SUMS?download=true
- Firma: https://huggingface.co/jamescaden/DudZ-Kestrel-One/resolve/main/SHA256SUMS.sig?download=true
- Certificado publico: https://huggingface.co/jamescaden/DudZ-Kestrel-One/resolve/main/DudZ.cer?download=true
- Licencia: https://huggingface.co/jamescaden/DudZ-Kestrel-One/blob/main/LICENSE
- Modelo base del backbone: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Documentacion referenciada en la model card: `BENCHMARKS.md`, `FORMAT.md`, `MOBILE.md`, `VERIFY.md`, `manifest.json`, `inspect_dudz.py`, `results/questions.json` (todos dentro del repositorio)
