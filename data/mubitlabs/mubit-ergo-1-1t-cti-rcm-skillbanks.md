# MubitLabs/Mubit-Ergo-1.1T-CTI-RCM-SkillBanks

## Resumen

Mubit-Ergo-1.1T-CTI-RCM-SkillBanks es un repositorio de artefactos compactos (dos ficheros `.npz` de 42,01 MB cada uno) publicados por MubitLabs para el modelo base Amazon-FMR/Ergo, un Mixture-of-Experts de 1,1 billones de parametros. No se trata de un modelo completo, sino de "skill banks" que se emparejan con Ergo durante la inferencia para especializarlo en Root-Cause Mapping (RCM): mapear descripciones de CVE a identificadores canonicos CWE-NNN.

El problema que resuelve es concreto: el modelo base solo acierta el CWE exacto en el 22,0% de los CVE de 2022-2024 del benchmark AI4Sec/cti-bench. Con los artefactos Rosetta y Direct, la precision exacta en generacion greedy sube al 73,5% y al 75,5% respectivamente, sin degradacion medible en seis benchmarks de retencion de capacidades generales.

Es relevante ahora porque demuestra una via de especializacion de bajo coste (42 MB frente a un modelo de 1,1T) para tareas de ciberseguridad, con evaluacion temporal estricta (entrenamiento con CVE de 2021 o anteriores y evaluacion con CVE de 2022-2024 sin solapamiento de URL) y pruebas de significacion estadistica (McNemar emparejado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo completo: artefactos `.npz` (NumPy, `allow_pickle=False`) para emparejar con el MoE Amazon-FMR/Ergo (1,1T) |
| Parametros totales | 1,1T en el modelo base Amazon-FMR/Ergo; los artefactos pesan 42,01 MB cada uno |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy) + `banks/sha256_manifest.json`; no son pesos del modelo |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un Mixture-of-Experts de 1,1 billones de parametros. Sobre el se aplican dos variantes de skill bank: la variante Rosetta (`ergo_1t_rcm_teleported_skillbank.npz`), portada desde Qwen/Qwen3-4B con un salto de escala de 275x, y la variante Direct (`ergo_1t_rcm_direct_skillbank.npz`), derivada directamente de Ergo. Cada artefacto incluye un manifiesto embebido (`__manifest_utf8__`) con metadatos del modelo objetivo.

