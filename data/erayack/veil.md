# erayack/veil

## Resumen
Veil es un detector de credenciales en texto UTF-8 desarrollado por el usuario erayack y publicado en Hugging Face. Su funcion es localizar fragmentos que probablemente contengan contrasenas, tokens o claves de API en configuraciones, registros y mensajes, devolviendo intervalos de bytes para su revision local. No es un modelo generativo ni un LLM: es una red convolucional compacta de 1.182.723 parametros entrenada desde cero para la tarea de deteccion de secretos.

El modelo se distribuye como paquete Core ML (FP16, dirigido a macOS 15 y Apple Silicon) y como diccionario de estados de PyTorch. Su relevancia radica en la ejecucion completamente local con bajo coste computacional (optimizado para CPU y Neural Engine) y una licencia Apache 2.0 permisiva. No identifica el proveedor de la credencial, no verifica su validez y no decide por si solo si un documento es seguro de compartir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de 10 bloques residuales sobre embeddings de bytes (campo receptivo de 133 bytes), con proyeccion final a 3 canales de puntuacion |
| Parametros totales | 1.182.723 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 512 bytes para inferencia de documento (paso de 320 bytes, solapamiento con descarte de 96 bytes por borde); ventanas de entrenamiento de hasta 192 bytes; variante exportada de 128 bytes para benchmarks |
| Tipos de cuantizacion | FP16 (exportacion Core ML); pesos PyTorch en precision nativa del diccionario de estados |
| Idiomas soportados | Generadores locales de mensajes en ingles, frances, aleman, espanol y turcos; conjunto de entrenamiento en ingles mayoritariamente |
| Licencia | Apache 2.0 (codigo y pesos); los conjuntos de datos de Aparte mantienen ODC-BY 1.0 |
| Formato de pesos | Core ML (`Veil.mlpackage`) y PyTorch (`veil.pt`); sumas SHA256 en `SHA256SUMS` |

## Arquitectura y entrenamiento
Veil es una CNN de deteccion de intervalos ("span detection") que opera sobre bytes UTF-8. Un embedding de 128 dimensiones por byte alimenta diez bloques residuales convolucionales con un campo receptivo de 133 bytes; la proyeccion final produce tres puntuaciones por posicion: pertenencia al secreto, primer byte y ultimo byte. La entrada es `int32[1, 512]` (desplazando cada byte en +1 y reservando 0 para padding) y la salida es `float32[1, 3, 512]`. Para documentos largos se ventanea en pasos de 320 bytes descartando 96 bytes en cada borde interior hacia el solapamiento y se decodifica una sola vez con programacion dinamica para elegir intervalos no solapados, incorporando puntuaciones de inicio, fin y evidencia de mascara (maximo por unidad de codigo recortado a +-4 y escalado por 0.35, coste de 1.5 por frontera; no son probabilidades calibradas).

Se entreno desde cero con 4.400 lotes de 48 ventanas (hasta 192 bytes cada una), AdamW con schedule one-cycle, LR pico 0.001, norma de gradiente limitada a 1 y semilla 2904; pesos de perdida positivos de 2 para pertenencia y 12 para cada frontera. Los datos combinan credenciales sinteticas generadas en prosa, configuraciones, ejemplos HTTP y salidas de desarrollador (con generadores locales en ingles, frances, aleman, espanol y turcos, y JSON anidado o escapado), junto con los splits `templates`, `configs`, `http` y `negatives` de Aparte Secrets Data. La evaluacion usa Aparte Secrets Gold (775 documentos) y suites de chat con contexto de WildChat. No hay RLHF ni DPO: es entrenamiento supervisado de etiquetado de intervalos. La exportacion es de PyTorch a Core ML FP16 para macOS 15.

## Capacidades
- Deteccion de secretos plausibles (contrasenas, tokens, claves de API) en texto UTF-8 con offsets de byte `(start, end)` no solapados y de extremo exclusivo.
- Procesamiento de texto de desarrollo: fragmentos de configuracion, registros, mensajes y ejemplos HTTP.
- Manejo de JSON escapado y anidado, con offsets referidos al JSON serializado.
- Soporte multilingue con generadores de mensajes en ingles, frances, aleman, espanol y turcos.
- Procesamiento de documentos largos mediante ventaneo y decodificacion por programacion dinamica.
- Ejecucion local en Apple Silicon con CPU y Neural Engine mediante Core ML.
- No realiza tool calling, ni razonamiento multi-paso, ni generacion de texto, ni vision, ni audio. No verifica la validez de las credenciales ni identifica su proveedor.

