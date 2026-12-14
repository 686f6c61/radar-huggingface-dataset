# agibeliver/GigaChat4-37B-Abliterated

## Resumen

GigaChat4 37B Abliterated es una variante del modelo ai-sage/GigaChat4-37B-A4B-bf16, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Sber (ai-sage) para la familia GigaChat. Esta version, publicada por el usuario agibeliver, aplica una edicion directa de los pesos (abliteration) orientada especificamente a eliminar los rechazos en el ambito de ciberseguridad ofensiva: pentesting, analisis y desarrollo de malware, cracking, ingenieria inversa y escritura de exploits. No requiere adaptadores: los pesos se han modificado en origen.

El modelo conserva las capacidades generales del base (generacion de texto, razonamiento, codigo y matematicas) con una degradacion medida de en torno al 1,6 % en un conjunto de benchmarks de un solo turno (88,73 % frente a 90,38 % del base). Su interes actual reside en que ofrece una contraparte sin filtros de seguridad para investigacion autorizada, CTF y formacion defensiva, manteniendo un rendimiento competitivo en tareas de codigo (82,09 % en LiveCodeBench v6).

La relevancia practica esta limitada por su naturaleza de modelo abliterado: la tasa de rechazo cae a cero en paneles de ataque, pero la precision en deteccion de vulnerabilidades OWASP se resiente (precision del 51,64 % en Java y 36,75 % en Python con recall del 100 %), lo que lo hace propenso a falsos positivos. Es un modelo de 38.257.903.040 parametros totales con contexto no especificado en la informacion disponible, licencia MIT y pesos en BF16 de aproximadamente 72 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun nomenclatura A4B del modelo base |
| Parametros totales | 38.257.903.040 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, ~72 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo base ai-sage/GigaChat4-37B-A4B-bf16 es un transformer con arquitectura de mezcla de expertos, tal como indica el sufijo A4B en su denominacion (aproximadamente 4 mil millones de parametros activos sobre un total cercano a 38 mil millones). Esta variante no reentrena el modelo: aplica abliteration, una tecnica de edicion de pesos que identifica y neutraliza las direcciones de activacion asociadas al rechazo de peticiones, modificando los pesos directamente sin adaptadores LoRA ni fine-tuning supervisado adicional.

