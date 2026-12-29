# Karo-Gore/Muse-Glimmer-1.5-30B-6GB-GGUF

## Resumen

Karo-Gore/Muse-Glimmer-1.5-30B-6GB-GGUF es una cuantizacion extrema en 1 bit de Muse Glimmer 1.5 30B, el modelo multimodal (image-text-to-text) de meta-models con 30.000 millones de parametros. El proyecto, desarrollado por el autor del agente de codigo KaroX y sin afiliacion con los autores del modelo original, comprime el modelo a un unico archivo GGUF de aproximadamente 5,1 GB (frente a los 15,7 GB de la version INT4 oficial), con el objetivo de que pesos, vision, tabla de tokens y hasta 200.000 tokens de contexto queden en la memoria de video de tarjetas de 8 GB.

La relevancia actual radica en su postura: el autor prioriza el rendimiento medido sobre la promesa publica, y retrasa la publicacion de pesos y runtime hasta validar el comportamiento en tarjetas de consumo reales (GeForce GTX 1080 bajo Windows 11, con pico de 6168 MiB y 14,8-17 tokens/s de escritura; Tesla T4 con 6129 MiB y 13-14 tokens/s). El paquete sacrifica conocimiento y recuperacion de hechos en contextos muy largos a cambio de reducir el tamano a un tercio del INT4, y su autor recomienda explicitamente usar el INT4 oficial si se dispone de 16 GB de VRAM o mas.

En el momento del registro, el repositorio figura con 0 descargas, 1 like, un tamano de repo de 0,0 GB y un aviso de la model card en el que se indica que los pesos y el codigo del runtime aun no se han publicado. Se trata, por tanto, de una ficha sobre un proyecto en fase de validacion que publica resultados de pruebas antes que los artefactos ejecutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse Glimmer 1.5 30B, de tipo transformer multimodal no detallado en la informacion) |
| Parametros totales | 30B (segun nombre y base_model) |
| Parametros activos | No disponible |
| Longitud de contexto | 200.000 tokens (segun model card: ventana de 200k dentro del presupuesto de memoria) |
| Tipos de cuantizacion | 1-bit GGUF (formato personalizado low-bit, calibrado contra el modelo original; INT4 oficial como referencia de 15,7 GB) |
| Idiomas soportados | Ingles, rusos (en, ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado a 1 bit; runtime propietario en desarrollo con soporte Vulkan) |

## Arquitectura y entrenamiento

El modelo base declarado es meta-models/Muse-Glimmer-1.5-30B, con pipeline image-text-to-text, y esta cuantizacion aplica una compresion a 1 bit mediante un formato low-bit personalizado junto con un paso de calibracion contra el modelo original. La model card detalla el mapa de memoria del presupuesto de 6 GB: 4872 MiB para pesos, 92 MiB para "correccion", 373 MiB para vision, 792 MiB para contexto y buffers, y 15 MiB libres. Asimismo, menciona un "context cache comprimido" que se usa en el paquete, mientras que las mediciones de tasks se realizaron con cache de contexto sin comprimir.

No se documentan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni innovaciones de arquitectura mas alla de las copias de seguridad low-bit. La unica innovacion destacada por el autor es el propio esquema de cuantizacion low-bit con correccion residual, que acompana el objetivo de encajar pesos, vision, tabla de tokens y contexto en 6 GB sin offload a RAM o disco y sin recortar idiomas ni tokens.

## Capacidades

