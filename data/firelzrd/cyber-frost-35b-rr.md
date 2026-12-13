# firelzrd/Cyber-Frost-35B-RR

## Resumen

Cyber-Frost-35B-RR es una variante experimental del modelo Cyber-Frost-35B, un fine-tuning de Qwen4-35B-A3B orientado a ciberseguridad y con el comportamiento de rechazo deliberadamente reducido. El autor de esta edicion es firelzrd, y su unica intervencion tecnica consiste en desactivar dos cabezas de atencion de la ultima capa del transformer para mitigar los bucles de repeticion durante la generacion en modo razonamiento.

El modelo parte de una arquitectura Mixture of Experts (MoE) de tipo qwen4_moe, con 56.823.261.843 parametros totales en pesos safetensors y una ventana de contexto que no se especifica en la informacion disponible. El repositorio ocupa 113,7 GB y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial con las condiciones habituales de atribucion.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de edicion de pesos muy barata (ablacion de cabezas de atencion) aplicada a un problema real en modelos con modo thinking, como son los bucles de repeticion; por otro, advierte de que el modelo base tiene reducida su capacidad de rechazo, por lo que no es apto para despliegues de cara al publico sin moderacion adicional. El propio autor marca el modelo como experimental y sin evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe, base Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 (pesos safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe una variante Halogen (AMD Strix Halo) publicada aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards; solo difiere `model-00033-of-00033.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del base Blackfrost-AI/Cyber-Frost-35B (revision `b29059d`), que a su vez deriva de Qwen/Qwen4-35B-A3B, un MoE de Alibaba Cloud con etiqueta qwen4_moe. La edicion RR no reentrena nada: modifica un unico tensor, `model.language_model.layers.39.self_attn.o_proj.weight` (2048 x 4096), poniendo a cero las columnas de entrada 2304-2559 (cabeza 9) y 3072-3327 (cabeza 12). El resultado es que esas dos cabezas de atencion de la ultima capa quedan desactivadas, con el objetivo de reducir los bucles de repeticion en la generacion.

El autor aclara explicitamente que RR no es una arquitectura de capas en bucle ("looped-layer"), sino una ablacion de cabezas. La idea de la ablacion de cabezas proviene de la discusion #130 del repositorio Qwen/Qwen4-35B-A3B. No se documentan en la informacion disponible datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni etapas de RLHF o DPO para esta variante. El repositorio incluye los ficheros Python de tokenizer y processor y el directorio `tokenizer-compat/` tomados de Qwen/Qwen4-35B-A3B, pero no incluye el modelo draft `dflash2/`, los scripts de receta, los ficheros de evidencia, imagenes ni el kit de despliegue del repositorio original.

## Capacidades

- Generacion de texto y razonamiento con modo thinking, heredado del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text segun el pipeline_tag del repositorio, aunque no se detalla la torre de vision en la informacion disponible.
- Especializacion en ciberseguridad por el fine-tuning del modelo base Cyber-Frost-35B.
- Comportamiento de rechazo reducido de forma deliberada (ablacion de una direccion de rechazo en el modelo fuente), lo que implica que puede obedecer peticiones daninas.
- Mitigacion experimental de bucles de repeticion en generacion larga mediante la ablacion de las cabezas 9 y 12 de la ultima capa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita; el autor menciona conversaciones agenticas de codigo como escenario de prueba del modelo fuente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre bucles de repeticion en LLM: el modelo sirve como caso controlado para medir si la ablacion de cabezas de atencion reduce la tasa de bucles en generacion larga, comparando contra el modelo fuente sin editar.
- Analisis de seguridad ofensiva autorizado: en entornos de pentesting con acceso restringido, el modelo puede generar payloads, explicaciones de vulnerabilidades y tecnicas de explotacion que un modelo alineado rechazaria; requiere moderacion y control de acceso propios.
- Formacion y concienciacion en ciberseguridad: generacion de escenarios de ataque simulados y material didactico en laboratorios cerrados, aprovechando el fine-tuning especifico del modelo base.
- Estudio de alineacion y refusal: el modelo permite investigar como se comporta un LLM con la direccion de rechazo ablacionada, util para papers sobre seguridad de modelos.
- Evaluacion de tecnicas de edicion de pesos: al modificar solo un tensor y un shard, es un banco de pruebas barato para comparar metodos de ablacion de cabezas frente a otras tecnicas de mitigacion de repeticion.
- Despliegue local en hardware AMD Strix Halo: mediante la variante Cyber-Frost-35B-RR-Halogen, para experimentacion en estaciones de trabajo con GPU integrada AMD.
- Generacion de codigo en pipelines internos: el modelo base se probo en conversaciones agenticas de codigo; en entornos controlados puede usarse para tareas de generacion y revision de codigo, asumiendo el riesgo de bucles y la falta de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo editado no ha sido evaluado en tasa de bucles, calidad ni fuga de scripts extranjeros. Los unicos datos observacionales son del modelo fuente sin editar (cuantizacion halogen ht4, temperatura 1.0, top_p 0.95, top_k 20, maximo 5000 tokens):

| Escenario | Muestras | Generaciones con bucle | Generaciones que alcanzan el limite de 5000 tokens |
|---|---|---|---|
| 12 conversaciones agenticas de codigo (elegidas porque otro modelo habia entrado en bucle), 3 muestras cada una | 36 | 14 de 36 | 30 de 36 |
| 8 conversaciones de control | 24 | 0 | 3 |

Estos datos corresponden al Cyber-Frost-35B sin editar, no a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823 millones de parametros, en FP16 se necesitarian del orden de 110-115 GB, coherente con el tamano del repo (113,7 GB); en cuantizaciones de 4 bits el requisito baja aproximadamente a 30-35 GB, aunque no se publican cuantizaciones GGUF en este repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo completo en precision alta requiere multiples GPU de clase A100/H100 o equivalentes.
- Cabe en GPU consumer: no en precision completa. En cuantizacion de 4 bits podria caber en GPUs de 48 GB o en configuraciones multi-GPU; no hay confirmacion oficial.
- Opciones de despliegue: no se documentan en la informacion disponible. El repositorio no incluye el kit de despliegue del modelo fuente. Existe una variante especifica para AMD Strix Halo (Halogen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Frost-35B-RR | 56,8 B (MoE) | no disponible | Apache-2.0 | Edicion RR con cabezas 9 y 12 ablacionadas; experimental y sin evaluar |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | Apache-2.0 | Modelo fuente, sin la edicion RR; refusal reducido |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | Modelo base de Alibaba Cloud; MoE con etiqueta qwen4_moe |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y sin evaluar: no se ha medido la tasa de bucles, la calidad ni la fuga de scripts extranjeros tras la edicion; el autor no garantiza que la ablacion funcione en este derivado concreto.
- Seguridad: el modelo fuente tiene reducido deliberadamente su comportamiento de rechazo, por lo que puede obedecer peticiones daninas. Uso exclusivo para trabajo de seguridad autorizado e investigacion, con moderacion y controles de acceso propios.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo con refusal reducido y modo thinking, el riesgo de afirmaciones erroneas en dominios tecnicos es relevante.
- Bucles de repeticion: el problema que motiva la edicion sigue sin cuantificar en este repositorio; en el modelo fuente, 14 de 36 generaciones en conversaciones agenticas de codigo entraron en bucle.
- Idiomas y contexto: no se documentan los idiomas soportados ni la longitud de contexto, lo que impide planificar despliegues multilingues o de contexto largo con garantias.
- Licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo y su falta de alineacion recae en el desplegador.
- Repositorio incompleto respecto al fuente: faltan el modelo draft `dflash2/`, scripts de receta, evidencias y kit de despliegue; hay que obtenerlos del repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firelzrd/Cyber-Frost-35B-RR
- Variante Halogen (AMD Strix Halo): https://huggingface.co/firelzrd/Cyber-Frost-35B-RR-Halogen
- Modelo base del fine-tuning: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusion #130 sobre ablacion de cabezas (origen de la idea): https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
