# Chargezen/Chargezen-Invoice-Scam-Guard-2B-GGUF

## Resumen

Chargezen-Invoice-Scam-Guard-2B-GGUF es un modelo de generacion de texto de 2B parametros publicado por Chargezen, derivado mediante un ajuste fino LoRA (rango 16) sobre Qwen/Qwen3.5-2B y distribuido en formato GGUF para su uso con Ollama y llama.cpp. Su proposito es actuar como triaje de fraude en cuentas a pagar: clasificar correos o mensajes relacionados con facturas para detectar compromiso de correo empresarial (BEC), phishing de marca suplantada y discrepancias en facturas.

El modelo se entrenó sobre el conjunto InvoiceScamBench-2027 (460 registros disjuntos por proveedor) y declara una precision del 81,67 % en una tarea de triaje estructurado de cuatro campos en validacion cruzada, frente al 15,00 % del modelo base (McNemar p = 1,955e-11). La distribucion se hace en dos cuantizaciones, Q4_K_M (1.225,7 MB) y Q8_0 (1.918,8 MB), verificadas con una prueba de coherencia que comprueba que el modelo conserva conocimiento general tras la cuantizacion.

Su relevancia practica es que ofrece un triaje BEC ejecutable en local, desconectado de la red (air-gapped), en CPU o GPU de consumo, mediante un solo comando de Ollama. El proceso de exportacion desde un ajuste MLX de Apple Silicon a GGUF incluye una etapa de des-saneado de tensores (61 RMSNorm desplazados y 18 pesos conv1d transpuestos) para evitar la corrupcion conocida que produce salidas sin sentido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B; ajuste fino LoRA rango 16) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1.225,7 MB) y Q8_0 (1.918,8 MB); intermedio F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de ~1,88B parametros. Chargezen aplicó un ajuste fino LoRA de rango 16 sobre 460 registros de InvoiceScamBench-2027 disjuntos por proveedor y posteriormente fusionó y des-cuantizó el adaptador en pesos completos bfloat16. El ajuste elevó la exactitud en el triaje estructurado de cuatro campos de 15,00 % a 81,67 % en el conjunto reservado, con una prueba de McNemar de p = 1,955e-11.

El proceso de exportacion es la parte diferenciadora: una funcion `unsanitize_mlx_for_hf_gguf()` revierte la sanitizacion de tensores que aplica MLX a los 61 tensores 1-D de RMSNorm (desplazamiento de -1,0 en los cinco sufijos de normalizacion de Qwen3.5) y transpone 18 pesos conv1d de vuelta al diseno de Hugging Face. Despues se genera un GGUF intermedio F16 y se cuantiza con `llama-quantize`. Cada cuantizacion pasa una prueba doble de coherencia con `llama-simple` que verifica retencion de conocimiento general y generacion de prompt de dominio estructurado. No se detalla el uso de RLHF, DPO ni datos de entrenamiento adicionales al conjunto citado.

## Capacidades

- Generacion de texto en espanol e ingles (idiomas declarados no disponibles en metadatos; la model card de referencias describe un modulo de triaje en ingles).
- Triaje estructurado de cuatro campos sobre mensajes y facturas (BEC, phishing de suplantacion de marca e discrepancias en facturas).
- Deteccion de fraude en cuentas a pagar en entornos aislados de red.
- Conversacion multi-turno (etiqueta conversational, `llama-cli -cnv`, `ollama run`).
- Razonamiento de dominio limitado al nicho de fraude de facturas; no se declara soporte de tool calling ni de agentes.
- Retencion de conocimiento general verificada mediante prueba de coherencia con `llama-simple`.
- Uso previsto con un "Computed-Facts Hook" deterministico para verificacion exacta de importes en punto flotante (no incluido en el GGUF).

## Casos de uso