- Generacion de texto multimodal a partir de imagen y texto (pipeline image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales).
- Razonamiento y resolucion de problemas en contextos largos: ventana movil de hasta 200.000 tokens (con advertencia de perdida de fidelidad en recuperacion de hechos).
- Matematicas y razonamiento numerico: el autor reporta mejoras en matematicas de competicion entre versiones de la cuantizacion (v10: 122 de 140 en tareas de MATH-500 niveles 3 a 5).
- Generacion de codigo: el conjunto de pruebas incluye 164 tareas de HumanEval compatibles con este tipo de modelo.
- Instrucciones: 120 tareas de tipo IFEval (seguimiento de instrucciones) en el conjunto de pruebas del paquete.
- Multilingue limitado a ingles y ruso, incluyendo tareas tipo MGSM en ruso (100 tareas).
- Modo de razonamiento con limite de 3000 tokens de "pensamiento" en las evaluaciones (etiquetas think segun la nomenclatura estandar).
- Funcionamiento offline en tarjetas de 8 GB de generaciones antiguas mediante Vulkan.
- Capacidades de tool calling, agentes y multi-step reasoning: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia multimodal local en equipos con 8 GB de VRAM: el paquete mantiene pesos, codificador visual y 200.000 tokens de contexto dentro de los 6 nhất GB (6129 MiB medidos en Tesla T4), permitiendo analisis de imagenes y redaccion en maquinas de escritorio sin GPU moderna.
- Prototipado de agentes de codigo en local: el autor de KaroX (agente de codigo open source para terminal) planea ejecutarlo sobre este modelo; el modelo incluye tareas de HumanEval y limite de razonamiento, adecuado para asistencia de programacion en entornos aislados.
- Procesamiento de documentos largos con imagenes: ventana de 200.000 tokens y soporte image-text-to-text facilitan resumir facturas, informes o articulos escaneados; no obstante, la baja recuperacion de hechos en textos muy largos (32 % frente a 73 % del INT4) lo descarta para extraccion critica.
- Comprobacion de robustez y cuantizacion en investigacion: el conjunto de 892 tareas fijas (GSM8K 60, MATH-500 140, MGSM ruso 100, HumanEval 164, MMLU-Pro 308, IFEval 120) sirve como banco de pruebas reproducible para estudiar el efecto de cuantizacion 1 bit en modelos de 30B.
- Razonamiento matematico en contextos educativos: la cuantizacion se optimizo hasta resolver 122 de 140 tareas de matematicas de competicion (v10), util para tutoria con problemas simbolicos sin conexion.
- Generacion de texto rapida en GPU de 2016: 14,8-17 tokens/s en GTX 1080 bajo Windows 11 hacen viable la redaccion interactiva en hardware no soportado por las versiones INT4 o de mayor tamano.
- Evaluacion de formatos GGUF alternativos en pipelines de despliegue: permite comparar 1 bit con INT4 (833 tareas resueltas) en el mismo conjunto de pruebas antes de decidir arquitectura de produccion.

## Benchmarks y rendimiento

El autor publica resultados de un conjunto propio de 892 tareas (GSM8K 60, MATH-500 niveles 3-5 140, MGSM ruso 100, HumanEval 164, MMLU-Pro 308, IFEval 120), con prompts identicos y limite de 3000 tokens de razonamiento para el paquete 1-bit y el INT4 oficial. Se remarca que los datos provienen de un solo ejecucion, con error aleatorio en cifras individuales, y que la cuantizacion se calibro con conjuntos publicos de entrenamiento (por ejemplo, particion de entrenamiento de MATH) eliminando coincidencias de ocho palabras con las pruebas.

| Metrica | Paquete 1-bit (Karo Glimmer) | INT4 oficial (referencia) |
|---|---|---|
| Tareas resueltas (v10, 892) | 718 / 892 | 833 / 892 |
| Conocimiento (MMLU-Pro, 308) | 198 | 265 |
| Matematicas de competicion (MATH-500, 140) | 122 (v10; 106 en v7) | No disponible |
| Hechos en textos largos (v7, 280) | 32 % | 73 % |
| Escritura en GTX 1080 (Windows 11) | 14,8-17,0 tokens/s | No disponible |
| Escritura en Tesla T4 (Vulkan) | 13-14 tokens/s | No disponible |
| Velocidad de lectura | 51 tokens/s sobre un texto de 7.500 tokens | No disponible |
| Memoria pico | 6168 MiB (GTX 1080); 6129 MiB (T4) | No disponible |

