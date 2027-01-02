# maxhuangmax/Qwen4-35B-A3B-ApexRL

## Resumen

Qwen4-35B-A3B-ApexRL es un ajuste fino con aprendizaje por refuerzo del modelo base oficial Qwen/Qwen4-35B-A3B, publicado por el usuario maxhuangmax (vinculado a ModelBank). Se trata de un modelo de mezcla de expertos (MoE) de 35B parametros totales con 3,8B activos, multimodal (entrada de imagen y texto), con contexto nativo de 1M tokens y soporte de salidas de 128K tokens o mas. El ajuste se orienta a razonamiento, programacion y uso como agente, mediante tecnicas de RL con retroalimentacion verificable (RLVR) y optimizacion de preferencias (RPO) sobre los pesos BF16 de referencia.

Su relevancia actual radica en que combina calidad de razonamiento competitiva con un coste de inferencia bajo gracias a la activacion dispersa (3,8B activos) y a un ecosistema amplio de cuantizaciones GGUF de 7 niveles (desde 16,52 GiB de VRAM hasta 39,12 GiB medidos) junto a builds FP8 para vLLM. Se distribuye bajo licencia Apache-2.0, con soporte para ingles y chino, y con control de esfuerzo de razonamiento en cuatro niveles (none, low, high, xhigh) que permite equilibrar latencia y profundidad de pensamiento. El repositorio correspondiente a esta ficha contiene los pesos BF16 (113,7 GB); los formatos cuantizados y FP8 se alojan en repositorios separados del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE, qwen4_moe) multimodal |
| Parametros totales | 56,82B segun metadatos del Hub; 35B segun la model card (35B total / 3,8B activos) |
| Parametros activos | 3,8B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | BF16, FP8 blockwise oficial, GGUF Dynamic imatrix en 7 niveles (Q8_0, Q6_K, Q5_K_M, UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL, UD-IQ2_XXS) en repo separado |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); GGUF y FP8 en repositorios separados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mezcla de expertos de Qwen4-35B-A3B: un transformer MoE con 35B parametros totales de los que se activan 3,8B por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. Incorpora ademas capacidades multimodales (procesa imagenes junto con texto) y una ventana de contexto nativa de 1M tokens, con posibilidad de generar salidas de 128K tokens o mas. El control de razonamiento se expone mediante cuatro niveles de effort (none, low, high, xhigh), documentados con etiquetas think, que permiten ajustar el presupuesto de tokens de pensamiento segun la tarea.

El post-entrenamiento parte de los pesos BF16 oficiales del modelo base y se denomina ApexRL v2. La model card indica tecnicas de RL con retroalimentacion verificable (RLVR) y optimizacion de preferencias (RPO), con el objetivo de mejorar razonamiento, programacion y comportamiento de agente. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la procedencia de los datos de imagen. El autor reporta ademas una evaluacion ciega en una prueba de ingenieria bilingual de 6 tareas no vistas, con 58/60 aciertos frente a 29/60 del modelo base original, y menciona que no se elimino ninguna capacidad del base (contexto, vision y niveles de razonamiento intactos).

## Capacidades

- Generacion de texto con razonamiento controlable en cuatro niveles: none (respuestas instantaneas y tool calls), low (programacion y escritura cotidiana), high y xhigh (matematicas de competicion, con recomendacion de al menos 49.152 tokens de salida).
- Programacion y generacion de codigo en multiples lenguajes, con tareas de ingenieria evaluadas (buffer lock-free en Rust, apps Three.js, SVG animado, auditoria de fugas en TypeScript multiarchivo).
- Matematicas y resolucion de problemas con verificacion, incluyendo problemas de competicion (AIME 2025).
- Capacidades multimodales: pipeline image-text-to-text, a partir de texto e imagenes.
- Soporte de tool calling y function calling, con parser de herramientas dedicado (qwen4) en vLLM y `--enable-auto-tool-choice`.
- Uso como agente y razonamiento multi-paso, con contexto largo de hasta 1M tokens.
- Multilingue: ingles y chino.
- Salidas largas (128K tokens o mas) y razonamiento extendido.
- Compatible con endpoints y con clientes OpenAI-compatibles.

## Casos de uso

