# Kiriti-Ray/schema-doc-vlm

## Resumen

schema-doc-vlm es un conjunto de adaptadores LoRA publicados por Kiriti-Ray sobre el modelo base PaddlePaddle/PaddleOCR-VL-1.8, un VLM especializado en extraccion de documentos. El adaptador resuelve un problema concreto: los extractores OCR/VLM convencionales transcriben bien el texto visible pero fallan cuando el llamante cambia en tiempo de peticion el significado de una clave del JSON de salida (por ejemplo, si `slot_a` debe mapear al primer item del menu o al total general). El modelo aprende a enlazar campos de un JSON Schema arbitrario con regiones del documento de forma reversible, guiado por el propio esquema y por instrucciones en lenguaje natural.

Tecnicamente es un adaptador ligero: LoRA con rango 8, alpha 16, dropout 0.0 y sin bias, aplicado unicamente a `q_proj` y `v_proj` de las 18 capas del decodificador del modelo base. Solo entrena 626.688 parametros (72 tensores LoRA, 2.517.256 bytes por fichero safetensors), manteniendo congelados el encoder visual, el proyector y los pesos del modelo de lenguaje. El repositorio incluye cinco etapas de checkpoint (adapter, adapter-varied, adapter-layout, adapter-cord-control y adapter-cord-paired), siendo la raiz `adapter-cord-paired` la version por defecto.

Es relevante ahora porque aborda el problema del "structured output" en pipelines documentales: en lugar de un extractor fijo con campos predefinidos, permite que el consumidor defina el esquema en cada peticion y obtenga JSON valido contra ese esquema, con soporte opcional de decodificacion restringida mediante `lm-format-enforcer`. La licencia MIT y el tamano minimo del adaptador lo hacen facil de integrar en produccion sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre VLM base PaddleOCR-VL-1.8 (encoder visual + proyector + decodificador de lenguaje de 18 capas) |
| Parametros totales | 626.688 parametros entrenables (72 tensores LoRA); pesos base congelados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT; `adapter_model.safetensors`, 2.517.256 bytes por adaptador) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre PaddleOCR-VL-1.8 (revision `104b2c073daf3dd0fa96d2f1eca46c5002f0e6f5`), un VLM de tipo image-text-to-text. La configuracion LoRA es identica en todas las etapas: `r=8`, `lora_alpha=16`, `lora_dropout=0.0`, `bias="none"`, con target en `self_attn.q_proj` y `self_attn.v_proj` de las capas `layers.0` a `layers.17` del decodificador. La supervision es cross-entropy solo sobre la respuesta (JSON objetivo + EOS), y la decodificacion por defecto es greedy (`do_sample=False`, `max_new_tokens=96`), opcionalmente combinada con `lm-format-enforcer` (`JsonSchemaParser`) mediante `prefix_allowed_tokens_fn`.

El entrenamiento es incremental por etapas. `adapter` parte de LoRA fresco y entrena 32 paginas sinteticas (128 pasos, LR 3e-4); `adapter-varied` parte de LoRA fresco con 64 paginas sinteticas (512 pasos, LR 3e-4) para renombrado de claves y dos campos; `adapter-layout` parte de `adapter-varied` con 60 registros sinteticos por 3 layouts (720 pasos, LR 3e-4); `adapter-cord-control` y `adapter-cord-paired` parten de `adapter-layout` y entrenan 120 recibos CORD v2 durante 600 pasos con LR 1e-4, diferenciandose en que el segundo aplica asignaciones de campo contrabalanceadas dentro del documento (ambas direcciones por documento). El dataset de ajuste fino es naver-clova-ix/cord-v2.

## Capacidades

