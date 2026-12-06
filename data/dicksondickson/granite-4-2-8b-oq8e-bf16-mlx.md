# dicksondickson/granite-4.2-8b-oQ8e-bf16-MLX

## Resumen

dicksondickson/granite-4.2-8b-oQ8e-bf16-MLX es una cuantización de 8 bits del modelo base ibm-granite/granite-4.2-8b, publicada por el usuario dicksondickson. El checkpoint se ha generado con la herramienta oMLX 0.7.1.dev1, que implementa el esquema de cuantización oQe con matriz de importancia (imatrix) y deja determinados tensores críticos en bf16. El resultado es un artefacto optimizado para ejecución local en Apple Silicon, concretamente en chips M3 y posteriores, que soportan bf16 de forma nativa.

El modelo base pertenece a la familia IBM Granite 4.2, una línea de modelos densos de 8.000 millones de parámetros orientada a tareas empresariales: generación de texto, razonamiento, código y uso de herramientas. Esta versión cuantizada reduce el peso del repositorio a 18,7 GB y mantiene la licencia MIT del original, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en equipos Apple sin GPU dedicada, empleando el framework MLX. Es una opción práctica para desarrolladores que trabajan en macOS y necesitan inferencia local con un equilibrio razonable entre calidad y consumo de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 4.2) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (oQe con imatrix), tensores críticos en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM Granite 4.2 con 8.791.592.960 parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la model card del modelo original ibm-granite/granite-4.2-8b, que no se incluye en la información proporcionada.

La innovación técnica de este checkpoint es el proceso de cuantización: se ha aplicado oQe (esquema propio de oMLX) con matriz de importancia activada, lo que permite preservar la precisión en las capas o tensores más sensibles mientras se comprime el resto a 8 bits. Los tensores marcados como importantes se mantienen en bf16, un formato que requiere hardware Apple M3 o superior. El resultado es un artefacto MLX listo para cargarse con la librería oMLX, sin necesidad de conversión adicional.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Granite 4.2 8B.
- Generación de código y tareas de programación, según las capacidades declaradas por IBM para la familia Granite.
- Soporte de tool calling y function calling, previsiblemente heredado del modelo base (no verificado en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la información proporcionada.
- Visión o audio: no disponibles; el modelo base es de texto.
- Ejecución local en Apple Silicon mediante MLX y oMLX.

## Casos de uso

- Asistente de código en local para desarrolladores macOS: el modelo puede cargarse con oMLX en un Mac con chip M3 o superior y emplearse para autocompletar, explicar o refactorizar código sin enviar datos a la nube, aprovechando la licencia MIT para uso comercial.
- Prototipado de agentes con tool calling: al heredar las capacidades del modelo base Granite 4.2, puede integrarse en flujos de llamada a funciones para tareas de automatización, aunque conviene validar el comportamiento tras la cuantización.
- Procesamiento de documentos y resúmenes en escritorio: con 8B de parámetros y pesos en 8 bits, cabe en la memoria unificada de un MacBook Pro, permitiendo resumir y extraer información de textos largos de forma local.
- Chatbot interno para equipos pequeños: la licencia MIT y el despliegue local facilitan montar un asistente conversacional sin costes de API ni dependencia de proveedores externos.
- Generación de texto técnico y documentación: adecuado para redactar borradores, descripciones de API o notas de versión en pipelines de desarrollo, con la ventaja de que el modelo corre íntegramente en el equipo del desarrollador.
- Evaluación y experimentación con cuantización: este checkpoint sirve como referencia para comparar la calidad de oQe 8-bit frente al modelo base en bf16, útil para investigadores que estudien el impacto de la cuantización en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,7 GB, por lo que se recomienda al menos 24 GB de memoria unificada para cargar el modelo con margen para el contexto y el runtime.
- GPU recomendadas: Apple Silicon M3 o posterior (requisito explícito por el uso de bf16 en tensores críticos). No está pensado para GPU NVIDIA ni AMD.
- Cabe en consumer hardware: sí, en equipos Apple con memoria unificada suficiente (MacBook Pro, Mac Studio, Mac mini con M3/M4 y 24 GB o más).
- Opciones de despliegue: oMLX (herramienta con la que se generó el checkpoint) y el ecosistema MLX de Apple. No se indica compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dicksondickson/granite-4.2-8b-oQ8e-bf16-MLX | 8,79B | no disponible | MIT | safetensors MLX 8-bit | Cuantización oQe para Apple Silicon |
| ibm-granite/granite-4.2-8b | 8,79B | no disponible | MIT (modelo base) | safetensors bf16 | Modelo original sin cuantizar |
| Otras cuantizaciones MLX de Granite 8B | 8,79B | no disponible | MIT | MLX 4/6/8-bit | Alternativas del ecosistema MLX, no detalladas en la información disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 8 bits puede degradar ligeramente la calidad respecto al modelo base en tareas sensibles; conviene validar en el caso de uso concreto.
- Requiere Apple Silicon M3 o posterior por el uso de bf16 en tensores críticos; no funcionará en M1, M2 ni en GPUs NVIDIA.
- No se dispone de información sobre idiomas soportados ni sobre la longitud de contexto efectiva tras la cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B; no se han publicado evaluaciones específicas de esta variante.
- Sesgos conocidos: no documentados en la información proporcionada; se heredarían los del modelo base.
- La licencia MIT permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del artefacto.
- El repositorio tiene pocas descargas (84) y un solo like, por lo que la validación comunitaria es escasa.
- La model card indica que se re-cuantizó el 18 de octubre de 2026; versiones anteriores pueden tener calidad inferior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dicksondickson/granite-4.2-8b-oQ8e-bf16-MLX
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Herramienta oMLX: https://github.com/jundot/omlx
