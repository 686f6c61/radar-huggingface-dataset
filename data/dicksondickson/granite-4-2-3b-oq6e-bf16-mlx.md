# dicksondickson/granite-4.2-3b-oQ6e-bf16-MLX

## Resumen

Este repositorio contiene una cuantización de 6 bits del modelo IBM Granite 4.2 de 3 mil millones de parámetros, publicada por el usuario dicksondickson bajo el identificador `dicksondickson/granite-4.2-3b-oQ6e-bf16-MLX`. No se trata de un modelo original, sino de un checkpoint derivado del modelo base `ibm-granite/granite-4.2-3b` de IBM, convertido al formato MLX para su ejecución en hardware de Apple Silicon. La cuantización se realizó con la herramienta oMLX 0.7.1.dev1 aplicando la técnica oQe con matriz de importancia (imatrix) activada.

El interés de esta ficha reside en que permite ejecutar un modelo de la familia Granite 4.2 en Macs con chip M3 o posterior, manteniendo los tensores críticos en bf16 mientras el resto del modelo se comprime a 6 bits. El resultado es un repositorio de 6,1 GB con 3.659.737.600 parámetros reales (ligeramente por encima de los 3B nominales), licencia MIT y librería MLX.

Es relevante para desarrolladores que quieran prototipar con un modelo IBM de tamaño medio en local, sin GPU dedicada, aprovechando la aceleración Metal de Apple. La información sobre arquitectura, contexto y entrenamiento del modelo base no está detallada en los datos proporcionados, por lo que se indica como no disponible cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base IBM Granite 4.2; transformer según la familia Granite, sin detalle en la información proporcionada) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (oQe con imatrix), tensores importantes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `ibm-granite/granite-4.2-3b`. Por la denominación de la familia Granite 4.2 y el recuento de parámetros (3.659.737.600), se trata de un modelo denso de aproximadamente 3B parámetros, pero no se confirma en los datos proporcionados si emplea atención estándar, atención lineal u otra variante, ni el número de capas, cabezas o dimensión oculta.

Respecto al proceso de cuantización, el checkpoint se generó con oMLX 0.7.1.dev1 usando cuantización oQe de 6 bits con matriz de importancia (imatrix) habilitada. Los tensores considerados importantes se mantienen en bf16, lo que según la model card está pensado para chips Apple M3 y posteriores. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en el modelo base: no se detallan capacidades específicas en la información proporcionada.
- Razonamiento, código y matemáticas: no confirmado en los datos disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local en Apple Silicon mediante la librería MLX y el runtime oMLX.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con oMLX en un Mac con chip M3 o posterior para probar flujos de generación de texto sin depender de servicios en la nube, aprovechando la cuantización de 6 bits y los tensores bf16.
- Desarrollo de asistentes de escritorio: integrar el modelo en aplicaciones nativas de macOS que requieran inferencia local con baja dependencia de red, usando MLX como backend.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la pérdida de calidad de la cuantización oQe de 6 bits frente al modelo base en tareas de generación.
- Pruebas de pipelines de agentes en local: si el modelo base soporta tool calling (no confirmado), se podría validar el comportamiento de llamadas a funciones en un entorno de escritorio antes de desplegar en servidor.
- Investigación sobre eficiencia en Apple Silicon: analizar el rendimiento y el consumo de memoria de un modelo de 3B en formato MLX con tensores mixtos bf16/6 bits.
- Educación y demos: desplegar demostraciones interactivas en portátiles Apple sin GPU dedicada, con un repositorio de 6,1 GB que cabe en disco local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo MLX para Apple Silicon, utiliza memoria unificada. El repositorio ocupa 6,1 GB, por lo que se recomienda un Mac con al menos 8 GB de memoria unificada, y 16 GB para trabajar con margen junto al sistema y el runtime.
- GPU recomendadas: chips Apple M3 o posteriores (según la model card, por el uso de bf16 en tensores importantes). No se indica compatibilidad con M1 o M2.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx) y la librería MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dicksondickson/granite-4.2-3b-oQ6e-bf16-MLX | 3.659.737.600 | no disponible | MLX safetensors 6 bits | MIT | Hugging Face, 18 descargas |
| ibm-granite/granite-4.2-3b (modelo base) | ~3B | no disponible | safetensors | no disponible en esta ficha | Hugging Face (referenciado) |
| Otras cuantizaciones MLX de Granite 4.2 3B | no disponible | no disponible | MLX | no disponible | no disponible |

La comparativa se limita al modelo base y a la propia cuantización, ya que la información proporcionada no incluye datos de rendimiento ni de otros modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización de 6 bits: puede producir degradación de calidad respecto al modelo base, especialmente en tareas de razonamiento o generación de código sensible a la precisión.
- Los tensores importantes se mantienen en bf16 y la model card indica que está pensado para Apple M3 y posteriores; en chips anteriores el comportamiento no está garantizado.
- Requiere el runtime oMLX y la librería MLX; no es directamente compatible con vLLM, llama.cpp u otros motores habituales.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en los datos proporcionados.
- La licencia del repositorio es MIT, pero no se confirma en la información disponible si el modelo base impone restricciones adicionales para uso comercial; conviene verificar la licencia de `ibm-granite/granite-4.2-3b`.
- El repositorio tiene solo 18 descargas y 1 like, por lo que la validación comunitaria es muy limitada.
- La model card advierte de que se re-cuantizó el 18 de octubre de 2026 con oMLX 0.7.1.dev1; las copias anteriores pueden diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dicksondickson/granite-4.2-3b-oQ6e-bf16-MLX
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Runtime oMLX: https://github.com/jundot/omlx