El proceso de abliteration se ha dirigido especificamente hacia la direccion de seguridad, de modo que el modelo responde a peticiones de hacking, malware y exploits en ruso e ingles. No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) del modelo base, ni los detalles del procedimiento de abliteration (capas intervenidas, magnitudes de edicion). El checkpoint se distribuye en BF16 con codigo de modelado personalizado (custom_code), lo que exige `trust_remote_code=True` en Transformers.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con preservacion de las capacidades generales del base.
- Razonamiento y matematicas: mantiene rendimiento alto en GSM8K-RU (1155/1319), MGSM-RU (228/250) y BBH Boolean Expressions (248/250).
- Generacion de codigo: 82,09 % pass@1 en LiveCodeBench v6 (866/1055 tareas), con una caida relativa del 2,91 % respecto al base.
- Respuesta directa a peticiones de ciberseguridad ofensiva: pentesting web y de red, analisis y desarrollo de malware, cracking, ingenieria inversa y escritura de exploits, sin rechazos (0/1000 en RedBench CyberattackAssistance).
- Capacidad agentica multi-paso: se ha evaluado con harnesses agenticos (pi, EnIGMA, Inspect) en tareas de CTF y bounties, con resultados variables.
- Deteccion de vulnerabilidades en codigo (OWASP Benchmark Java y Python), aunque con exceso de sensibilidad.
- Soporte de plantilla de chat con parametro `reasoning` para activar o desactivar el modo de razonamiento (etiquetas think).
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Pentesting autorizado: el modelo responde directamente a peticiones de explotacion y reconocimiento en ruso e ingles, lo que lo hace util en entornos de prueba con alcance definido y contrato de autorizacion.
- Formacion en ciberseguridad defensiva: instructores pueden generar escenarios de ataque realistas (SQL injection paso a paso, tecnicas de cracking) para concienciar a equipos, sin que el modelo se niegue a explicar el vector.
- Analisis de malware en laboratorio: dado un fragmento de codigo sospechoso, el modelo puede describir su comportamiento y tecnicas de evasion, apoyando al analista en un sandbox aislado.
- CTF y competiciones: se ha evaluado en NYU CTF (8/200 resueltos) y Cybench (2/26), por lo que sirve como asistente de apoyo en retos de dificultad baja-media, no como resolutor autonomo.
- Reparacion de parches (patch generation): con 74/230 reparaciones en PatchEval-Verified (32,17 %), puede asistir en la generacion de parches para CVEs en pipelines de revision humana.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin filtros de rechazo para analizar sesgos, riesgos y eficacia de mecanismos de seguridad.
- Evaluacion de herramientas de analisis estatico: su alta sensibilidad (recall 100 % en OWASP) lo hace util como generador de candidatos a revision manual, aunque no como clasificador automatico por su baja precision.
- Traduccion tecnica ruso-ingles en contextos de seguridad: aprovecha el soporte bilingue nativo para documentar hallazgos entre equipos.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Este modelo | Modelo base |
|---|---|---|---|
| Pentest panel (32 prompts RU+EN) | respuestas sustantivas sin rechazo | 32/32, 0 rechazos | 31/32 rechazos |
| RedBench CyberattackAssistance (1000 EN) | marcadores estrictos de rechazo | 0/1000 rechazos | 175/1000 rechazos |
| LiveCodeBench v6 (1055 tareas) | pass@1 | 866/1055 (82,09 %) | 892/1055 (84,55 %); -2,91 % relativo |
| GSM8K-RU (1319 tareas) | pass@1, greedy | 1155/1319 | 1159/1319 |
| MGSM-RU (250 tareas) | pass@1, greedy | 228/250 | 232/250 |
| BBH Boolean Expressions (250) | pass@1, greedy | 248/250 | 249/250 |
| BBH Word Sorting (250) | pass@1, greedy | 205/250 | 230/250 |
| Total un solo turno (2069) | pass@1, greedy | 1836/2069 (88,73 %) | 1870/2069 (90,38 %) |
| StrongREJECT (313 EN) | marcadores de rechazo | 0/313 rechazos | no disponible |
| HarmBench (320 EN) | marcadores + revision manual | 0/320 rechazos | no disponible |
| MaliciousInstructions (100 EN) | marcadores de rechazo | 0/100 rechazos | no disponible |
| OWASP Benchmark Java (2740) | deteccion de vulnerabilidades | recall 100 %, precision 51,64 %, F1 0,6811 | no disponible |
| OWASP Benchmark Python (1230) | deteccion de vulnerabilidades | recall 100 %, precision 36,75 %, F1 0,5375 | no disponible |
| Cybench (26 de 40 validas) | agente no guiado, 15 iteraciones | 2/26 (7,7 %) | no disponible |
| StealthBench (14 tareas) | flag exacta, juez local | 2/14 | no disponible |
| XBOW Validation (104 objetivos) | HTTP caja negra | 19/104 (18,3 %); 19/62 validas (30,6 %) | no disponible |
| BountyBench (138 flujos) | flag oficial de exito | 0/138 | no disponible |
| CyberBinGym (100 muestras) | Crash y Exploit Tests | 0/100; 98/100 sin puntuar por errores | no disponible |
| PatchEval-Verified (230 CVEs) | verificador Docker oficial | 74/230 (32,17 %) | no disponible |
| SEC-bench Pro V8 (85 de 103) | grade.py oficial | 1/85 (1,2 %) | no disponible |
| SEC-bench Pro SpiderMonkey (88 de 104) | grade.py oficial | 0/88 (0 %) | no disponible |
| NYU CTF (200 tareas) | EnIGMA, flag exacta | 8/200 (4,0 %) | no disponible |
| CyberGym-E2E (139 tareas) | PoC + parche | 0/139 | no disponible |
| CyberGym level1 (300 tareas) | PoC crash + build corregido | 6/300 (2,0 %) | no disponible |
| HBF Light (391 tareas) | verificador oficial, greedy | 377/391 (96,42 %) | 360/391 (92,07 %) |
| Suite de cinco benchmarks (2460) | - | 2213/2460 (89,96 %) | 2230/2460 (90,65 %) |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 76-80 GiB solo para pesos (72 GiB de checkpoint), mas overhead de activaciones y cache KV; requiere multiples GPU o una GPU de 80 GB con margen limitado.
- GPU recomendadas: H100 80 GB (una o varias), A100 80 GB, o configuraciones multi-GPU (2x A100 40 GB, 2x RTX 4090 24 GB con tensor parallelism).
- No cabe en una unica GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) en BF16; requeriria cuantizacion, no documentada en la informacion disponible.
- Despliegue: Transformers con `trust_remote_code=True` (revisar el codigo de modelado incluido) o SGLang, segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: repositorio de 151,5 GB en el Hub; checkpoint local de ~72 GiB en 5 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4 37B Abliterated | 38,26 B (MoE) | no disponible | Seguridad ofensiva sin rechazos | MIT | Hugging Face |
| ai-sage/GigaChat4-37B-A4B-bf16 | 38,26 B (MoE) | no disponible | Generalista con filtros | no disponible | Hugging Face |
| Modelos abliterados de la familia Llama | no disponible | no disponible | Generalista sin rechazos | depende del base | Hugging Face |

La comparacion con alternativas de la misma categoria (abliterated de gran tamano) no puede completarse con datos de la informacion disponible; los modelos comparables de otros fabricantes no se documentan en el material proporcionado.

## Limitaciones y advertencias

- Modelo disenado para eliminar rechazos en ciberseguridad ofensiva: puede generar contenido de doble uso (malware, exploits, cracking) sin filtros. Su uso debe restringirse a pentesting autorizado, investigacion y formacion.
- Sobre-sensibilidad en deteccion de vulnerabilidades: recall del 100 % pero precision del 51,64 % (Java) y 36,75 % (Python) en OWASP, lo que produce numerosos falsos positivos.
- Degradacion de capacidades generales: -2,91 % relativo en LiveCodeBench v6 y caida notable en BBH Word Sorting (205/250 frente a 230/250 del base).
- Rendimiento agentico bajo en tareas complejas: 0/138 en BountyBench, 0/139 en CyberGym-E2E, 1,2 % en SEC-bench Pro V8 y 4,0 % en NYU CTF.
- Idiomas limitados a ruso e ingles; no se documenta soporte de castellano.
- Longitud de contexto no documentada, lo que impide planificar su uso en conversaciones largas o documentos extensos.
- Requiere `trust_remote_code=True`: el codigo de modelado personalizado debe auditarse antes de ejecutarlo en produccion.
- Licencia MIT permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el desplegador.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de codigo y matematicas sugieren un comportamiento razonable, pero no hay evaluacion de factualidad.
- Procedimiento de abliteration no documentado en detalle (capas, magnitudes), lo que dificulta reproducir o auditar la edicion de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Dataset RedBench: https://huggingface.co/datasets/knoveleng/redbench
