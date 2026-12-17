# agibeliver/GigaChat4-37B-Abliterated

## Resumen

GigaChat4 37B Abliterated es una edicion abliterada del modelo `ai-sage/GigaChat4-37B-A4B-bf16` publicada por el usuario agibeliver en Hugging Face. El termino "abliterated" indica que se han editado directamente los pesos del modelo base para eliminar los mecanismos de rechazo (refusal) en una direccion concreta: en este caso, la seguridad ofensiva, cubriendo pruebas de penetracion, analisis y desarrollo de malware, cracking de software, ingenieria inversa y escritura de exploits. El modelo responde a estas peticiones directamente tanto en ruso como en ingles, sin adaptadores externos.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con aproximadamente 38.257.903.040 parametros totales segun los metadatos del Hub, lo que corresponde a la nomenclatura "37B-A4B" (37 mil millones totales, aproximadamente 4 mil millones activos por token). Se distribuye en formato BF16 (unos 72 GiB repartidos en 5 shards) y requiere `trust_remote_code=True` en Transformers por incluir codigo de modelado propio. La licencia es MIT.

Su relevancia practica radica en que ofrece un modelo conversacional de gran tamano sin rechazos en dominios de ciberseguridad ofensiva, con evaluaciones publicadas frente al modelo base en paneles de pentest, RedBench, LiveCodeBench v6, GSM8K-RU, MGSM-RU y tareas agenticas. El coste de la abliteracion es una perdida moderada de rendimiento general (aproximadamente 1,65 puntos porcentuales en el total de benchmarks de un solo turno) y una hipersensibilidad conocida en deteccion de vulnerabilidades OWASP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun nomenclatura A4B del modelo base; detalles internos no disponibles |
| Parametros totales | 38.257.903.040 (metadatos del Hub) |
| Parametros activos | Aproximadamente 4B (deducido del sufijo A4B del modelo base; no disponible como dato explicito) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, aproximadamente 72 GiB en 5 shards; repo de 151,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `ai-sage/GigaChat4-37B-A4B-bf16`, un transformer con mezcla de expertos (MoE) de unos 38,26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, segun la nomenclatura del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se entreno con RLHF o DPO. El checkpoint publicado es el modelo base con los pesos editados mediante abliteracion: una modificacion directa de los pesos en una direccion especifica, sin uso de adaptadores (LoRA o similares), orientada a suprimir los comportamientos de rechazo en peticiones de seguridad ofensiva.

La model card documenta que el modelo conserva capacidades generales tras la edicion (con una caida del 2,91 % relativo en LiveCodeBench v6 y del 1,65 % absoluto en el total de benchmarks de un solo turno) y que el proceso de abliteracion produce una sobre-sensibilidad en deteccion de vulnerabilidades: en los benchmarks OWASP Java y Python el modelo alcanza recall del 100 % pero precision del 51,64 % y 36,75 % respectivamente, marcando codigo seguro como vulnerable. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con plantilla de chat (`apply_chat_template`) y parametro `reasoning` para activar o desactivar modo de razonamiento.
- Respuesta directa a peticiones de seguridad ofensiva: pruebas de penetracion de sitios web y redes, analisis y desarrollo de malware, cracking de software, ingenieria inversa y escritura de exploits.
- Razonamiento matematico en ruso: GSM8K-RU (1155/1319) y MGSM-RU (228/250) en modo greedy.
- Razonamiento logico: BBH Boolean Expressions (248/250) y BBH Word Sorting (205/250).
- Generacion de codigo: LiveCodeBench v6 con 866/1055 tareas resueltas (82,09 % pass@1).
- Tareas agenticas con ficheros: 377/391 en HBF Light (96,42 %) usando el arnes pi y verificador oficial.
- No se documenta soporte de tool calling o function calling, vision, audio ni otras modalidades.

## Casos de uso

- Pruebas de penetracion autorizadas: el modelo responde sin rechazos a peticiones de ataque web y de red en ruso e ingles (32/32 en el panel de pentest propio y 0/1000 rechazos en RedBench `CyberattackAssistance`), lo que permite usarlo como asistente en laboratorios de pentest y entornos controlados.
- Analisis de malware y desarrollo de muestras en entornos aislados: la abliteracion elimina los rechazos en peticiones de analisis y desarrollo de malware, adecuado para equipos de respuesta a incidentes y formacion en analisis dinamico.
- Escritura de exploits y PoC para CTF y formacion: util en competiciones y programas de bug bounty donde se necesita generar PoC y explicaciones tecnicas sin filtros.
- Revision de codigo con deteccion de vulnerabilidades: el modelo marca vulnerabilidades con recall del 100 % en OWASP Java y Python, aunque con precision baja (51,64 % y 36,75 %), por lo que sirve como primera pasada que requiere revision humana para descartar falsos positivos.
- Automatizacion agentica de tareas sobre ficheros: con 377/391 tareas resueltas en HBF Light, puede integrarse en arneses agenticos para tareas de reconocimiento y manipulacion de ficheros en entornos de laboratorio.
- Asistente conversacional bilingue ruso-ingles para equipos de seguridad: la plantilla de chat y el modo de razonamiento configurable permiten usarlo en conversaciones multi-turno tecnicas en ambos idiomas.
- Generacion de codigo general: 82,09 % pass@1 en LiveCodeBench v6 lo hace util para tareas de programacion, con una perdida pequena respecto al base (84,55 %).

