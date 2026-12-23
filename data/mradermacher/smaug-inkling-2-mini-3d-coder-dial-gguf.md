# mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF

## Resumen

Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF es la version cuantizada en formato GGUF del modelo abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial, publicada por el usuario mradermacher. El modelo base esta desarrollado por Abacus.AI y esta especializado en generacion de codigo para escenas 3D, en concreto Three.js, WebGL y HTML, segun indican las etiquetas del repositorio. Se distribuye bajo licencia Apache 2.0 y esta orientado a la generacion de codigo y a la creacion de contenido 3D.

El repositorio contiene unicamente cuantizaciones estaticas del modelo original, con un peso total de aproximadamente 26.070 millones de parametros segun los metadatos del Hub. El tamano del repositorio es de 105,6 GB, lo que refleja la inclusion de multiples cuantizaciones (desde Q2_K hasta Q8_0) y de archivos mmproj para un suplemento multimodal. El modelo declara soporte unicamente para ingles y una ventana de contexto no disponible en la informacion proporcionada.

La relevancia actual de esta ficha radica en que permite ejecutar un modelo de 26.000 millones de parametros especializado en codigo 3D en hardware de consumo mediante cuantizacion GGUF, lo que facilita su despliegue en entornos locales con llama.cpp u Ollama. No obstante, la informacion publicada es limitada: no se incluyen datos de arquitectura, entrenamiento, benchmarks ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.385.152 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 (segun metadatos de la model card) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivos mmproj-Q8_0 y mmproj-f16 para suplemento multimodal) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card disponible. Las etiquetas del repositorio indican que el modelo base es abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial y que se ha entrenado o ajustado con los datasets ccore/ThreeJS-3D-Scenes y ccore/ThreeJS-3D-Scenes-v2, ambos orientados a escenas 3D en Three.js. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras.

La unica informacion tecnica adicional es la presencia de archivos mmproj (multi-modal supplement) en el repositorio, lo que sugiere que el modelo base podria tener capacidades multimodales, aunque no se detalla que modalidades soporta ni como se integran. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo especializado en Three.js, WebGL y HTML, segun las etiquetas del repositorio.
- Generacion de escenas 3D a partir de descripciones, orientada al ecosistema Three.js.
- Capacidad conversacional (etiqueta conversational en el Hub).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Suplemento multimodal mediante archivos mmproj, aunque no se especifica que modalidades cubre.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de escenas Three.js para prototipado web: el modelo puede producir codigo HTML y JavaScript con Three.js a partir de una descripcion textual, lo que acelera la creacion de demos interactivas 3D en el navegador.
- Asistente de codigo en editores para proyectos WebGL: integrado como backend de autocompletado o chat, ayuda a escribir shaders, geometrias y animaciones en Three.js dentro de un flujo de desarrollo frontend.
- Educacion y tutoriales de graficos 3D: el modelo puede generar ejemplos comentados de escenas 3D para materiales didacticos, aprovechando su especializacion en Three.js y HTML.
- Generacion de contenido para visores 3D embebidos: permite crear visores WebGL autocontenidos para mostrar modelos o escenas en paginas web sin escribir el codigo manualmente.
- Prototipado rapido de interfaces 3D: en equipos de diseno o producto, el modelo puede generar maquetas funcionales de escenas 3D para validar ideas antes de invertir en desarrollo.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF (desde Q2_K de 11 GB hasta Q8_0 de 27,9 GB), puede ejecutarse en equipos con GPU de consumo para tareas de generacion de codigo 3D sin depender de la nube.
- Integracion en pipelines de generacion de codigo: mediante llama.cpp u Ollama, el modelo puede formar parte de un pipeline que genere y valide fragmentos de codigo Three.js de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: Q2_K aproximadamente 11 GB, Q3_K_M aproximadamente 13,8 GB, Q4_K_S aproximadamente 16,2 GB, Q6_K aproximadamente 23,6 GB, Q8_0 aproximadamente 27,9 GB. Los archivos mmproj anaden 0,4 GB (Q8_0) o 0,7 GB (f16).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de las cuantizaciones, Q4_K_S (16,2 GB) encaja en GPUs de consumo de 24 GB como la RTX 4090; Q8_0 (27,9 GB) requiere GPUs profesionales como A100 40 GB o H100.
- Cabe en GPU de consumo: si, en configuraciones de 24 GB con cuantizaciones Q4_K_S o inferiores; las cuantizaciones Q6_K y Q8_0 superan la VRAM de las GPU de consumo habituales.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el repositorio tambien declara compatibilidad con endpoints y la libreria transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF | 26,07 B | no disponible | Apache 2.0 | GGUF | Especializado en Three.js/WebGL/HTML, solo ingles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de generacion de codigo, existe riesgo de producir APIs o funciones inexistentes en Three.js, por lo que el codigo generado debe revisarse.
- Limitaciones de contexto o idioma: solo se declara soporte para ingles; la longitud de contexto no esta disponible, lo que impide garantizar el manejo de conversaciones o archivos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del modelo base abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial antes de su uso en produccion.
- Caveats para produccion: el repositorio es una cuantizacion de terceros (mradermacher) y no se han publicado evaluaciones de calidad de las cuantizaciones; las cuantizaciones bajas (Q2_K, Q3_K_M) pueden degradar notablemente la calidad del codigo generado. No se dispone de informacion sobre la arquitectura ni el entrenamiento del modelo base, lo que limita la evaluacion de su robustez.
- Los archivos mmproj sugieren capacidades multimodales, pero no se documenta su funcionamiento ni su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial
- Pagina de descarga y vision general de cuantizaciones: https://hf.tst.eu/model#Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset ccore/ThreeJS-3D-Scenes: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset ccore/ThreeJS-3D-Scenes-v2: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
