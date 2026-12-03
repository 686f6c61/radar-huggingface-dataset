# faizanamir/scoregap-qwen3-1.7b-cvss

## Resumen

ScoreGap es un ajuste fino (LoRA fusionado) del modelo Qwen3-1.7B de Alibaba, desarrollado por faizanamir en el contexto del Qwen Local Hackathon 2026. Su proposito es leer la descripcion de una vulnerabilidad y redactar el vector base CVSS v3.1 que los analistas del NVD de NIST asignarian con mayor probabilidad, ademas de un identificador CWE. El modelo no calcula la puntuacion: genera las letras del vector y es codigo Python quien valida y computa el score final.

El modelo resulta relevante porque, desde abril de 2026, NIST solo puntua aproximadamente 1 de cada 10 CVEs nuevas. ScoreGap cubre ese hueco de forma offline, pensado para ejecutarse en un portatil o en redes aisladas. Con 1.720.574.976 parametros, se distribuye como GGUF Q4_K_M (1.107.408.864 bytes) y como adaptador PEFT sobre Qwen3-1.7B.

La propuesta de valor es la especializacion: frente al Qwen3-1.7B sin ajustar, que acierta el vector exacto solo el 2,4% de las veces, ScoreGap alcanza el 55,5% en un test de 2.000 CVEs de 2026 nunca vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador PEFT sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador y base), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre el se aplica un ajuste fino con LoRA mediante Unsloth, y el adaptador resultante se fusiona en los pesos base antes de convertirlo a GGUF con llama.cpp (build 12359) y cuantizarlo a Q4_K_M. El chat template embebido lleva el modo de razonamiento (thinking) desactivado.

El entrenamiento emplea 80.000 filas de datos, con etiquetas tomadas de los vectores CVSS v3.1 propios del NVD. El repositorio incluye `run.json` con la configuracion exacta, la curva de perdida, las versiones de software y los hashes de los datos. El conjunto de evaluacion (2.000 CVEs de 2026) se congelo antes del entrenamiento para garantizar que ningun ejemplo de test estuviera en los datos de entrenamiento.

## Capacidades

- Generacion de vectores base CVSS v3.1 (AV, AC, PR, UI, S, C, I, A) a partir de descripciones de vulnerabilidad en texto libre.
- Asignacion de CWE (Common Weakness Enumeration), con soporte para el valor "NVD-CWE-noinfo" cuando la debilidad no es determinable.
- Salida estructurada en JSON con los campos `vector` y `cwe`, validable por codigo posterior.
- Calibracion de confianza por metrica: el modelo reporta confianza por cada componente del vector.
- Ejecucion offline en CPU o GPU de consumo mediante llama.cpp.
- Capacidad bilingue limitada al ingles (idioma de las descripciones del NVD).
- No soporta tool calling ni agentes multi-paso; su tarea es de extraccion y clasificacion estructurada.

## Casos de uso

- Triaje de vulnerabilidades: dada la lista de CVEs nuevas de un escaner sin puntuacion de NIST, ScoreGap redacta un vector borrador para cada una, permitiendo ordenarlas y revisar primero las metricas de baja confianza.
- Segunda opinion sobre la puntuacion de un proveedor: en los CVEs de test, la severidad del proveedor fue inferior a la de NIST el 44,9% de las veces, por lo que el modelo sirve para detectar discrepancias.
- Redaccion de avisos y informes: genera el vector de un advisory no publicado o de un hallazgo de pentest sin enviar detalles confidenciales a un servicio en la nube.
- Redes restringidas: despliegue en bancos, telecomunicaciones, gobierno o redes air-gapped, incluso solo con CPU.
- Formacion: estudio practico de CVSS mediante explicaciones por metrica comparadas con las respuestas reales de NIST.
- Enriquecimiento de pipelines de gestion de vulnerabilidades: integracion en flujos que necesitan un vector preliminar antes de la revision humana.