- Atencion al cliente automatizada en chino e ingles: el modelo gestiona conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, y el nivel de razonamiento none permite respuestas rapidas en consultas sencillas sin sobrecoste de pensamiento.
- Asistentes de codigo en produccion: la integracion con vLLM y el soporte de tool calling permiten construir agentes que editan repositorios, ejecutan herramientas y verifican cambios en pipelines de CI/CD. El nivel low de razonamiento equilibra latencia y calidad para revisiones cotidianas.
- Generacion de codigo con restricciones formales: las pruebas reportadas incluyen tareas de ingenieria con restricciones estrictas de especificacion y multiples archivos, lo que lo hace adecuado para generacion de modulos completos y refactorizaciones auditables.
- Tutoria y resolucion de problemas matematicos: con effort high o xhigh y un presupuesto de salida amplio, el modelo aborda problemas de nivel de competicion (AIME 2025) con explicaciones paso a paso.
- Analisis de documentos e imagenes: al ser multimodal, permite procesar capturas de pantalla, diagramas o documentacion tecnica junto con texto para extraer informacion o generar resumenes con contexto largo.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF permiten ejecutar el modelo en GPUs de 16 a 24 GB con llama.cpp o en Apple Silicon, manteniendo entre el 91% y el 96% de Core-100 segun la model card.
- Servicio de razonamiento a escala mediante API: el build FP8 con vLLM reduce la huella de memoria a 60,16 GB y se ofrece como opcion para APIs de produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (v2):

| Build | Runtime | Disco | Velocidad | HumanEval | GSM8K | MATH-500 | MMLU-Pro | ToolCall |
|---|---|---|---|---|---|---|---|---|
| BF16 | vLLM | 113,65 GB | 159,2 tok/s | 100,0% | 100,0% | 95,0% | 88,0% (44/50) | 4,0% |
| FP8 | vLLM | 60,16 GB | 158,3 tok/s | 92,0% | 100,0% | 100,0% | 88,0% (44/50) | 0,0% |
| Q8_0 | llama.cpp | 59,98 GB | 195,2 tok/s | 96,0% | 100,0% | 95,0% | 92,0% (23/25) | 92,0% |
| Q6_K | llama.cpp | 51,56 GB | 199,3 tok/s | 84,0% | 100,0% | 100,0% | 92,0% (23/25) | 84,0% |
| Q5_K_M | llama.cpp | 47,8 GB | 201,8 tok/s | 96,0% | 100,0% | 95,0% | 100,0% (25/25) | 92,0% |
| UD-Q4_K_XL | llama.cpp | 46,21 GB | 196,4 tok/s | 96,0% | 100,0% | 95,0% | 84,0% (42/50) | 88,0% |
| UD-Q3_K_XL | llama.cpp | 41,8 GB | 196,2 tok/s | 96,0% | 100,0% | 100,0% | 92,0% (23/25) | 84,0% |
| UD-Q2_K_XL | llama.cpp | 38,17 GB | 201,9 tok/s | 96,0% | 96,7% | 90,0% | 88,0% (22/25) | 84,0% |
| UD-IQ2_XXS | llama.cpp | 35,42 GB | 198,4 tok/s | 96,0% | 100,0% | 85,0% | 88,0% (22/25) | 80,0% |

Otras cifras reportadas: AIME 2025 con BF16 al 80,0% (12/15); GPQA-Diamond con BF16 al 76,7%, FP8 al 80,0% y UD-Q4_K_XL al 90,0%; y prueba ciega de ingenieria bilingual de 6 tareas con 58/60 frente a 29/60 del modelo base. La comparacion de ToolCall debe hacerse dentro del mismo runtime (vLLM con effort desactivado frente a llama.cpp), segun advierte la propia model card. El autor enlaza una version posterior (ApexRL-Max v3) con 92,50% en AIME 2025 completo y 86,87% en GPQA-Diamond completo. No se han publicado en la informacion disponible comparativas directas con modelos externos en estos benchmarks.

## Requisitos de hardware

