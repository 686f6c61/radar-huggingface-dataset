# Chargezen/Chargezen-Invoice-Scam-Guard-2B-MLX-4bit

## Resumen

Chargezen-Invoice-Scam-Guard-2B-MLX-4bit es un ajuste fino (post-entrenamiento con LoRA) del modelo base Qwen/Qwen3.5-2B, especializado en la deteccion de fraude en facturas y en compromiso de correo empresarial (BEC, business email compromise). Lo desarrolla Chargezen y esta empaquetado como checkpoint MLX cuantizado en 4 bits para ejecucion local en Apple Silicon, orientado a equipos de finanzas y seguridad que necesitan triaje estructurado en JSON de hilos de proveedores confidenciales sin salida a la nube.

El modelo resolve un problema concreto: los modelos base de 2B sin adaptar solo alcanzan un 15,00 % de precision exacta en dominios de proveedores no vistos y cometen errores en subtotales de factura. Tras el ajuste fino con LoRA de rango 16 (120 iteraciones sobre 460 hilos disjuntos por proveedor) y su fusion en bfloat16, el checkpoint alcanza un 81,67 % de precision multi-campo en el conjunto de evaluacion, con un 100,00 % de validez de esquema JSON.

Es relevante ahora porque permite ejecutar el triaje con `mlx_lm.generate` en una sola orden en macOS, con cero egress a la nube, y porque la exportacion preserva el desplazamiento `+1.0` nativo de RMSNorm de MLX que suele corromperse si se aplican primero las conversiones de GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; familia qwen3_5). Detalles internos de capas y atencion: no disponible |
| Parametros totales | ~2B (modelo base Qwen/Qwen3.5-2B; el recuento exacto del checkpoint fusionado no se ha verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit afino (MLX), `q_group_size = 64` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B. El desarrollo de Chargezen consistio en un ajuste fino con LoRA de rango 16 sobre 460 hilos de proveedores disjuntos por dominio, durante 120 iteraciones, con el dataset propio Chargezen/InvoiceScamBench-2027. Posteriormente, el adaptador se fusiono en el modelo en bfloat16 y se cuantizo inmediatamente mediante `mlx_lm.convert -q --q-bits 4 --q-group-size 64`.

La innovacion tecnica principal es el orden de exportacion: el checkpoint se exporta desde el paso de fusion en `bfloat16` antes de la "desanitizacion" de RMSNorm que aplican las rutas de conversion a HF/GGUF, de modo que el desplazamiento nativo de `+1.0` en RMSNorm de MLX queda intacto. Si se aplica primero el desplazamiento de `-1.0` de GGUF antes de cuantizar para MLX, las normalizaciones de capa colapsan y la fidelidad del esquema JSON se degrada de forma silenciosa. No hay informacion sobre el numero total de tokens de entrenamiento ni sobre tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`).
- Triaje estructurado de correos de proveedores y registros de factura con salida en JSON.
- Clasificacion de fraude BEC y de phishing de facturas: dominios de remitente, dominios de Reply-To, mensajes con solicitud urgente de cambio de ACH o de datos de pago.
- Evaluacion multi-campo de registros de factura, incluida la verificacion de subtotales e impuestos.
- Verdicto de triaje con salida tipo `HOLD_CALLBACK_VERIFY` para casos que exigen verificacion telefonica humana con numeros de proveedor conocidos.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking y capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial: funciona como eslabon local de una decision automatica de triaje dentro de agentes Chargezen One en macOS, sin salida a la nube.

## Casos de uso

- Triaje automatico de facturas en cuentas por pagar: el modelo recibe remitente, dominio de Reply-To y texto del mensaje, y devuelve un JSON con el verdicto y los campos de riesgo. Es adecuado porque ya fue entrenado y evaluado precisamente sobre este formato de entrada y salida, con un 81,67 % de precision multi-campo en dominios no vistos.
- Deteccion de compromiso de correo empresarial (BEC) en equipos de seguridad macOS: el modelo se ejecuta localmente con `mlx_lm.generate` y sin egress a la nube, lo que evita enviar hilos de proveedoresconfidenciales a un servicio externo.
- Clasificacion de solicitudes de cambio de datos bancarios o de ACH: los mensajes con peticiones urgentes de nueva ruta de pago se marcan con verdictos como `HOLD_CALLBACK_VERIFY`, dejando el caso en cola para verificacion telefonica humana.
- Comprobacion de subtotales e impuestos de facturas: el modelo incorpora en su entrenamiento la evaluacion de bloques de subtotal e impuesto, por lo que puede detectar discrepancias aritmeticas sin necesidad de un motor de calculo externo.
- Agentes locales Chargezen One en macOS: el modelo se integra como eslabon de triaje dentro del agente, con validez de esquema JSON del 100,00 % y baja huella de memoria unificada en Apple Silicon.
- Prototipado y validacion de esquemas de deteccion de fraude por desarrolladores: al ser un checkpoint MLX fusable y cuantizado, permite iterar sobre prompts, envelopes de hechos calculados y bloques de subtotal e impuesto con inferencia local rapida.
- Formacion y auditoria de decisiones de seguridad: como el modelo trabaja con `temp 0.0` y envuelve resultados en un sobre determinista `[COMPUTED_FACTS]`, sus salidas son reproducibles y utiles para revisiones internas de cumplimiento.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a su evaluacion propia (arm A base sin hook, arm B base con hook y arm C LoRA mas hook), no a los benchmarks estandar MMLU, HumanEval o GSM8K.

| Metrica | Valor medido |
|---|---|
| Modelo base upstream | Qwen/Qwen3.5-2B (`mlx-community/Qwen3.5-2B-MLX-8bit` como base de entrenamiento) |
| Cuantizacion | 4-bit afino (`q_group_size = 64`) |
| Arm A (base sin hook) | 15,00 % de precision exacta |
| Arm B (base + hook) | 43,33 % de precision exacta |
| Arm C (LoRA + hook) | 81,67 % de precision multi-campo en el conjunto reservado |
| Mejora emparejada (Arm C menos Arm A) | +66,67 % (IC 95 % [+53,33 %, +78,33 %], McNemar p = 1,955e-11) |
| Validez del esquema JSON | 100,00 % |
| Memoria Metal pico (M5 Pro 48 GiB) | 24,68 GiB en evaluacion / 26,50 GB en entrenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion 4-bit y `q_group_size = 64` el repo ocupa 1,1 GB en disco, aunque el autor reporta un pico de memoria Metal de 24,68 GiB durante la evaluacion en Apple M5 Pro de 48 GiB. Conviene prever ese margen en la practica.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor menciona Apple M5 Pro con 48 GiB. No es compatible con GPUs CUDA (NVIDIA) en su forma MLX.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon y memoria unificada amplia; no cabe en tarjetas graficas convencionales de consumo con menos de 24 GiB dedicados.
- Opciones de despliegue: `mlx_lm` nativo en macOS (`mlx_lm.generate`). Existe tambien una variante GGUF para Ollama y llama.cpp (Chargezen/Chargezen-Invoice-Scam-Guard-2B-GGUF) y una demo web en navegador (Chargezen/Invoice-BEC-and-Phishing-Scam-Radar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-Invoice-Scam-Guard-2B-MLX-4bit | ~2B (4-bit MLX) | No disponible | 81,67 % de precision multi-campo en su evaluacion propia; 100 % JSON valido | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 15,00 % en la misma evaluacion propia | Apache 2.0 | Hugging Face |
| Chargezen-Invoice-Scam-Guard-2B-LoRA | Adapter sobre 2B | No disponible | 81,67 % (mismo modelo, en formato PEFT + MLX LoRA) | Apache 2.0 | Hugging Face |
| Chargezen-Invoice-Scam-Guard-2B-GGUF | ~2B (GGUF) | No disponible | No se han publicado mediciones independientes del formato GGUF | Apache 2.0 | Hugging Face |

No hay informacion suficiente en la fuente para comparar conicionadores de fraude de la misma categoria (por ejemplo, detectores de BEC de otros proveedores).

## Limitaciones y advertencias

- Los verdictos `HOLD_CALLBACK_VERIFY` requieren siempre verificacion telefonica humana con numeros de proveedor conocidos; el modelo no cierra el caso por si solo.
- La precision maxima depende de preparar manualmente el sobre determinista `[COMPUTED_FACTS]` y el bloque de subtotal e impuesto en el prompt; sin ese preprocesado, la precision baja al 43,33 % en la propia evaluacion del autor.
- La precision del 81,67 % se midio sobre 460 hilos de proveedores disjuntos por dominio; se desconoce su comportamiento fuera de esa distribucion.
- No se han publicado datos sobre sesgos, alucinaciones, cobertura idiomatica, ni sobre el numero exacto de tokens de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantias de seguridad en produccion.
- Este checkpoint solo funciona en formato MLX (macOS/Apple Silicon). Para CUDA o Linux conviene usar la variante GGUF, aunque el autor advierte de que el orden incorrecto de aplicacion del desplazamiento RMSNorm de GGUF degrada la fidelidad del esquema JSON.
- El modelo esta limitado a tareas de triaje de facturas y BEC; no es un modelo de proposito general y no se ha evaluado en otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-MLX-4bit
- Adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-LoRA
- Variante GGUF: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Demo web (Space): https://huggingface.co/spaces/Chargezen/Invoice-BEC-and-Phishing-Scam-Radar
- Blog del autor: https://chargezen.com/blog/invoice-bec-scam-radar-qwen-2b-macbook-mlx
- Chargezen One Verified Mail: https://chargezen.com/one