Evolucion versionada: v7 (700/892, primer paquete completo dentro de 6 GB); v10 (718/892, matematicas 106->122 sobre 140); v11 (parcial: 321/398, salidas 5 % mas cercanas al original); v11b (sin medir, salidas 2 % mas cercanas, primer ejecucion en GTX 1080).

## Requisitos de hardware

- VRAM estimada para inferencia: 6129 MiB en Tesla T4 (Linux, con contexto de 200k y vision) y 6168 MiB de pico en GeForce GTX 1080 (Windows 11); el objetivo de diseno era 6144 MiB y existe un plan de cerrar la brecha en Windows tambien.
- GPU recomendadas: GeForce GTX 1080 (reportado) y Tesla T4 (reportado); el autor recomienda el INT4 oficial si se dispone de 16 GB de VRAM o mas.
- Cabida en consumidor: disenado para tarjetas de 8 GB; puntualiza que Windows suma 462 MiB de memoria de sistema compartida.
- Opciones de despliegue: runtime propio con backend Vulkan, sin cuando ni codigo fuente publicado aun; GGUF como formato de archivo, pero no se documenta compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: 14,8-17,0 tokens/s de escritura en GTX 1080 y 13-14 en T4; 51 tokens/s de lectura en un texto de 7.500 tokens; llenar la ventana completa de 200k requeriria mas de una hora.
- Advertencia practica: con los pesos sin publicar, la memoria y el rendimiento solo pueden verificarse cuando el autor libere runtime y archivos.

## Comparativa con modelos similares

No hay datos fiables sobre alternativas de 1 bit para modelos multimodales de 30B en la informacion proporcionada. La comparacion directa posible es contra el propio INT4 oficial del base model:

| Modelo | Parametros | Contexto | Tareas resueltas (892) | Conocimiento (MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Karo Glimmer 1.5 30B 6GB (1-bit) | 30B | 200k | 718 (v10) | 198 / 308 | Apache 2.0 | Anunciada; pesos y runtime pendientes |
| Muse Glimmer 1.5 30B INT4 oficial | 30B | No disponible (intrinseco del modelo base) | 833 | 265 / 308 | Apache 2.0 | Publicado |
| Alternativas 1-bit de terceros para modelos similares | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento degradado frente al INT4: 115 tareas menos resueltas (718 frente a 833 de 892); la mayor perdida se da en conocimiento (198 frente a 265).
- Fidelidad de recuperacion en contextos largos muy baja: encuentra el 32 % de hechos en textos largos frente al 73 % del INT4 (v7, 280 tareas). La ventana de 200k funciona, pero el autor advierte de no confiar en ella para busquedas exactas.
- Velocidad insuficiente para llenar la ventana: 51 tokens/s de lectura implica mas de una hora para 200k tokens; las escrituras en GTX 1080/T4 se mueven en 13-17 tokens/s.
- Uso excedido del objetivo de memoria en Windows: 6168 MiB frente al objetivo de 6144; expresamente confirmado como paso pendiente.
- Sin publicacion efectiva: el repositorio marca 0,0 GB de tamano, 0 descargas y la model card indica que pesos y runtime no estan lanzados; no se cumplen pruebas de reproducibilidad externa.
- Compatibilidad de runtime restringida: solo Vulkan; Radeon bajo Windows aun no probada; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Conjunto de evaluacion parcialmente creado por el autor con 892 tareas y 3000 tokens de razonamiento; una sola ejecucion por prueba, con error aleatorio admitido; comparacion solo contra INT4 en las mismas condiciones.
- Idiomas limitados a ingles y ruso; carencia documentada en el resto, incluido español.
- Proyecto comunitario independiente, no afiliado ni respaldado por los autores del modelo original; licencia Apache 2.0 compatible con uso comercial del modelo base, pero el formato y runtime propios no tienen licencia publicada explicitamente.
- Riesgo de alucinacion no cuantificado por el autor; la perdida de conocimiento sugiere mayor probabilidad de respuestas inventadas en dominios especializados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Karo-Gore/Muse-Glimmer-1.5-30B-6GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Agente KaroX (autor): https://github.com/kar0777/KaroX
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
