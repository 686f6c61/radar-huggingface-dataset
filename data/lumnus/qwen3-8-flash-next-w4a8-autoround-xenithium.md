# Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound-Xenithium

## Resumen

Qwen3.8-Flash-Next-W4A8-AutoRound-Xenithium es una conversion de formato del checkpoint cuantizado W4A8 de Qwen3.8-Flash-Next, publicado por el usuario Lumnus. El modelo base es un modelo MoE multimodal (image-text-to-text) de la familia Qwen, y esta variante adapta sus pesos a la disposicion que espera el motor de inferencia Xenithium, de modo que el servidor pueda cargarlo tal cual se descarga.

La conversion no re-cuantiza: los expertos enrutados se mantienen en int4 (grupo 128, simetrico, empaquetado AutoGPTQ) y el tronco denso se des-cuantiza de INT8 por canal a BF16, mientras que las escalas de activacion se delegan a los kernels de Xenithium. El resultado es un checkpoint de 126,1 GB que solo carga en Xenithium y que se ha validado en dos tarjetas Intel Arc Pro B70 con contexto de 262.144 tokens y 16 slots.

Su relevancia es acotada pero concreta: sirve como punto de partida reproducible para desplegar un MoE multimodal cuantizado en hardware Intel Arc con el stack oneAPI, un nicho poco cubierto por vLLM o transformers en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, segun tags del modelo base; detalles de capas no disponibles |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de servicio documentada; el maximo del modelo base no se detalla) |
| Tipos de cuantizacion | W4A8: expertos en int4 simetrico grupo 128 (AutoGPTQ), tronco denso en BF16 tras des-cuantizar INT8 por canal, tabla PLE en INT8 con escalas por fila |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiqueta `other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | safetensors por capas (`experts-LNN`, `trunk-NN`, `lm_head-00`, `vision-00`, `ple-00`, `ple-int8-NN`), formato de checkpoint Xenithium |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE multimodal del equipo Qwen, segun los tags del repositorio (`moe`, `image-text-to-text`, `qwen4_exp`). La variante publicada por Lumnus no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponderian a la model card del modelo base, que no se incluye en la informacion disponible.

La innovacion de esta ficha es de formato y despliegue, no de arquitectura. El checkpoint separa los expertos enrutados (int4, grupo 128, simetrico, empaquetado AutoGPTQ, un fichero por capa) del tronco denso, que se des-cuantiza una sola vez de INT8 por canal a BF16. La tabla PLE de n-gramas se conserva en INT8 troceada en rangos de filas, sin version BF16. No se envian escalas de activacion porque Xenithium cuantiza las activaciones dentro de sus propios kernels. El autor indica que la conversion mueve bytes y no re-cuantiza nada, y que comparo tensor a tensor el resultado con la carpeta servida previamente. La cuantizacion original se hizo con un fork de Intel AutoRound.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline `conversational`).
- Entrada de imagen y texto (`image-text-to-text`); los pesos de vision estan en la carpeta, aunque el autor no los ha probado con esta conversion.
- Modo de razonamiento conmutable: la plantilla de chat incluye el interruptor de "thinking" de la version `v2`, y se han verificado respuestas con thinking activado y desactivado.
- Tool calling: se ha probado el parseo de una llamada a herramienta a partir de la respuesta.
- Salida estructurada (structured output), verificada en las pruebas del autor.
- Peticiones con prefijo repetido y streams concurrentes, soportados por el servidor Xenithium.
- Decodificacion especulativa opcional mediante un drafter DFlash 2 (`--drafter-model`); sin drafter se usan los ajustes propios del modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imagen y texto y mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite adjuntar documentos largos o historiales extensos sin truncar.
- Atencion al cliente automatizada: con 16 slots concurrentes y streams verificados, el servidor Xenithium puede atender varias sesiones simultaneas en dos Arc Pro B70, manteniendo contexto largo por conversacion.
- Agentes con tool calling: la capacidad verificada de parsear llamadas a herramientas permite integrar el modelo en flujos de agente que consultan APIs o ejecutan acciones, con salida estructurada para encadenar pasos.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, encaja en tareas de extraccion de informacion de capturas, formularios o paginas escaneadas, aunque el autor advierte que la rama de vision no se ha probado con esta carpeta.
- Razonamiento con modo thinking para analisis tecnico: el interruptor de razonamiento permite activar cadenas de pensamiento en tareas complejas y desactivarlas en consultas simples para reducir latencia.
- Despliegue en infraestructura Intel Arc: es el caso de uso mas directo, ya que el checkpoint esta pensado para cargarse en Xenithium sobre Arc Pro B70 con oneAPI, cubriendo un escenario de inferencia en GPU Intel que otros motores no soportan.
- Evaluacion de cuantizacion W4A8: investigadores pueden comparar la calidad del checkpoint convertido frente al original AutoRound, ya que los tensores son identicos y la unica diferencia es el formato de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados del modelo original estan en su model card y que espera los mismos numeros porque los tensores son los mismos, pero no los ha re-medido. Tampoco se publican latencias ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo es de 126,1 GB, pero el autor advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: Intel Arc Pro B70, validada con dos tarjetas en tensor parallel (`--tp 2`). El autor menciona que el Xenithium upstream tambien lista B65, B60 y B50, pero no se han probado.
- Configuraciones no probadas: cuatro tarjetas, una sola tarjeta y cualquier GPU distinta de la B70.
- Opciones de despliegue: exclusivamente Xenithium, con el fork de Lumnus (rama `main`, commit `bdff2195`) compilado con oneAPI 2026.2 y compute runtime 26.44. No es compatible con vLLM ni con transformers; para esos motores debe usarse el repositorio original Qwen3.8-Flash-Next-W4A8-AutoRound.
- Parametros de servicio documentados: `--tp 2 --context 262144 --kv int8-v4 --slots 16`, con opcion `--drafter-model` para decodificacion especulativa y `--cjk-mask` para suprimir caracteres Han espurios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W4A8-AutoRound-Xenithium (este) | no disponible | 262.144 tokens en servicio | W4A8 (int4 expertos + BF16 tronco) | Qwen Community License 1.0 | Solo Xenithium (fork Lumnus) |
| Qwen3.8-Flash-Next-W4A8-AutoRound (original de Lumnus) | no disponible | no disponible | W4A8 con escalas de activacion INT8 | Qwen Community License 1.0 | Motores compatibles con el checkpoint original (no detallados) |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16/FP16 sin cuantizar | Qwen Community License 1.0 | transformers, vLLM y otros segun el modelo base |

La comparativa se limita a las tres variantes de la misma familia presentes en la informacion; no se dispone de datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Solo carga en Xenithium, y concretamente en el fork de Lumnus en la rama `main`. No funciona en vLLM, transformers ni en builds upstream de Xenithium.
- La rama de vision (imagenes y video) no se ha probado con esta carpeta, pese a incluir los pesos.
- No se han re-medido benchmarks de calidad sobre el checkpoint convertido; la equivalencia con el original es una expectativa del autor, no una medicion.
- Solo se ha validado en dos Arc Pro B70; no hay datos para una o cuatro tarjetas ni para B65, B60 o B50.
- Pueden aparecer caracteres Han espurios en prompts que no son en chino, como en el modelo base; se mitiga con `--cjk-mask`.
- La licencia Qwen Community License 1.0 impone condiciones adicionales al uso comercial; debe revisarse el fichero `LICENSE` incluido antes de desplegar en produccion.
- El autor declara no estar afiliado a Qwen, Intel ni Niluthon; el soporte y el mantenimiento del fork son responsabilidad de Lumnus.
- El recuento de parametros del repositorio no esta verificado, por lo que no deben hacerse estimaciones de memoria a partir de el.
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue mas alla de lo indicado por el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound-Xenithium
- Checkpoint original AutoRound: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Xenithium (upstream, Apache-2.0): https://github.com/Niluthon/Xenithium
- Fork de Xenithium de Lumnus: https://github.com/Lumnus/Xenithium
- Intel AutoRound: https://github.com/intel/auto-round
