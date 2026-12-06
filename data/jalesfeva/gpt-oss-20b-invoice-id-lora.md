# jalesfeva/gpt-oss-20b-invoice-id-lora

## Resumen

El modelo `jalesfeva/gpt-oss-20b-invoice-id-lora` es un adaptador LoRA de tipo attention-only (r=32, alpha=64 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`) construido sobre el checkpoint base `openai/gpt-oss-20b` (revision `6cee5e81`). Lo desarrolla el usuario jalesfeva en el contexto de la competicion White Circle Halo, en la pista `ft-gpt-oss`, y su proposito es muy concreto: resolver una tarea de conciliacion de facturas en indonesio, emitiendo exactamente cuatro claves JSON (`invoice_id`, `terbayar_rp`, `sisa_rp`, `status`) a partir de una factura y una lista de movimientos bancarios.

El adaptador se entrena con el script SFT de Halo sobre una unica GPU B200 durante 48 pasos, y se distribuye como pesos PEFT en safetensors (0,1 GB), no como un modelo completo. Su interes no esta en la calidad general sino en el analisis honesto que acompana la model card: el autor demuestra que la mayor parte de la mejora sobre el modelo base proviene del cumplimiento de formato (eliminar los bloques de codigo Markdown) y no de una mejora sustantiva en el razonamiento de conciliacion, hasta el punto de que el modelo base con prompting few-shot supera al adaptador en el conjunto de 160 facturas no vistas.

Es, por tanto, una ficha relevante como caso de estudio de evaluacion rigurosa y de los limites del fine-tuning LoRA frente al prompting estructurado en tareas dominadas por el formato de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA attention-only sobre transformer denso (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | no disponible (adaptador LoRA; el base es de 20B) |
| Parametros activos | no aplica (el base no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del base; no especificada en la model card) |
| Tipos de cuantizacion | base en MXFP4 (decodificado a bfloat16 mediante `Mxfp4Config(dequantize=True)`); adaptador en safetensors |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el base en MXFP4 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado exclusivamente a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo base `openai/gpt-oss-20b`, fijado en la revision `6cee5e81ee83917806bbde320786a8fb61efebee`. El entrenamiento se realizo con el script SFT de Halo sobre una B200 durante 48 pasos, con decodificacion greedy, esfuerzo de razonamiento `low`, un maximo de 1.024 tokens nuevos y la plantilla Harmony con la fecha del sistema congelada al 2026-12-02. El adaptador se entrena para responder sin canal `analysis` y sin bloques de codigo Markdown, leyendo unicamente el canal `final` de la salida Harmony.

Los datos de entrenamiento son sinteticos y generados por el propio autor: 37 filas en el conjunto de entrenamiento, 8 en el de ajuste y 160 en el de evaluacion held-out (generado con `build_eval_large.py`, semilla 20261205, sin solapamiento de prompt, id de factura ni id de transaccion con otros conjuntos). La tarea exige emitir JSON plano con cuatro claves y aplicar una regla de abstencion: cuando un pago exitoso podria corresponder a la factura objetivo pero su referencia no lo demuestra, la unica respuesta correcta es `{"invoice_id": <objetivo>, "terbayar_rp": null, "sisa_rp": null, "status": "tidak_cukup_bukti"}`. No se documenta RLHF ni DPO; es SFT supervisado puro.

## Capacidades

- Generacion de JSON estructurado estricto con cuatro claves fijas (`invoice_id`, `terbayar_rp`, `sisa_rp`, `status`) sin bloques de codigo Markdown.
- Conciliacion de facturas contra listas de movimientos bancarios en indonesio, incluyendo aritmetica de importes (`terbayar_rp`, `sisa_rp`).
- Regla de abstencion selectiva: emite `tidak_cukup_bukti` cuando la evidencia de pago es insuficiente, y responde normalmente cuando la evidencia es clara (5/5 controles respondibles en el conjunto de estres).
- Capacidad de transferencia parcial a generadores de datos independientes: formato y aritmetica transfieren, la abstencion no.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking mas alla del canal `analysis` de Harmony (que el adaptador aprende a omitir).
- Capacidad multilingue limitada al indonesio segun la model card.

## Casos de uso

- Conciliacion automatica de facturas en un ERP indonesio: el adaptador recibe una factura y una lista de movimientos y devuelve el JSON con importe pagado, saldo y estado, listo para ingerir en un pipeline contable sin post-procesado de formato.
- Clasificacion de pagos ambiguos con abstencion: en lugar de forzar una conciliacion incorrecta, el modelo devuelve `tidak_cukup_bukti` cuando la referencia bancaria no prueba la correspondencia, lo que permite derivar el caso a revision humana.
- Extraccion de estado de pago en un flujo de cuentas por cobrar: el campo `status` y `sisa_rp` alimentan dashboards de cobro sin necesidad de parsear texto libre.
- Prototipo de evaluacion de fine-tuning para equipos financieros: sirve como referencia para medir cuanto de la mejora viene del formato y cuanto del razonamiento, gracias a la comparacion con prompting few-shot documentada.
- Base para adaptadores especializados por vertical: al ser un LoRA pequeno (0,1 GB) sobre un base de 20B, se puede reentrenar para otros formatos de factura o numeraciones (`FKT/2026/NNNN`, `MASUK`/`KELUAR`, importes con puntos) con coste bajo.
- Investigacion sobre robustez de salida estructurada: util para estudiar la sensibilidad al prompt (el adaptador baja de 0,8625 a 0,700 con few-shot) y el efecto de la plantilla Harmony en la conformidad de formato.

## Benchmarks y rendimiento

Resultados de exact match estricto sobre los cuatro campos, decodificacion greedy, sin reparacion del texto del modelo:

| Conjunto | Modelo base | Con adaptador |
|---|---|---|
| Held out, 160 facturas no vistas | 108/160 = 0,675 | 138/160 = 0,8625 |
| Items frescos, 160 (semilla 777) | 80/160 = 0,500 | 128/160 = 0,800 |
| Primer held-out, 40 items | 27/40 = 0,675 | 35/40 = 0,875 |
| Desarrollo, 8 items | 6/8 = 0,750 | 8/8 = 1,000 |
| Estres, 25 casos solo-abstencion | 6/25 = 0,240 | 19/25 = 0,760 |
| Few-shot, mismos 40 + 3 ejemplos | 34/40 = 0,850 | 28/40 = 0,700 |
| Generador independiente, 80 items | 47/80 = 0,5875 | 54/80 = 0,675 |

Comparaciones adicionales reportadas por el autor: el modelo base con tres ejemplos resueltos alcanza 151/160 = 0,94375; con instruccion estricta de "solo JSON, sin bloques de codigo" 143/160 = 0,89375; y eliminando solo los bloques Markdown de la salida base 141/160. En los 120 items donde el base ya emite JSON parseable, acierta 108 veces frente a 104 del adaptador. Un subconjunto de 12 filas alcanza 134/160 frente a 138/160 del conjunto completo; la ablacion sin las 12 filas de abstencion baja a 98/160 = 0,6125.

## Requisitos de hardware

- El adaptador pesa 0,1 GB en safetensors; el coste real esta en el modelo base de 20B.
- El base se distribuye en MXFP4; la carga documentada lo decodifica a bfloat16 con `Mxfp4Config(dequantize=True)`, lo que implica VRAM de orden de decenas de GB (no se especifica cifra exacta en la model card).
- GPU recomendadas: el entrenamiento se hizo en una B200; para inferencia se requiere una GPU con VRAM suficiente para el base decodificado (A100/H100 de 80 GB son opciones seguras; no se confirma que quepa en consumer GPU de 24 GB en la configuracion documentada).
- Despliegue: via `transformers` + `peft` con `PeftModel.from_pretrained`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las condiciones de medida son greedy, `reasoning effort low`, maximo 1.024 tokens nuevos.
- Reproducibilidad: tres ejecuciones repetidas con semillas 42, 43 y 44 dieron predicciones identicas byte a byte; una barrida de semillas con cuatro adaptadores dio 0,3125, 0,675, 0,7375 y 0,800, lo que indica que el entrenamiento a 48 pasos es una muestra de una distribucion amplia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-invoice-id-lora (este) | LoRA sobre 20B | no disponible | 0,8625 exact match (160 held-out) | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base, zero-shot) | 20B | no disponible | 0,675 exact match | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b + 3 ejemplos few-shot | 20B | no disponible | 0,94375 exact match | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b + instruccion "solo JSON" | 20B | no disponible | 0,89375 exact match | Apache 2.0 | Hugging Face |

No se dispone de comparacion con otros adaptadores LoRA publicos para esta tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los datos (37 de entrenamiento, 8 de ajuste, 40 y 160 de evaluacion) son sinteticos y generados por el propio autor; el 0,8625 mide generalizacion dentro de la distribucion de ese generador, no comprension de facturas del mundo real.
- El adaptador queda por detras del modelo base con few-shot (0,94375) y con instruccion estricta de JSON (0,89375); la mejora principal es de conformidad de formato (de 40 respuestas con bloque de codigo a 1), no de contenido.
- En los 120 items donde el base ya emite JSON parseable, el adaptador acierta menos que el base (104 frente a 108).
- La abstencion no transfiere a un generador independiente: 2/20 en ambos lados en el conjunto de 80 items con formato distinto.
- Sensibilidad al prompt: con few-shot el adaptador baja a 0,700; el protocolo servido es zero-shot.
- Entrenamiento no reproducible como receta: la barrida de semillas produjo adaptadores entre 0,3125 y 0,800, ninguno por encima del umbral de cambio en el conjunto principal.
- Idioma limitado al indonesio; no se documenta soporte de otros idiomas.
- Requiere leer solo el canal `final` de Harmony y decodificar en greedy; otros ajustes de decodificacion no estan validados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en produccion; se recomienda validacion con datos reales antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jalesfeva/gpt-oss-20b-invoice-id-lora
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/jalesfeva/halo-invoice-reconciliation-data
- Writeup completo y desglose de fallos: https://huggingface.co/spaces/jalesfeva/invoice-reconciliation
- Script SFT de Halo: https://github.com/whitecircle/halo
- Competicion White Circle Halo: https://whitecircle.com/halo/competition/
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
