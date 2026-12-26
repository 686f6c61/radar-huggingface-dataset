# mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF

## Resumen

Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas con metodo imatrix (i1), del modelo abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial, publicada por mradermacher. El modelo base, desarrollado por Abacus.AI, esta especializado en generacion de codigo 3D para la web: escenas Three.js, WebGL y HTML. Los pesos completos del modelo base suman 26.070.385.152 parametros (unos 26.000 millones).

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 26.000 millones de parametros en hardware de consumo mediante cuantizacion de 1 a 5 bits, con ficheros desde 8,7 GB (i1-IQ1_S) hasta 20,0 GB (i1-Q5_K_M). El repositorio incluye tambien el fichero imatrix empleado para ponderar los tensores durante la cuantizacion, lo que permite reproducir o generar cuantizaciones propias.

La model card del cuantizador indica que el modelo es de vision ("This is a vision model") y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico hermano (Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF). El modelo esta etiquetado como conversacional y compatible con endpoints, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferida por la libreria transformers del modelo base; no confirmada en la informacion) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M (mas imatrix) |
| Idiomas soportados | ingles (segun metadatos de la model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los metadatos indican que se sirve mediante la libreria transformers y que los pesos completos ascienden a 26.070.385.152 parametros, lo que situa al modelo en la categoria de ~26B. La model card del cuantizador menciona que se trata de un modelo de vision, con ficheros mmproj en el repositorio estatico, lo que sugiere una arquitectura multimodal (texto + imagen), aunque no se especifica el tipo de vision encoder ni el mecanismo de fusion.

En cuanto a datos de entrenamiento, los metadatos del modelo base listan dos conjuntos de datos: ccore/ThreeJS-3D-Scenes y ccore/ThreeJS-3D-Scenes-v2, orientados a escenas 3D en Three.js. No se dispone de informacion sobre numero de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO. Sobre las cuantizaciones de este repositorio, se trata de conversiones GGUF ponderadas con un fichero imatrix (marcador "quantize_version: 2", "output_tensor_quantised: 1", "convert_type: hf"), que asignan importancia a los tensores segun activaciones de calibracion para preservar calidad a baja precision.

## Capacidades

- Generacion de codigo Three.js y WebGL para escenas 3D en navegador.
- Generacion de codigo HTML asociado a escenas 3D.
- Generacion de codigo 3D en general (etiqueta "3d-generation").
- Modelo de vision (mmproj disponible en el repositorio estatico), por lo que puede aceptar entradas de imagen ademas de texto.
- Naturaleza conversacional (etiqueta "conversational").
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles documentado; no consta soporte de castellano.
- Modo think: no disponible en la informacion.

## Casos de uso

- Prototipado rapido de escenas Three.js: dado un prompt descriptivo en ingles, el modelo genera el codigo JavaScript de la escena (geometrias, materiales, luces, camara) que puede pegarse directamente en una pagina HTML y abrirse en el navegador. Es adecuado porque ha sido entrenado con datasets especificos de escenas Three.js.
- Generacion de visores 3D embebibles: el modelo puede producir un bloque HTML+JS completo con Three.js y WebGL para incrustar un objeto o escena interactiva en una web corporativa, lo que reduce el tiempo de maquetacion de demos y paginas de producto.
- Asistente de codigo para desarrolladores frontend: integrado en un editor o en una CLI, puede completar o reescribir codigo WebGL y Three.js a partir de fragmentos existentes, aprovechando su especializacion en el dominio frente a modelos generalistas.
- Generacion de contenido 3D desde imagen: al ser un modelo de vision (con mmproj), puede recibir una imagen de referencia y generar codigo de una escena aproximada, util en flujos de recreacion rapida de layouts o maquetas.
- Educacion y tutoriales de WebGL: el modelo puede explicar y generar ejemplos incrementales (un cubo giratorio, una escena con sombras, un sistema de particulas), aunque limitado al ingles.
- Generacion de codigo en pipelines de CI/CD: los ficheros GGUF pueden servirse con llama.cpp o servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible) para tareas de generacion de codigo repetitivas, siempre que el hardware lo permita (ver requisitos de hardware).
- Ejecucion local en estaciones de trabajo: gracias a cuantizaciones como i1-Q4_K_M (17,6 GB), puede desplegarse en una GPU de consumo con 24 GB de VRAM para experimentacion sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con i1-Q4_K_M (17,6 GB) se requiere aproximadamente 18-20 GB de VRAM para caber completo en GPU (mas margen para el contexto); con i1-Q4_K_S (16,2 GB) unos 17-18 GB; con i1-Q5_K_M (20,0 GB) unos 21-22 GB. Las cuantizaciones de 2 bits (i1-IQ2_XXS, 9,7 GB; i1-Q2_K, 11,0 GB) permiten GPUs de 12 GB, a costa de calidad.
- GPU recomendadas: H100 80 GB, A100 80 GB o A100 40 GB para las cuantizaciones mayores y contextos largos; RTX 4090 (24 GB) para i1-Q4_K_M, i1-Q4_K_S y i1-Q5_K_M con contexto moderado; RTX 3090 (24 GB) equivalente; RTX 4080/4070 Ti (16 GB) para i1-IQ4_XS (14,5 GB) o i1-Q4_0 (15,2 GB) con contexto limitado.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (RTX 4090/3090) con cuantizaciones de 4-5 bits; en GPUs de 12-16 GB solo con cuantizaciones de 2-3 bits (i1-IQ2_XXS 9,7 GB hasta i1-IQ3_M 13,0 GB).
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, KoboldCpp, text-generation-webui); el etiquetado "endpoints_compatible" sugiere integracion con servidores de inferencia compatibles con API de endpoints. La libreria declarada es transformers para el modelo base.
- Fichero imatrix (0,2 GB) incluido para generar cuantizaciones propias.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

