# Chargezen/Chargezen-Invoice-Scam-Guard-2B-LoRA

## Resumen

Chargezen-Invoice-Scam-Guard-2B-LoRA es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Chargezen, especializado en la clasificación estructurada de correos de cuentas a pagar (accounts payable) potencialmente fraudulentos, en particular casos de business email compromise (BEC) y fraude de facturas. El objetivo es emitir JSON auditable con cuatro campos estrictos de triaje, evitando que un modelo de 2B sin adaptar genere prosa plausible pero clasifique erróneamente swaps de ACH del mismo dominio como seguros u omita discrepancias aritméticas del tipo `Subtotal + Tax != Total Due`.

El adaptador se combina con un hook determinista de extracción de hechos calculados (envelope y aritmética de factura) y se publica en formato PEFT (`adapter_model.safetensors`) y en formato MLX para Apple Silicon (`mlx/adapters.safetensors`), con equivalencia verificada de los deltas lineales (`max |ΔW_MLX^T - ΔW_PEFT| = 0.00e+00`). Sobre el conjunto de evaluación InvoiceScamBench-2027 (60 registros held-out disjuntos por proveedor), el sistema completo alcanza un 81,67 % de precisión estricta en los cuatro campos, frente al 15,00 % del base sin adaptar y el 43,33 % del base con el hook sin LoRA.

