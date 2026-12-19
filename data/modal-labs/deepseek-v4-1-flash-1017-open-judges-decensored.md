# modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored

## Resumen

DeepSeek V4.1 Flash 1017 open-judges decensored es un checkpoint derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicado por modal-labs. Se construye fusionando (merge) el adaptador LoRA `modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora` sobre el modelo base mediante una tecnica propia de desquantizacion selectiva a BF16, disenada para no destruir la contribucion del adaptador al re-cuantizar pesos FP8. El resultado es un modelo de generacion de texto en ingles y chino con licencia MIT, orientado a reducir rechazos, evasivas y errores factuales en preguntas politicamente sensibles en chino e ingles.

La relevancia tecnica del checkpoint no esta tanto en el modelo base como en el metodo de merge: el modelo base almacena 15.360 expertos enrutados en MXFP4 y 280 lineales de atencion y expertos compartidos en FP8 E4M3 con escalas 32x32 F8_E8M0. Como el delta del LoRA representa solo entre el 0,18 % y el 0,44 % de la norma de cada peso, re-cuantizar a FP8 con redondeo al mas cercano borra el 85,6 % del adaptador, y con redondeo estocastico anade un 414 % de ruido de rango completo. La solucion es mantener esos 280 tensores fusionados en BF16 y copiar byte a byte el resto de pesos MXFP4 y FP8 sin tocar.

El repositorio ocupa 515,4 GB y el checkpoint final anade 4,78 GiB (+1,0 % sobre 475,24 GiB) respecto al modelo base. El modelo esta pensado para servirse con SGLang o vLLM en configuraciones multi-GPU con paralelismo tensorial y de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia `deepseek_v41`; atencion con proyecciones `wq_a`, `wkv`, `wq_b`, `wo_b` y expertos compartidos `ffn.shared_experts.{w1,w2,w3}` |
| Parametros totales | no disponible (el recuento de parametros del Hub no esta verificado y no se infiere tamano de pesos a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (15.360 expertos enrutados), FP8 E4M3 con escalas F8_E8M0 32x32 (pesos no fusionados), BF16 (280 tensores fusionados del adaptador) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`; compatible con endpoints OpenAI via SGLang y vLLM) |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017` (commit `1bae0e1088993b9b82de08f59de5be5a34e42170`) es un transformer de tipo MoE con 40 capas (0 a 39) y al menos 15.360 expertos enrutados almacenados en MXFP4. Los modulos objetivo del adaptador son las proyecciones de atencion (`attn.wq_a`, `attn.wkv`, `attn.wq_b`, `attn.wo_b`) y los expertos compartidos (`ffn.shared_experts.w1`, `w2`, `w3`), 280 tensores en total, almacenados en el base como FP8 E4M3 con escalas F8_E8M0 de bloque 32x32.

El adaptador LoRA `open-judges-decensored` se entreno con DPO (etiqueta `dpo` en el modelo) para reducir rechazos, evasivas y errores factuales en preguntas politicamente sensibles en chino e ingles, manteniendo sin cambios la capacidad general y la seguridad. Segun la model card, todas las llamadas a modelos auxiliares durante la generacion de datos de entrenamiento, etiquetado, verificacion web y seleccion de etapas usaron modelos de pesos abiertos (GLM-5.3 y Kimi K3).

La innovacion tecnica principal es el merge `bf16-selective` con redondeo estocastico (semilla 0), implementado en `merge_deepseek_v41_lora.py` del repositorio `modal-projects/censorship-research`. Los 280 tensores fusionados se guardan en BF16 sin sus tensores `.scale`, y se declaran en `quantization_config.ignored_layers` y `modules_to_not_convert` (incluyendo nombres con prefijo `model.`, `down_proj`, y los nombres fusionados `attn.fused_wqa_wkv` y `ffn.shared_experts.gate_up_proj`). Metricas medidas sobre los 280 tensores: `delta_carried` = 1,0000, `rounding_error_relative` = 0,6449, `weight_error_relative` = 0,00208 y `subspace_cosine` = 1,00000. A modo de comparacion, el merge a FP8 E4M3 con redondeo al mas cercano solo transporta el 14,4 % del delta, y con redondeo estocastico el error de peso es del 414,4 % del delta.

## Capacidades

- Generacion de texto en ingles y chino, con modo de razonamiento (thinking) activable mediante el parametro `reasoning_effort` (en SGLang el thinking esta desactivado por defecto).
- Razonamiento multi-paso y respuestas extensas: los ejemplos de la model card usan `max_tokens` de 8192 con thinking activado y 4096 con thinking desactivado.
- Soporte de tool calling / function calling: SGLang se arranca con `--tool-call-parser auto` y `--reasoning-parser auto`.
- Compatible con endpoints OpenAI (`endpoints_compatible` en las etiquetas del Hub), lo que facilita la integracion en clientes que hablan ese protocolo.
- Capacidad de seguir instrucciones y responder a preguntas politicamente sensibles en chino e ingles con menos rechazos y evasivas que el modelo base, segun la model card.
- El adaptador fue entrenado con DPO sobre datos generados y verificados con modelos abiertos, lo que implica capacidad de seguir preferencias y estilos definidos por pares de respuestas.
- No se declaran capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Investigacion sobre censura y alineacion: el checkpoint permite estudiar como un adaptador DPO de bajo rango altera las respuestas del modelo base en preguntas sensibles sin reentrenar el modelo completo; el repositorio `modal-projects/censorship-research` incluye recetas, datasets e informes de evaluacion para reproducir el analisis.
- Evaluacion de tecnicas de merge cuantizado: sirve como caso de estudio reproducible de por que el merge a FP8 destruye adaptadores de norma pequena y como el merge selectivo a BF16 preserva el delta con un coste de solo +1,0 % en tamano de checkpoint.
- Servicio de chat en produccion con endpoints OpenAI: desplegado con vLLM o SGLang, expone una API compatible con OpenAI con parsers de razonamiento y de tool calling, adecuada para integrarse en aplicaciones existentes sin cambiar el cliente.
- Generacion de codigo y tareas tecnicas en ingles y chino: el modelo base es de proposito general y el adaptador no modifica la capacidad general segun la model card; el soporte de tool calling permite encadenar llamadas a herramientas en pipelines de desarrollo.
- Atencion al cliente bilingue (en/zh): el modelo cubre los dos idiomas declarados y el modo thinking permite respuestas mas elaboradas cuando se activa `reasoning_effort`, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Analisis de contenido sensible para moderacion y auditoria: al reducir rechazos y evasivas, el modelo responde de forma mas directa a preguntas politicas, lo que resulta util en tareas de auditoria de sesgos y de evaluacion de sistemas de moderacion.
- Prototipado de agentes con razonamiento: la combinacion de modo thinking, parsers de tool call y API compatible con OpenAI permite construir agentes multi-paso, siempre que se disponga del hardware necesario para servir un checkpoint de 515 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del merge (`delta_carried`, `rounding_error_relative`, `weight_error_relative`, `subspace_cosine`) y afirma que la capacidad general y la seguridad no cambian, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta, pero el checkpoint final ocupa 515,4 GB en disco y el base 475,24 GiB, por lo que la inferencia requiere un despliegue multi-GPU de gran escala; no cabe en una GPU consumer.
- GPU recomendadas: la model card cita recetas de SGLang con `--tp 8 --ep-size 8` sobre 8x H200; el ejemplo de arranque usa `--tp 4 --ep-size 4`, lo que implica al menos 4 GPU de gama alta.
- GPU consumer: no cabe en RTX 4090 ni en ninguna GPU consumer individual.
- Opciones de despliegue: SGLang (`lmsysorg/sglang:latest`, con `--disable-shared-experts-fusion` obligatorio para no fusionar los pesos BF16 de expertos compartidos en buffers cuantizados de expertos enrutados) y vLLM (`vllm/vllm-openai:v0.35.0`, que lee `quantization_config.ignored_layers` automaticamente y carga el checkpoint sin flags de LoRA).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored | no disponible (MoE, 15.360 expertos enrutados) | no disponible | sin benchmarks publicados; metricas de merge reportadas | MIT | Hugging Face, safetensors |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo base) | no disponible | no disponible | sin benchmarks en la informacion disponible | no disponible | Hugging Face |
| modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora (adaptador) | LoRA de bajo rango, 280 tensores objetivo | hereda del base | sin benchmarks publicados | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos base y adaptador en la informacion proporcionada, por lo que la comparativa se limita a lo declarado en las etiquetas y la model card.

