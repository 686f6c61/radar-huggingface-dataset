# alexpospekhov/Nemotron-Page-Elements-v3-Apple-Silicon-ANE

## Resumen

Nemotron-Page-Elements-v3-Apple-Silicon-ANE es una conversión nativa a Apple Core AI Neural Engine del detector de layout documental nvidia/nemotron-page-elements-v3, un YOLOX de 54,15 millones de parámetros que opera a resolución 1024x1024. La conversión, publicada por el usuario alexpospekhov, ejecuta la inferencia al 100 % en el Neural Engine de 16 núcleos de los chips Apple Silicon, sin uso de la GPU Metal, y está pensada para detección de elementos de página (texto, títulos, tablas, gráficos) en local.

El interés de esta ficha radica en que demuestra un caso real de despliegue on-device de un modelo de visión para procesamiento de documentos: el paquete compilado ocupa 111,3 MB en FP16, alcanza una mediana de 42,53 ms por página en un M3 Max y mantiene paridad exacta (23/23 cajas) frente a PyTorch FP32 en la página de referencia. Es relevante para pipelines de extracción de información documental que deban funcionar sin conexión y sin enviar documentos a la nube.

No es un modelo de lenguaje: es un detector de objetos especializado en layout de documentos, con etiquetas en inglés, licencia NVIDIA Open Model License y formato propietario `.aimodelc` para Core AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX (detector de objetos de una etapa con FPN, salidas p3/p4/p5) |
| Parametros totales | 54,15 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1024x1024 RGB) |
| Tipos de cuantizacion | FP16 (ANE y GPU); INT8 y paletizacion LUT8 fallan en compilacion ANE; Core ML 9 LUT8 probado pero no distribuido |
| Idiomas soportados | en (etiquetas de clases y documentacion en ingles) |
| Licencia | nvidia-open-model-license (otra, con enlace a NVIDIA Open Model License) |
| Formato de pesos | paquetes compilados Core AI `.h15c.aimodelc` con verificacion SHA256SUMS; tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es un YOLOX de NVIDIA con 54,15 M de parametros que produce tres mapas de caracteristicas FPN en formato NCHW (p3, p4 y p5) y una rejilla de 21.504 anclas con 11 valores por ancla. La conversion a Apple Silicon detiene el grafo compilado en esas tres salidas crudas y realiza la decodificacion de las 21.504 anclas en el host en 0,2 ms, porque exportar la cabeza aplanada de 1x21504x11 excede el limite de eje de 16.384 del Neural Engine.

La compilacion se hizo ahead-of-time con coreai-build 3610.5.4 para macOS 27.3, generando variantes para Neural Engine y GPU Metal. La variante ANE FP16 se compila en una unica region ANE fusionada y se verifico la paridad caja por caja en las 23 detecciones de la pagina de referencia, ademas de los 236.544 elementos de salida decodificados frente a un oraculo FP64 independiente. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens (no aplica) ni si hubo tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Deteccion de objetos de layout documental a 1024x1024 RGB: clases de layout como texto, titulo, tabla y grafico.
- Inferencia 100 % en Neural Engine con 0 % de uso de GPU Metal en la variante ANE.
- Decodificacion de anclas en host (21.504 anclas, 11 valores por ancla) en 0,2 ms.
- Paridad numerica con PyTorch FP32: similitud coseno de 0,999921 y acuerdo exacto de 23/23 cajas en la pagina de referencia.
- Ejecucion on-device sin conexion en Apple Silicon (M3 Max verificado, macOS 27.3+).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues; es exclusivamente un detector de vision.

## Casos de uso

- Extraccion de layout en pipelines RAG locales: el modelo detecta titulos, texto, tablas y graficos en cada pagina antes de segmentar y trocear el contenido, ejecutandose en el Neural Engine sin enviar documentos a la nube.
- Procesamiento de articulos cientificos en macOS: sobre la pagina 3 de arXiv 2406.08085, la variante ANE reproduce las 6/6 detecciones de PyTorch FP32 con IoU entre 0,973 y 0,998, adecuado para indexar PDFs de investigacion en un portatil.
- Digitalizacion de documentos confidenciales: al ejecutarse al 100 % en el Neural Engine con 0 % de GPU Metal, permite procesar contratos o informes que no pueden salir del dispositivo.
- Clasificacion previa de tablas y figuras: las detecciones con confianza >= 0,40 permiten enrutar tablas a un extractor de tablas y graficos a un modulo de vision distinto dentro de un pipeline de ingestion.
- Automatizacion de archivo documental en escritorio: con 42,53 ms de mediana por pagina en M3 Max (49,2 ms en vivo), un lote de cientos de paginas se procesa en decenas de segundos sin servidor.
- Integracion en aplicaciones Core AI nativas: el paquete `.aimodelc` se carga con `AIModel.load` y `ComputeUnitKind.neural_engine()`, lo que permite incrustar la deteccion en apps macOS 27.3+ sin dependencias de Python en produccion.

