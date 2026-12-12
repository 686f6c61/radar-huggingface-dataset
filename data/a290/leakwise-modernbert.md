# a290/leakwise-modernbert

## Resumen

leakwise-modernbert es un modelo de clasificacion de texto (text-classification) desarrollado por el usuario a290, afinado a partir de answerdotai/ModernBERT-base. Su tarea es determinar si una linea de codigo fuente contiene una credencial real (contrasena, token de API, clave privada, etc.), actuando como segunda etapa de filtrado dentro de la herramienta leakwise, que selecciona lineas candidatas y las pasa al modelo para su verificacion.

El modelo resuelve un problema concreto de seguridad: los escaneres de secretos basados en reglas (gitleaks, detect-secrets) generan falsos positivos y tienen recall limitado. Este afinado convierte un encoder ModernBERT de 149,6 millones de parametros en un clasificador binario de secretos, entrenado sobre el dataset CredData de Samsung y evaluado sobre 108 repositorios no vistos. Es relevante porque ofrece un punto de partida abierto (licencia Apache-2.0) para integrar deteccion de credenciales en pipelines de CI/CD.

La arquitectura subyacente es ModernBERT, un transformer encoder con atencion de contexto largo y rotatoria, aunque este modelo se usa con un maximo de 128 tokens por muestra. Se distribuye en formato PyTorch (safetensors) y ONNX int8 para CPU, con un repositorio de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base, afinado para clasificacion) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens en entrenamiento (maximo usado); contexto nativo de ModernBERT-base no disponible en la informacion |
| Tipos de cuantizacion | fp32 (PyTorch) e int8 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), quick.npz (pre-filtro lineal) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base, un encoder transformer de la familia ModernBERT que incorpora atencion rotatoria (RoPE) y mecanismos de atencion local/global alternados; la model card no detalla la configuracion interna del afinado. Sobre esa base se aplica una cabeza de clasificacion binaria (etiqueta 1 = secreto) y se entrena durante 1 epoca con batch 16, learning rate 3e-5, secuencias de 128 tokens, precision fp32 y una unica GPU de 8 GB, en aproximadamente 1,5 horas.

Los datos de entrenamiento proceden de CredData (Apache-2.0, con valores ya sustituidos por falsos por parte de CredData), dividido por repositorio en 70/10/20. La entrada no es la linea aislada: se construye con `leakwise.features.make_text` e incluye la extension del fichero y su tipo (src/test/doc), la linea anterior, la linea bajo revision marcada con `>>` y la linea siguiente, de modo que el modelo aprovecha el contexto local del codigo. El umbral de decision se almacena en `leakwise.json`. No se menciona RLHF, DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Clasificacion binaria de lineas de codigo como secreto real o no secreto.
- Uso de contexto local (linea anterior y siguiente, extension y tipo de fichero) para desambiguar.
- Deteccion de credenciales en codigo fuente de proyectos open source.
- Inferencia en GPU (PyTorch) y en CPU (ONNX int8) con distinto equilibrio precision/recall.
- Pre-filtro lineal complementario (`quick.npz`) para descartar lineas rapidamente antes del modelo.
- Integracion con la herramienta leakwise, que gestiona la seleccion de lineas candidatas.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito; es un clasificador, no un modelo generativo.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Escaneo de secretos en CI/CD: integrar el modelo como etapa de verificacion tras un escaner basado en reglas para reducir falsos positivos antes de bloquear un merge.
- Auditoria de repositorios historicos: procesar commits antiguos con la variante ONNX int8 en CPU para detectar credenciales filtradas sin necesidad de GPU.
- Pre-commit hooks: usar el pre-filtro `quick.npz` y el modelo para revisar solo las lineas anadidas en cada commit, manteniendo baja la latencia.
- Revision de codigo asistida: marcar lineas sospechosas en herramientas de revision para que el revisor humano confirme.
- Analisis de dependencias y vendor: escanear codigo de terceros copiado en el repositorio, donde las reglas fijas suelen fallar.
- Formacion y concienciacion: generar informes de credenciales hardcodeadas en proyectos de ejemplo para equipos de desarrollo.
- Investigacion en deteccion de secretos: usar el modelo como baseline afinable sobre otros datasets o dominios.