## Benchmarks y rendimiento

Resultados sobre 2.000 CVEs de NIST de 2026 (posteriores al entrenamiento), medidos con el GGUF Q4_K_M en llama.cpp sobre un Apple M1 Pro, mismo prompt y decodificacion greedy. Intervalos de confianza al 95% por bootstrap.

| Sistema | Vector exacto | Banda de severidad | Media por metrica | CWE (n=572) |
|---|---|---|---|---|
| ScoreGap (este modelo) | 55,5% [53,2–57,5] | 69,9% | 89,6% | 69,2% |
| TF-IDF + regresion logistica (mismas 80k filas) | 46,2% | 66,1% | 87,8% | 70,5% |
| Qwen3-1.7B sin ajustar | 2,4% | 23,6% | 39,0% | 1,9% |
| Qwen3-1.7B + 8 ejemplos recuperados | 27,0% | 49,2% | 77,6% | 39,7% |
| Qwen3-4B + 4 ejemplos | 19,1% | 35,5% | 72,1% | 13,6% |
| Vector del proveedor (923 CVEs) | 6,7% | 43,3% | 77,9% | — |

Ganancias emparejadas: +53,1 puntos de vector exacto sobre el modelo base (IC 95% +51,0 a +55,0) y +9,2 (+7,5 a +11,2) sobre TF-IDF con las mismas filas. El 95,7% de los CVEs queda dentro de una banda de severidad de NIST, con error absoluto medio de puntuacion de 0,77. Error de calibracion esperado de 0,023 en validacion de 2025; cuando todas las metricas tienen confianza ≥ 0,9 (25,5% de los CVEs), el vector exacto acierta el 90,7% de las veces.

## Requisitos de hardware

- VRAM estimada: unos 1,1 GB para el GGUF Q4_K_M en inferencia.
- Cabe en cualquier GPU de consumo con 2 GB o mas (GTX 1650, RTX 3050, RTX 4090 sobrada).
- Funciona solo con CPU; el benchmark de velocidad del repositorio se ejecuto en un Apple M1 Pro.
- Despliegue mediante llama.cpp (`llama-server` con `--jinja -c 4096 --cache-ram 0`), compatible con endpoints tipo OpenAI.
- Latencia y throughput: datos disponibles en `evaluation/r3a_q4km.json` del repositorio; no se detallan cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vector exacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScoreGap (Qwen3-1.7B + LoRA) | 1,72B | 4096 | 55,5% | Apache-2.0 | GGUF + adaptador |
| Qwen3-1.7B sin ajustar | 1,72B | 4096 (recomendado) | 2,4% | Apache-2.0 | safetensors/GGUF |
| Qwen3-4B + 4 ejemplos | 4B | no disponible | 19,1% | Apache-2.0 | safetensors/GGUF |
| TF-IDF + regresion logistica | no aplica | no aplica | 46,2% | no aplica | modelo clasico |

## Limitaciones y advertencias

- No es un escaner: no descubre vulnerabilidades, solo redacta vectores a partir de descripciones existentes.
- No produce puntuaciones oficiales de NIST; son borradores para revision humana.
- CVSS base ignora explotacion real y valor del activo; debe combinarse con KEV, EPSS y contexto propio.
- Solo ingles: las descripciones en otros idiomas pueden degradar el rendimiento.
- Errores de metrica concretos: en el ejemplo CVE-2026-59275 asigno PR:N donde NIST puso PR:H, resultando 7,5 HIGH en lugar de 4,9 MEDIUM.
- En CWE, TF-IDF supera ligeramente al modelo (70,5% vs 69,2%).
- Contexto limitado a 4096 tokens; descripciones muy largas pueden truncarse.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las puntuaciones en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faizanamir/scoregap-qwen3-1.7b-cvss
- Codigo, app y evaluacion completa: https://github.com/faizanamer123/scoregap
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
