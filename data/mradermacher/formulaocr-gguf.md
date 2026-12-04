# mradermacher/FormulaOCR-GGUF

## Resumen

FormulaOCR-GGUF es la version cuantizada en formato GGUF del modelo Stuart08/FormulaOCR, un sistema de reconocimiento optico de caracteres (OCR) especializado en formulas matematicas. El modelo convierte imagenes de expresiones matematicas en su representacion LaTeX, resolviendo el problema de digitalizar contenido cientifico y tecnico que aparece como imagen. Con 752 millones de parametros, es un modelo compacto de tipo vision-lenguaje que combina un codificador visual con un decodificador de texto.

La relevancia de esta ficha radica en que mradermacher ha publicado cuantizaciones estaticas que reducen el modelo original a tamanos de entre 0,5 GB y 1,6 GB, lo que permite ejecutarlo en hardware de consumo. Esto democratiza una tarea tradicionalmente reservada a modelos mucho mas grandes, como la transcripcion de formulas en articulos academicos, apuntes manuscritos o libros de texto escaneados.

El modelo soporta los idiomas ingles y chino segun la model card, y se distribuye bajo licencia CC BY-NC 4.0, lo que restringe el uso comercial. Es importante senalar que esta ficha describe la version GGUF producida por mradermacher; el modelo base Stuart08/FormulaOCR es el desarrollo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (codificador visual + decodificador transformer); detalles no disponibles |
| Parametros totales | 752.393.024 (aprox. 752 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura concreta no esta detallada en la informacion disponible. Por los tags y el tamano (752 M de parametros) y por la presencia de ficheros mmproj, se trata de un modelo multimodal de tipo vision-lenguaje: un codificador de imagenes alimenta un decodificador de texto que genera la secuencia LaTeX correspondiente a la formula de la imagen. El tag "image-to-latex" y la categoria "conversational" confirman este diseno de entrada imagen y salida texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Las cuantizaciones de mradermacher son estaticas y no se han publicado versiones con imatrix segun la propia model card.

## Capacidades

- Reconocimiento de formulas matematicas en imagenes y conversion a LaTeX.
- Procesamiento de entrada multimodal (imagen a texto).
- Generacion de texto conversacional (tag "conversational").
- Soporte de los idiomas ingles y chino.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No hay evidencia de soporte de tool calling, function calling ni capacidades de agente.
- No hay evidencia de modo de razonamiento explicito ni de procesamiento de audio.

## Casos de uso

- Digitalizacion de articulos academicos: convertir figuras y ecuaciones escaneadas en LaTeX editable para reintroducirlas en editores como Overleaf o LaTeX, aprovechando la salida directa en formato LaTeX.
- Procesamiento de apuntes manuscritos de matematicas: transcribir formulas escritas a mano en cuadernos o pizarras fotografadas, adecuado por su capacidad de imagen a LaTeX.
- Construccion de bases de datos cientificas: extraer automaticamente ecuaciones de PDFs escaneados para indexarlas en buscadores o repositorios, dado el bajo coste de inferencia del modelo cuantizado.
- Herramientas de accesibilidad: convertir formulas en imagenes a texto LaTeX que pueda ser leido por lectores de pantalla o procesado por sistemas de sintesis de voz.
- Asistencia en educacion: generar ejercicios resueltos donde el alumno fotografia un problema y el sistema obtiene la expresion formal para su correccion automatica.
- Integracion en pipelines de documentacion tecnica: procesar lotes de imagenes de formulas en la generacion de manuales y libros de texto, desplegando el modelo con llama.cpp u Ollama en hardware modesto.
- Preprocesado para modelos mayores: usar FormulaOCR como primer paso para transcribir formulas y alimentar despues a un LLM de razonamiento matematico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-0,9 GB para cuantizaciones Q2_K a Q8_0; alrededor de 1,6 GB para f16. Sumar 0,2-0,3 GB del fichero mmproj para el codificador visual.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente; tambien funciona en CPU. Para mayor throughput, GPU como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en sistemas integrados con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FormulaOCR-GGUF (esta ficha) | 752 M | no disponible | CC BY-NC 4.0 | GGUF | OCR de formulas a LaTeX, en/zh |
| Stuart08/FormulaOCR (base) | 752 M | no disponible | CC BY-NC 4.0 | safetensors | Modelo original sin cuantizar |
| Otros modelos OCR de formulas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Solo se declaran los idiomas ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo generativo, puede producir LaTeX sintacticamente valido pero incorrecto respecto a la formula de la imagen.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar la precision del reconocimiento; se recomienda Q4_K_M o superior para produccion.
- No hay datos publicados de benchmarks, por lo que la calidad real frente a alternativas no puede verificarse con cifras.
- No se han publicado cuantizaciones con imatrix para este modelo, lo que puede afectar a la calidad relativa de las cuantizaciones pequenas.
- No hay informacion sobre sesgos, limites de contexto ni robustez ante imagenes de baja resolucion.
- El modelo base es el desarrollo original; esta version GGUF es una conversion de terceros (mradermacher) y no debe atribuirse al autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FormulaOCR-GGUF
- Modelo base: https://huggingface.co/Stuart08/FormulaOCR
- Pagina de descargas del autor de las cuantizaciones: https://hf.tst.eu/model#FormulaOCR-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
