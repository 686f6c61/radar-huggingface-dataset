# kabcnd/Kenzan-Clover-35B-A3B-PinGrid-GGUF

## Resumen

Kenzan-Clover-35B-A3B-PinGrid-GGUF es una cuantizacion GGUF del modelo Diffuspace/Clover-35B-A3B-Preview, un modelo de lenguaje de tipo mixture-of-experts (MoE) con 34.660.610.688 parametros totales y aproximadamente 3B parametros activos por token (segun la nomenclatura A3B del nombre). El modelo base emplea una arquitectura de diffusion-LLM, una variante poco comun que genera texto mediante un proceso de difusion en lugar de la decodificacion autorregresiva clasica. Esta publicada por el usuario kabcnd bajo el identificador Kenzan-Clover-35B-A3B-PinGrid-GGUF.

La ficha resulta relevante porque combina tres elementos poco frecuentes en el ecosistema abierto: una arquitectura de difusion para generacion de texto, un diseno MoE de gran tamano con pocos parametros activos, y cuantizaciones agresivas (IQ2_XXS con imatrix) orientadas a ejecucion en Apple Silicon con 16 GB de memoria unificada, como un Mac Mini M6. El repositorio ocupa 11,8 GB y acumula 1794 descargas.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es mitnc-1.0, una licencia personalizada que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con enfoque diffusion-LLM; detalles internos de capas no disponibles |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del nombre; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF, incluyendo IQ2_XXS con imatrix |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | mitnc-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base, Diffuspace/Clover-35B-A3B-Preview, se presenta como un modelo de difusion para lenguaje (diffusion-LLM) con arquitectura mixture-of-experts. En lugar de generar tokens de forma autorregresiva uno a uno, los modelos de difusion para texto generan secuencias mediante un proceso iterativo de denoising sobre representaciones continuas o discretas. La etiqueta clover_moe y el sufijo A3B confirman el diseno MoE con aproximadamente 3B parametros activos sobre un total de 34,66B.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifican innovaciones concretas del mecanismo de atencion o del scheduler de difusion. La cuantizacion GGUF publicada emplea imatrix (importance matrix), una tecnica que calcula la importancia de cada peso sobre un corpus de calibracion para reducir el error de cuantizacion en niveles muy bajos como IQ2_XXS.

## Capacidades

- Generacion de texto conversacional en ingles, ruso y chino.
- Razonamiento y generacion de codigo: capacidad esperable en un modelo de este tamano, aunque no hay evaluaciones publicadas que la confirmen.
- Soporte multilingue limitado a los tres idiomas declarados (en, ru, zh).
- Generacion mediante difusion: el proceso de muestreo es iterativo y no autorregresivo, lo que puede ofrecer ventajas de paralelizacion en la generacion.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: las cuantizaciones IQ2_XXS con imatrix estan pensadas para ejecutarse en equipos con 16 GB de memoria unificada, como un Mac Mini M6, permitiendo generar texto en local sin GPU dedicada.
- Prototipado de investigacion sobre diffusion-LLM: el modelo permite experimentar con generacion de texto por difusion en un entorno de consumo, algo poco habitual en modelos abiertos de este tamano.
- Asistente conversacional multilingue (en/ru/zh): adecuado para aplicaciones que atiendan a usuarios en esos tres idiomas con un unico modelo cuantizado.
- Generacion de texto en entornos con memoria restringida: gracias a los aproximadamente 3B parametros activos del MoE, el coste computacional por token es menor que el de un modelo denso de 35B, lo que facilita el despliegue en hardware modesto.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve para medir la perdida de calidad de IQ2_XXS frente a cuantizaciones mayores del mismo modelo base.
- Integracion en pipelines de generacion de texto via API: el tag endpoints_compatible permite servirlo detras de endpoints compatibles con la API de Hugging Face para pruebas controladas.
- Educacion y demostraciones: util para mostrar en clase o en talleres como funciona un modelo MoE de difusion cuantizado en un portatil o mini-PC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio completo ocupa 11,8 GB; una cuantizacion IQ2_XXS individual deberia caber en torno a 9-11 GB de memoria, compatible con equipos de 16 GB de memoria unificada.
- GPU recomendadas: no hay datos especificos; por tamano, cabria en GPUs consumer con 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en GPUs profesionales (A100, H100) con holgura.
- Apple Silicon: el tag apple-silicon y mac-mini-m6 con 16gb indica que el modelo esta optimizado para ejecutarse en Mac con memoria unificada de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere soporte en infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kenzan-Clover-35B-A3B-PinGrid-GGUF | 34,66B totales / ~3B activos | No disponible | mitnc-1.0 | GGUF | Diffusion-LLM MoE, cuantizado para Apple Silicon 16 GB |
| Diffuspace/Clover-35B-A3B-Preview | 34,66B totales / ~3B activos | No disponible | No disponible | No disponible | Modelo base sin cuantizar del que deriva esta ficha |
| Alternativas MoE de ~30-35B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su distribucion automatica en pipelines.
- Licencia mitnc-1.0: es una licencia personalizada; debe revisarse en detalle antes de cualquier uso comercial, ya que no equivale a MIT estandar.
- Cuantizacion muy agresiva: IQ2_XXS es un nivel de cuantizacion extremadamente bajo que introduce perdida de calidad apreciable en tareas de razonamiento y codigo; no se recomienda para produccion con requisitos de precision.
- Arquitectura de difusion: el muestreo por difusion puede presentar comportamientos distintos a los modelos autorregresivos (longitud de salida variable, menor madurez del ecosistema de herramientas).
- Idiomas limitados: solo ingles, ruso y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion del modelo base ni de la cuantizacion.
- Sesgos: no se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones de contexto largo.
- Modelo en estado Preview: el modelo base lleva el sufijo Preview, lo que sugiere que puede cambiar o ser sustituido por una version estable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Clover-35B-A3B-PinGrid-GGUF
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
