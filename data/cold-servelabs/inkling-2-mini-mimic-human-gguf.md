# Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-GGUF

## Resumen

Inkling-2-Mini-Mimic-Human-GGUF es un ajuste fino (finetune) del modelo thinkingmachines/Inkling-2-Mini, un MoE con arquitectura de bucle ("looped MoE"), publicado por Cold-ServeLabs en formato GGUF. El objetivo del ajuste no es mejorar el razonamiento ni el código, sino reducir el denominado "AI slop" en la escritura generada: un adaptador LoRA quirúrgico aplicado únicamente sobre la capa `lm_head` (r=64, alpha=32) que reajusta las preferencias de decodificación hacia un registro de prosa más humano, sin tocar el backbone ni la torre de visión.

El modelo parte de Inkling-2-Mini, con 26.070.390.272 parámetros totales (26B) y 5B activos por token (etiqueta 26B-A5B), y conserva la licencia Apache 2.0 del modelo base. La relevancia de esta versión GGUF radica en que fusiona el adaptador de forma "lossless" en los pesos cuantizados: los tensores no afectados se verifican bit a bit (733 de 734 idénticos) y la cuantización de `output.weight` se eleva a Q8_0 o Q6_K para preservar el efecto del adaptador.

El resultado es un modelo orientado a escritura creativa, correos y prosa cotidiana que reduce el slop compuesto un 17,5% en EQ-Bench CW v3 y aumenta el pase humano "Fakespot" en 25 puntos porcentuales respecto al base, manteniendo un rendimiento casi idéntico en GSM8K e IFEval. Es una pieza interesante para quienes despliegan modelos locales de escritura y quieren evitar el estilo formulaico típico de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped MoE, L06-17 x 3) |
| Parametros totales | 26.070.390.272 (26B) |
| Parametros activos | 5B (etiqueta 26B-A5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL y UD-IQ4_XS (con `output.weight` en Q8_0 y Q6_K respectivamente) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con capas repetidas en bucle: el bloque L06-17 se aplica tres veces, lo que da 26B parámetros totales con solo 5B activos por token. El ajuste de Cold-ServeLabs es un adaptador LoRA de rango 64 y alpha 32 aplicado exclusivamente sobre `lm_head`, es decir, sobre la proyección de salida al vocabulario de 201k tokens. El backbone de atención, los expertos enrutados del MoE y la torre de visión nativa quedan congelados al 100%.

El entrenamiento usó Final-Token Preference Optimization (FTPO), una variante que cancela exactamente el término `log Z`, combinada con Adam con epsilon 1e-4, sobre 167 "pivotes" de AI-slop considerados ultrapuros (tasa de acierto del 0,0319% en prosa humana pre-IA) distribuidos en 35 palabras objetivo. El resultado declarado es un 99,90% de actualización on-target y solo un 0,10% de deriva off-target en el vocabulario, con una `rel_delta_fro` de 0,00275. La fusión en GGUF se hace en FP32 (`W_merged = W_bf16 + 0.5 * (B @ A)`) directamente sobre el `output.weight` oficial, con verificación SHA-256 de los tensores no modificados.

## Capacidades

- Generación de texto en registro de prosa humana, con reducción medible de fórmulas y clichés típicos de LLM.
- Escritura creativa: relatos, ensayos, correspondencia epistolar y diálogo multi-escena.
- Redacción profesional cotidiana: correos de trabajo, reseñas, columnas de consejos y comunicados.
- Razonamiento y matemáticas básicas preservadas del base (GSM8K 72,86%).
- Seguimiento de instrucciones verificables preservado (IFEval 90,20%).
- Capacidades de visión nativas del modelo base (torre de visión congelada, no alterada por el ajuste).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada (la model card no menciona etiquetas think para esta variante).

## Casos de uso

- Generación de correos profesionales: el ajuste reduce el slop un 16% en la suite Everyday12 de correos formales, por lo que encaja en asistentes de redacción de email donde el registro formulaico resulta evidente.
- Escritura creativa y narrativa: con una ventana de contexto no especificada pero heredada del base, sirve para relatos largos; en la prueba de estrés de 2.000 palabras reduce el slop un 42% y mejora la diversidad léxica (distinct-4 0,873).
- Contenido editorial y blogging: para artículos, ensayos y columnas donde se busca un tono menos "generado por IA" y más cercano a prosa humana verificada con Fakespot.
- Reseñas y contenido de producto: en la suite OOD-80 de reseñas y textos cotidianos alcanza un 30% de pase humano frente al 23,8% del base.
- Despliegue local en estaciones de trabajo: al estar en GGUF, se puede ejecutar con llama.cpp u Ollama en hardware de consumo con las cuantizaciones de 15,73 GB y 17,63 GB.
- Prototipado de asistentes conversacionales: la naturaleza MoE con 5B activos reduce el coste de inferencia frente a un denso de 26B, adecuado para entornos con presupuesto de GPU limitado.
- Fine-tuning posterior sobre escritura de marca: al ser Apache 2.0 y disponer del LoRA original de 52 MB, se puede recombinar o reentrenar el adaptador sin tocar el backbone.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Mimic-Human v2 | Delta |
|---|---:|---:|---:|
| EQ-Bench Creative Writing v3 (n=32) | 54,34 | 52,54 | -1,80 |
| EQ-Bench CW v3 Fakespot human pass | 46,9% | 71,9% | +25,0 pp |
| EQ-Bench CW v3 AI Slop Composite | 9,98 | 8,23 | -17,5% |
| GSM8K-1319 (T=0,0) | 71,49% | 72,86% | +1,37 pp |
| IFEval-541 (T=0,6) | 91,50% | 90,20% | -1,30 pp |
| SVD off-target spillover | 0,00% | 0,10% | 940x más limpio que v1 |
| Estrés de 2.000 palabras (n=8) | slop 0,43 | slop 0,25 | -42% |
| OOD-80 prosa cotidiana | Fakespot 23,8% | Fakespot 30,0% | +6,2 pp |
| Everyday12 correos formales | slop 9,51 | slop 7,99 | -16,0% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 16-18 GB para los ficheros GGUF completos (15,73 GB IQ4_XS y 17,63 GB Q4_K_XL), más overhead de contexto KV.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_XL con contexto moderado; A100 40 GB o H100 para contextos largos y mayor paralelismo.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB con offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF (el tag `endpoints_compatible` sugiere integración con endpoints tipo TGI o vLLM en modo GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; al ser MoE con 5B activos, el coste por token es inferior al de un denso de 26B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Inkling-2-Mini-Mimic-Human | 26B totales / 5B activos | no disponible | Apache 2.0 | Escritura anti-slop |
| Inkling-2-Mini (base) | 26B totales / 5B activos | no disponible | Apache 2.0 | Propósito general |
| Mimic-Human LoRA | adaptador de 52 MB | heredado del base | Apache 2.0 | Adaptador reutilizable |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada para establecer una comparativa cuantitativa con otros modelos de escritura.

## Limitaciones y advertencias

- El ajuste solo modifica `lm_head`; no corrige sesgos ni conocimiento factual del backbone, que permanece intacto.
- El modelo base puede alucinar; el adaptador no incluye mecanismos de verificación factual.
- El objetivo declarado es reducir slop en inglés; no hay información sobre rendimiento en castellano ni sobre idiomas soportados.
- La longitud de contexto no está especificada en la información disponible; conviene verificar la del modelo base antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dominios sensibles.
- El adaptador está entrenado sobre 35 palabras de slop; puede no generalizar a otros registros formulaicos no cubiertos.
- La cuantización IQ4_XS usa Q6_K para `output.weight`, lo que introduce una ligera pérdida (coseno 0,999920) frente a Q4_K_XL (1,000041); para máxima fidelidad al adaptador, preferir Q4_K_XL.
- La model card cita modelos de referencia (Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Neon) que no se han podido verificar de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA original: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Write-up metodológico (EN): https://coldservelabs.com/research/mimic-human
- Write-up metodológico (JA): https://coldservelabs.com/ja/research/mimic-human
