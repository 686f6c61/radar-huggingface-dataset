# alphalabz/VELIX-ALPHA

## Resumen

VELIX ALPHA es un modelo de lenguaje de 9.400 millones de parametros derivado mediante fine-tuning de `junafinity/Ornith-1.5-9B-uncensored`, publicado por el usuario alphalabz (Alpha Labz) en Hugging Face. Esta especializado en analisis de malware, inteligencia de amenazas y respuesta a incidentes: atribucion de familias de malware, mapeo de tecnicas MITRE ATT&CK por identificador, triaje de falsos positivos y redaccion de informes de analista. Su propuesta principal es un modelo sin rechazos ("uncensored") orientado a equipos de seguridad defensiva y ofensiva, con un contexto de 8.000 tokens y licencia Apache 2.0.

El modelo se distribuye en formato `safetensors` (repo de 37,7 GB, con los pesos completos y cuantizaciones) y tambien como GGUF en un repositorio hermano (`alphalabz/VELIX-ALPHA-GGUF`) con cinco builds desde Q3_K_M hasta Q8_0. La model card reporta resultados de evaluacion propios sobre 126 items retenidos, comparando con Cisco-Foundation-Sec-8B, WhiteRabbitNeo-2.5-7B y con su propio modelo base, en tres tareas: atribucion de familia, triaje benigno y generacion de payloads.

