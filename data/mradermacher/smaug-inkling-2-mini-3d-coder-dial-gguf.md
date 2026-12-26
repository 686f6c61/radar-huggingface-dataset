# mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF

## Resumen

Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF es la version cuantizada en formato GGUF del modelo abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial, publicada por mradermacher. El modelo original esta desarrollado por Abacus.AI y esta orientado a la generacion de codigo para escenas 3D en Three.js, WebGL y HTML, con entrenamiento especifico sobre datasets de escenas 3D como ccore/ThreeJS-3D-Scenes y su version v2. Segun los metadatos del Hub, el modelo pesa 26.070.385.152 parametros (aproximadamente 26.000 millones), lo que lo situa en la categoria de modelos de codigo de gran tamano pensados para generacion de codigo de calidad en entornos de escritorio o servidores con GPU.

La relevancia de esta version GGUF radica en que permite ejecutar un modelo de 26.000 millones de parametros en formatos cuantizados que van desde los 11 GB (Q2_K) hasta los 28 GB (Q8_0), facilitando su despliegue local con llama.cpp, Ollama u otros runtimes compatibles con GGUF, sin necesidad de infraestructura de servidor dedicada. Está publicado bajo licencia Apache 2.0, lo que permite uso comercial, y solo soporta ingles como idioma declarado. El repositorio incluye 13 variantes de cuantizacion mas dos ficheros mmproj (multi-modal supplement), lo que indica soporte de entrada multimodal en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según metadatos, modelo de código con soporte multimodal; no se detalla arquitectura interna) |
| Parametros totales | 26.070.385.152 (aprox. 26B) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original; este repo solo contiene GGUF) |

## Arquitectura y entrenamiento

El modelo base es abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial, un modelo de generacion de codigo especializado en Three.js, WebGL y HTML para la creacion de escenas 3D. Segun los metadatos, se ha entrenado (o fine-tuneado) sobre los datasets ccore/ThreeJS-3D-Scenes y ccore/ThreeJS-3D-Scenes-v2, lo que indica un enfoque especifico en la generacion de codigo de 3D en navegador. Los datos de arquitectura interna, numero de tokens de entrenamiento, composicion del dataset y metodos de alineamiento (RLHF/DPO) no estan disponibles en la informacion proporcionada.

Los metadatos del Hub indican 26.070.385.152 parametros en el modelo base, y la existencia de ficheros mmproj en el repositorio GGUF sugiere que el modelo original soporta entrada multimodal (probablemente imagen y texto), aunque no se especifica el modulo visual concreto. La cuantizacion publicada es estatica (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf), generada con las herramientas estándar de mradermacher. Existe adicionalmente una version con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF.

## Capacidades

- Generacion de codigo para escenas 3D en Three.js, WebGL y HTML.
- Generacion de codigo general (code-generation), segun los tags del repositorio.
- Entrada multimodal segun la presencia de ficheros mmproj (multi-modal supplement), aunque no se especifica el tipo de entrada en los metadatos.
- Modelo conversacional (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Idiomas: ingles exclusivamente.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso o thinking mode.

## Casos de uso

- Generacion automatica de escenas 3D interactivas para la web: el modelo puede producir codigo Three.js y WebGL completo (escena, camara, luces, materiales, geometrias) para prototipos de visualizacion 3D en navegador, aprovechando el entrenamiento especifico sobre los datasets ThreeJS-3D-Scenes.
- Integracion en editores de diseno 3D web: generar o modificar escenas a partir de descripciones en lenguaje natural, util para herramientas tipo configurador de productos con preview 3D.
- Prototipado de demos de WebGL en pipelines de CI: generar codigo de escenas de ejemplo para validar renderizado en entornos de CI/CD sin intervencion manual.
- Educacion y formacion en desarrollo 3D: elaborar ejemplos de codigo Three.js comentados a partir de solicitudes del usuario, como apoyo a cursos de programacion grafica.
- Generacion de visualizaciones 3D de datos: convertir especificaciones de datos en escenas interactivas para dashboards o paginas de presentacion.
- Despliegue local con cuantizaciones reducidas: con las variantes Q4_K_S (16,2 GB) o Q4_K_M (17,6 GB) es viable ejecutar el modelo en equipos de escritorio con una GPU consumer de 24 GB como la RTX 4090 (cuantizaciones menores, como Q2_K de 11 GB, permiten soluciones con 12-16 GB de VRAM).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: Q2_K (~11,0 GB), Q3_K_S (~12,7 GB), Q3_K_M (~13,8 GB), Q3_K_L (~14,3 GB), IQ4_XS (~14,9 GB), Q4_K_S (~16,2 GB), Q4_K_M (~17,6 GB), Q5_K_S (~18,7 GB), Q5_K_M (~20,0 GB), Q6_K (~23,6 GB), Q8_0 (~27,9 GB).
- GPU recomendadas: para cuantizaciones Q8_0 y Q6_K, GPU de tipo A100/H100 de 40-80 GB o GPUs con 32 GB de VRAM; para Q4_K_M, una RTX 4090 de 24 GB; para Q2_K o Q3_K_S, GPUs de 12-16 GB como RTX 4070 o RTX 3060 de 12 GB.
- Cabe en consumer GPU: si, en el rango de cuantizaciones Q2_K a Q4_K_M en GPUs con 12-24 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio ofrece la variante mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF con cuantizaciones ponderadas (imatrix), que puede compararse por tamano y calidad frente a los quants estaticos de este repositorio; no hay resultados comparativos publicados.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion: el entrenamiento sobre datasets de escenas Three.js 3D puede sesgar las respuestas hacia ese dominio, con rendimiento incierto en otros tipos de codigo no relacionados con WebGL/Three.js.
- Riesgo de alucinacion: no hay datos de benchmarks ni evaluaciones de fiabilidad; al ser un modelo de generacion de codigo, existe riesgo de producir APIs o funciones inexistentes.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar usos con entradas largas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial con atribucion y avisos de licencia; sin embargo, conviene verificar las condiciones del modelo base abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial antes de desplegar en produccion.
- Cuantizaciones de baja precision: los quants Q2_K y Q3_K pueden degradar notablemente la calidad; el propio repositorio recomienda Q4_K_S y Q4_K_M como equilibrados ("fast, recommended").
- Ficheros mmproj: para funcionalidades multimodales es necesario descargar ademas el fichero mmproj correspondiente (Q8_0 o f16), y se recomienda IQ-quants frente a quants no-IQ de tamano similar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