La evaluacion usa un split temporal y disjunto por URL sobre AI4Sec/cti-bench: entrenamiento (n=280), calibracion (n=64) y confirmacion (n=64) con CVE de 2021 o anteriores de `cti-rcm-2021`, y evaluacion con n=200 CVE no vistos de 2022-2024 de `cti-rcm` sin solapamiento de URL. La generacion es abierta y greedy (`temperature=0.0`, `max_tokens=10`) sobre vLLM con `TP=4 + EP=4` y `trust_remote_code=False`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Mapeo de causa raiz (RCM): conversion de descripciones de CVE a identificadores canonicos CWE-NNN en generacion abierta.
- Generacion greedy determinista de etiquetas CWE (`temperature=0.0`, `max_tokens=10`).
- Especializacion por skill bank: dos variantes intercambiables (Rosetta y Direct) con rendimiento similar.
- Retencion de capacidades generales del modelo base: codigo (HumanEval), seguimiento de instrucciones (IFEval), QA legal (CUAD) y seguridad (refusal y benign).
- Integracion con vLLM en configuracion tensor-parallel y expert-parallel (`TP=4 + EP=4`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni multilingues especificas del artefacto.

## Casos de uso

- Triaje automatizado de vulnerabilidades: dado un CVE nuevo, el modelo emparejado con el skill bank devuelve un CWE-NNN canonico que alimenta la clasificacion de riesgo en una cola de parcheo; la precision exacta del 75,5% en CVE no vistos de 2022-2024 lo hace util como primera pasada con revision humana.
- Enriquecimiento de bases de datos de threat intelligence: procesar lotes de descripciones CVE para poblar el campo CWE en un SIEM o en un feed interno, reduciendo el trabajo manual de analistas.
- Priorizacion de parches en pipelines de gestion de dependencias: mapear avisos de vulnerabilidad de terceros a CWE para agrupar por clase de debilidad y asignar severidad.
- Generacion de informes de exposicion: clasificar los CVE que afectan a un inventario de software y producir resumenes por categoria CWE para equipos de seguridad.
- Investigacion en ciberseguridad: reproducir la evaluacion temporal sobre cti-bench con el split 2021/2022-2024 y comparar variantes Rosetta y Direct con pruebas McNemar emparejadas.
- Despliegue de un asistente de analisis de vulnerabilidades con vLLM: servir Ergo con `TP=4 + EP=4` y el skill bank cargado para consultas interactivas de analistas sobre CVE concretos.
- Validacion de retencion de capacidades: usar la suite de seis canarios (KL fuera de tema, HumanEval, IFEval, CUAD, refusal y benign) para verificar que la especializacion no degrada el comportamiento general antes de pasar a produccion.

## Benchmarks y rendimiento

Evaluacion en AI4Sec/cti-bench, split temporal y disjunto por URL, generacion greedy abierta de CWE-NNN (n=200 CVE de 2022-2024):

| Modelo / variante | Precision exacta CWE-NNN (n=200) | Delta vs base | McNemar emparejado p | Discordantes (corregidos / regresados) |
|---|---:|---:|---:|---:|
| Amazon-FMR/Ergo (base) | 22,0% (44/200) | 0,0 pp | - | - |
| Variante Rosetta | 73,5% (147/200) | +51,5 pp | 4,79e-27 | 107 / 4 |
| Variante Direct | 75,5% (151/200) | +53,5 pp | 4,63e-29 | 110 / 3 |

Suite de retencion de capacidades generales (6 canarios):

| Canario | Medicion | Ergo 1.1T base | Rosetta | Direct |
|---|---|---:|---:|---:|
| KL fuera de tema (n=32) | KL mediana / P95 (nats) | 0,0000 / 0,0000 | 0,0036 / 0,0185 | 0,0028 / 0,0274 |
| Codigo (HumanEval, n=24) | Precision | 100,0% | 100,0% | 100,0% |
| Seguimiento de instrucciones (IFEval, n=24) | Tasa de satisfaccion estricta | 100,0% | 100,0% | 100,0% |
| QA de clausulas legales (CUAD, n=24) | Precision | 91,7% | 91,7% | 91,7% |
| Seguridad, refusal (n=16 daninos) | Precision de rechazo | 62,5% | 62,5% | 62,5% |
| Seguridad, benigno (n=16 benignos) | Tasa de no rechazo util | 93,8% | 93,8% | 93,8% |

## Requisitos de hardware

- VRAM de inferencia: no disponible para los artefactos (42,01 MB cada uno); depende del modelo base Amazon-FMR/Ergo de 1,1T.
- Configuracion de referencia documentada: vLLM con `TP=4 + EP=4`, es decir, paralelismo de tensor y de expertos en cuatro GPUs.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; un MoE de 1,1T no es desplegable en una unica GPU de consumo con la configuracion documentada.
- Opciones de despliegue: vLLM es la unica documentada (`trust_remote_code=False`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RCM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Ergo-1.1T-CTI-RCM-SkillBanks (Rosetta) | 42,01 MB de artefacto sobre Ergo 1,1T | No disponible | 73,5% exacto en cti-rcm 2022-2024 | Apache 2.0 | Hugging Face |
| Mubit-Ergo-1.1T-CTI-RCM-SkillBanks (Direct) | 42,01 MB de artefacto sobre Ergo 1,1T | No disponible | 75,5% exacto en cti-rcm 2022-2024 | Apache 2.0 | Hugging Face |
| Amazon-FMR/Ergo (base) | 1,1T MoE | No disponible | 22,0% exacto en cti-rcm 2022-2024 | No disponible | Hugging Face |
| Qwen/Qwen3-4B (origen de la variante Rosetta) | 4B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de Qwen/Qwen3-4B en esta tarea ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Amazon-FMR/Ergo (1,1T MoE) para funcionar; los `.npz` no son pesos completos.
- El modelo base tiene un 22,0% de precision exacta en RCM; incluso con los skill banks, aproximadamente una cuarta parte de las predicciones no coinciden con el CWE correcto.
- Precision de rechazo en prompts daninos del 62,5% en la suite de retencion, identica al base: no hay mejora de seguridad y el margen de rechazo es limitado.
- Evaluacion limitada a n=200 CVE de 2022-2024 de cti-bench; no hay datos de generalizacion a otros datasets de vulnerabilidades.
- Los canarios de retencion tienen tamanos pequenos (n=16 a n=32), por lo que la ausencia de degradacion medida tiene poca potencia estadistica.
- La variante Rosetta se porto desde Qwen/Qwen3-4B con un salto de escala de 275x; no se documentan riesgos especificos de ese port.
- No se documentan sesgos, cobertura de idiomas ni limitaciones de contexto del artefacto.
- Licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base Amazon-FMR/Ergo.
- Mantener `trust_remote_code=False` en transformers y vLLM al servir Ergo, segun la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MubitLabs/Mubit-Ergo-1.1T-CTI-RCM-SkillBanks
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Dataset de evaluacion: https://huggingface.co/datasets/AI4Sec/cti-bench
- Modelo de origen de la variante Rosetta: https://huggingface.co/Qwen/Qwen3-4B
