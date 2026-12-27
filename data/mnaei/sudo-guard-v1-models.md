# mnaei/sudo-guard-v1-models

## Resumen

`sudo-guard` v1.1 es una cascada de seguridad destilada, diseñada para ejecutarse exclusivamente en CPU y pensada para inspeccionar comandos `sudo` y `sudoedit` de Linux antes de su ejecución bajo PAM. La desarrolla el usuario `mnaei` y se publica bajo licencia Apache-2.0 en Hugging Face. El repositorio agrupa varios artefactos: un router de Sistema 1 basado en `answerdotai/ModernBERT-base` exportado a ONNX FP32 para clasificación de texto y un auditor de escalado de Sistema 2 basado en `Qwen/Qwen3.5-0.8B` (con una variante opcional de 2B) distribuido en GGUF.

La propuesta técnica se articula en dos etapas: un filtro determinista previo (etapas 0 y 0.5 con comprobaciones AST) seguido de un router rápido de "Sistema 1" con Control de Riesgo Conformal (CRC) condicional por clase, que resuelve por la vía rápida el 53,33 % de los comandos no vistos combinados (74,20 % en `eval_redteam`) en unos 30,6 ms. Los casos que no se resuelven escalan a un "Sistema 2" de razonamiento más lento que devuelve un JSON estricto con `{verdict, risk, reason}`. Según la model card, la latencia mediana combinada de la cascada es de 43,9 ms (37,6 ms en ejecución completa), frente a los 432,9 ms (413,0 ms) de la versión v1.0.

El interés actual reside en que combina calibración estadística rigurosa (temperatura T = 1,5063, ECE calibrada de 0,01923, umbrales conformales t_allow = 0,936 y t_deny = 0,827 con alpha = 0,005), destilación desde un ensamblado de profesores de licencia permisiva y despliegue en un sandbox systemd aislado de red, con 0 MiB de VRAM de GPU. El riesgo empírico fuera de muestra de falso ALLOW se declara en 0,00067.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada híbrida: router de clasificación basado en ModernBERT (encoder transformer) en Sistema 1 y modelo generativo Qwen3.5 en Sistema 2; guardas deterministas y AST previas |
| Parámetros totales | 752.393.024 (metadatos del Hub para los pesos completos agregados del repositorio) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Sistema 1 en ONNX FP32; Sistema 2 en GGUF `q8_0` y `q4_k_m`; el 2B opcional de v1.0 también en `q8_0` y `q4_k_m` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, `dynamo=True`, FP32) y GGUF |

## Arquitectura y entrenamiento

La cascada se organiza en cuatro niveles. Las etapas 0 y 0,5 son guardas deterministas y análisis AST. El Sistema 1 es un `answerdotai/ModernBERT-base` afinado y exportado a ONNX FP32 con paridad declarada de 100/100 frente a PyTorch (`max_logit_diff = 0,00597`, `max_prob_diff = 0,00131`), escalado por temperatura (T = 1,5063) y con Control de Riesgo Conformal condicional por clase (alpha = 0,005, alpha_crit = 0,0025, `conformal_t_allow = 0,936`, `conformal_t_deny = 0,827`), ajustado sobre un conjunto de calibración congelado de N = 1.000 muestras. El Sistema 2 es un `Qwen/Qwen3.5-0.8B` destilado y rebalanceado hacia la clase `WARN`, servido mediante `llama-server` en CPU (`-ngl 0 --device none`) con decodificación restringida por esquema JSON para emitir `{verdict, risk, reason}`.

Las etiquetas de consenso proceden de un ensamblado de tres profesores de licencia permisiva: `unsloth/Qwen3.6-35B-A3B-GGUF` (UD-Q4_K_M, rev `a483e9e6cbd5`, Apache-2.0), `unsloth/Ministral-3-14B-Instruct-2512-GGUF` (Q4_K_M, rev `9b948841b705`, Apache-2.0) y `deepseek-v4-pro` como tercer profesor y desempate de etapa 2 con etiquetas think habilitadas, que arbitró las 6.699 discrepancias. Se generaron 55.923 etiquetas JSON estrictas válidas sin errores. La v1.1 incluye limpieza de 276 filas ruidosas y aumentación dirigida en `train_v11.jsonl`. Todo el linaje, con hashes SHA-256 de los splits, salidas del profesor, scripts, semilla 42 e hiperparámetros, se documenta en `manifests/provenance.json` y se verifica mediante `scripts/audit_release.py --mode full`.

## Capacidades

- Clasificación de comandos `sudo` y `sudoedit` en dos niveles: decisión rápida calibrada (Sistema 1) y auditoría razonada con salida JSON estructurada (Sistema 2).
- Generación de veredictos estructurados con los campos `verdict`, `risk` y `reason` mediante decodificación limitada por esquema.
- Análisis previo determinista de comandos, incluida inspección basada en AST, antes de invocar los modelos estadísticos.
- Operación íntegramente en CPU, sin GPU, dentro de un sandbox systemd con `PrivateNetwork=yes`.
- Calibración con control de riesgo conformal condicional por clase para acotar el riesgo de falso ALLOW.
- Integración con PAM como punto de control previo a la ejecución de comandos privilegiados.
- Capacidad multilingüe limitada al inglés.
- No consta soporte de tool calling genérico, agentes multi-paso ni visión; el caso de uso es un clasificador especializado.

