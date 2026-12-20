# mradermacher/molmoweb2_4B-i1-GGUF

## Resumen

molmoweb2_4B-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix del modelo allenai/molmoweb2_4B, publicada por mradermacher. El modelo base, desarrollado por el Allen Institute for AI (Ai2), es un modelo multimodal de 4.205.751.296 parámetros (~4,2 mil millones) orientado a tareas de agente web, computer-use y automatización de navegador. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicación radica en que facilita el despliegue local de un agente web multimodal: las cuantizaciones i1 (generadas con imatrix) ofrecen una relación calidad/tamaño superior a las cuantizaciones estáticas tradicionales, con opciones desde 1,6 GB (IQ1_S) hasta 3,6 GB (Q6_K). El repositorio incluye el archivo imatrix para que los usuarios puedan generar sus propias cuantizaciones.

El modelo está licenciado bajo Apache 2.0 y su idioma declarado es inglés. Los archivos mmproj (proyector multimodal) no se incluyen en este repositorio, sino en el repositorio estático hermano de mradermacher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de tipo transformer; detalles concretos no publicados en la informacion disponible) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); archivo imatrix incluido |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos completos en la informacion proporcionada. El modelo base allenai/molmoweb2_4B es un modelo multimodal (vision + texto) disenado para computer-use y automatizacion de navegador. Los datasets declarados en los metadatos son allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding, lo que sugiere un entrenamiento orientado a comprension visual de paginas web (VQA) y localizacion de elementos en pantalla (grounding).

Esta publicacion concreta es una cuantizacion GGUF generada por mradermacher con cuantizacion ponderada/imatrix (quantize_version 2, output_tensor_quantised 1), lo que mejora la calidad respecto a cuantizaciones sin calibracion para el mismo tamano. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion detallada del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Comprension multimodal de capturas de pantalla y paginas web (vision + texto).
- Ejecucion de tareas de agente web y computer-use: interpretacion de interfaz y generacion de acciones.
- Localizacion visual de elementos (grounding) sobre imagenes de paginas web, segun el dataset MolmoWebMix2-Grounding.
- Respuesta a preguntas visuales sobre contenido web (VQA).
- Automatizacion de navegador en flujos de varios pasos.
- Conversacion (tag "conversational" en los metadatos).
- Compatible con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de navegador local: desplegar el modelo con llama.cpp y un proyector mmproj para que un agente interprete capturas de pantalla y decida clics, escritura o navegacion en tareas repetitivas, aprovechando que las cuantizaciones Q4_K_M (2,8 GB) caben en GPU de consumo.
- Rellenado de formularios web: el modelo puede analizar la captura del formulario, localizar campos (grounding) y generar los valores a introducir en un pipeline de automatizacion de back-office.
- Extraccion de datos de paginas web: usar la capacidad VQA para responder preguntas estructuradas sobre el contenido visible de una pagina, integrándolo en un scraper asistido por vision.
- Agente de soporte para tareas de escritorio: con la cuantizacion Q5_K_M o Q6_K (3,1-3,6 GB) en una RTX 4090 o similar, ejecutar un asistente que observe la pantalla y guie al usuario paso a paso.
- Testing de interfaces web: automatizar comprobaciones de regresion visual donde el agente verifica que elementos esperados aparecen y son interactuables.
- Prototipado de computer-use en entornos sin conexion: al ser GGUF y Apache 2.0, permite experimentar con agentes de navegador en maquinas locales sin depender de APIs externas.
- Investigacion academica en agentes multimodales: el archivo imatrix y el rango de cuantizaciones permiten estudiar el impacto de la cuantizacion en tareas de grounding y VQA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,6 GB (IQ1_S) y ~3,6 GB (Q6_K) solo para los pesos; hay que sumar el proyector multimodal (mmproj, en el repositorio estatico) y la cache KV, cuyo tamano depende del contexto, no disponible.
- Cuantizacion recomendada: Q4_K_M (2,8 GB) por equilibrio velocidad/calidad; IQ4_XS (2,7 GB) como alternativa de calidad similar.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM o mas para cuantizaciones Q4-Q6; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Las cuantizaciones IQ2-IQ3 permiten incluso GPUs de 2-3 GB o ejecucion parcial en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM para Q4_K_M; las variantes IQ1/IQ2 caben en 2 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. Para el modelo base en safetensors se usaria transformers/vLLM, pero esta publicacion es exclusivamente GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molmoweb2_4B-i1-GGUF | ~4,2B | no disponible | Agente web multimodal (GGUF imatrix) | Apache 2.0 | Hugging Face (este repo) |
| allenai/molmoweb2_4B | ~4,2B | no disponible | Agente web multimodal (pesos originales) | Apache 2.0 | Hugging Face |
| molmoweb2_4B-GGUF (estatico) | ~4,2B | no disponible | Agente web multimodal (GGUF sin imatrix) | Apache 2.0 | Hugging Face (mradermacher) |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de ~4B; en tareas de grounding y VQA puede producir coordenadas o respuestas incorrectas, por lo que conviene validar acciones antes de ejecutarlas en produccion.
- Limitaciones de contexto o idioma: el modelo declara unicamente ingles; el contexto maximo no esta publicado.
- Las cuantizaciones IQ1/IQ2 (1,6-1,9 GB) tienen calidad degradada segun la propia model card ("for the desperate", "very low quality"); no se recomiendan para produccion.
- El proyector multimodal (mmproj) no esta en este repositorio: hay que descargarlo del repositorio estatico molmoweb2_4B-GGUF para usar la vision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base allenai/molmoweb2_4B por si anade condiciones adicionales.
- Al ser una cuantizacion de terceros, la calidad puede diferir del modelo original; para evaluaciones de referencia usar los pesos safetensors del modelo base.

## Enlaces

- Repositorio Hugging Face (esta publicacion): https://huggingface.co/mradermacher/molmoweb2_4B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_4B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/molmoweb2_4B-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#molmoweb2_4B-i1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
