# hiyori-akane/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una cuantizacion de 2 bits en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario hiyori-akane. Se trata de una variante "abliterated" (tambien llamada uncensored), es decir, un ajuste que elimina o atenua las capas de rechazo del modelo base para reducir las negativas a responder determinadas peticiones. El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B.

La publicacion se distribuye exclusivamente en GGUF con cuantizacion de 2 bits generada mediante imatrix, lo que reduce el peso a unos 45,3 GB en el repositorio. El dato de parametros totales reportado en safetensors (56.376.690.560) no coincide con la nomenclatura del nombre, lo que conviene tener en cuenta al planificar el despliegue. La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Es relevante ahora porque combina un modelo MoE de gran tamano con una cuantizacion extrema de 2 bits, pensada para ejecucion en llama.cpp, y porque las variantes abliterated interesan a quienes investigan el comportamiento de rechazo, la alineacion y los sesgos en modelos abiertos. No obstante, la ausencia de descargas y likes y la falta de documentacion tecnica detallada obligan a tratar sus datos con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato reportado en safetensors); el nombre indica 35B nominales |
| Parametros activos | aproximadamente 3B por token (sufijo A3B del nombre; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits con imatrix (GGUF) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos, segun la convencion de nombres de la familia Qwen. El sufijo A3B indica que se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano total. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La variante publicada es un proceso de abliteration sobre el modelo base, seguido de cuantizacion a 2 bits con imatrix. La abliteration consiste en identificar y proyectar fuera las direcciones de activacion asociadas al rechazo, de modo que el modelo deja de negarse a ciertas peticiones. La cuantizacion imatrix usa una matriz de importancia calculada a partir de datos de calibracion para minimizar la perdida de calidad en precisiones muy bajas. No se documentan en la informacion proporcionada los datos de calibracion, el procedimiento exacto de abliteration ni las metricas de degradacion respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en japones e ingles, segun los idiomas declarados.
- Razonamiento y respuesta multi-turno, heredados del modelo base Qwen4.
- Capacidad de seguir instrucciones y mantener formato conversacional en llama.cpp.
- Variante abliterated: menor tendencia a rechazar peticiones que el modelo base, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: comparar las respuestas del modelo abliterated con las del Qwen4-35B-A3B original para estudiar como se manifiestan las capas de rechazo y que coste tiene eliminarlas.
- Experimentacion en local con hardware limitado: la cuantizacion de 2 bits permite cargar un modelo MoE de gran tamano en equipos con menos VRAM que la version completa, usando llama.cpp.
- Generacion de texto creativo sin restricciones tematicas: util para escritura de ficcion que aborde temas sensibles, donde el modelo base podria negarse.
- Prototipado de chatbots en japones e ingles: el modelo puede gestionar conversaciones en ambos idiomas para pruebas de concepto antes de pasar a un modelo mayor.
- Evaluacion de cuantizacion extrema: medir la degradacion de calidad de una cuantizacion de 2 bits con imatrix frente a precisiones mayores en tareas de generacion y razonamiento.
- Analisis de sesgos y contenido: estudiar que tipo de respuestas produce un modelo sin capas de rechazo, con fines de auditoria y documentacion de riesgos.
- Despliegue en entornos de investigacion controlados: servir el modelo mediante llama.cpp en un entorno aislado para experimentos que no requieran garantias de seguridad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,3 GB en cuantizacion de 2 bits; se necesita al menos esa cantidad de memoria, mas overhead de contexto y cache KV. Con contexto largo, la VRAM requerida puede superar los 48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para contexto amplio. Una RTX 4090 de 24 GB no es suficiente para cargar el modelo completo en VRAM.
- Cabe en consumer GPU: no en una sola GPU de consumo. Es posible con descarga parcial a RAM (offloading) en llama.cpp, a costa de latencia mucho mayor.
- Opciones de despliegue: llama.cpp es el soporte nativo del formato GGUF; Ollama puede usarlo si se importa el modelo. vLLM y TGI no soportan GGUF de forma directa en todos los casos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 35B nominales / ~3B activos | no disponible | 2 bits imatrix (GGUF) | Apache 2.0 | Gated en Hugging Face |
| Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | no disponible | safetensors y otras | Apache 2.0 | Publico en Hugging Face |
| Otras variantes abliterated de la familia Qwen | variable | variable | variable | variable | variable |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; los datos del modelo base se limitan a lo indicado en el nombre y la licencia.

## Limitaciones y advertencias

- La abliteration elimina o reduce las capas de rechazo, por lo que el modelo puede generar contenido ofensivo, ilegal o peligroso sin filtros. No es adecuado para produccion sin moderacion externa.
- La cuantizacion de 2 bits degrada la calidad respecto al modelo original; es probable una perdida notable en razonamiento, coherencia y fidelidad, aunque no se documenta su magnitud.
- Riesgo elevado de alucinacion, agravado por la precision tan baja de los pesos.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta garantizado.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La discrepancia entre los parametros reportados (56.376.690.560) y el nombre (35B) debe verificarse antes de planificar recursos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la variante abliterated puede incumplir politicas de uso de plataformas o proveedores.
- No hay datos de benchmarks, calibracion ni procedimiento de abliteration, lo que impide evaluar su calidad de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/hiyori-akane/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (repositorio de referencia para GGUF): https://github.com/ggerganov/llama.cpp