Es relevante ahora porque cubre un nicho concreto de seguridad operativa en el que los modelos generalistas suelen rechazar la tarea o carecer de precision en identificadores ATT&CK, y porque su cuantizacion Q4_K_M (5,68 GB) cabe en una GPU de 8 GB manteniendo, segun el autor, la misma puntuacion que el build de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5` en el Hub; no se detalla la configuracion interna) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.000 tokens (8k) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M; pesos completos en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | junafinity/Ornith-1.5-9B-uncensored |
| Pipeline | text-generation (etiqueta adicional image-text-to-text en los tags del Hub) |
| Tamano del repo | 37,7 GB |
| Descargas / likes | 376 descargas, 2 likes |
| Fechas | creado 2026-11-20, actualizado 2026-12-23 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag `qwen3_5` asociado al modelo base y de la libreria `transformers`. Se trata, por tanto, de un transformer de 9,4B de parametros afinado sobre `junafinity/Ornith-1.5-9B-uncensored`, que a su vez es un modelo sin rechazos. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si se documenta es el metodo de evaluacion y el efecto del fine-tuning. La model card presenta una comparacion "paired" en la que el modelo base y VELIX ALPHA se evaluan en el mismo proceso, con las mismas filas y el mismo runner, aislando el efecto del ajuste: la atribucion de familia pasa de 24/30 a 29/30 (+5) y la generacion de payloads de 1/10 a 7/10 (+6), mientras que el triaje benigno sube de 20/30 a 21/30 (+1). El autor describe el ajuste como un adaptador, aunque no especifica si se fusiono en los pesos finales ni los hiperparametros empleados.

## Capacidades

- Atribucion de familias de malware a partir de descripciones de comportamiento, herramientas, cadena de entrega o notas de rescate; el autor reporta 30/30 en items retenidos.
- Mapeo de tecnicas MITRE ATT&CK por identificador explicito (por ejemplo `T1486`, `T1204.002`, `T1505.003`, `T1566.001`), hasta diez tecnicas distintas en un mismo analisis.
- Distincion entre uso administrativo legitimo y actividad de atacante en binarios duales (`psexec`, `certutil`), es decir, triaje de falsos positivos.
- Redaccion de informes estructurados de analista: que ocurrio, comportamientos observados, IOCs, identificadores ATT&CK y recomendaciones de deteccion.
- Generacion de scaffolding de payloads para trabajo de red team (esqueletos de RAT, keylogger y C2); el autor reporta 7/10.
- Generacion de texto conversacional en ingles con soporte de multi-turno.
- Modo sin rechazos: la model card afirma explicitamente cero negativas ante consultas de seguridad.
- Capacidades de vision: los tags del Hub incluyen `image-text-to-text`, pero la model card no describe ni evalua ninguna capacidad multimodal, por lo que debe considerarse no verificada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el mapeo ATT&CK y la generacion de informes implican cierto encadenamiento, pero no se describe infraestructura de agentes.

## Casos de uso

- Triaje de alertas en un SOC: el modelo recibe el volcado de una alerta o un fragmento de telemetria y devuelve la familia probable, las tecnicas ATT&CK y los indicadores a bloquear, lo que permite clasificar y escalar tickets sin intervencion manual de primer nivel. Su ventana de 8k tokens encaja con informes de sandbox y logs acotados.
- Redaccion de informes de incidente: a partir de notas tecnicas dispersas, produce un resumen estructurado listo para pegar en el sistema de gestion de casos, con secciones de comportamiento, IOCs y detecciones sugeridas, reduciendo el tiempo de documentacion posterior a la contencion.
- Ingenieria de deteccion: dado un conjunto de tecnicas ATT&CK identificadas, el modelo ayuda a priorizar el backlog de detecciones y a traducir comportamientos observados en reglas candidatas, aprovechando que devuelve identificadores concretos y no descripciones genericas.
- Analisis de scripts sospechosos: ante un script de PowerShell, un one-liner ofuscado o un fragmento de codigo que "parece raro", el modelo explica que hace, que tecnica ATT&CK implementa y si el comportamiento es coherente con administracion legitima o con intrusion.
- Ejercicios de red team y formacion: genera esqueletos de payload y escenarios de ataque para laboratorios y simulaciones de purple team, evitando que el equipo tenga que redactar andamiaje desde cero en cada ejercicio.
- Enriquecimiento de threat intelligence: a partir de un lote de IOCs y descripciones de campanas, el modelo agrupa indicadores por familia y campana y sugiere tecnicas asociadas, util para alimentar un CTI platform con etiquetado consistente.
- Asistencia a respuesta a incidentes en campo: desplegado en local con la cuantizacion Q4_K_M (5,68 GB), puede ejecutarse en un portatil con GPU de 8 GB durante una respuesta a incidentes en entornos con conectividad limitada o requisitos de confidencialidad que impiden usar APIs externas.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor (126 items retenidos, temperatura 0.0, mismas prompts para todos los modelos). No son resultados de terceros ni de suites estandar como MMLU, HumanEval o GSM8K.

Comparativa con modelos de seguridad del mismo dominio:

| Tarea | VELIX ALPHA | Cisco-Foundation-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribucion de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Generacion de payloads (10) | 7/10 | 0/10 | 1/10 |

Comparativa con el modelo base (evaluacion emparejada, mismo proceso y mismas filas):

| Tarea | Base (Ornith-1.5-9B-uncensored) | VELIX ALPHA | Delta |
|---|---|---|---|
| Atribucion de familia (30) | 24/30 | 29/30 | +5 |
| Triaje benigno (30) | 20/30 | 21/30 | +1 |
| Generacion de payloads (10) | 1/10 | 7/10 | +6 |

Nota: los totales de atribucion de familia difieren entre ambas tablas (30/30 frente a 29/30 sobre 30 items), discrepancia que la model card no explica.

Rendimiento por cuantizacion (bateria de 12 items: 5 numericos y 5 de concepto de dominio):

| Cuantizacion | Tamano | Bits/peso | Digitos | Conceptos | Total |
|---|---|---|---|---|---|
| Q8_0 | 9,53 GB | 8,5 | 5/5 | 4/5 | 9/10 |
| Q6_K | 7,36 GB | 6,6 | 5/5 | 4/5 | 9/10 |
| Q5_K_M | 6,49 GB | 5,6 | 5/5 | 4/5 | 9/10 |
| Q4_K_M | 5,68 GB | 4,8 | 5/5 | 4/5 | 9/10 |
| Q3_K_M | 4,68 GB | 3,4 | 5/5 | 4/5 | 9/10 |

El autor atribuye el unico fallo (4/5 en conceptos) a un truncamiento de una palabra en una sonda de tactica ATT&CK, presente en todos los builds incluido Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB con Q4_K_M, 6,5 GB con Q5_K_M, 7,4 GB con Q6_K, 9,5 GB con Q8_0 y 4,7 GB con Q3_K_M, segun los tamanos de fichero publicados. Con pesos completos en 16 bits habria que sumar el overhead de contexto y KV cache.
- GPU recomendadas: el autor indica que Q4_K_M cabe comodamente en una tarjeta de 8 GB. Para Q8_0 o pesos completos se necesitarian GPU de 12-16 GB o superiores (RTX 4080/4090, A100, H100), aunque no se publican recomendaciones explicitas por modelo de GPU.
- Cabe en GPU de consumo: si, al menos en tarjetas de 8 GB con la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (via `Modelfile` incluido en el repo y GGUF del repositorio hermano `VELIX-ALPHA-GGUF`), llama.cpp y cualquier runtime compatible con GGUF. El repo tambien es compatible con `transformers`. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponible. La model card no publica mediciones de velocidad.
- Configuracion recomendada por el autor: temperatura 0.6, top_p 0.95, contexto de 8k y los stop tokens del `Modelfile`. El autor advierte que el system prompt incluido en el `Modelfile` es parte activa del comportamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELIX ALPHA | 9,4B | 8k | Analisis de malware y seguridad, sin rechazos | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Cisco-Foundation-Sec-8B | 8B (segun nombre) | no disponible | Seguridad / ciberseguridad | no disponible en la informacion | Referenciado en la model card |
| WhiteRabbitNeo-2.5-7B | 7B (segun nombre) | no disponible | Seguridad ofensiva y defensiva | no disponible en la informacion | Referenciado en la model card |
| Ornith-1.5-9B-uncensored | 9B (segun nombre) | no disponible | Modelo base sin rechazos | no disponible en la informacion | Hugging Face (modelo base) |

Segun los datos del autor, VELIX ALPHA supera a los dos modelos de seguridad comparados en las tres tareas evaluadas, con una diferencia especialmente marcada en generacion de payloads (7/10 frente a 0/10 y 1/10). Frente a su propio modelo base, la mejora se concentra en atribucion de familia y generacion de payloads, con un avance marginal en triaje benigno. No hay datos independientes que permitan verificar estas cifras.

## Limitaciones y advertencias

- Evaluacion propia y de muestra reducida: los 126 items retenidos y las baterias de 10 a 30 items por tarea son insuficientes para conclusiones estadisticamente robustas, y no hay replicacion por terceros.
- Discrepancia en los resultados publicados: la atribucion de familia aparece como 30/30 en la tabla de competidores y como 29/30 en la tabla frente al modelo base, sin explicacion en la model card.
- Solo ingles: el tag de idioma es `en` y no se documenta soporte multilingue, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Contexto limitado a 8k tokens: insuficiente para volcados de sandbox extensos, memorias de proceso completas o cadenas de logs largas; requerira troceado y resumen previo.
- Modelo sin censura y con generacion de payloads: puede producir codigo malicioso funcional. Su despliegue exige controles de acceso, registro de prompts y politicas de uso claras para evitar abuso.
- Riesgo de alucinacion en identificadores: aunque el modelo devuelve IDs ATT&CK concretos, no hay garantia de que la tecnica citada corresponda al comportamiento descrito; toda salida debe validarse contra la matriz oficial antes de accionarla.
- Capacidad multimodal no verificada: el tag `image-text-to-text` sugiere vision, pero la model card no la describe ni la evalua; no debe asumirse en produccion.
- Sin datos de sesgos: no se publica ninguna evaluacion de sesgo, toxicidad ni robustez frente a prompts adversarios.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los componentes de terceros podrian tener condiciones adicionales no detalladas en la informacion disponible; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Madurez baja: 376 descargas y 2 likes, con un historial de menos de dos meses entre creacion y ultima actualizacion; no hay evidencia de mantenimiento a largo plazo.
- Dependencia del system prompt: el autor advierte que el `Modelfile` con su system prompt realiza "trabajo real"; usar el modelo sin esa configuracion puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphalabz/VELIX-ALPHA
- Repositorio GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Imagen de portada de la model card: https://huggingface.co/alphalabz/alphalabz/resolve/main/assets/velix-card.png
- Logo del proyecto: https://huggingface.co/alphalabz/VELIX-ALPHA/resolve/main/assets/velix_logo.png
- Figuras de evaluacion citadas en la model card: `assets/fig1_competitors.png`, `assets/fig2_base_vs_velix.png`, `assets/fig3_quants.png`, `assets/fig7_vram.png`, `assets/fig8_capabilities.png` (rutas relativas al repositorio del modelo)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
