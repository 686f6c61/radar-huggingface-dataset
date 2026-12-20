# dlcaio/gotoshigoto-cv-parser

## Resumen

Gotoshigoto CV parser es un pipeline de extraccion de informacion disenado especificamente para analizar curriculos en ingles y japones. Lo desarrolla el usuario dlcaio como componente del proyecto Gotoshigoto, una herramienta de busqueda de empleo para el mercado japones, y se distribuye como un conjunto de tres modelos ONNX (un extractor de caracteristicas y dos clasificadores) que se ejecutan en el navegador mediante WebAssembly y ONNX Runtime Web.

El sistema parte de SmolLM2-135M, un modelo de lenguaje de 135 millones de parametros de HuggingFaceTB, cuantizado a 4 bits y adaptado con LoRA de rango 8 sobre la proyeccion MLP final. Sobre esa base se anaden cabezas de clasificacion independientes: una que puntua lineas de texto para detectar puestos, idiomas, habilidades y menciones, y otra que evalua si un intervalo de fechas propuesto corresponde a un empleo real.

Su relevancia radica en el enfoque de privacidad y despliegue: todo el procesamiento ocurre localmente en el navegador sin enviar el curriculo a ningun servicio externo, con un peso total de 86,8 MB repartido en cuatro ficheros. No es un modelo generativo, sino un clasificador especializado de extraccion de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M) adaptado con LoRA rank-8 y cabezas de clasificacion; exportado a ONNX |
| Parametros totales | 135 millones (modelo base SmolLM2-135M, cuantizado a 4 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 127 tokens de contenido mas un marcador de nueva linea por linea procesada |
| Tipos de cuantizacion | 4 bits (fichero `smol-q4.onnx`) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado 4 bits); tokenizer en `tokenizer.json` (formato SmolLM2) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de SmolLM2-135M en la revision `93efa2f` con pesos de 4 bits, sin la capa de salida del modelo de lenguaje. La extraccion de caracteristicas se realiza mediante pooling sobre las representaciones ocultas: la mitad del peso de pooling recae sobre el marcador de nueva linea y la otra mitad sobre los tokens de contenido. Sobre esas caracteristicas (`hidden` y `mlp`) se entrenaron dos clasificadores: `cvs.onnx`, que puntua cada linea para posiciones, idiomas, habilidades demostradas, habilidades listadas, habilidades inferidas y menciones; y `periods.onnx`, que evalua si un intervalo de fechas propuesto describe un empleo. Las actualizaciones LoRA de rango 8 se aplican a la proyeccion MLP final.

El entrenamiento se realizo en PyTorch con semilla 317 y 45 epocas por ajuste. El clasificador de lineas se entreno con 25 curriculos ficticios. El clasificador de menciones incorporo ademas 4.652 lineas etiquetadas de 1.589 curriculos de entrenamiento del dataset publico Mehyaar/Annotated_NER_PDF_Resumes. El clasificador de fechas uso 458 ventanas candidatas de 55 curriculos sinteticos, 50 extractos sinteticos adicionales y 66 textos publicos de entrenamiento, enmascarando digitos y aportando el encabezado de seccion reconocido mas cercano y el texto vecino. La seleccion de modelo se hizo con documentos de validacion separados. El pipeline no genera texto ni funciona con un pipeline generico de Transformers; requiere el parser JavaScript incluido (`parser.mjs`) para normalizacion, tokenizacion, inferencia y ensamblado de resultados.

## Capacidades

- Clasificacion de lineas de curriculo para detectar puestos, idiomas, habilidades demostradas, habilidades listadas, habilidades inferidas y menciones.
- Sugerencia de roles, skills y niveles de idioma a partir de texto de CV en ingles y japones.
- Identificacion de periodos de empleo con mes de inicio, mes de fin y cita textual de origen; un valor `null` en fin indica trabajo en curso.
- Deteccion de intervalos solapados para que se cuenten una sola vez al calcular tiempo total.
- Devolucion de lineas fuente para revisar cada habilidad y fecha propuesta.
- Ejecucion local en navegador via ONNX Runtime Web y WebAssembly, sin envio de datos a servicios externos.
- No genera texto ni ejecuta razonamiento multi-paso; es un clasificador de extraccion de informacion.
- No soporta tool calling, function calling ni modo thinking.

## Casos de uso