- Extraccion de documentos guiada por esquema: enlaza campos de un JSON Schema arbitrario con regiones del documento de imagen.
- Enlace reversible de campos: el mismo campo del esquema puede mapear a distintos elementos segun la instruccion o la `description` del schema en cada peticion.
- Generacion de JSON estructurado valido contra el esquema proporcionado (`additionalProperties: false`, soporte de `null` para campos opcionales).
- Decodificacion restringida opcional por gramatica JSON Schema (`lm-format-enforcer`), que garantiza validez sintactica de la salida.
- Comprension de imagenes de documentos (recibos, formularios) mediante el encoder visual del modelo base.
- Instrucciones en lenguaje natural que especifican el mapeo campo-a-region ("Copy Lender into person and Pieces into total").
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de recibos con esquema variable: el consumidor define en cada peticion que campos quiere (comercio, fecha, total, impuestos) y el adaptador los localiza en la imagen; util cuando distintos clientes exigen esquemas distintos sobre el mismo tipo de documento.
- Integracion en pipelines de ingesta documental: la salida JSON valida contra esquema permite insertar directamente en bases de datos o APIs sin capa de post-procesado, apoyandose en `lm-format-enforcer` para garantizar el contrato.
- Extraccion de formularios y facturas con campos renombrados: cuando el sistema aguas arriba cambia el nombre o el significado de un campo, no es necesario reentrenar; basta con modificar el schema o la instruccion.
- Enrutado de campos a sistemas destino: el enlace reversible permite mapear el mismo elemento extraido a claves distintas segun el sistema consumidor (por ejemplo, `total` frente a `grand_total`), reduciendo adaptadores por integracion.
- Prototipado rapido de extractores: el tamano del adaptador (626.688 parametros, ~2,5 MB) permite iterar y desplegar multiples variantes sobre un unico modelo base congelado.
- Validacion de calidad de OCR estructurado: combinado con el parser de esquema, sirve para medir si el modelo respeta el contrato JSON en entornos de evaluacion con CORD v2 y datos sinteticos.
- Investigacion sobre binding guiado por esquema: las cinco etapas publicadas y los logs crudos en el repositorio permiten reproducir experimentos de contrabalanceo de campos y evaluar el efecto del presupuesto de entrenamiento.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son recuentos de exactitud sobre conjuntos internos, no benchmarks estandar:

| Checkpoint | Evaluacion | Resultado |
|---|---|---|
| `adapter-cord-paired` (raiz) | `cord-test` exacto / valido contra esquema | 63/200 exactos, 200/200 validos; 10/80 pares |
| `adapter-cord-control` | `cord-test` exacto / pares | 42/200 exactos, 6/80 pares |
| `adapter-layout` | sintetico multi-layout y transferencia | 192/192 y 24/24 |
| `adapter-varied` | `fresh` | 58/60 |
| `adapter` | `test` | 23/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, DocVQA, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa ~2,5 MB por checkpoint; el coste real de VRAM lo determina el modelo base PaddleOCR-VL-1.8, cuyos requisitos no se detallan en la informacion disponible.
- El codigo de ejemplo usa `torch.bfloat16` en CUDA o MPS y `torch.float32` en CPU, con `attn_implementation="eager"`.
- GPU recomendadas: no disponible de forma especifica; el ejemplo es agnostico (CUDA, MPS o CPU). Para un VLM de este tipo se asume viabilidad en GPUs de consumo recientes, pero no hay datos publicados que lo confirmen.
- Despliegue: `transformers` + `peft` (`PeftModel.from_pretrained`), con `AutoModelForImageTextToText` y `AutoProcessor`. Soporte opcional de `lm-format-enforcer==0.11.3` para decodificacion restringida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schema-doc-vlm (este) | 626.688 entrenables (LoRA) | no disponible | Extraccion guiada por JSON Schema sobre PaddleOCR-VL-1.8 | MIT | Hugging Face + GitHub |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | no disponible | no disponible | VLM OCR/documentos | no disponible en la informacion | Hugging Face |
| Otros extractores OCR/VLM con salida estructurada | no disponible | no disponible | Esquema fijo o prompt-based | variable | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a enfoque y licencia.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles (`language: en`) y sobre recibos CORD v2 y datos sinteticos; la generalizacion a otros dominios documentales no esta demostrada.
- El mejor resultado exacto en `cord-test` es 63/200 (31,5 %), lo que indica una tasa de error alta en extraccion exacta; solo la validez contra esquema alcanza 200/200.
- El enlace de pares es debil: 10/80 pares correctos en el mejor checkpoint.
- Riesgo de alucinacion y de mapeo incorrecto de campos cuando la instruccion o las `description` del schema son ambiguas; la validez sintactica del JSON no garantiza correccion semantica.
- Limitaciones de contexto no documentadas; `max_new_tokens=96` en el ejemplo restringe la longitud de salida.
- El adaptador depende de una revision concreta del modelo base (`104b2c073daf3dd0fa96d2f1eca46c5002f0e6f5`); cambios en el base pueden romper la compatibilidad.
- Licencia MIT permite uso comercial, pero el modelo base PaddleOCR-VL-1.8 tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kiriti-Ray/schema-doc-vlm
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio GitHub: https://github.com/Kiriti96-Ray/schema-doc-vlm
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Checksums de pesos: `WEIGHTS-SHA256.txt` en el repositorio de Hugging Face
- Libreria de decodificacion restringida: `lm-format-enforcer==0.11.3` (referenciada en la model card)