- Triaje de correo de cuentas a pagar: enviar cada mensaje recibido a un endpoint de Ollama y obtener una clasificacion de cuatro campos (tipo de fraude, entidad suplantada, discrepancia detectada y veredicto) antes de que un analista lo revise.
- Pasarela air-gapped en entornos financieros regulados: al ejecutarse en CPU o GPU de consumo con Ollama o llama.cpp, puede desplegarse sin salida a Internet y sin enviar correos con datos sensibles a servicios en la nube.
- Pre-filtro en pipelines de facturacion: clasificar en milisegundos mensajes de proveedores y remitir solo los sospechosos al equipo de fraude, reduciendo el volumen que llega a los revisores humanos.
- Analisis de phishing de suplantacion de marca: usar el modelo para comprobar si un dominio, remitente o enlace imita a un proveedor o entidad financiera conocida.
- Revision de discrepancias en facturas: detectar diferencias entre lo solicitado y lo facturado en el texto libre del correo; la model card advierte que debe complementarse con el hook de verificacion exacta de subtotales.
- Integracion en herramientas de escritorio y portatiles: los dos tamanos de cuantizacion (1.225,7 MB y 1.918,8 MB) caben en equipos portatiles y permiten un radar WASM o una extension de correo en el navegador (se cita el espacio Invoice-BEC-and-Phishing-Scam-Radar).
- Evaluacion de un modelo de dominio pequeno en investigacion sobre seguridad financiera: replicar el flujo LoRA -> des-saneado -> GGUF con verificacion de coherencia sobre su propio conjunto de datos.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Metrica | Modelo base | Chargezen-Invoice-Scam-Guard-2B |
|---|---:|---:|
| Exactitud de triaje de 4 campos (held-out) | 15,00 % | 81,67 % (McNemar p = 1,955e-11) |
| Prueba de coherencia `llama-simple` ("The capital of France is" -> "Paris") | no disponible | PASS (Q4_K_M), Q8_0 cuantizado desde F16 verificado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,5-2,5 GB para Q4_K_M (1.225,7 MB de pesos) y ~2,5-3,5 GB para Q8_0 (1.918,8 MB), incluyendo contexto y perfil de ejecucion.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM (RTX 3050/3060, RTX 4060, RTX 4090); A100 y H100 tambien sirven aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB de VRAM o mas; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...:Q4_K_M -cnv`), y endpoint compatible; se citan tambien la puerta ONNX INT8 Chargezen-ScamPulse-10M-ONNX y los pesos LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que es un triaje ejecutable en estaciones de trabajo y que el modelo ONNX de 10M sirve como puerta rapida en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Chargezen-Invoice-Scam-Guard-2B-GGUF | ~1,88B | no disponible | 81,67 % en triaje BEC de 4 campos (held-out) | Apache 2.0 | GGUF en Hugging Face (Ollama, llama.cpp) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | 15,00 % en la misma tarea de triaje | no disponible en la informacion dada | Hugging Face |
| Chargezen-ScamPulse-10M-ONNX | ~10M | no disponible | no disponible (puerta rapida italiana, no comparable en precision) | no disponible | Hugging Face |
| Chargezen-Invoice-Scam-Guard-2B-LoRA | ~2B base + LoRA r16 | no disponible | mismas metricas que el GGUF (mismo ajuste) | Apache 2.0 (heredado) | Hugging Face (PEFT/MLX) |

No se dispone de modelos comparables de terceros para este nicho especifico en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo ha sido validado en una tarea muy concreta (triaje de 4 campos sobre BEC y facturas) y sobre 460 registros; la generalizacion a otros fraudes, idiomas o formatos de factura no esta demostrada.
- La exactitud del 81,67 % implica que un 18,33 % de casos pueden clasificarse erroneamente; no debe usarse como unico filtro en cuentas a pagar sin revision humana.
- La model card advierte que el modelo no verifica aritmetica en punto flotante; para comprobar subtotales exactos debe combinarse con el "Computed-Facts Hook".
- Riesgo de alucinacion en dominio: al ser un modelo de ~1,88B ajustado sobre un conjunto pequeno, puede generar justificaciones o clasificaciones plausibles pero incorrectas.
- Idiomas: no disponibles en los metadatos; se desconoce el comportamiento fuera del ingles.
- Sin datos de contexto maximo ni de comportamiento en conversaciones largas.
- El paquete GGUF es reciente (creado el 26-12-2026), con 0 descargas y 0 likes; no hay evidencia de produccion ni de terceros que lo hayan auditado.
- El proceso de exportacion incluye un paso manual de des-saneado de tensores; una re-exportacion incorrecta puede producir salidas sin sentido, por lo que conviene verificar la coherencia al reempaquetar.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen3.5-2B, no mostrada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-GGUF
- LoRA / MLX: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-LoRA
- ONNX INT8: https://huggingface.co/Chargezen/Chargezen-ScamPulse-10M-ONNX
- Demo WASM: https://huggingface.co/spaces/Chargezen/Invoice-BEC-and-Phishing-Scam-Radar
- Blog tecnico: https://chargezen.com/blog/invoice-bec-scam-radar-qwen-2b-macbook-mlx
- Producto: https://chargezen.com/one
- Dataset (referenciado en metadatos): Chargezen/InvoiceScamBench-2027
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de llama.cpp (no enlazado en la fuente): no disponible
- Repositorio de Ollama (no enlazado en la fuente): no disponible