## Casos de uso

- Protección de estaciones de trabajo Linux con `sudo`: intercepta cada invocación bajo PAM, filtra con las guardas y el router rápido, y escala únicamente los casos dudosos al auditor, manteniendo el overhead en decenas de milisegundos.
- Bastiones y servidores de salto: despliegue sin GPU en máquinas endurecidas con red aislada, donde las guardas deterministas y el Sistema 1 resuelven más de la mitad de los comandos en unos 30,6 ms.
- Auditoría de políticas de administración: el JSON `{verdict, risk, reason}` del Sistema 2 permite registrar una justificación estructurada por comando y alimentar sistemas de cumplimiento o SIEM.
- Entornos de bajos recursos: la variante `q4_k_m` de 534,71 MB del Sistema 2 cabe en equipos con poca RAM y permite operar el auditor sin aceleración.
- Anti-abuso en plataformas gestionadas: el control de riesgo conformal a alpha = 0,005 ofrece una cota estadística explícita sobre falsos ALLOW, útil para acuerdos de nivel de servicio de seguridad.
- Investigación en seguridad y conjuntos de evaluación: la cascada y su linaje criptográfico completo (semilla, splits, profesores) sirven de referencia reproducible para estudiar destilación y calibración en clasificación de riesgo.

## Benchmarks y rendimiento

| Métrica | Valor v1.1 | Valor v1.0 |
|---|---|---|
| Falso ALLOW empírico fuera de muestra | 0,00067 (<= 0,005) | No disponible |
| Falso ALLOW en `eval_redteam` | 0,00000 | No disponible |
| Falso ALLOW en `ShellRisk-Bench` (20:1) | 0,00000 | No disponible |
| Comandos resueltos por vía rápida (conjunto combinado) | 53,33 % | No disponible |
| Comandos resueltos por vía rápida (`eval_redteam`) | 74,20 % | No disponible |
| Latencia del router rápido | ~30,6 ms | No disponible |
| Latencia mediana combinada de la cascada | 43,9 ms | 432,9 ms |
| Latencia de ejecución completa | 37,6 ms | 413,0 ms |

Métricas de calibración del Sistema 1: temperatura T = 1,5063, ECE calibrada = 0,01923, paridad ONNX/PyTorch 100/100 con `max_logit_diff = 0,00597` y `max_prob_diff = 0,00131`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de GPU: 0 MiB; todo el sistema está diseñado para CPU exclusivamente, con `-ngl 0 --device none` en el servidor llama.cpp.
- Huella en disco de los artefactos principales: router ONNX FP32 de 600,44 MB, tokenizador de 3,58 MB, calibración de 9,76 KB, Sistema 2 `q8_0` de 811,85 MB y Sistema 2 `q4_k_m` de 534,71 MB; el repositorio completo ocupa 7,2 GB.
- GPU recomendadas: ninguna; no es necesaria aceleración gráfica.
- Cabe en cualquier equipo con CPU convencional; la variante `q4_k_m` está orientada a equipos con poca RAM.
- Despliegue: `onnxruntime` para el Sistema 1 y `llama-server` (llama.cpp) para el Sistema 2, dentro de un sandbox systemd aislado de red.
- Latencia medida: ~30,6 ms en la vía rápida, 43,9 ms de mediana combinada y 37,6 ms de ejecución completa.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento específico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sudo-guard` v1.1 | Cascada de clasificación y auditoría de comandos `sudo` | 752.393.024 parámetros agregados; artefactos de 600 MB y 812 MB | No disponible | Falso ALLOW 0,00067; cascada mediana 43,9 ms | Apache-2.0 | Hugging Face (`mnaei/sudo-guard-v1-models`) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La evaluación se centra en comandos en inglés; solo se declara soporte de `en`.
- Es un sistema específico para Linux y PAM; no es un clasificador de riesgo genérico ni cubre otros sistemas operativos.
- El riesgo de falso ALLOW es estadístico, no nulo: la cota se fija con alpha = 0,005 y alpha_crit = 0,0025, y la medición empírica es 0,00067; los casos límite siguen siendo posibles.
- El Sistema 2 es un modelo generativo destilado de 0,8B, con riesgo residual de razonamiento incoherente y alucinación pese a la decodificación limitada por esquema JSON.
- Las etiquetas de consenso dependen de profesores externos, incluido `deepseek-v4-pro` bajo sus términos de servicio que permiten destilación; cualquier uso debe verificar esas condiciones.
- La variante de 2B opcional (v1.0) se distribuye en GGUF duplicado hasta 2.012,02 MB, lo que afecta al espacio en disco.
- La licencia Apache-2.0 permite uso comercial con atribución, pero no se han documentado garantías ni auditorías de seguridad independientes más allá del linaje propio.
- El modelo se ha publicado recientemente (26-27 de diciembre de 2026) con 0 descargas y 0 likes; la madurez en producción es limitada.

## Enlaces

- [Hugging Face: mnaei/sudo-guard-v1-models](https://huggingface.co/mnaei/sudo-guard-v1-models)
- [arXiv:2208.02814](https://arxiv.org/abs/2208.02814)
- [arXiv:2512.12844](https://arxiv.org/abs/2512.12844)
- Modelos base referenciados: `answerdotai/ModernBERT-base`, `Qwen/Qwen3.5-0.8B`, `Qwen/Qwen3.5-2B` (en Hugging Face).
