# kabcnd/Kenzan-Inkling2-26B-HexaCore-GGUF

## Resumen

Kenzan-Inkling2-26B-HexaCore-GGUF es una cuantizacion en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario kabcnd. Se trata de un modelo de generacion de texto con arquitectura MoE (mixture of experts) y tecnicas de cuantizacion ternaria/BitNet, disenado para ejecutarse en llama.cpp con aceleracion Metal en Apple Silicon. El repositorio ocupa 10,4 GB y declara 26.066.005.504 parametros de pesos completos en los metadatos del Hub.

La relevancia de esta ficha radica en que combina dos tendencias tecnicas: la cuantizacion extrema (formatos q2_0 y q4_0 con transformada FWHT) y la arquitectura MoE con pesos ternarios, lo que permite reducir drasticamente el peso en disco y la memoria necesaria para inferencia. El modelo esta orientado exclusivamente a ingles y su acceso es restringido (gated), requiriendo aceptar condiciones en Hugging Face.

El repositorio acumula 720 descargas y 0 likes en el momento de la consulta, con licencia mitnc-1.0 y etiquetas que indican compatibilidad con endpoints y uso en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con cuantizacion ternaria/BitNet (transformada FWHT) |
| Parametros totales | 26.066.005.504 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q2_0, q4_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | mitnc-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 10,4 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (mixture of experts) combinada con tecnicas de cuantizacion ternaria/BitNet, segun las etiquetas del repositorio. La transformada FWHT (Fast Walsh-Hadamard Transform) se menciona como tecnica asociada a la cuantizacion, lo que sugiere un esquema de compresion de pesos que reduce el rango de valores representables. Los formatos q2_0 y q4_0 indican cuantizaciones de 2 y 4 bits respectivamente, compatibles con llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. La arquitectura MoE implica que solo una fraccion de los parametros se activa por token, pero el numero de parametros activos no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles, con arquitectura MoE y cuantizacion ternaria.
- Compatibilidad con llama.cpp y aceleracion Metal en Apple Silicon.
- Soporte de cuantizacion q2_0 y q4_0 para despliegue con bajo consumo de memoria.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades de razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitado a ingles segun la etiqueta de idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta optimizado para llama.cpp con Metal, lo que permite ejecutar un MoE de 26B en equipos Mac con memoria unificada, usando cuantizacion q4_0 o q2_0 para reducir el peso en disco a 10,4 GB.
- Prototipado de aplicaciones de texto en ingles: al ser un GGUF ligero, se puede integrar en pipelines de generacion de texto con llama.cpp sin necesidad de GPU dedicada.
- Evaluacion de tecnicas de cuantizacion ternaria: el repositorio sirve como referencia para investigar el impacto de BitNet y FWHT en la calidad de salida de un MoE.
- Despliegue en entornos con memoria limitada: la cuantizacion q2_0 permite cargar el modelo en dispositivos con poca RAM, a costa de una posible perdida de calidad.
- Integracion en endpoints compatibles: la etiqueta endpoints_compatible sugiere que puede servirse a traves de infraestructuras de inferencia estandar.
- Experimentacion con modelos base restringidos: al derivar de thinkingmachines/Inkling-2-Mini, permite probar el modelo base en formato GGUF una vez aceptadas las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 10,4 GB, por lo que la inferencia en q4_0 o q2_0 requerira aproximadamente esa cantidad de memoria, mas overhead.
- GPU recomendadas: Apple Silicon con Metal (segun las etiquetas apple-silicon y metal). No se especifican GPUs NVIDIA.
- Cabe en consumer GPU: no disponible; el enfoque declarado es Apple Silicon, no se confirma compatibilidad con GPUs consumer NVIDIA.
- Opciones de despliegue: llama.cpp (etiqueta explicita), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Inkling2-26B-HexaCore-GGUF | 26.066.005.504 | no disponible | mitnc-1.0 | GGUF | gated |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE cuantizadas en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos similares. El unico comparable directo es el modelo base thinkingmachines/Inkling-2-Mini, del que no se detallan especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La cuantizacion q2_0 y ternaria puede degradar la calidad de salida frente al modelo base en precision completa.
- No se dispone de datos de benchmarks, por lo que no se puede evaluar el rendimiento real frente a alternativas.
- La licencia mitnc-1.0 esta etiquetada como "other" en el Hub; es necesario revisar los terminos exactos antes de uso comercial.
- No se especifica la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El modelo es una cuantizacion de terceros (kabcnd), no una publicacion oficial de thinkingmachines; la calidad de la cuantizacion no esta verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Inkling2-26B-HexaCore-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- llama.cpp (proyecto de inferencia GGUF): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
