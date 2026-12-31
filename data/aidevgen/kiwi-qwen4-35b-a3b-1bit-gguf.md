# aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF

## Resumen

Kiwi-Qwen4-35B-A3B-1bit-GGUF es una cuantizacion experimental en formato GGUF de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) publicado originalmente por Qwen y redistribuido por aidevgen. El objetivo es reducir el peso en disco y en RAM de aproximadamente 34 GB (de donde saldria la variante Mango del mismo autor) hasta unos 21 GB, mediante la compresion de los expertos a 1 bit (~1.875 millones de parametros de pesos en metadatos del Hub no cuadra con el nombre comercial; el autor indica archivos de unos 21 GB).

El modelo esta pensado para inferencia local en equipos con poca RAM, tanto en CPU como en GPU, a traves de llama.cpp o del motor propietario aidevgen engine v1.2.7 (Windows y Linux). Prioriza el espacio sobre la precision: segun la model card, es algo mas rapido que Mango en CPU pero diverge aproximadamente tres veces mas respecto al modelo original.

Su relevancia actual radica en habilitar un MoE de decenas de miles de millones de parametros en hardware de consumo mediante cuantizacion de precision mixta a 1 bit en los expertos, aunque su estado es explicitamente experimental y la licencia no es estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen4-35B-A3B; cuantizacion de precision mixta con expertos a 1 bit |
| Parametros totales | No disponible en la model card; la nomenclatura indica 35B totales y los metadatos del Hub registran 1.875.743.488 parametros de pesos tras la cuantizacion |
| Parametros activos | A3B por nomenclatura del modelo base (no detallado en la model card) |
| Longitud de contexto | Configurable en el lanzador: 8k, 16k, 32k, 64k, 128k hasta 1M, o auto |
| Tipos de cuantizacion | 1 bit en expertos con precision mixta (identificador interno iq1s_A_mixB); memoria de chat a 4 bits por defecto en todos los perfiles salvo exact, opcion de 16 bits (--chat-bits 16 o -ctk f16 -ctv f16) |
| Idiomas soportados | Ingles (en) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token segun la nomenclatura del modelo base. Kiwi no reentrena el modelo: es un proceso de cuantizacion post-entrenamiento que comprime los expertos a 1 bit y usa precision mixta en el resto de los tensores (identificador de build iq1s_A_mixB). No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion principal es la politica de precision mixta que mantiene los expertos a 1 bit mientras conserva formatos de mayor precision en las capas mas sensibles, permitiendo descomprimir el modelo de ~34 GB a ~21 GB con una perdida de fidelidad acotada (aprox. tres veces la divergencia de Mango respecto al original). El motor aidevgen admite, ademas, memoria de chat a 4 bits por defecto, perfiles de velocidad (exact, exact_fast, balanced, high, fast, faster, turbo, turbo_plus) y ejecucion en CPU, hibrida o GPU.

## Capacidades

- Generacion de texto conversacional en ingles.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp mediante llama-server.
- Inferencia local en CPU, GPU o modo hibrido a traves de aidevgen engine v1.2.7.
- Contexto configurable desde 8k hasta 1M tokens, con modo auto que selecciona el maximo que cabe a plena velocidad.
- Capacidad MoE con parametros activos reducidos (A3B) para buen rendimiento por token.
- Perfiles de calidad/velocidad seleccionables y benchmark integrado (--benchmark).
- Soporte de seleccion de backend de GPU por libreria (cuda, vulkan, rocm, sycl, metal, opencl, openvino), aunque solo CUDA y Vulkan estan probados en dispositivo real.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en equipos con 16-24 GB de RAM: el modelo cabe en ~21 GB en disco y puede ejecutarse en CPU o modo hibrido sin necesidad de GPU dedicada, gracias al formato GGUF y al soporte de memoria no contigua del motor.
- Prototipado de pipelines de generacion de texto en entornos sin GPU: usa llama.cpp o aidevgen con --where cpu para pruebas en portatiles o estaciones sin acelerador, asumiendo menor calidad que el modelo base.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia practica de cuantizacion a 1 bit en MoE, comparando divergencia frente a Mango (~34 GB) y Ternberry (aun menor).
- Chat de contexto largo en machine learning research: la ventana configurable hasta 128k-1M permite probar escenarios de documentacion tecnica extensa en ingles, aunque con mayor consumo de memoria.
- Despliegue en servidores de bajo presupuesto con API compatible: al exponerse mediante llama-server y soportar endpoints, puede integrarse en aplicaciones internas de generacion de texto en ingles.
- Entorno educativo y de demostracion: permite ejecutar un modelo de ~35B MoE en hardware de consumo para demostraciones de inferencia local, asumiendo las limitaciones de precision del formato 1 bit.
- Pruebas comparativas de motor aidevgen: los comandos --benchmark y --dothemath facilitan medir velocidad real y seleccionar perfiles balanced/fast/turbo en funcion del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comparaciones cualitativas y relativas: Kiwi es ligeramente mas rapido que Mango en CPU pero con una divergencia aproximada de tres veces la de Mango respecto al modelo original (modelo que se prefiere cuando la calidad es prioritaria). Las cifras de velocidad recogidas en la card se midieron antes de aidevgen engine v1.2.5.