## Benchmarks y rendimiento

Mediciones del autor en Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC), entrada 1024x1024 RGB, 236.544 valores de salida:

| Variante | Tamano (MB) | p10 (ms) | Mediana (ms) | SNR (dB) |
|---|---:|---:|---:|---:|
| Core AI ANE FP16 | 111,3 | 35,24 | 42,53 | 37,98 |
| Core AI GPU FP16 | 108,4 | 68,78 | 94,03 | 63,88 |
| Core ML 9 LUT8 (no distribuida) | 55,0 | 99,31 | 101,45 | 16,50 |

La variante ANE FP16 es 2,21 veces mas rapida que la GPU FP16 de M3 Max y 2,39 veces mas rapida que Core ML 9 con paletizacion de 8 bits en ANE. En la pagina 3 de arXiv 2406.08085, la variante ANE coincide con PyTorch FP32 en 6/6 detecciones con confianza >= 0,40 (clases chart, table, title y text), con IoU de 0,973 a 0,998 y diferencia de score inferior a 0,007. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un detector de objetos.

## Requisitos de hardware

- VRAM/unified memory: el paquete ANE FP16 ocupa 111,3 MB en disco; el modelo base tiene 54,15 M de parametros, por lo que la huella en memoria es inferior a 1 GB.
- GPU recomendadas: no requiere GPU; la variante ANE usa el Neural Engine de 16 nucleos de Apple Silicon. Verificado en M3 Max (48 GB); el autor indica el identificador h15c y macOS 27.3+.
- Cabe en GPU de consumo: si, en cualquier Apple Silicon con Neural Engine de 16 nucleos y macOS 27.3 o superior; no esta pensado para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime Core AI (`coreai.runtime`, `coreai-core 1.0.0`) con `USE_OS_COREAI=1`; el repositorio del autor incluye runners independientes y benchmarks. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: mediana de 42,53 ms por pagina a 1024x1024 en M3 Max con la variante ANE FP16; 49,2 ms en inferencia en vivo de una sola pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Latencia (M3 Max) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Page-Elements-v3-Apple-Silicon-ANE (ANE FP16) | 54,15 M | 1024x1024 RGB | 42,53 ms mediana | NVIDIA Open Model License | Hugging Face, paquete `.aimodelc` |
| Nemotron-Page-Elements-v3-Apple-Silicon-ANE (GPU FP16) | 54,15 M | 1024x1024 RGB | 94,03 ms mediana | NVIDIA Open Model License | Mismo repositorio |
| Core ML 9 LUT8 ANE (no distribuida) | 54,15 M | 1024x1024 RGB | 101,45 ms mediana | NVIDIA Open Model License | No publicada |
| nvidia/nemotron-page-elements-v3 (base PyTorch) | 54,15 M | 1024x1024 RGB | no disponible | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de otros detectores de layout comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 de pesos y la paletizacion LUT8 de 8 bits fallan en la compilacion offline para ANE (`aneCompileStatus=1`) en convoluciones 3x3 con coreai-build 3610.5.4; solo la variante FP16 es viable en Neural Engine.
- La variante Core ML 9 LUT8 reduce el disco a 55,0 MB pero desborda 11 operaciones a GPU y 2 a CPU, eleva la latencia a 101,45 ms y baja el SNR a 16,50 dB (similitud coseno 0,988974); no se distribuye.
- El modelo solo maneja etiquetas en ingles y clases de layout documental; no es un modelo de lenguaje ni admite generacion de texto, tool calling ni razonamiento.
- La licencia NVIDIA Open Model License impone condiciones adicionales para uso comercial; es necesario revisar el acuerdo antes de desplegar en produccion.
- Depende de macOS 27.3 o superior y de coreai-core 1.0.0; no funciona en versiones anteriores ni fuera de Apple Silicon.
- El limite de eje de 16.384 del Neural Engine obliga a decodificar las anclas en el host; cualquier cambio en la cabeza del modelo requerira redisenar ese paso.
- Riesgo de alucinacion no aplica como tal, pero si existe riesgo de falsos positivos o clases mal asignadas en paginas con layouts atipicos; se recomienda umbral de confianza >= 0,40 como en las pruebas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Nemotron-Page-Elements-v3-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/nemotron-page-elements-v3
- Repositorio GitHub del autor: https://github.com/alexpospekhov/nemo-retriever-apple-silicon
- Coleccion en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-nemotron-retriever-on-apple-neural-engine-6b1e413f1c25be2686605b4d
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- DOI: https://doi.org/10.57967/hf/12398
