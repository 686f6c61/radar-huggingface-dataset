# finema-lab/FinemaOCR-V1-Identity

## Resumen

FinemaOCR-ID-V1 es un sistema OCR de documentos de identidad desarrollado por finema-lab, orientado especificamente a la lectura de campos del DNI tailandes (anverso) y de la pagina de datos biometricos de pasaportes ICAO TD3. Se distribuye como dos modelos ONNX independientes: un detector de campos basado en YOLO26s (10,0 M de parametros, 38 MB, 22 clases, entrada de hasta 1024 px) y un reconocedor de lineas de texto finema-ocr-v10.4 con decodificacion CTC sobre un alfabeto de 530 caracteres (1,73 M de parametros, 7 MB).

El modelo resuelve el problema de extraer campos estructurados (numero de documento, nombres, fechas, direccion, MRZ) con bounding box, confianza de deteccion, texto y confianza de reconocimiento en un unico pipeline ejecutable solo con ONNX Runtime, OpenCV y NumPy. Ademas incluye post-procesado de MRZ con validacion de digitos de control ICAO, lo que reduce errores tipicos de OCR en cadenas de relleno (`<`) y confundibles entre letras y digitos.

Es relevante para荷载 procesos de verificacion de identidad (KYC) y document AI en entornos tailandeses, donde la infraestructura CPU-only es frecuente: el pipeline completo pesa unos 45 MB de pesos y no requiere GPU. La licencia es AGPL-3.0 combinada con la Finema Model License, por lo que el uso comercial requiere revision legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos modelos ONNX: detector YOLO26s + reconocedor CTC de lineas (finema-ocr-v10.4) |
| Parametros totales | 11,73 M (10,0 M detector + 1,73 M reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos ONNX en precision original) |
| Idiomas soportados | Tailandes (th), ingles (en), digitos |
| Licencia | AGPL-3.0 + Finema Model License (agpl-3.0-and-finema-model-license) |
| Formato de pesos | ONNX (detector.onnx, recognizer.onnx); tambien detector.pt en PyTorch |
| Tarea | Deteccion de objetos / extraccion de campos OCR |
| Documentos soportados | DNI tailandes (anverso), pasaporte pagina biodata (ICAO TD3) |
| Clases detectadas | 22 tipos de campo |
| Entrada del detector | Lado largo escalado a 1024 px, padding a multiplo de 32 |
| Entrada del reconocedor | 48 px de alto, fondo aplanado |
| Runtime | ONNX Runtime (CPU o GPU), OpenCV, NumPy |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El pipeline encadena dos etapas. La primera es un detector YOLO26s entrenado por Finema bajo el nombre interno `finema-ocr-id-v0.1`, que puntua cada anchor para 22 clases de campo y aplica supresion de no maximos por clase con IoU 0,5 y umbral de confianza configurable (`detector.conf`, 0,25 por defecto). La segunda es el reconocedor de lineas finema-ocr-v10.4, reutilizado sin modificaciones, que procesa cada recorte (con 5 px de margen) a 48 px de alto y aplica decodificacion CTC voraz sobre 530 caracteres.

Sobre los recortes del pasaporte, el modulo `mrz.py` implementa post-procesado especifico de MRZ TD3: elimina espacios, normaliza glifos confundibles junto a `<`, fuerza a relleno todo lo que sigue a un triple `<` en la linea 1, convierte posiciones de digitos en la linea 2 (O→0, I→1, S→5) y valida los digitos de control ICAO del numero de documento, fecha de nacimiento, fecha de caducidad, numero personal y control compuesto. Si un campo falla, el modulo intenta intercambios de caracteres confundibles hasta que el digito de control pasa.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO (no aplica a este tipo de modelo). El autor indica que la salida del pipeline ONNX coincide con la de los pesos PyTorch (`detector.pt`) ejecutados con Ultralytics, verificado sobre las imagenes reales de la seccion de evaluacion.

## Capacidades

- Deteccion y extraccion de 22 tipos de campo en DNI tailandes (anverso) y pagina biodata de pasaporte ICAO TD3.
- Salida estructurada por campo: identificador de campo, confianza de deteccion, bounding box `[x0, y0, x1, y1]`, texto reconocido y confianza de texto (probabilidad media de caracteres).
- Agrupacion de campos que ocupan varias cajas (lineas de direccion, autoridad emisora en dos lineas), unidas de arriba a abajo en el diccionario `values`.
- Identificacion automatica del tipo de documento (`thai_id_front`, `passport_biodata` o `unknown`).
- Limpieza y validacion de MRZ en pasaportes: dos lineas de 44 caracteres, campos parseados, resultado de cada digito de control y flag `valid` global.
- Ejecucion en CPU con ONNX Runtime, sin dependencia de GPU.
- Interfaz Python (`FinemaOCRID`) y linea de comandos (`python inference.py card.jpg passport.jpg`).
- No dispone de tool calling, modo thinking, vision generativa ni capacidades de agente: es un modelo discriminativo de deteccion y OCR.

