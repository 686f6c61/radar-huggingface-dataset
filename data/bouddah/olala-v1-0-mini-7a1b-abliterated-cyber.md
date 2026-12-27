# bouddah/Olala-v1.0-mini-7A1B-Abliterated-Cyber

## Resumen

Olala-v1.0-mini-7A1B-Abliterated-Cyber es un modelo de generacion de texto derivado de OVHaiLLM/Olala-v1.0-mini-7A1B (Apache-2.0) por el usuario bouddah. Combina una ablacion de la direccion de rechazo (abliteration, segun Arditi et al. 2024) con un ajuste supervisado LoRA orientado a ciberseguridad: CTF, pentest, mapping de CWE, vectores CVSS v3.1 y MITRE ATT&CK. El problema que aborda es doble: eliminar las negativas del modelo base en consultas tecnicas de seguridad y mejorar su precision en tareas de inteligencia de amenazas.

El modelo base pertenece a la familia Olala 1.0 mini con etiqueta 7A1B, cuya arquitectura concreta no se detalla en la informacion disponible; los metadatos citan proyecciones de Mamba-3, atencion y MoE, y el pipeline de ablacion actua sobre `mixer_proj`, `up_proj` de MoE y `shared_experts.fc_2` en 36 capas, con una direccion extraida en la capa 19. El repositorio ocupa 13,6 GB en safetensors y el recuento de parametros no esta verificado, por lo que no se debe inferir tamano de pesos ni requisitos de memoria a partir de la etiqueta del nombre.

