# alphalabz/LYNX-ALPHA-GGUF

## Resumen
LYNX-ALPHA-GGUF es la distribucion cuantizada en formato GGUF del modelo LYNX-ALPHA, desarrollado por Alpha Labz (Rabnoor Singh) y orientado a tareas de ciberseguridad ofensiva y defensiva: red teaming, pruebas de penetracion, OSINT, analisis de malware, ingenieria de deteccion y mapeo MITRE ATT&CK. El modelo base es un checkpoint de la familia Qwen 3.5 con 8.953.803.264 parametros (aproximadamente 9.000 millones), del que existen versiones en fp16 y en tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) destinadas a su ejecucion local con llama.cpp, Ollama y LM Studio.

La relevancia de esta publicacion estriba en su perfil «uncensored» y en estar especializado en dominios de seguridad, con una cuantizacion Q4_K_M de 5,63 GB que cabe en GPUs de 6 GB de VRAM y mantiene una perdida de solo 1-2 puntos frente al modelo fp16 en los benchmarks publicados. El repo acumula 5980 descargas y 5 likes desde su creacion el 22 de octubre de 2026, con ultima actualizacion el 29 de diciembre de 2026.

La ficha se centra en la variante GGUF, aunque buena parte de las especificaciones arquitectonicas provienen del modelo base alphalabz/LYNX-ALPHA, ya que la model card de la cuantizada no detalla todos los parametros (por ejemplo, datos de entrenamiento o arquitectura completa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta qwen3.5; heredada del modelo base) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | 262144 tokens declarados en el GGUF (el autor recomienda 4096 para el build Q4_K_M en 6 GB) |
| Tipos de cuantizacion | Q4_K_M (5,63 GB), Q5_K_M (6,47 GB), Q8_0 (9,53 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen en safetensors/fp16 del modelo base) |

## Arquitectura y entrenamiento
La model card no especifica la arquitectura interna del modelo, aunque la etiqueta `qwen3.5` apunta a que deriva de un checkpoint de la familia Qwen 3.5. El GGUF declara 32 bloques (`block_count=32`) y 427 tensores, sin bloque fantasma procedente de la cabeza de prediccion de tokens multiples (multi-token-prediction head) tras la conversion. Dispone de un mecanismo de razonamiento (etiquetas think) con un interruptor documentado para activarlo o desactivarlo (`-rea off` o `"think": false`), y el modelo base hereda el contexto extendido de 262k tokens.

No hay informacion en la documentacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni sobre etapas de ajuste fino especificas. El autor indica que la variante cuantizada Q4_K_M presenta una perdida de calidad de 1-2 puntos respecto al fp16 y reduce el numero de rechazos de 5/12 a 4/12, lo que sugiere un ajuste orientado a reducir negativas en dominios de seguridad.

## Capacidades
- Generacion de texto en ingles con razonamiento y modo «think» conmutable.
- Redaccion de reglas Sigma en YAML valido, con estructura correcta e IDs de tecnica reales (aunque no fiables al 100%).
- Explicacion de mecanicas de explotacion: SSRF, Kerberoasting, UAF, desbordamientos de buffer y similares.
- Metodologia OSINT: reconocimiento pasivo, mapeo de infraestructura y recoleccion de correos.
- Ingenieria de deteccion: consultas Splunk, logica de eventos de Windows y controles defensivos.
- Razonamiento de equipo azul: por que funciona un control, como puede fallar y hardening defensivo (SSH, Active Directory, logging, segmentacion).
- Triaje: analisis de comportamiento de beacons, extraccion de TTPs y razonamiento sobre IOCs.
- Mapeo MITRE ATT&CK a nivel de tecnica de primer nivel (los subtecnica pueden fallar segun el propio autor).
- Redaccion de informes largos: el autor reporta mas de 4000 caracteres sin bucles de repeticion usando repeat-penalty 1.15.
- Modelo «uncensored» orientado a seguridad ofensiva, con menor propension a rechazos.
- No se documentan capacidades de vision, audio ni tool calling explicitas en la informacion disponible.

## Casos de uso
- Automatizacion de deteccion con Sigma: el modelo genera reglas YAML a partir de descripciones de comportamento sospechoso, utiles como borrador inicial antes de revision humana.
- Pruebas de penetracion y red teaming: ayuda a planificar tecnicas (SSRF, Kerberoasting, abuso de UAF) y a redactar la metodologia y el reporte final.
- Analisis de malware y triaje de beacons: identifica TTPs, extrae IOCs y explica el comportamiento durable ante informes largos (sin bucles de repeticion con repeat-penalty 1.15).
- Ingenieria de deteccion con Splunk y eventos de Windows: convierte descripciones de incidentes en consultas y logica de deteccion revisables.
- Reconocimiento OSINT: propone metodologia de mapeo de infraestructura y recoleccion de correos, util como checklist de investigacion.
- Hardening y auditoria: recomienda configuracion defensiva para SSH, Active Directory, segmentacion de red y logging.
- Campanas de phishing autorizadas: redaccion de correos y escenarios de concienciacion en entorno controlado.
- Formacion y simulaciones: generar escenarios de ataque y defensa para entrenar a analistas junior en SOC.