- Analisis de curriculos en el navegador para herramientas de busqueda de empleo: el modelo procesa el texto del CV localmente y devuelve un borrador editable con roles, skills y periodos de empleo, sin exponer datos personales a un servidor.
- Prellenado de formularios de perfil profesional: a partir de un CV en texto, el parser extrae habilidades y niveles de idioma que pueden precargar campos de un formulario de candidato, con las lineas fuente para revision manual.
- Revision de experiencia laboral en candidaturas: el clasificador de periodos propone intervalos de empleo con citas textuales, lo que permite al candidato verificar y corregir fechas antes de enviar su solicitud.
- Deteccion de skills en curriculos japoneses e ingleses: la clasificacion de habilidades listadas y demostradas sirve para indexar candidatos por competencias en un buscador interno.
- Auditoria de calidad de curriculos: el parser senala menciones que pueden ser objetivos de aprendizaje o proyectos, ayudando al candidato a revisar si su CV refleja experiencia real.
- Prototipado de pipelines de extraccion de informacion en local: el ejemplo `example.mjs` y el parser JavaScript sirven como base para integrar extraccion de CV en aplicaciones web sin backend.
- Filtrado previo en procesos de seleccion internos: el modelo puede etiquetar lineas de CV para clasificacion preliminar, siempre con revision humana y sin uso para decisiones de contratacion.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Nombres de habilidades soportadas en 100 PDF publicos | 87 de 97 encontradas, 9 extra, 90,2 % F1 |
| Periodos de empleo en 12 CV sinteticos reservados | 19 de 25 encontrados, 2 extra, 82,6 % F1 |
| Auditoria publica original, un empleo completado seleccionado por CV elegible | 10 de 15 rangos seleccionados coincidieron en ambos meses |
| 60 PDF publicos adicionales, candidatos de fecha revisados | 94 de 112 rangos de empleo aceptados, 8 de 16 rangos no laborales tambien aceptados |

En la ultima comprobacion, 59 de 60 PDF se importaron y 37 contenian intervalos revisables. Las muestras son pequenas para caracterizar fiabilidad por idioma, diseno o ocupacion.

## Requisitos de hardware

- VRAM estimada: el peso total de los cuatro ficheros de inferencia es de 86,8 MB (68,2 MB comprimidos en gzip); el modelo puede usar bastante mas memoria durante la inferencia.
- GPU recomendadas: no aplica en el flujo previsto, que corre en navegador con WebAssembly; no se especifican GPU para despliegue servidor.
- Cabe en cualquier equipo con navegador moderno que soporte ONNX Runtime Web y WebAssembly, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime Web en navegador (worker recomendado), con `parser.mjs` empaquetado y los assets WASM autoalojados; el ejemplo local usa Node.js 22 y el CLI de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dlcaio/gotoshigoto-cv-parser | 135 M (base SmolLM2-135M, 4 bits) | 127 tokens de contenido por linea | Clasificacion de lineas de CV y periodos de empleo | Apache 2.0 | Hugging Face, ONNX + WebAssembly |
| HuggingFaceTB/SmolLM2-135M | 135 M | 8.192 tokens (segun model card del base) | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos NER genericos sobre curriculos | No disponible | No disponible | Extraccion de entidades nombradas | Variable | No disponible |

El parser de Gotoshigoto es un ajuste especializado del base SmolLM2-135M para clasificacion de curriculos; no compite en generacion de texto general. No se dispone de comparativas publicadas con otros parsers de CV en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado debe usarse como borrador editable para la persona que escribio el CV; no debe emplearse para tomar decisiones de contratacion.
- Una mencion puede describir un objetivo de aprendizaje, y un proyecto o titulo pueden parecer un empleo; hay que comprobar la evidencia antes de contar experiencia.
- El modelo no verifica empleadores, no vincula cada intervalo a un rol concreto ni infiere fechas de empleo que falten.
- Los escaneos requieren OCR previo; la extraccion de PDF y DOCX es un paso separado que debe preservar saltos de linea y encabezados de seccion.
- El clasificador de fechas acepto 8 de 16 rangos no laborales en la ultima revision, lo que indica falsos positivos en intervalos que no son empleo.
- Las muestras de evaluacion son pequenas (12 CV sinteticos, 60 PDF publicos) y no permiten caracterizar la fiabilidad por idioma, diseno o ocupacion.
- El modelo no genera texto y no funciona con pipelines genericos de Transformers; requiere el parser JavaScript y los cuatro ficheros ONNX.
- La salida incluye extractos del texto de entrada; conviene mantenerla privada.
- Licencia Apache 2.0: permite uso comercial con las condiciones de atribucion y aviso de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlcaio/gotoshigoto-cv-parser
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Revision del base usada: https://huggingface.co/HuggingFaceTB/SmolLM2-135M/tree/93efa2f097d58c2a74874c7e644dbc9b0cee75a2
- Dataset de entrenamiento: https://huggingface.co/datasets/Mehyaar/Annotated_NER_PDF_Resumes
- Aplicacion Gotoshigoto: https://gotoshigoto.vercel.app/prospects
- Documentacion del CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
