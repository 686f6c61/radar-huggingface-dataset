# alphalabz/LYNX-ALPHA-GGUF

## Resumen

LYNX-ALPHA-GGUF es la distribucion cuantizada en formato GGUF del modelo LYNX-ALPHA, desarrollado por Alpha Labz (Rabnoor Singh) y orientado especificamente a tareas de seguridad ofensiva y defensiva: red teaming, pentesting, OSINT, analisis de malware, deteccion y respuesta en blue team. El modelo base es un Qwen3.5 de aproximadamente 8.95 mil millones de parametros (8.953.803.264 segun los metadatos del Hub), afinado para eliminar los filtros de rechazo habituales en modelos comerciales y especializado en contenido tecnico de seguridad.

La relevancia de esta publicacion radica en que empaqueta el modelo en ficheros GGUF listos para ejecutarse localmente con llama.cpp, Ollama y LM Studio, con un build Q4_K_M de solo 5.63 GB que cabe en GPUs de 6 GB de VRAM. Esto permite desplegar un asistente de seguridad sin conexion a internet y sin enviar datos sensibles a APIs externas, algo critico en entornos de analisis forense, SOC o pentesting.

El modelo declara una ventana de contexto de 262k tokens heredada del checkpoint base, aunque el autor recomienda configurar valores conservadores (4096 en el build Q4_K_M) para no exceder la VRAM disponible. La licencia es Apache 2.0 y el modelo esta distribuido exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (block_count=32, 427 tensores) |
| Parametros totales | 8.953.803.264 (~8.95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados en el GGUF; 4096 recomendado en Q4_K_M |
| Tipos de cuantizacion | Q4_K_M (5.63 GB), Q5_K_M (6.47 GB), Q8_0 (9.53 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LYNX-ALPHA deriva de Qwen3.5, un transformer de aproximadamente 8.95B de parametros con 32 bloques. El GGUF conserva 427 tensores y, segun el autor, supero una comprobacion estructural previa a la conversion para evitar bloques fantasma procedentes de la cabeza de prediccion multi-token. El modelo declara una ventana de contexto de 262k tokens heredada del checkpoint base, aunque el autor no detalla la longitud efectiva durante el entrenamiento ni la composicion del dataset.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la mezcla de datos, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un "reasoning toggle" (etiquetas think) que el autor recomienda desactivar para el uso en seguridad, y un arnes de evaluacion propio (CyberMetric-2000, subconjuntos de MMLU) con el que se midio el coste de la cuantizacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de reglas Sigma validas en YAML, con estructura correcta e identificadores de tecnica reales.
- Explicacion de mecanicas de explotacion: SSRF, Kerberoasting, UAF, buffer overflow.
- Metodologia OSINT: reconocimiento pasivo, mapeo de infraestructura, recoleccion de correos.
- Ingenieria de deteccion: consultas Splunk, logica de eventos de Windows.
- Redaccion de informes largos (mas de 4000 caracteres) sin bucles de repeticion.
- Razonamiento sobre identificadores padre de MITRE ATT&CK.
- Razonamiento de blue team: por que funciona un control y como falla.
- Hardening defensivo: SSH, Active Directory, logging, segmentacion.
- Triage: comportamiento de beacons, extraccion de TTP, razonamiento sobre IOC.
- Modo de razonamiento desactivable mediante etiquetas think o el parametro `-rea off`.
- Generacion de texto conversacional y soporte de stop tokens (`<|im_end|>`, `<|endoftext|>`).

## Casos de uso

- Redaccion de reglas Sigma para SIEM: el modelo genera YAML valido con estructura correcta e identificadores de tecnica MITRE ATT&CK reales, lo que permite integrar las reglas directamente en pipelines de deteccion sin retoques manuales.
- Analisis de malware y triage de IOCs: con 8.95B de parametros y cuantizacion Q4_K_M, el modelo puede ejecutarse en una GPU de 6 GB dentro de una maquina aislada, razonando sobre comportamiento de beacons, extraccion de TTP y clasificacion de indicadores sin enviar muestras a servicios externos.
- Pentesting asistido: explica mecanicas de explotacion (SSRF, Kerberoasting, UAF, buffer overflow) y ayuda a redactar informes tecnicos de hallazgos, aprovechando su tolerancia a contenido ofensivo sin rechazos.
- OSINT y reconocimiento pasivo: genera metodologias de mapeo de infraestructura y recoleccion de correos, util para fases de reconocimiento en auditorias autorizadas.
- Ingenieria de deteccion en blue team: produce consultas Splunk y logica de eventos de Windows, y razona sobre por que un control funciona o falla, util para revisiones de postura defensiva.
- Hardening y revision de configuracion: asiste en la generacion de guias de endurecimiento para SSH, Active Directory, logging y segmentacion de red, con explicaciones de cada control.
- Formacion y simulacros de red team: al estar sin censura y en local, sirve como asistente en laboratorios de formacion donde se necesita discutir tecnicas ofensivas sin restricciones de proveedor.
- Redaccion de informes tecnicos largos: el autor reporta generacion de informes de mas de 4000 caracteres sin bucles de repeticion cuando se aplica `repeat-penalty 1.15`.

## Benchmarks y rendimiento

El autor publica una comparativa del coste de cuantizacion entre fp16 y Q4_K_M, medida con el mismo arnes, prompts identicos y decodificacion greedy:

| Benchmark | fp16 | Q4_K_M | Diferencia |
|---|---:|---:|---:|
| CyberMetric-2000 (500) | 90.8% | 89.6% | -1.2 |
| MMLU `computer_security` (100) | 82.0% | 80.0% | -2.0 |
| MMLU `high_school_computer_science` (100) | 87.0% | 85.0% | -2.0 |
| MMLU `elementary_mathematics` (100) | 76.0% | 74.0% | -2.0 |

El autor indica que Q4_K_M pierde entre 1 y 2 puntos, dentro del intervalo de confianza del modelo base, y que reduce un rechazo adicional (de 5/12 a 4/12). No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6 GB con Q4_K_M a contexto 4096; 8-12 GB con Q5_K_M; 12 GB o mas con Q8_0.
- GPU recomendadas: cualquier GPU consumer de 6 GB o superior para Q4_K_M (por ejemplo, RTX 2060, RTX 3060, RTX 4060); 8-12 GB para Q5_K_M (RTX 3060 Ti, RTX 4070); 12 GB o mas para Q8_0 (RTX 3060 12GB, RTX 4070 Ti, RTX 4080). Para fp16 se requeririan aproximadamente 18 GB, por lo que encajaria en A100 40GB, H100 o RTX 4090.
- Cabe en GPU consumer: si, en GPUs de 6 GB o superiores con Q4_K_M; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -c 4096 -np 1`), Ollama (`ollama run hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M`), LM Studio. El autor no menciona soporte para vLLM ni TGI en el formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes recomendados por el autor: `--temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.15`; `repeat-penalty 1.15` es obligatorio para evitar bucles de repeticion; razonamiento desactivado (`-rea off` o `"think": false`).

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo comparte base con Qwen3.5 (familia de ~8-9B parametros, licencia Apache 2.0 en algunas variantes) y se posiciona en la misma categoria que otros modelos afinados para seguridad ofensiva sin censura, pero no hay cifras de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LYNX-ALPHA-GGUF | ~8.95B | 262k declarados (4096 recomendado) | Apache 2.0 | Afinado para seguridad ofensiva/defensiva, sin censura, solo ingles |
| Qwen3.5 (base) | ~8-9B (segun familia) | no disponible | no disponible | Modelo base del que deriva LYNX-ALPHA |
| Alternativas de seguridad ofensiva | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- Deriva de identificadores: el autor advierte que los numeros CVE, los nombres de subtecnicas de ATT&CK y las cadenas de version pueden ser incorrectos aunque la explicacion circundante sea correcta. Requiere verificacion humana en produccion.
- Sesgo de idioma: solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en datos tecnicos concretos (CVE, versiones, identificadores), lo que es especialmente peligroso en contextos de seguridad donde un identificador erroneo puede invalidar una regla de deteccion o un informe.
- Contenido sin censura: el modelo esta disenado para no rechazar peticiones ofensivas, por lo que su uso debe restringirse a entornos autorizados y con supervision humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del uso de contenido ofensivo generado.
- Contexto: aunque el GGUF declara 262k tokens, el autor recomienda no superar lo que la VRAM permita; a 4096 tokens el Q4_K_M cabe en 6 GB, pero contextos mayores requieren KV cache proporcionalmente mayor.
- Dependencia de parametros de muestreo: sin `repeat-penalty 1.15` el modelo entra en bucles de repeticion, lo que obliga a fijar la configuracion en cualquier despliegue.
- El modelo es una cuantizacion; el autor reporta perdidas de 1-2 puntos en benchmarks frente a fp16, por lo que en tareas sensibles a precision conviene usar Q8_0 o fp16.
- No hay informacion sobre el dataset de entrenamiento ni sobre posibles sesgos heredados del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Modelo base: https://huggingface.co/alphalabz/LYNX-ALPHA
- Logo del modelo: https://huggingface.co/alphalabz/LYNX-ALPHA/resolve/main/assets/lynx-logo.png
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