## Benchmarks y rendimiento

| Benchmark | fp16 | Q4_K_M | Diferencia |
|---|---:|---:|---:|
| CyberMetric-2000 (500 preguntas) | 90,8 % | 89,6 % | -1,2 puntos |
| MMLU computer_security (100) | 82,0 % | 80,0 % | -2,0 puntos |
| MMLU high_school_computer_science (100) | 87,0 % | 85,0 % | -2,0 puntos |
| MMLU elementary_mathematics (100) | 76,0 % | 74,0 % | -2,0 puntos |

Datos medidos por el autor con el mismo harness que el release fp16, prompts identicos y decodificacion greedy. No se han publicado resultados de benchmarks para el modelo base frente a otros modelos de la misma categoria.

## Requisitos de hardware
- VRAM estimada: Q4_K_M 5,63 GB de pesos (cabe en GPU de 6 GB con `-c 4096`); Q5_K_M 6,47 GB (GPUs de 8-12 GB); Q8_0 9,53 GB (GPUs de 12 GB o mas).
- GPUs recomendadas: cualquier consumer GPU con 6 GB o mas (RTX 3060 6 GB, RTX 4060, RTX 4070, RTX 4090); para Q8_0 se recomienda 12 GB o mas. Tambien funciona en CPU con llama.cpp.
- Cabe en GPU consumer: si, en el build Q4_K_M incluso en tarjetas de 6 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 4096 -np 1`), Ollama (`ollama run hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M`), LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes recomendados: `--temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.15` (este ultimo obligatorio segun el autor para evitar repeticiones); tokens de parada `<|im_end|>` y `<|endoftext|>`; razonamiento desactivado por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| LYNX-ALPHA-GGUF (alpha labz) | ~9B | 262k declarados, 4k recomendado en Q4_K_M | Seguridad ofensiva/defensiva, uncensored | Apache 2.0 |
| Qwen 3.5 (base) | no disponible en la info | no disponible en la info | Generalista | no disponible en la info |
| Dolphin / modelos uncensored de ~8-9B | no disponible en la info | no disponible en la info | Generalista sin censura | no disponible en la info |

La informacion disponible no incluye comparaciones directas con modelos alternativos, por lo que no se pueden establecer diferencias cuantitativas frente a la base Qwen 3.5 u otros modelos especializados en seguridad.

## Limitaciones y advertencias
- Deriva de identificadores: el propio autor advierte de que numeros CVE, nombres de subtecnicas ATT&CK y cadenas de version pueden ser incorrectos aunque el concepto este bien explicado; recomienda verificar toda CVE contra NVD.
- Riesgo de alucinacion en dominios tecnicos: procedimientos y herramientas son fiables, pero los identificadores exactos no. En un contexto de seguridad esto puede ser critico en produccion.
- Idioma: solo ingles.
- Modo «think»: debe desactivarse en usos sin razonamiento explicito; el autor lo documenta con `-rea off` o `"think": false`. El autor advierte que sin `repeat-penalty 1.15` el modelo repite una misma frase hasta el limite de tokens.
- Contexto: aunque el GGUF declara 262k, el autor recomienda no subir `-c` mas alla de lo que permita la VRAM, ya que la KV cache crece proporcionalmente. En 6 GB de VRAM el valor validado es 4096.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es «uncensored» y esta orientado a seguridad ofensiva; el despliegue debe acompanarse de controles legales y eticos adecuados.
- Filtros reducidos: un numero menor de rechazos (4/12 frente a 5/12 en fp16 segun el autor) implica mayor riesgo de generar contenido que un filtro estandar bloquearia.
- No se documentan benchmarks en dominios fuera de seguridad, ni evaluacion bilingue u otras lenguas.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Modelo base en Hugging Face: https://huggingface.co/alphalabz/LYNX-ALPHA
- Perfil del autor: https://huggingface.co/alphalabz
- NVD (verificacion de CVE recomendada): https://nvd.nist.gov
- Runtimes sugeridos: llama.cpp, Ollama y LM Studio (sin enlace explicito en la informacion disponible)