## Casos de uso
- Revision local de fragmentos de configuracion antes de compartirlos en una incidencia: el detector marca intervalos sospechosos y el desarrollador revisa el contexto original sin salir de su maquina.
- Filtro previo en registros de aplicacion: se escanea la salida de logs con ventanas de 512 bytes para localizar tokens o claves antes de adjuntarlos a un ticket de soporte.
- Analisis de ejemplos HTTP y documentacion de API: localiza cabeceras `Authorization` u otros valores que parezcan credenciales en ficheros Markdown o colecciones de peticiones.
- Auditoria de infraestructura como codigo: se ejecuta sobre manifiestos y plantillas en un pipeline local para avisar (no sustituir revision humana) de posibles secretos incrustados.
- Deteccion en mensajes de desarrolladores dentro de suites de chat: util para comprobar si usuarios pegan credenciales en conversaciones multi-turno de contexto extenso.
- Pre-filtrado en herramientas de redaccion o DLP como primera capa: reduce el volumen de texto a revisar, aunque la model card advierte de que no debe usarse como unica garantia de redaccion.
- Integracion en apps de escritorio para macOS: el paquete Core ML permite inferencia en Neural Engine con latencia baja enApple Silicon, algo util para escaneos al pegar texto en un portapapeles.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks completos en la informacion disponible. La model card menciona una evaluacion sobre 775 documentos de Aparte Secrets Gold y suites de chat, pero los valores de precision, recall o F1 no aparecen en los datos proporcionados, por lo que no se presentan cifras.

## Requisitos de hardware
- Inferencia en Apple Silicon (macOS 15+) via Core ML FP16, con CPU y Neural Engine habilitados; el tamano de 1,18M de parametros implica un consumo de memoria negligente (del orden de unos pocos MB en FP16).
- Cabe sin problema en cualquier Mac con chip de la serie M o en GPU de consumo (RTX 2060 o superior) si se convierte el diccionario de estados PyTorch a otro runtime.
- Despliegue: el ejemplo oficial usa Core ML y los ficheros `veil.pt`/`Veil.mlpackage`; no hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI porque no es un LLM.
- Se recomienda ventana de 512 bytes con paso de 320 y descarte de 96 bytes por borde; la latencia y el throughput no estan cuantificados en la model card, aunque por el tamano del modelo se espera del orden de milisegundos por documento en Apple Silicon.
- Entrenamiento y evaluacion: `make model` y `make evaluate` en un checkout limpio; requiere Python 3.12, Xcode Command Line Tools y `uv`.

## Comparativa con modelos similares
No se proporciona una comparativa con herramientas como truffleHog, Gitleaks, detect-secrets o modelos de deteccion especificos en los datos disponibles. Las similitudes se limitan a los generadores de datos compartidos con Aparte (no se especifica si Aparte tiene modelos publicados). Dado que no hay benchmarks ni descripciones de alternativas en la informacion suministrada, la comparativa figura como no disponible.

## Limitaciones y advertencias
- No usar como unica barrera de redaccion ni de prevencion de fugas: un hallazgo parcial puede dejar parte del secreto expuesto, y un falso positivo puede eliminar identificadores utiles.
- No identifica el proveedor de la credencial, no verifica que sea valida y no decide si un documento es seguro de compartir.
- Las puntuaciones del decodificador no son probabilidades calibradas.
- Los conjuntos de datos incluyen credenciales sinteticas, pero el contexto circundante puede provenir de conversaciones reales de WildChat; tratar el texto fuente en consecuencia.
- Riesgo de similitud de plantillas o duplicados cercanos entre entrenamiento y evaluacion: no se han encontrado coincidencias exactas, pero no se excluyen plantillas compartidas.
- El paquete Core ML solo proporciona puntuaciones, no intervalos: para su uso fuera del ejemplo hay que reimplementar el ventaneo y la decodificacion.
- La evaluacion Gold fue usada previamente durante el desarrollo de Aparte y las suites de chat ya habian sido utilizadas, lo que puede introducir sesgo de seleccion.
- Restricciones de licencia: los pesos y el codigo son Apache 2.0, pero los datasets de Aparte son ODC-BY 1.0 y exigen atribucion.
- Funcionamiento limitado al ambito UTF-8 y a las lenguas de los generadores (ingles, frances, aleman, espanol, turcos); no cubre otros idiomas de forma explicita.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/erayack/veil
- Ficheros y sumas de verificacion: https://huggingface.co/erayack/veil/tree/main
- Codigo fuente y quickstart: https://github.com/erayack/veil#run-locally
- Ejemplo de escaneo en Python: https://github.com/erayack/veil/blob/main/examples/scan.py
- Implementacion de ventaneo: https://github.com/erayack/veil/blob/main/veil/inference.py
- Implementacion de decodificacion: https://github.com/erayack/veil/blob/main/veil/network.py
- Benchmark: https://github.com/erayack/veil/blob/main/veil/evaluation/benchmark.py
- Script de descarga de datos: https://github.com/erayack/veil/blob/main/scripts/fetch-data.sh
- Licencia Apache 2.0: https://huggingface.co/erayack/veil/blob/main/LICENSE
- Conjunto Aparte Secrets Data: https://huggingface.co/datasets/apartejs/aparte-secrets-data/tree/e787b53d325dc0c3f475bc800f4397e3f3459168
- Conjunto Aparte Secrets Gold: https://huggingface.co/datasets/apartejs/aparte-secrets-gold/tree/efca9c0004ac8435ef58c0dcaec61c88605fbb76
- Conjunto WildChat: https://huggingface.co/datasets/allenai/WildChat
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