## Benchmarks y rendimiento

Conjunto de test retenido: 108 repositorios no usados en entrenamiento, 3.060 secretos etiquetados; intervalos del 95% por bootstrap a nivel de repositorio (2.000 remuestreos).

| Escaner | Precision | Recall | F1 (IC 95%) | Tiempo |
|---|---|---|---|---|
| leakwise (PyTorch, GPU T600) | 0,850 | 0,855 | 0,853 (0,79-0,90) | 1868 s |
| leakwise (ONNX int8, CPU) | 0,892 | 0,767 | 0,825 (0,77-0,88) | 3899 s |
| detect-secrets 1.5.0 | 0,457 | 0,402 | 0,428 (0,35-0,52) | 54 s |
| gitleaks 8.30.1 | 0,855 | 0,269 | 0,409 (0,31-0,51) | 9 s |
| CredSweeper 1.20.2 (entrenado con CredData) | 0,993 | 0,985 | 0,989 (0,98-0,99) | 169 s |

F1 por linea (regla de CredData, cada linea de un bloque de clave cuenta): leakwise PyTorch 0,835; leakwise ONNX int8 0,809; detect-secrets 0,351; gitleaks 0,635; CredSweeper 0,974. La fila de CredSweeper no es estrictamente retenida porque su modelo se entreno con CredData incluyendo los repositorios de test.

## Requisitos de hardware

- VRAM estimada: el entrenamiento cupo en una GPU de 8 GB; la inferencia en fp32 de un encoder de 149,6 M de parametros requiere del orden de 1-2 GB de VRAM, aunque la model card no da cifras exactas de inferencia.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (el benchmark usa una T600); para mayor throughput, A100 o H100 en despliegues por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna con 8 GB o mas.
- Despliegue: transformers (PyTorch), ONNX Runtime (modelo int8 en CPU), text-embeddings-inference segun los tags, y la propia herramienta leakwise.
- Latencia y throughput: no disponibles como cifras de inferencia por muestra; el benchmark reporta tiempos totales del escaneo completo (1868 s en GPU, 3899 s en CPU para el conjunto de test).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leakwise-modernbert (PyTorch) | 149,6 M | 128 tokens | 0,853 | apache-2.0 | Hugging Face |
| CredSweeper 1.20.2 | no disponible | no disponible | 0,989 (no retenido) | no disponible | herramienta open source |
| gitleaks 8.30.1 | basado en reglas | no aplica | 0,409 | no disponible | herramienta open source |
| detect-secrets 1.5.0 | basado en reglas | no aplica | 0,428 | no disponible | herramienta open source |

CredSweeper obtiene mejor F1, pero su evaluacion no es estrictamente retenida al haber visto los repositorios de test durante el entrenamiento. Frente a los escaneres de reglas, leakwise-modernbert mejora el F1 de forma clara a costa de mayor tiempo de ejecucion.

## Limitaciones y advertencias

- Solo cubre codigo open source; el rendimiento en codigo propietario o en otros dominios no esta validado.
- Pierde aproximadamente el 15% de los secretos reales (recall ~0,85 en GPU, ~0,77 en int8).
- Aproximadamente el 15% de sus hallazgos son falsos positivos.
- Debe usarse junto al escaneo de secretos del proveedor, no como unica defensa.
- La variante ONNX int8 reduce el recall de forma notable (0,767 frente a 0,855).
- Ventana de 128 tokens: no captura contexto mas alla de la linea anterior y siguiente.
- Idiomas soportados no disponibles; el modelo esta orientado a codigo, no a texto natural multilingue.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en lineas ambiguas.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a290/leakwise-modernbert
- Repositorio de leakwise: https://github.com/Eh290/leakwise
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset CredData: https://huggingface.co/datasets/Samsung/CredData
- Los resultados de busqueda web recibidos corresponden al automovil Alpine A290 y no guardan relacion con este modelo; se descartan.