## Casos de uso

- Onboarding KYC en banca y fintech tailandesas: el pipeline lee el DNI tailandes y devuelve `citizen_id`, nombres en tailandes e ingles, fechas de nacimiento y caducidad y direccion, con confianza por campo para decidir que registros requieren revision manual.
- Verificacion de pasaportes en frontera o check-in: la validacion de digitos de control ICAO sobre la MRZ permite descartar lecturas corruptas antes de comparar con la base de datos de viajeros, lo que reduce falsos positivos en la comparacion de nombres.
- Digitalizacion de archivos de identidad en back office: procesamiento por lotes en CPU sobre escaneos almacenados, con salida JSON por imagen via CLI para indexar en un sistema documental.
- Automatizacion de formularios de alta de clientes: el diccionario `values` se mapea directamente a los campos del CRM (por ejemplo, `given_name_en` cubre titulo y nombre en el DNI tailandes; `full_name_th` cubre titulo, nombre y apellido).
- Control de acceso fisico: lectura de DNI o pasaporte en mostrador con un equipo sin GPU, usando ONNX Runtime en CPU y un tiempo de procesamiento bajo gracias al tamano reducido de los modelos (45 MB en pesos).
- Auditoria y trazabilidad de lecturas: las bounding boxes y las confianzas por campo permiten reconstruir que region de la imagen genero cada valor, util en reclamaciones o revisiones de cumplimiento.
- Extraccion de datos de pasaportes para agencias de viaje: parseo estructurado de la MRZ (pais, numero de pasaporte, fecha de nacimiento, sexo, fecha de caducidad) sin necesidad de un OCR generico adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una evaluacion sobre imagenes reales para verificar la equivalencia entre el pipeline ONNX y los pesos PyTorch con Ultralytics, pero no se proporcionan metricas numericas (mAP, precision, recall ni tasas de error de caracteres).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; los pesos suman unos 45 MB (38 MB detector + 7 MB reconocedor), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ejecutarse con ONNX Runtime, es compatible con CPU y con GPU via los execution providers de ONNX Runtime.
- GPU consumer: si, cualquier GPU con soporte de ONNX Runtime CUDA; el modelo no impone requisitos de VRAM relevantes.
- Despliegue: ONNX Runtime (CPU o GPU), con OpenCV y NumPy como dependencias; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste dominante es el detector a 1024 px y el reconocedor sobre los recortes de cada campo.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. Como referencia estructural, la categoria de OCR de documentos de identidad suele resolverse con pipelines especializados (detector de campos + reconocedor de lineas) similares a este; no obstante, no se dispone de cifras que permitan comparar FinemaOCR-ID-V1 con alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinemaOCR-ID-V1 | 11,73 M (10,0 M + 1,73 M) | No aplica (modelo de vision) | No disponible | AGPL-3.0 + Finema Model License | ONNX en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cobertura documental restringida: solo DNI tailandes por el anverso y pasaporte ICAO TD3. El reverso del DNI tailandes no esta soportado, y la clase `laser_id` nunca se predice porque corresponde al reverso.
- La reparacion por digitos de control de la MRZ solo puede corregir un caracter erroneo por campo y solo en la linea 2; si el reconocedor inserta o elimina un caracter, las posiciones se desplazan y las comprobaciones devuelven `false`.
- El umbral de deteccion por defecto (0,25) puede bajarse para recuperar campos tenues, a costa de generar mas cajas falsas.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni rendimiento por subgrupos; al ser un modelo de OCR, el riesgo principal es la lectura erronea de caracteres, no la generacion de contenido.
- El reconocedor esta entrenado para tailandes, ingles y digitos; no se garantiza soporte de otros alfabetos.
- Licencia AGPL-3.0 combinada con Finema Model License: el uso comercial y la distribucion de servicios derivados requieren revision legal; no es una licencia permisiva.
- Ambiguedad en la documentacion: la model card se titula "FinemaOCR-ID-V1" mientras que el identificador del repositorio es `finema-lab/FinemaOCR-V1-Identity`; conviene fijar la version al descargar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-25, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1-Identity
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