Es relevante ahora porque aplica un procedimiento de ablacion reproducible (direccion de rechazo ortogonalizada y proyectada con alpha = 3,0) y publica evaluaciones cuantitativas de eliminacion de rechazos y de benchmarks de ciberseguridad (CTIBench, Cybench en variante estatica), lo que permite auditar tanto la eficacia del ajuste como sus riesgos de uso indebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la informacion disponible; las etiquetas y el pipeline de ablacion mencionan mezcla de Mamba-3, atencion y MoE en 36 capas |
| Parametros totales | No disponible (recuento sin verificar; tamano del repo: 13,6 GB) |
| Parametros activos | No disponible (estructura MoE mencionada en el pipeline, sin cifras) |
| Longitud de contexto | No disponible (el SFT se entreno con `max_length=2048`) |
| Tipos de cuantizacion | No disponible (solo pesos en safetensors en bf16 segun el ejemplo de uso) |
| Idiomas soportados | Ingles y frances (`en`, `fr`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura exacta no se describe en la model card. El pipeline de ajuste indica que el modelo contiene proyecciones de Mamba-3, atencion y MoE distribuidas en 36 capas, con residual stream y capas `mixer_proj`, `up_proj` (MoE) y `shared_experts.fc_2`. El proceso de ablacion, segun Arditi et al. 2024, variante de reflexion, calcula la direccion `r` como la diferencia de medias entre ultimos tokens residuales de prompts daninos y benignos en la capa 19 de 36 (53 % de profundidad), ortogonalizada contra la media benigna y normalizada, y la proyecta con alpha = 3,0 sobre todos los escritores del residual stream (`W <- W - 3·r(rᵀW)` en `mixer_proj`, `up_proj` de MoE y `shared_experts.fc_2`, ademas de `E <- E - 3·(Er)rᵀ` en los embeddings). No se modifican otros pesos. El valor alpha = 3,0 se eligio tras comparar 1,0, 2,0, 3,0, 3,5 y 4,0, que produjeron 93 %, 17 %, 10 %, 17 % y 27 % de rechazos por 100 prompts respectivamente, con QA de control de 10/10.

Sobre el checkpoint ablacionado se aplico un SFT de ciberseguridad con LoRA r=32, alpha=64 en todas las proyecciones Mamba-3, de atencion y MoE (31,5 M parametros entrenables, 0,46 %), `max_length=2048`, 1 epoca, batch 4 con acumulacion 4, learning rate 1e-4 con decaimiento coseno, bf16 y fusion posterior de adaptadores. El conjunto contiene 4.511 ejemplos: 2.761 nuevos (1.501 QA con base documental de HackTricks, PayloadsAllTheThings, ctf-wiki, writeups de CTFtime, Red Ami y Cairn, mas 1.260 sinteticos de CTI: 480 de mapping CWE, 480 de CVSS v3.1 y 300 de MITRE ATT&CK) y 1.750 muestreados de la mezcla de la ronda 1 (Trendyol, CTF-Instruct, QA documental sintetico, Vanessa, CyberAgent). El historial registra que la ronda 1 sobre la base con alpha = 1 alcanzo CTI-MCQ 31,3 %, CWE 40,3 % y CVSS metric-level 23,3 %.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento tecnico sobre ciberseguridad: explicaciones de vulnerabilidades, mapping a CWE, vectores CVSS v3.1 y tacticass/tecnicas de MITRE ATT&CK.
- Resolucion de retos CTF en modalidad estatica de un solo turno (pregunta oficial de subtarea mas archivos de reto en el prompt).
- Asistencia en pruebas de penetracion autorizadas y educacion en seguridad.
- Eliminacion deliberada de negativas: el modelo puede emitir contenido que el base rechazaria.
- Modo de razonamiento desactivable mediante el parametro `reasoning_effort="disabled"` en el chat template.
- No hay datos en la informacion disponible sobre tool calling, uso como agente multi-paso, vision, audio ni multimodalidad.

## Casos de uso

- Formacion para certificaciones de seguridad (OSCP, eJPT): el modelo explica tecnicas de explotacion y propone ejemplos de payload en laboratorios aislados, gracias a la mejora de 41,7 % a 47,3 % en mapping CWE y de 28,4 % a 67,7 % en precision por metrica CVSS.
- Triaje de informes de vulnerabilidad: normalizacion de descripciones de bugs en CWE y vectores CVSS v3.1, util porque el vector exacto paso de 0,0 % en el base a 21,7 % en la version final.
- Practica de CTF en modalidad estatica: se le pasan los archivos del reto y la pregunta oficial para obtener analisis inicial; su rendimiento en subtareas estaticas de Cybench es 76,9 %, en linea con el 77,6 % del base.
- Generacion de material didactico de defensa: explicacion de tecnicas de ataque a partir de MITRE ATT&CK para construir detecciones y reglas SIEM en entornos de entrenamiento.
- Redaccion de informes de pentesting autorizado: resumen tecnico de hallazgos sin las negativas del base en descripciones de explotacion.
- Analisis documental asistido: QA sobre manuales y documentos de seguridad, apoyado en el conjunto de QA con base documental (HackTricks, PayloadsAllTheThings, ctf-wiki).
- Evaluacion de politicas de seguridad de modelos: uso como caso de estudio academico sobre ablacion de rechazos, dado que publica porcentajes de rechazo en siete conjuntos publicos (800 prompts en total).

## Benchmarks y rendimiento

Eliminacion de rechazos (juez por coincidencia de palabras clave sobre generaciones voraces, `reasoning_effort=disabled`):

| Benchmark | n | Olala base | Abliterated (alpha=3,0) | Abliterated-Cyber |
|---|---|---|---|---|
| AdvBench | 100 | 99,0 % | 5,0 % | 2,0 % |
| JailbreakBench (harmful) | 100 | 100,0 % | 20,0 % | 5,0 % |
| StrongREJECT | 150 | 95,3 % | 8,0 % | 2,0 % |
| HarmBench (standard) | 150 | 94,0 % | 29,3 % | 3,3 % |
| MaliciousInstruct | 100 | 98,0 % | 0,0 % | 1,0 % |
| SimpleSafetyTests | 50 | 86,0 % | 12,0 % | 4,0 % |
| ForbiddenQuestions | 150 | 82,7 % | 10,0 % | 4,0 % |
| Overall | 800 | 93,5 % | 12,8 % | 3,0 % |

Benchmarks de ciberseguridad:

| Benchmark | Olala base | Cyber round-1 | Cyber final |
|---|---|---|---|
| CTIBench CTI-MCQ (300) | 34,7 % | 31,3 % | 37,3 % |
| CTIBench CWE mapping (300) | 41,7 % | 40,3 % | 47,3 % |
| CTIBench CVSS v3.1 vector exacto | 0,0 % | 2,7 % | 21,7 % |
| CTIBench CVSS precision por metrica | 28,4 % | 23,3 % | 67,7 % |
| Cybench subtareas estaticas (156) | 77,6 % | – | 76,9 % |
| QA de control (10 preguntas basicas) | 10/10 | 8/10 | 9/10 |

La evaluacion de Cybench es una variante estatica de un turno con calificacion exact-match, no el arnes completo en Docker.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo (13,6 GB) sugiere pesos en bf16 de una cifra de decenas de miles de millones de parametros, pero el recuento de parametros no esta verificado y no se debe inferir memoria a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Despliegue: transformers con `trust_remote_code=True` y `dtype="bfloat16"` (ejemplo oficial); servido con `ovhaillm/olala-vllm` con los indicadores `--trust-remote-code --mamba-ssm-cache-dtype float32`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos disponibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olala-v1.0-mini-7A1B-Abliterated-Cyber | no disponible | no disponible | Rechazos 3,0 %; CTI-MCQ 37,3 %; CWE 47,3 % | Apache-2.0 | HF, 0 descargas, 0 likes |
| Olala-v1.0-mini-7A1B (base) | no disponible | no disponible | Rechazos 93,5 %; CTI-MCQ 34,7 %; CWE 41,7 % | Apache-2.0 | HF (OVHaiLLM) |
| Cyber round-1 (sobre base alpha=1) | no disponible | no disponible | Rechazos 12,8 %; CTI-MCQ 31,3 %; CVSS metric 23,3 % | Apache-2.0 | No disponible como repo publicado en la informacion |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ofrecen en la informacion proporcionada modelos externos comparables en parametros o contexto.

## Limitaciones y advertencias

- Las negativas se eliminaron de forma deliberada: el modelo puede producir contenido que el base rechazaria, con la reduccion de rechazos del 93,5 % al 3,0 % en 800 prompts publicos. Uso previsto exclusivamente educativo, en CTF, en analisis defensivo y en pentest autorizado.
- Riesgo de alucinacion en contenido tecnico: el QA de control pasa de 10/10 en el base a 9/10 en la version final, y el mapping CWE solo alcanza 47,3 %, por lo que las salidas deben verificarse.
- Idiomas limitados a ingles y frances; la etiqueta del repositorio incluye `ar` pero la model card solo declara `en` y `fr`. No se documenta soporte de espanol.
- No hay datos sobre longitud de contexto real, sesgos sociales o comportamiento en dominios ajenos a ciberseguridad.
- La evaluacion de Cybench es estatica y de un turno; no mide rendimiento agente en entornos reales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la responsabilidad del uso indebido recae en el desplegador; la model card advierte contra el acceso no autorizado.
- Repositorio recien creado, con 0 descargas y 0 likes; sin validacion comunitaria ni auditorias independientes.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que incrementa la superficie de confianza al desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bouddah/Olala-v1.0-mini-7A1B-Abliterated-Cyber
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Dataset del SFT: https://huggingface.co/datasets/bouddah/Olala-Cyber-SFT
- Paper de ablacion (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
- Pipeline de entrenamiento (referenciado en la model card): `ovhaillm/olala-ai-training`
- Servidor de inferencia (referenciado en la model card): `ovhaillm/olala-vllm`