- VRAM minima estimada: 16,52 GiB con la cuantizacion UD-IQ2_XXS (medida por el autor); 22,61 GiB con UD-Q3_K_XL; hasta 39,12 GiB en los niveles superiores, segun el texto de la model card.
- Huella en disco: 113,65 GB en BF16, 60,16 GB en FP8 y entre 35,42 y 59,98 GB en las cuantizaciones GGUF.
- GPUs recomendadas: la model card reporta velocidades sobre Blackwell; no especifica modelos concretos de GPU mas alla de la generacion utilizada en sus pruebas.
- Cabida en GPU de consumo: si, segun las indicaciones del autor: GPU de 16 GB con UD-IQ2_XXS, GPU de 24 GB con UD-Q3_K_XL, GPU de 32 GB o Mac de 64 GB con Q5_K_M o UD-Q4_K_XL.
- Opciones de despliegue: vLLM (BF16 y FP8, con `--enable-prefix-caching`, parser de herramientas y de razonamiento qwen4), llama.cpp (GGUF con proyector mmproj), y compatibilidad con cualquier cliente OpenAI-compatible; tambien se menciona el ModelBank Engine and Studio.
- Rendimiento: 159,2 tok/s en BF16 y 158,3 tok/s en FP8 con vLLM; 195,2 a 201,9 tok/s con llama.cpp en hardware Blackwell.
- Recomendacion de contexto: para razonamiento con effort high o xhigh se recomienda habilitar al menos 49.152 tokens de salida; vLLM admite configuracion de `--max-model-len` hasta 131.072 en el ejemplo de arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL (este) | 35B totales / 3,8B activos | 1M | Apache-2.0 | Hub, build BF16 (repo de esta ficha), FP8 y GGUF en repos separados |
| Qwen4-35B-A3B (base) | 35B totales / 3,8B activos | 1M | Apache-2.0 | Hub oficial Qwen |
| Qwen4-35B-A3B-ApexRL-Max | no disponible | no disponible | no disponible | Hub del autor (v3) |

Frente al modelo base, el autor reporta una mejora en su prueba ciega de ingenieria (58/60 frente a 29/60), sin datos comparativos publicados en MMLU, HumanEval u otros benchmarks estandar. La version ApexRL-Max v3 se presenta como actualizacion con resultados de AIME 2025 (92,50%) y GPQA-Diamond (86,87%) superiores a los de esta version, aunque la informacion disponible no detalla su configuracion completa ni su licencia. No se dispone de datos en la informacion proporcionada para comparar con otros modelos MoE de la misma categoria, por lo que esa comparativa figura como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenar sobre datos mayoritariamente en ingles y chino y carecer de estudio de sesgos publicado, se recomienda evaluar en los dominios de despliegue.
- Riesgo de alucinacion: no se publican tasas de hallucination; como en cualquier modelo con razonamiento extendido, conviene verificar factualmente las salidas en tareas criticas.
- Limitaciones de idioma: solo se declara soporte para ingles y chino; el rendimiento en otros idiomas no esta evaluado y puede degradarse.
- Tool calling: el resultado de ToolCall en vLLM con effort desactivado es muy bajo (4,0% en BF16 y 0,0% en FP8), mientras que en llama.cpp alcanza el 80-92%. Conviene medirlo en el runtime elegido y no mezclar cifras entre motores.
- Contexto: aunque la ventana es de 1M tokens, el ejemplo de despliegue de vLLM usa `--max-model-len 131072`; el coste de memoria y latencia crece con el contexto efectivo, especialmente en configuraciones cuantizadas.
- Discrepancia en parametros: los metadatos del Hub indican 56,82B parametros totales frente a los 35B del nombre y la model card; conviene validar el tamano real con la configuracion oficial del base antes de dimensionar hardware.
- Licencia: Apache-2.0 permite uso comercial, pero las cuantizaciones GGUF y los pesos FP8 proceden de conversiones del autor, por lo que conviene verificar su repositorio especifico y mantener la atribucion correspondiente.
- Repositorio de tercera parte: el modelo lo publica un usuario individual, no la organizacion Qwen; para produccion se recomienda contrastar con los pesos oficiales del base y con la version posterior ApexRL-Max.

## Enlaces

- Repositorio Hugging Face (BF16): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Build FP8: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- Build GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version posterior ApexRL-Max v3: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Sitio del autor (ModelBank): https://modelbank.ai
- Repositorio GitHub (ModelBank Desktop & Engine): https://github.com/modelbank-ai/modelbank
- Organizacion en Hugging Face: https://huggingface.co/ModelBank
- Perfil en X: https://x.com/MaxChinaMax
