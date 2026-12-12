# 3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF es una cuantizacion en formato GGUF (Q4_K_M, 4 bits) del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) publicado originalmente por Alibaba Qwen. Esta version concreta la ha producido el usuario 3MPER0RR a partir del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del modelo oficial y le aplica una tecnica de "abliteration" para eliminar los mecanismos de rechazo aprendidos durante el alineamiento. El resultado es un modelo de generacion de texto sin filtros de seguridad integrados, empaquetado para su uso con llama.cpp.

El modelo emplea una arquitectura Qwen4 MoE con 256 expertos, de los cuales se activan 8 por token, distribuidos en 40 capas de transformer. Aunque la nomenclatura comercial lo etiqueta como "35B-A3B" (aproximadamente 35 mil millones de parametros totales y 3 mil millones activos), el recuento real de parametros en safetensors asciende a 56.376.690.560, una discrepancia que conviene tener en cuenta al planificar el despliegue. La longitud de contexto declarada en los metadatos es de 1.048.576 tokens.

Su relevancia actual es doble: por un lado, ofrece una ventana de contexto extremadamente larga en un formato cuantizado a 4 bits que reduce los requisitos de memoria; por otro, al estar "abliterado" y sin censura, esta pensado para investigacion sobre alineamiento, red teaming y generacion de contenido sin restricciones, con las implicaciones eticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (clase `Qwen4MoeForConditionalGeneration`, tipo `qwen4_moe`) |
| Parametros totales | 56.376.690.560 (segun safetensors); etiqueta comercial 35B-A3B |
| Parametros activos | 8 expertos de 256 por token (aproximadamente 3B activos segun nomenclatura) |
| Longitud de contexto | 1.048.576 tokens (metadatos) |
| Tipos de cuantizacion | Q4_K_M (4 bits, principal); pesos primarios en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor); BF16 como formato primario de origen |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo mixture-of-experts con 40 capas y 256 expertos, activando 8 expertos por token. Esta configuracion dispersa permite que, aunque el modelo tenga decenas de miles de millones de parametros, el coste computacional por token sea mucho menor que el de un modelo denso del mismo tamano. La clase de arquitectura es `Qwen4MoeForConditionalGeneration` y el modelo no incluye cabeza MTP (multi-token prediction), segun indica la model card.

La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Lo que si se documenta es el proceso de "abliteration" heredado del checkpoint OpenUncensored, una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento. La conversion a GGUF Q4_K_M la ha realizado 3MPER0RR para su uso con llama.cpp.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF compatible con llama.cpp.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo Qwen4 base, no verificadas en esta ficha).
- Ventana de contexto muy extendida: hasta 1.048.576 tokens segun metadatos.
- Modelo sin censura ("abliterated"/"uncensored"): no incorpora los mecanismos de rechazo del modelo original.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; la clase `ConditionalGeneration` podria sugerir soporte de modalidades, pero no se confirma.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como responde un LLM sin mecanismos de rechazo, comparando su comportamiento con el modelo original alineado en tareas de red teaming controlado.
- Procesamiento de documentos largos: con un contexto declarado de 1.048.576 tokens, puede ingerir libros completos, bases de codigo o expedientes extensos en una sola pasada para tareas de resumen o extraccion de informacion.
- Generacion creativa sin restricciones: util para escritura de ficcion, guiones o contenido donde los filtros del modelo base resultan limitativos, siempre dentro del marco legal aplicable.
- Analisis de codigo en repositorios grandes: la ventana de contexto permite cargar modulos completos y razonar sobre dependencias sin trocear el codigo.
- Despliegue local con llama.cpp: al estar cuantizado a Q4_K_M, puede ejecutarse en hardware de gama alta de consumo, lo que facilita prototipado e investigacion sin infraestructura en la nube.
- Experimentacion con arquitecturas MoE: sirve como banco de pruebas para estudiar el comportamiento de modelos dispersos de 256 expertos en entornos de inferencia locales.
- Generacion de datasets sinteticos: un modelo sin censura puede producir corpus de entrenamiento diversos para tareas de investigacion, con la debida supervision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 147,2 GB (incluye BF16 y Q4_K_M). La variante Q4_K_M de un modelo de aproximadamente 56B parametros requiere del orden de 32-40 GB de VRAM o memoria unificada, aunque esta cifra es una estimacion y no un dato confirmado en la model card.
- GPU recomendadas: A100 80 GB, H100 80 GB o varias GPU de 24 GB en paralelo para la variante BF16; para Q4_K_M podria bastar una RTX 4090 (24 GB) o una RTX 6000 Ada, dependiendo de la memoria real necesaria.
- Cabe en GPU de consumo: probablemente si en Q4_K_M con 24 GB o mas de VRAM, aunque no confirmado; en BF16 no cabe en GPU de consumo.
- Opciones de despliegue: llama.cpp (framework indicado en la model card); otras opciones como vLLM, Ollama o TGI no se mencionan explicitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3MPER0RR-Abliterated (este) | 56,4B totales / ~3B activos | 1.048.576 | Apache 2.0 | GGUF Q4_K_M / BF16 | Sin censura, llama.cpp |
| Qwen/Qwen4-35B-A3B (original) | ~35B (etiqueta) | no disponible | Apache 2.0 | safetensors | Modelo alineado de referencia |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B (etiqueta) | no disponible | Apache 2.0 | safetensors | Checkpoint intermedio abliterado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina los mecanismos de rechazo, por lo que puede generar contenido danino, ofensivo o ilegal. Su uso en produccion exige filtros externos y supervision humana.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; como todo LLM, puede inventar datos, especialmente en contextos muy largos.
- Discrepancia de parametros: la etiqueta comercial (35B-A3B) no coincide con el recuento real de safetensors (56,4B), lo que puede llevar a infraestimar los requisitos de memoria.
- Idiomas: no se especifican los idiomas soportados ni la calidad en castellano.
- Contexto: los 1.048.576 tokens son un dato de metadatos; el rendimiento real en contextos extremos no esta verificado y puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el usuario.
- Sin cabeza MTP: no se beneficia de decodificacion especulativa basada en multi-token prediction.
- Solo documentado para llama.cpp: la compatibilidad con otros frameworks no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-Q4_K_M-GGUF
- Modelo base directo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aviso legal del autor: https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF/blob/main/Disclaimer.md
