# kyi153/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-MLFix-gguf

## Resumen

El repositorio `kyi153/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-MLFix-gguf` es una publicacion de pesos en formato GGUF alojada en Hugging Face por el usuario kyi153. Por la nomenclatura del identificador se deduce que se trata de una cuantizacion de un modelo de la familia Qwen con una variante de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos (sufijo "A3B", indicativo de arquitectura de mezcla de expertos, MoE). El sufijo "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir el comportamiento de negativa del modelo, y "MLFix" apunta a una correccion o parche aplicado sobre el modelo original.

La cuantizacion empleada es Q4_K_XL dentro de la convencion de Unsloth Dynamic (UD), un esquema de cuantizacion mixta que mantiene ciertas capas en mayor precision para preservar calidad. El modelo se distribuye bajo licencia Apache 2.0.

Es relevante para desarrolladores que necesitan ejecutar un modelo MoE de gran tamano en hardware de consumo mediante llama.cpp u Ollama, priorizando el rendimiento por token activo frente al coste de VRAM total. La model card publicada no contiene informacion tecnica adicional: unicamente la linea de licencia, por lo que la mayor parte de los datos de esta ficha se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, inferida del sufijo "A3B"; no confirmada en la model card |
| Parametros totales | 35B (inferido del identificador) |
| Parametros activos | ~3B (inferido del sufijo "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el proceso de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El identificador sugiere una arquitectura MoE con unos 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que encaja con el patron de modelos dispersos de la familia Qwen. La variante "abliterated" implica una modificacion post-entrenamiento orientada a eliminar direcciones de activacion asociadas al rechazo, y "MLFix" sugiere un parche tecnico aplicado por el autor de la cuantizacion, cuyo contenido no se detalla.

La cuantizacion Q4_K_XL de Unsloth Dynamic aplica precision mixta: mantiene en mayor numero de bits las capas consideradas sensibles (por ejemplo, embeddings y algunas proyecciones de atencion) y comprime el resto a 4 bits, buscando un equilibrio entre tamano en disco y degradacion de calidad. No se especifica el tamano exacto del archivo GGUF ni el metodo de calibracion empleado.

## Capacidades

- Generacion de texto y razonamiento general, asumiendo las capacidades del modelo base Qwen subyacente (no verificadas en la informacion disponible).
- Generacion de codigo y matematicas, previsible en la familia Qwen, si bien no hay confirmacion en la model card.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Comportamiento de rechazo reducido por la ablacion aplicada, lo que puede alterar respuestas ante solicitudes que el modelo original rechazaria.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: al ser un MoE con unos 3B de parametros activos, la inferencia por token es mas barata que en un modelo denso de 35B, lo que permite ejecutarlo en llama.cpp con una sola GPU de 24 GB si el tamano del GGUF Q4 lo permite.
- Experimentacion en investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin los mecanismos de rechazo, util para analisis de sesgos y robustez.
- Prototipado de asistentes conversacionales offline: un GGUF Q4 ejecutable en local facilita pruebas de concepto sin dependencia de APIs externas.
- Evaluacion comparativa de cuantizaciones: sirve para medir la degradacion de calidad de Q4_K_XL frente a otros esquemas sobre el mismo modelo base.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen de la infraestructura del usuario, adecuado para entornos con datos sensibles.
- Fines educativos y demos de modelos MoE: permite ilustrar el funcionamiento de la dispersion de expertos y el enrutamiento por token en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; para un MoE de 35B en Q4 se situa tipicamente en el rango de 18-22 GB, aunque el dato exacto depende del tamano del archivo GGUF, que no se especifica.
- GPU recomendadas: no disponible. Por el perfil del modelo, serian adecuadas GPU con 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100).
- Compatibilidad con GPU de consumo: probable en RTX 3090/4090 (24 GB) si el GGUF cabe en VRAM; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| kyi153/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-MLFix-gguf | 35B (inferido) | ~3B (inferido) | no disponible | Apache 2.0 | GGUF |
| Modelo base Qwen4-35B-A3B (referencia) | 35B | ~3B | no disponible | no disponible | safetensors |
| Otras cuantizaciones GGUF del mismo modelo base | 35B | ~3B | no disponible | segun autor | GGUF |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no aporta informacion tecnica: no hay datos de contexto, idiomas, entrenamiento ni evaluacion, lo que impide validar el comportamiento real del modelo.
- La ablacion de rechazo ("abliterated") puede degradar la utilidad del modelo en tareas que requieren filtrado de contenido y aumentar el riesgo de generar respuestas inapropiadas o daninas.
- El parche "MLFix" no esta documentado; se desconoce que modifica exactamente y si introduce regresiones.
- Riesgo de alucinacion no cuantificado; sin benchmarks no puede estimarse.
- La cuantizacion Q4_K_XL introduce perdida de precision frente a los pesos originales; el impacto no se ha medido.
- El repositorio tiene cero descargas y cero likes, sin senales de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo modificado recae en el usuario.
- No se especifica el modelo base exacto ni la version, lo que dificulta la trazabilidad y la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyi153/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-MLFix-gguf
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