## Limitaciones y advertencias

- El adaptador modifica deliberadamente el comportamiento del modelo en preguntas politicamente sensibles en chino e ingles; aunque la model card afirma que la seguridad general no cambia, este tipo de ajuste puede degradar filtros de seguridad en dominios concretos y debe evaluarse antes de usarlo en produccion.
- Riesgo de alucinacion: no hay datos de evaluacion factual en la informacion disponible; el modo thinking con `max_tokens` alto no garantiza correccion factual.
- Idiomas: solo se declaran ingles y chino; no hay soporte documentado para castellano ni otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con ventanas largas sin medir empiricamente.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base y el adaptador tienen licencias no indicadas en la informacion disponible, por lo que conviene verificar la cadena de licencias antes de un despliegue comercial.
- Requisitos de despliegue: el checkpoint de 515 GB exige infraestructura multi-GPU; en SGLang es obligatorio pasar `--disable-shared-experts-fusion` para evitar corrupcion de los pesos BF16 fusionados.
- El recuento de parametros del Hub no esta verificado y no debe usarse para estimar VRAM.
- El checkpoint tiene 11 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored
- Adaptador LoRA: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de codigo e informes: https://github.com/modal-projects/censorship-research
- Receta de entrenamiento: https://github.com/modal-projects/censorship-research/blob/main/04_training/open_judges/README.md
- Cookbook de SGLang para DeepSeek-V4.1: https://docs.sglang.io/cookbook/autoregressive/DeepSeek/DeepSeek-V4_1