Su relevancia actual reside en que demuestra que un modelo de 2B parámetros puede cubrir una tarea de política interna de AP con un coste de entrenamiento muy bajo (120 iteraciones, 9,71 minutos en un Apple M5 Pro) y sin salida de datos a la nube, lo que encaja con requisitos de confidencialidad en finanzas y con despliegues locales en macOS o mediante GGUF/Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer autoregresivo Qwen/Qwen3.5-2B; rank 16, alpha 32.0 |
| Parametros totales | No disponible (adaptador LoRA rank 16; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; se referencia una variante MLX 4-bit y una variante GGUF Q4_K_M publicadas por el autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`; MLX: `mlx/adapters.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32,0 aplicado sobre Qwen/Qwen3.5-2B, un transformer autoregresivo de 2.000 millones de parámetros. El entrenamiento se realizó durante 120 iteraciones sobre 460 hilos de correo de proveedores disjuntos, empleando el dataset Chargezen/InvoiceScamBench-2027, en un Apple M5 Pro MacBook Pro con un tiempo total de 9,71 minutos y un pico de memoria Metal de 26,50 GB.

La innovación metodológica principal es el emparejamiento del adaptador con un hook determinista de extracción de hechos calculados (`[COMPUTED_FACTS]`) que inyecta en el prompt el sobre del correo y la aritmética de la factura. El autor evalúa esta combinación mediante una ablación de tres brazos con decodificación greedy (`temp = 0.0`) sobre 60 registros held-out, mostrando que el hook por sí solo eleva la precisión estricta del 15,00 % al 43,33 %, y el LoRA añade otros 38,33 puntos porcentuales hasta el 81,67 %. No se mencionan fases de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto con salida estructurada en JSON de cuatro campos para triaje de facturas y correos de AP.
- Clasificación de políticas internas de cuentas a pagar: `HOLD_CALLBACK_VERIFY` para actualizaciones de ACH del mismo dominio y `BLOCK_SCAM` para hijacks de Reply-To o inflación urgente del total.
- Detección de business email compromise (BEC) y fraude de facturas.
- Extracción y verificación de discrepancias aritméticas en facturas (`Subtotal + Tax != Total Due`) mediante el hook de hechos calculados.
- Soporte de despliegue dual: PEFT sobre PyTorch/vLLM y MLX en Apple Silicon, con equivalencia verificada de pesos.
- Capacidad multilingüe: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.

## Casos de uso

- Triaje automático de bandeja de cuentas a pagar: el modelo recibe el correo y el hook de hechos calculados y devuelve un JSON auditable con la decisión (`HOLD_CALLBACK_VERIFY` o `BLOCK_SCAM`) y los campos justificativos, lo que permite enrutar cada factura a revisión humana o a bloqueo sin exponer datos fuera de la infraestructura local.
- Detección de hijacks de Reply-To: el modelo identifica cambios de dirección de respuesta en hilos de facturación y los clasifica como `BLOCK_SCAM`, un patrón habitual en BEC que los modelos pequeños sin adaptar tienden a pasar por alto.
- Verificación aritmética de facturas: gracias al hook `[COMPUTED_FACTS]`, el sistema detecta discrepancias entre subtotal, impuestos y total debido antes de aprobar el pago, reduciendo el riesgo de pagos inflados.
- Control de cambios de cuenta bancaria (ACH): el modelo distingue actualizaciones legítimas del mismo dominio (que requieren llamada de verificación) de cambios sospechosos, aplicando la política interna de AP de forma consistente.
- Despliegue en estaciones de trabajo macOS de equipos financieros: la variante MLX 4-bit permite ejecutar el triaje en un MacBook con memoria unificada, sin GPU dedicada ni conexión a servicios externos, lo que encaja con políticas de cero egreso de datos.
- Integración en pipelines de correo con Ollama: la variante GGUF Q4_K_M permite lanzar el modelo con un solo comando (`ollama run hf.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-GGUF:Q4_K_M`) y conectarlo a un webhook de correo para preclasificar antes de la revisión humana.
- Demo interactiva en navegador: el Space Chargezen/Invoice-BEC-and-Phishing-Scam-Radar permite probar el triaje en WASM sin instalación, útil para formación de equipos de finanzas en detección de fraude.

## Benchmarks y rendimiento

Ablación de tres brazos con decodificación greedy (`temp = 0.0`, n = 60 registros held-out disjuntos por proveedor) sobre InvoiceScamBench-2027:

| Brazo de ablación | Tasa de esquema válido | Precisión estricta en 4 campos | Mejora pareada frente a Arm C (IC 95 %) | McNemar exacto (p) |
|---|---:|---:|---:|---:|
| Arm A: Qwen3.5-2B sin adaptar (entrada cruda) | 98,33 % | 15,00 % | +66,67 % ([+53,33 %, +78,33 %]) | 1,955e-11 |
| Arm B: Qwen3.5-2B sin adaptar + hook de hechos calculados | 100,00 % | 43,33 % | +38,33 % ([+21,67 %, +55,00 %]) | 6,619e-05 |
| Arm C: LoRA post-entrenado + hook de hechos calculados | 100,00 % | 81,67 % | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3.5-2B en bfloat16 requiere del orden de 4-5 GB de memoria para pesos, más overhead de contexto, y el adaptador LoRA añade una cantidad marginal.
- Entrenamiento de referencia: 9,71 minutos y pico de memoria Metal de 26,50 GB en un Apple M5 Pro MacBook Pro, con 120 iteraciones sobre 460 hilos.
- GPU recomendadas: no disponibles en la información proporcionada; el autor reporta entrenamiento en Apple Silicon (Metal) y despliegue en macOS vía MLX.
- Compatibilidad con GPU de consumo: presumiblemente sí en GPUs con 8 GB o más para el base en cuantización de 4 bits, aunque no se aportan mediciones específicas.
- Opciones de despliegue: PEFT sobre PyTorch/vLLM, `mlx_lm` en Apple Silicon (variante MLX 4-bit publicada), Ollama con GGUF Q4_K_M y demo en navegador vía WASM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-Invoice-Scam-Guard-2B-LoRA + hook | 2B (base) + LoRA r16 | No disponible | 81,67 % estricta en 4 campos (n=60) | Apache 2.0 | PEFT, MLX, GGUF, Space |
| Qwen/Qwen3.5-2B sin adaptar (Arm A) | 2B | No disponible | 15,00 % estricta en 4 campos | No disponible | Hugging Face |
| Qwen/Qwen3.5-2B + hook (Arm B) | 2B | No disponible | 43,33 % estricta en 4 campos | No disponible | Hugging Face |
| Chargezen-ScamPulse-10M-ONNX | 10M | No disponible | No disponible (se propone como gate conformal de primera pasada) | No disponible | Referenciado por el autor |

Otros modelos comparables en la misma categoría de detección de fraude en facturas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación held-out tiene solo 60 registros, por lo que los intervalos de confianza son amplios en comparación con benchmarks de encoder de miles de filas.
- La corrupción OCR en PDF fuera de las cabeceras de texto puede evadir la extracción aritmética basada en regex del hook, degradando la precisión.
- El propio autor recomienda usar Chargezen-ScamPulse-10M-ONNX como gate conformal de primera pasada y exigir confirmación telefónica humana en toda salida `HOLD_CALLBACK_VERIFY`.
- Riesgo de alucinación en la generación de JSON: aunque la tasa de esquema válido es del 100 % en el brazo C, la evaluación se limita al conjunto mencionado.
- No se documentan sesgos conocidos ni cobertura de idiomas distinta del inglés en la información disponible.
- Licencia Apache 2.0 permite uso comercial con atribución; conviene revisar las condiciones del modelo base Qwen3.5-2B, no detalladas aquí.
- El adaptador no es un modelo autónomo: requiere cargar Qwen/Qwen3.5-2B y aplicar el LoRA, además del hook de hechos calculados para alcanzar el rendimiento reportado.
- No se han publicado mediciones de latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/Chargezen/InvoiceScamBench-2027
- Variante MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-MLX-4bit
- Variante GGUF: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-GGUF
- Space de demostración: https://huggingface.co/spaces/Chargezen/Invoice-BEC-and-Phishing-Scam-Radar
- Guía de producción: https://chargezen.com/blog/invoice-bec-scam-radar-qwen-2b-macbook-mlx
- Producto Chargezen One Verified Mail: https://chargezen.com/one