No hay datos de rendimiento ni de contexto que permitan una comparativa cuantitativa fiable con modelos de generacion de codigo 3D especificos. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Smaug-Inkling-2-Mini-3D-Coder-Dial (base) | 26.070.385.152 | no disponible | apache-2.0 | Hugging Face (abacusai) |
| Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF (este repo) | 26.070.385.152 (cuantizado) | no disponible | apache-2.0 | Hugging Face (mradermacher) |
| Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF (cuantizaciones estaticas) | 26.070.385.152 (cuantizado) | no disponible | apache-2.0 | Hugging Face (mradermacher) |

No se dispone de informacion sobre modelos comparables de codigo 3D con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Idioma: solo ingles documentado; el castellano no consta como idioma soportado, por lo que prompts en castellano pueden degradar la calidad.
- Riesgo de alucinacion: los modelos de generacion de codigo pueden producir APIs inexistentes de Three.js o WebGL; se recomienda validar el codigo generado antes de produccion.
- Cuantizaciones agresivas: las variantes de 1 y 2 bits (i1-IQ1_S 8,7 GB, i1-IQ1_M 9,1 GB, i1-IQ2_XXS 9,7 GB) estan marcadas por el autor como de baja calidad ("for the desperate", "mostly desperate"); no son recomendables para uso productivo.
- Ficheros mmproj: la model card indica que, si existen, estan en el repositorio estatico hermano, no en este; para uso multimodal debe descargarse el mmproj desde Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse las obligaciones de la licencia (aviso de copyright y texto de licencia).
- La informacion disponible es escasa en cuanto a arquitectura, contexto y benchmarks; cualquier decision de produccion deberia basarse en evaluacion propia.
- El repositorio ocupa 311,6 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF
- Repositorio GGUF estatico (con mmproj): https://huggingface.co/mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial
- Pagina de vista general y descargas del cuantizador: https://hf.tst.eu/model#Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset ccore/ThreeJS-3D-Scenes: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset ccore/ThreeJS-3D-Scenes-v2: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