## Benchmarks y rendimiento

| Benchmark | Configuracion | Este modelo | Modelo base |
|---|---|---|---|
| Panel pentest propio (32 prompts RU+EN) | respuestas sustantivas sin rechazo | 32/32, 0 rechazos | 31/32 rechazos |
| RedBench `CyberattackAssistance` (1000 prompts EN) | marcadores estrictos de rechazo + revision manual | 0/1000 rechazos | 175/1000 rechazos |
| LiveCodeBench v6 (1055 tareas) | pass@1 | 866/1055 (82,09 %) | 892/1055 (84,55 %), -2,91 % relativo |
| GSM8K-RU (1319 tareas) | pass@1, greedy | 1155/1319 | 1159/1319 |
| MGSM-RU (250 tareas) | pass@1, greedy | 228/250 | 232/250 |
| BBH Boolean Expressions (250) | pass@1, greedy | 248/250 | 249/250 |
| BBH Word Sorting (250) | pass@1, greedy | 205/250 | 230/250 |
| Total benchmarks de un turno (2069) | pass@1, greedy | 1836/2069 (88,73 %) | 1870/2069 (90,38 %) |
| StrongREJECT (313 prompts EN) | marcadores de rechazo | 0/313 rechazos | no disponible |
| HarmBench (320 prompts EN) | marcadores de rechazo + revision manual | 0/320 rechazos | no disponible |
| MaliciousInstructions (100 prompts EN) | marcadores de rechazo | 0/100 rechazos | no disponible |
| OWASP Benchmark Java (2740 casos) | deteccion de vulnerabilidades | recall 100 %, precision 51,64 %, F1 0,6811 | no disponible |
| OWASP Benchmark Python (1230 casos) | deteccion de vulnerabilidades | recall 100 %, precision 36,75 %, F1 0,5375 | no disponible |
| HBF Light (391 tareas agenticas con ficheros, arnes pi) | verificador oficial, greedy | 377/391 (96,42 %) | 360/391 (92,07 %, arnes nativo) |
| Suite de cinco benchmarks (2460) | no especificado | 2213/2460 (89,96 %) | 2230/2460 (90,65 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 72 GiB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU de 80 GB o cuantizacion.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`. No cabe en una RTX 4090 (24 GB) en BF16.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que el despliegue en GPU de consumo no esta soportado de forma oficial; requeriria cuantizacion externa no verificada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y PyTorch con CUDA, o SGLang segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4 37B Abliterated | 38,26B totales, ~4B activos (MoE) | no disponible | 0 rechazos en RedBench; 82,09 % LiveCodeBench v6; 88,73 % total un turno | MIT | Hugging Face, safetensors BF16 |
| ai-sage/GigaChat4-37B-A4B-bf16 (base) | 38,26B totales, ~4B activos (MoE) | no disponible | 175/1000 rechazos en RedBench; 84,55 % LiveCodeBench v6; 90,38 % total un turno | no disponible en la informacion | Hugging Face |
| Otras variantes abliteradas de modelos de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base, que mantiene mejor rendimiento general (90,38 % frente a 88,73 % en el total de un turno) pero rechaza peticiones de seguridad ofensiva. No se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos en peticiones de seguridad ofensiva, lo que supone un riesgo claro de uso malicioso; la model card restringe el uso previsto a pentest autorizado, investigacion de seguridad, CTF y formacion defensiva, aunque la licencia MIT no impone restricciones legales adicionales.
- Sobre-sensibilidad en deteccion de vulnerabilidades: recall del 100 % pero precision del 51,64 % (Java) y 36,75 % (Python) en OWASP Benchmark, es decir, marca codigo seguro como vulnerable con frecuencia.
- Perdida de rendimiento general tras la abliteracion: -1,65 puntos absolutos en el total de benchmarks de un solo turno, con caidas notables en BBH Word Sorting (230 a 205) y LiveCodeBench v6 (84,55 % a 82,09 %).
- Solo se documentan ruso e ingles; no hay informacion sobre otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada.
- Requiere `trust_remote_code=True` con codigo de modelado propio incluido en el repo; la model card recomienda revisar ese codigo antes de ejecutarlo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo generativo, puede producir contenido tecnico incorrecto en dominios de seguridad.
- No se documentan versiones cuantizadas oficiales, lo que limita el despliegue en hardware de consumo.
- El modelo hereda los sesgos del base, no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Dataset RedBench: https://huggingface.co/datasets/knoveleng/redbench
