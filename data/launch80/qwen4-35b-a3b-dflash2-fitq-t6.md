# Launch80/Qwen4-35B-A3B-DFlash2-FITQ-t6

## Resumen

Qwen4-35B-A3B-DFlash2-FITQ-t6 es un modelo borrador (drafter) para decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario Launch80 sobre el modelo base incoai/Qwen4-35B-A3B-DFlash2, y se distribuye en el formato FITQ 1.0 con cuantizacion de trellis de 6 bits (t6). Su funcion es proponer tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica despues, acelerando la generacion sin alterar la distribucion final de salida.

El artefacto ocupa 469 MB en disco (0.437 GiB de pesos en GPU) y esta disenado para emparejarse con el pack objetivo Launch80/Qwen4-35B-A3B-FITQ dentro del motor de inferencia Saber Engine, con soporte nativo de tensor parallelism TP=1 a TP=16. Segun la model card, alcanza una tasa de aceptacion de entre 3.8 y 5.4 tokens por actualizacion en dominios de codigo, JSON, matematicas y resumen, con un coste adicional inferior a 0.5 GiB de VRAM.

La relevancia de esta publicacion es practica: demuestra un flujo reproducible de cuantizacion de drafters con verificacion criptografica de pesos y un rendimiento medido sobre hardware AMD ROCm/RDNA4 (dos Radeon AI PRO R9700). No es un modelo para uso directo via `transformers`, sino una pieza de infraestructura de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (D-Flash 2) sobre base Qwen4 MoE; formato FITQ 1.0 con lineales en trellis t6 |
| Parametros totales | No disponible (el repo pesa 469 MB en t6; el modelo base es 35B-A3B) |
| Parametros activos | No disponible para el drafter; el modelo base es 3B activos (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | t6 (trellis de 6 bits) en 36 matrices lineales; 45 tensores en precision exacta; escalas FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ 1.0 (drafter), fichero `drafter.fitq` |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa construido sobre incoai/Qwen4-35B-A3B-DFlash2 mediante la herramienta FITQ v1.0.3 en modo `drafter`. El proceso ancla el borrador al pack objetivo Launch80/Qwen4-35B-A3B-FITQ (con `config_sha256=14f1a7430d1af641`) para garantizar compatibilidad de cabeceras y eliminar sobrecoste en la verificacion. La receta aplica cuantizacion t6 solo a las proyecciones `fc`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con `rot_in_max = 128`, dejando el resto de tensores en precision exacta.

El resultado son 117 tensores verificados (45 exactos, 36 empaquetados, 36 de signos), con 96.768 escalas FP16 comprobadas como finitas. El recibo de verificacion incluye SHA-256 del fichero (`970156c5...a10084e`) y de los pesos (`744fca3f...e90d7c3`). La innovacion principal es la combinacion de trellis de 6 bits con anclaje directo al objetivo, que preserva alta tasa de aceptacion con un incremento de VRAM inferior a 0.5 GiB. No se documentan datos de entrenamiento, numero de tokens ni fases de RLHF/DPO, ya que se trata de un proceso de cuantizacion, no de entrenamiento.

## Capacidades

- Decodificacion especulativa: propone entre 3.8 y 5.4 tokens candidatos por actualizacion en codigo, JSON, matematicas y resumen.
- Aceleracion de inferencia: pensado para emparejarse con el pack objetivo Qwen4-35B-A3B-FITQ en Saber Engine.
- Soporte nativo de tensor parallelism: TP=1, TP=2, TP=4, TP=8 y TP=16.
- Compatibilidad con hardware AMD ROCm/RDNA4 (validado en Radeon AI PRO R9700).
- No es un modelo generativo autonomo: no soporta tool calling, agentes ni vision por si mismo; hereda las capacidades del objetivo a traves del proceso de verificacion.
- Idiomas: no disponible de forma explicita; depende del modelo base.

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar el par objetivo+drafter en Saber Engine para servir Qwen4-35B-A3B con decodificacion especulativa, reduciendo la latencia por token en entornos de produccion.
- Generacion de codigo asistida: usar la alta tasa de aceptacion en dominios de codigo (hasta 5.4 tokens/actualizacion) para autocompletado o generacion en IDE con menor coste por token generado.
- Pipelines de JSON estructurado: aprovechar la aceptacion elevada en salidas JSON para APIs que devuelven objetos tipados con baja latencia.
- Razonamiento matematico en lote: acelerar la generacion de cadenas de razonamiento donde la verificacion especulativa mantiene la distribucion del modelo objetivo.
- Resumen de documentos largos: beneficiarse de la aceptacion en tareas de resumen para reducir el tiempo total de generacion en flujos batch.
- Despliegue multi-GPU en AMD: usar TP=2/4/8/16 sobre Radeon AI PRO R9700 para escalar throughput agregado (861.9 tok/s a concurrencia 8 segun la card).
- Laboratorio de investigacion en decodificacion especulativa: servir como referencia reproducible (receta FITQ y recibo de verificacion) para estudiar el impacto de la cuantizacion t6 en la tasa de aceptacion.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son de throughput y latencia, no de calidad en benchmarks academicos:

| Metrica | Valor | Configuracion |
|---|---|---|
| Tokens por actualizacion (aceptacion) | ~3.8-5.4 | Codigo, JSON, matematicas, resumen |
| Decodificacion single-stream | ~395-445 tok/s | 2x Radeon AI PRO R9700, TP=2 |
| Latencia p50 por actualizacion | 10.2-10.5 ms | 2x Radeon AI PRO R9700, TP=2 |
| Throughput agregado | 861.9 tok/s | Concurrencia 8, TP=2 |
| VRAM adicional del drafter | < 0.5 GiB | Pesos 0.437 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: 0.437 GiB de pesos en GPU; menos de 0.5 GiB adicionales sobre el objetivo.
- VRAM total: depende del pack objetivo Qwen4-35B-A3B-FITQ (no especificada en la informacion disponible).
- GPU validadas: 2x Radeon AI PRO R9700 (ROCm, RDNA4) en TP=2.
- GPU recomendadas: hardware AMD con soporte ROCm/RDNA4; el soporte en NVIDIA no se menciona en la card.
- Cabe en GPU consumer: no confirmado; el drafter es pequeno, pero el objetivo de 35B-A3B requiere hardware de gama alta.
- Despliegue: exclusivamente Saber Engine (`tools/serve_qwen4.sh`); no compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 10.2-10.5 ms p50 por actualizacion y 395-445 tok/s single-stream en la configuracion TP=2 citada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros drafters FITQ o de decodificacion especulativa comparables con parametros, contexto y licencia verificables.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el pack objetivo Launch80/Qwen4-35B-A3B-FITQ y el motor Saber Engine; no funciona con `transformers` estandar.
- Dependencia de version: anclado a FITQ v1.0.3 y a un `config_sha256` concreto del objetivo; cambios en el pack objetivo pueden romper la compatibilidad.
- Sin datos de calidad: no hay benchmarks academicos publicados; el rendimiento medido es solo de latencia y throughput.
- Riesgo de alucinacion: heredado del modelo objetivo, no evaluado de forma independiente para este drafter.
- Idiomas y sesgos: no documentados; dependen del modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero el cumplimiento debe verificarse tambien en el modelo base y en las dependencias (Saber Engine, FITQ).
- Hardware limitado: validado solo en AMD ROCm/RDNA4; el comportamiento en otras plataformas no esta documentado.
- Sin descargas ni likes: publicacion muy reciente (diciembre de 2026) sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Launch80/Qwen4-35B-A3B-DFlash2-FITQ-t6
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Pack objetivo: https://huggingface.co/Launch80/Qwen4-35B-A3B-FITQ
- Saber Engine: https://github.com/GGZ14/saber-engine
- FITQ: https://github.com/Morrowmake/fitq