## Requisitos de hardware

- Disco: alrededor de 21 GB para la descarga de Kiwi (frente a ~34 GB de Mango).
- RAM/VRAM: el modelo no necesita caber completamente en memoria; el tamano de memoria determina la velocidad, no la posibilidad de ejecucion.
- Modos de ejecucion: CPU (--where cpu, funciona en cualquier PC), hibrido ( --where hybrid, GPU con memoria detras) y GPU pura (--where gpu).
- GPU compatibles: NVIDIA via CUDA y otras GPU dedicadas via Vulkan estan probadas en dispositivo real. ROCm, SYCL, Metal, OpenCL y OpenVINO estan disponibles desde v1.2.7 pero no se han probado en dispositivo real; OpenCL y OpenVINO no pueden ejecutar uno de los formatos de peso de Kiwi en la GPU, por lo que caen a CPU.
- Despliegue: aidevgen engine v1.2.7 (Windows/Linux, unica descarga), llama.cpp/llama-server (con -ctk f16 -ctv f16 para memoria de chat a 16 bits) y cualquier runtime GGUF que soporte el formato de cuantizacion 1 bit especifico del build.
- Latencia y throughput: no disponible como cifra; se recomienda ejecutar aidevgen --model kiwi --benchmark para medir la velocidad real por equipo.

## Comparativa con modelos similares

| Modelo | Tamano aprox. | Formato | Calidad relativa | Licencia | Notas |
|---|---|---|---|---|---|
| Kiwi (este modelo) | ~21 GB | GGUF 1 bit en expertos, precision mixta | Divergencia ~3x la de Mango; algo mas rapido en CPU | aidevgen-community-license-1.0 | Experimental; eleccion por memoria |
| Mango-Qwen4-35B-A3B-GGUF | ~34 GB | GGUF | Referencia de calidad del autor | Licencia propia de aidevgen (no detallada) | Recomendado cuando la calidad prima |
| Ternberry-Qwen4-35B-A3B-Ternary-GGUF | Menor que Kiwi | GGUF ternario | No disponible | Licencia propia de aidevgen (no detallada) | La descarga mas pequena de la familia |
| Qwen4-35B-A3B (modelo base) | No disponible | Original | Referencia original | Licencia del modelo base no detallada | Fuente de la cuantizacion |

## Limitaciones y advertencias

- Estado experimental: el autor lo etiqueta explicitamente como EXPERIMENTAL y advierte de perdida sustancial de fidelidad (aprox. 3x respecto a Mango).
- Solo ingles: no hay soporte multilingue documentado.
- Licencia no estandar (aidevgen-community-license-1.0): hay que revisar los terminos para uso comercial antes de produccion.
- Memoria de chat a 4 bits por defecto en todos los perfiles salvo exact, lo que altera el texto generado; desactivar con --chat-bits 16 o -ctk f16 -ctv f16.
- Los backends ROCm, SYCL, Metal, OpenCL y OpenVINO no se han probado en dispositivo real y pueden fallar y caer a CPU.
- Las cifras de rendimiento de la model card se midieron antes de la version v1.2.5 del motor; la memoria de 4 bits puede cambiar las respuestas.
- Contextos largos (128k-1M) incrementan el consumo de memoria y pueden no caber en equipos modestos.
- Los metadatos del Hub indican 1.875.743.488 parametros de pesos, lo que no concuerda con la nomenclatura 35B-A3B; conviene verificar el conteo real de parametros y la calidad efectiva antes de desplegar.
- Riesgo de alucinacion inherente a modelos cuantizados a 1 bit en expertos, sin evaluaciones publicadas de benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Ternberry: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen (release v1.2.7): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Documentacion de perfiles: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#pick-a-profile
- Documentacion de tarjetas graficas: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usa
- Sitio del autor: https://aidevgen.org
