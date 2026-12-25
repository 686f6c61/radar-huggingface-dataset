# Focalcrest/RK1820-Models

## Resumen

RK1820-Models es una coleccion de paquetes precompilados en formato RKNN3 para los aceleradores Rockchip RK1820, orientada a inferencia en el borde. El repositorio, publicado por Focalcrest, agrupa 75 paquetes que cubren vision por computador, audio y modelos de lenguaje, con los grafos, pesos y ficheros auxiliares necesarios para ejecutarlos sobre hardware Rockchip. El catalogo se detalla en `catalog.json` e incluye rutas de descarga, fuentes alternativas (Hugging Face y ModelScope) y digests SHA-256 para verificar la integridad.

No se trata de un unico modelo entrenado por el autor, sino de un empaquetado y adaptacion de modelos de terceros —Qwen2.5, Qwen3, GLM-Edge, FastVLM, YOLO, DINOv2/v3, SigLIP, MobileNet, ResNet, entre otros— convertidos a RKNN3 para ejecutarse en las tarjetas RK1820. Su relevancia actual radica en que facilita el despliegue de LLMs y modelos de vision en hardware de bajo consumo sin requerir conversion manual del grafo.

El repositorio ocupa 78,8 GB y acumula 2492 descargas. La licencia no es unica: cada paquete mantiene los terminos del modelo original, con restricciones específicas para FastVLM, los paquetes Qwen 3B (Qwen Research License), FunctionGemma, DINOv3 y Janus-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: CNNs (MobileNet, ResNet, YOLO), ViT (DINOv2/v3, SigLIP, ViT), LLMs transformer (Qwen2.5, Qwen3, GLM-Edge, FunctionGemma, HY-MT1.5) y modelos multimodales (FastVLM, Janus-Pro) |
| Parametros totales | Variable por paquete; el rango documentado va de modelos de ~0,5B (Qwen2.5-0.5B) a ~4B (Qwen3-4B) en la seccion de lenguaje |
| Parametros activos | No disponible (no se documenta que ningun paquete sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens en Qwen3-4B (version de contexto largo en la raiz del paquete); version rapida de hasta 2.048 tokens en subcarpeta `2k/` |
| Tipos de cuantizacion | FP16, INT8, w8a8-224, w4a16, w6a16 (segun paquete) |
| Idiomas soportados | No disponible |
| Licencia | No unica: licencias de cada modelo upstream; incluye Qwen Research License, Apple Machine Learning Research Model License, DeepSeek model license (Janus-Pro) y restricciones adicionales para FunctionGemma y DINOv3 |
| Formato de pesos | RKNN3 (grafo + pesos + ficheros auxiliares); el repo tambien se etiqueta con `gguf`, pero los paquetes descritos son RKNN3 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: actua como capa de conversion y distribucion. Cada paquete contiene un grafo RKNN3, los pesos correspondientes y ficheros de soporte (tokenizer, embeddings, tensores RoPE, etc.) listados en `catalog.json`. La conversion a RKNN3 implica cuantizacion y compilacion para el acelerador RK1820, de modo que el modelo original se ejecuta en la NPU del chip en lugar de en CPU o GPU.

Las arquitecturas subyacentes cubren tres familias: vision clasica y deteccion (MobileNetV1/V2, ResNet50V2, YOLOv5/v6/v8/11s/26s, DA3-Base para profundidad), embeddings visuales (DINOv2-ViT-S14, DINOv3-ViT-S16/L16, SigLIP-SO400M, SigLIP2-SO400M, ViT-Base-Patch16-224) y modelos de lenguaje y multimodales (Qwen2.5-0.5B, Qwen3-4B, GLM-Edge, FunctionGemma, HY-MT1.5-1.8B, FastVLM, Janus-Pro). Algunos modelos se ofrecen en dos etapas, requiriendo descargar ambas etapas y los ficheros compartidos. Qwen3-4B emplea dos tarjetas RK1820 y dispone de dos configuraciones de contexto (2K y 32K) que comparten pesos, embeddings y tokenizer.

No se documentan en la informacion disponible detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas propias del autor, mas alla del proceso de conversion, cuantizacion y empaquetado para RKNN3.

## Capacidades

- Clasificacion de imagen con MobileNetV1/V2 y ResNet50V2 en FP16 e INT8.
- Deteccion de objetos con YOLOv5, YOLOv6, YOLOv8, YOLO11s y YOLO26s.
- Estimacion de profundidad con DA3-Base.
- Embeddings visuales con DINOv2, DINOv3, SigLIP, SigLIP2 y ViT-Base.
- Generacion de texto y conversacion con Qwen2.5-0.5B, Qwen3-4B y GLM-Edge.
- Traduccion automatica con HY-MT1.5-1.8B (disponible solo via ModelScope).
- Modelos multimodales con FastVLM y Janus-Pro.
- Soporte de function calling mediante FunctionGemma.
- Ejecucion en aceleradores RK1820 con runtime RKNN3 y runners por tarea; Qwen3-4B soporta contexto de hasta 32.768 tokens y el kit Mixtile AI Kit selecciona la version de contexto al cargar el modelo.
- La seccion de audio aparece en el indice del README, pero el listado de paquetes de audio no se muestra en la informacion disponible.

## Casos de uso

- Vigilancia y analitica de video en el borde: desplegar YOLOv8, YOLO11s o YOLO26s en una RK1820 para deteccion de objetos en tiempo real en camaras IP o embebidas, evitando enviar video a la nube.
- Control de calidad industrial: usar MobileNetV2 o ResNet50V2 cuantizados en INT8 para clasificacion de defectos en linea de produccion, con latencia baja al ejecutarse en NPU local.
- Asistente conversacional embebido: ejecutar Qwen2.5-0.5B o GLM-Edge en un dispositivo con RK1820 para atencion al cliente o comandos por voz sin conexion.
- Procesamiento de contexto largo en el borde: Qwen3-4B con hasta 32.768 tokens permite resumir documentos extensos o mantener conversaciones multi-turno largas en dos tarjetas RK1820.
- Traduccion automatica local: HY-MT1.5-1.8B (descargado desde ModelScope) para traduccion en dispositivos sin acceso a servicios en la nube.
- Busqueda visual y recuperacion multimedia: generar embeddings con DINOv3-ViT-L16 o SigLIP-SO400M y comparar similitudes en un motor de busqueda de imagenes local.
- Agentes con llamada a funciones: FunctionGemma permite integrar agentes que invocan herramientas locales en un dispositivo con RK1820, respetando las restricciones de uso adicionales del paquete.
- Automatizacion robótica y navegacion: DA3-Base para estimacion de profundidad y YOLO para deteccion, combinados en un robot movil con RK1820.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README solo indica el numero de tarjetas RK1820 probadas por paquete (1 tarjeta para la mayoria, 2 tarjetas para Qwen3-4B) y advierte que los requisitos reales de memoria dependen de la longitud de contexto, las entradas y el runner.

## Requisitos de hardware

- Acelerador Rockchip RK1820 como destino de inferencia; los paquetes estan compilados en RKNN3 y no se describen como ejecutables en GPU generica.
- Numero de tarjetas RK1820: 1 tarjeta para la mayoria de paquetes de vision, audio y LLM pequenos; 2 tarjetas para Qwen3-4B.
- VRAM y memoria exacta: no disponible; depende de la cuantizacion (FP16, INT8, w8a8, w4a16, w6a16), del contexto y del runner.
- Opciones de despliegue: runtime compatible con RKNN3 y un runner por tarea; el README menciona Mixtile AI Kit como entorno que selecciona automaticamente la version de contexto de Qwen3-4B.
- Descarga: CLI de Hugging Face (`hf download Focalcrest/RK1820-Models --include ...`), con fuente alternativa en ModelScope para la mayoria de paquetes; HY-MT1.5-1.8B solo en ModelScope.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | RK1820-Models (Focalcrest) | Paquetes RKNN oficiales de Rockchip | Repositorios GGUF para CPU/GPU |
|---|---|---|---|
| Contenido | 75 paquetes: vision, audio, lenguaje y multimodales | No disponible en la informacion | No disponible en la informacion |
| Formato | RKNN3 (grafo + pesos + auxiliares) | No disponible | GGUF |
| Acelerador objetivo | Rockchip RK1820 (NPU del fabricante) | Acelerador Rockchip | CPU/GPU generica |
| Contexto maximo documentado | 32.768 tokens (Qwen3-4B) | No disponible | No disponible |
| Licencia | Por paquete, con restricciones especificas | No disponible | Por modelo |
| Tamano del repo | 78,8 GB | No disponible | No disponible |

La comparativa con modelos concretos de la misma categoria (LLM de 0,5B a 4B) no esta desarrollada en la informacion disponible; el repositorio agrupa variantes de Qwen2.5, Qwen3, GLM-Edge, FunctionGemma y HY-MT1.5 cuyas especificaciones individuales no se detallan.

## Limitaciones y advertencias

- Dependencia de hardware: los paquetes estan compilados para RK1820/RKNN3 y requieren un runtime y runner especificos; no son directamente portables a GPU genericas.
- Licencias heterogeneas: cada paquete tiene su propia licencia. FastVLM y los paquetes Qwen 3B usan Qwen Research License (uso no comercial de investigacion); FunctionGemma y DINOv3 tienen restricciones adicionales; Janus-Pro esta sujeto al parrafo 5 y al anexo A de la licencia de DeepSeek. Hay que revisar licencia y avisos de cada paquete antes de uso o redistribucion.
- Riesgo de alucinacion: no disponible en la informacion; aplican las limitaciones habituales de los modelos base (Qwen, GLM-Edge, etc.) en LLMs pequenos.
- Sesgos: no disponibles.
- Idiomas soportados: no disponibles; el catalogo incluye HY-MT1.5-1.8B para traduccion, pero no se detalla la lista de idiomas.
- Contexto: Qwen3-4B ofrece hasta 32.768 tokens en la version larga y 2.048 tokens en la version `2k/`; usar la version correcta es critico para el rendimiento.
- Integridad de descarga: es necesario conservar rutas relativas, verificar cada SHA-256 y elegir una sola fuente (`preferred`) para todos los ficheros de cada paquete. Los modelos de dos etapas requieren descargar ambas etapas y los ficheros compartidos aunque se ejecuten en una sola tarjeta.
- HY-MT1.5-1.8B solo esta disponible a traves de ModelScope, no en Hugging Face, lo que complica pipelines que dependan unicamente de la CLI de Hugging Face.
- Los recuentos de tarjetas del README corresponden a ejecuciones de ejemplo; el consumo real de memoria varia con el contexto, la cuantizacion y el runner.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Focalcrest/RK1820-Models
- Catalogo de paquetes: https://huggingface.co/Focalcrest/RK1820-Models/blob/main/catalog.json
- Vision (clasificacion, deteccion, profundidad y embeddings): https://huggingface.co/Focalcrest/RK1820-Models/tree/main/vision
- Lenguaje (incluye Qwen2.5-0.5B, Qwen3-4B, GLM-Edge, FunctionGemma, HY-MT1.5-1.8B): https://huggingface.co/Focalcrest/RK1820-Models/tree/main/language
- Audio: https://huggingface.co/Focalcrest/RK1820-Models/tree/main/audio
