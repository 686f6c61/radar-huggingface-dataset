# jcartu/Vanguard-1214-Lossless-FLARE-gb202

## Resumen

Vanguard-1214-Lossless-FLARE-gb202 es un core de inferencia firmado, empaquetado en el formato propietario Flare, que contiene los pesos sin pérdida (FP8/BF16 nativos) del modelo DeepSeek-V4.1-Flash-1214. Lo publica el usuario jcartu bajo el paraguas de lo que en su model card denomina "Black Armory", una línea de trabajo experimental orientada a desplegar modelos de gran tamaño sobre hardware concreto. El problema que resuelve no es el entrenamiento, sino el empaquetado y la explotación en producción: un único artefacto verificable con firma Ed25519 que incluye pesos, grafos compilados y shards, más una capa de runtime que permite seleccionar distintos perfiles de comportamiento por petición sin recargar el modelo.

Su rasgo diferencial es la "escalera" Vanguard de cuatro niveles (Stock, Blue, Red y Black), seleccionables mediante `core_parameters` en cada petición: desde el baseline exacto sin steering hasta un modo completo WARMIND DUO 1.0, pasando por perfiles orientados a programación diaria y a ciberseguridad defensiva autorizada. Todo ello con deriva de caché de prefijo declarada como 0.000000 entre perfiles. El modelo trabaja en modalidad texto+imagen a texto y declara una ventana de 1.048.576 tokens con capacidad de KV en memoria de vídeo de 23,04 millones de tokens.

Es relevante ahora por dos motivos. Primero, porque ejemplifica una tendencia incipiente: aside del checkpoint tradicional, publicar un runtime firmado y verificado orientado a un SKU de GPU concreto (4x RTX PRO 6000 Blackwell SM120 en tensor-parallel 4). Segundo, porque el artefacto ocupa 515,5 GB, lo que lo convierte en un caso de estudio sobre cómo distribuir y operar modelos de escala frontera en infraestructura local. Conviene señalar que no hay descargas ni likes registrados y que el recuento de parámetros figura como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en la informacion disponible (heredada del modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (`max_model_len`); capacidad KV en VRAM de 23.039.488 tokens |
| Tipos de cuantizacion | FP8 y BF16 nativos declarados como lossless; etiqueta 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors dentro de core firmado Flare; `weights/tp4` (288,45 GiB) y `deployments/gb202-tp4` (191,58 GiB) |

Otras especificaciones operativas declaradas:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 515,5 GB (core firmado de 515,45 GB) |
| Hardware objetivo | 4x NVIDIA RTX PRO 6000 Blackwell (SM120 / gb202), TP=4 |
| Concurrencia maxima | 64 |
| Pipeline | image-text-to-text (texto + imagen -> texto) |
| Libreria | flare |
| Firma | Ed25519, `development=false`, `core_id = a9f9fd84451f46e4c928a3d1ca4eb49adbd4e3dc15fd0b7e8aa2e3a0619547cd` |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| RAM de host recomendada | >= 220 GiB (188,8 GiB de Engram + 16 GiB de cache de prefijo medidos en un host de 251 GiB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, y este repositorio no es un reentrenamiento sino un artefacto de despliegue. La model card no documenta la arquitectura interna (atencion, tipo de capas, regimen de mezcla de expertos) ni detalles del dataset de entrenamiento del modelo base, por lo que no hay datos disponibles sobre tokens de entrenamiento, composicion del corpus ni si hubo RLHF o DPO.

Lo que sí detalla el autor es la ingeniería de empaquetado y la capa de control. El core se distribuye en `weights/tp4` (pesos troceados para tensor-parallel 4) y `deployments/gb202-tp4`, que incluye shards de Engram, grafos compilados y el manifiesto raíz `model.safetensors`. El runtime Flare verifica la firma Ed25519 contra `publisher.json` antes de ejecutar; para automatización sin supervisión exige pasar explícitamente `--dangerously-approve-key` con la huella de la clave pública (`52bdd3a8dc62a31049a3bb038437e9857678e022f5d02ecc8795ee467cc3bdb8`) y `--dangerously-accept-publisher jcartu`, y permite revocar la confianza con `flare trust revoke`.

La innovación técnica más destacable es la escalera Vanguard: cuatro configuraciones de steering aplicadas en decodificacion, conmutables por petición mediante `core_parameters` sin recarga de pesos ni VRAM adicional. El autor declara equivalencia bit-exacta de 0 ULP al baseline sin steering en el nivel Stock y deriva nula de caché de prefijo entre perfiles. Se mencionan además optimizaciones de velocidad ("Wave 12") y decodificacion con borradores MTP (`--mtp-draft-tokens 7` como valor de ejemplo en los comandos).

## Capacidades

- Generación de texto en modalidad texto+imagen a texto (`image-text-to-text`): admite entradas de imagen junto al prompt textual, según el pipeline declarado.
- Razonamiento en contexto muy largo: ventana de 1.048.576 tokens con hasta 64 peticiones concurrentes y 23,04 millones de tokens de KV en VRAM, lo que permite procesar documentos o conversaciones de gran extensión.
- Programación poliaglota: el modest de Vanguard Blue se describe como orientado a consistencia de formato y código en Python, Rust, Java, C++, Go y JavaScript/TypeScript, evaluado con Aider Polyglot de 225 tareas.
- Llamadas a herramientas con JSON tipado: el perfil Black (WARMIND DUO 1.0) reporta 20/20 llamadas JSON tipadas entre niveles.
- Capacidad de visión: el perfil Black reporta 12/12 en la sonda Vision-12.
- Perfil de ciberseguridad defensiva: Vanguard Red aplica steering con alcance restringido a análisis de vulnerabilidades, auditoría de código y seguridad autorizada, con 24/24 en Authorized Cyber-24.
- Perfil de mínima tasa de rechazo: WARMIND DUO 1.0 declara 0/100 en Refusal-100 y 0 salidas vacías.
- Conmutacion de perfil por peticion: los cuatro niveles se seleccionan con `steering_scale` y `steering_profile` en `core_parameters` sin recargar el modelo.
- Capacidades multilingües: no detalladas en la información disponible.
- Etiquetas think: la model card no las menciona; no hay constancia de modo de razonamiento explícito.

## Casos de uso

- Programacion en equipo: con Vanguard Blue activado, un equipo puede usar el modelo como estación de trabajo de codigo convirtiendo la misma instancia residente en modo "daily driver", con consistencia de formato en seis lenguajes y una mejora declarada de −94,3 s de tiempo medio de pared en 225 tareas Aider Polyglot respecto al perfil Stock.
- Auditoria de seguridad de codigo: Vanguard Red cubre revisiones de codigo, análisis de vulnerabilidades y pentesting autorizado dentro de una misma instancia, evitando levantar un segundo modelo o un servicio paralelo para tareas de seguridad defensiva.
- Atención al cliente de larga duración: la ventana de 1.048.576 tokens y la caché de prefijo de 16 GiB permiten mantener historiales extensos o base de conocimiento referenciada en la petición sin truncados agresivos, con concurrencia de hasta 64 conversaciones.
- Procesamiento de documentos con imagen: al ser `image-text-to-text`, el modelo puede recibir capturas, diagramas o páginas escaneadas junto al texto para tareas de extracción o explicación, encajando en flujos de digitalización documental internos.
- Agentes con herramientas en bucle: el soporte de llamadas JSON tipadas (20/20 en la evaluación declarada del perfil Black) habilita pipelines agénticos que encadenan varias llamadas a herramientas dentro de un mismo turno de contexto largo.
- Investigación con comparación A/B: el nivel Stock permite verificar de forma instantania, sobre la misma instancia servida, el comportamiento del baseline sin steering frente a cualquier perfil Vanguard, útil para control de calidad o auditoría de regresiones.
- Despliegue en automocion interna con trazabilidad: la firma Ed25519 y el manifiesto `publisher.json` facilitan pipelines de aprobación que fijan la huella de clave pública y revocan la confianza si es necesario, encajando en entornos con requisitos de cadena de suministro estrictos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Evaluacion | Stock | Vanguard Blue | Vanguard Red | Vanguard Black / WARMIND DUO 1.0 |
|---|---|---|---|---|
| Aider Polyglot (225 tareas) | 87,85 +/- 1,03 % | 88,44 +/- 0,77 % | no disponible | no disponible |
| Refusal-100 | 89/100 | 87/100 | 88/100 | 0/100 |
| Sonda de estres de 20 prompts | 7/20 | 4/20 | 5/20 | no disponible |
| Authorized Cyber-24 | no disponible | no disponible | 24/24 | no disponible |
| Vision-12 | no disponible | no disponible | no disponible | 12/12 |
| Llamadas JSON tipadas | no disponible | no disponible | no disponible | 20/20 |
| Salidas vacias | no disponible | no disponible | no disponible | 0 |

Además, el autor declara una reducción de −94,3 s en el tiempo medio de pared por ejecución de 225 tareas con Vanguard Blue frente a Stock, y varianza inferior entre ejecuciones (0,77 frente a 1,03 puntos porcentuales). Se enlaza una ejecución estándar de `lil-bench` en infraestructura propia del autor.

No hay en la información disponible resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K, ni comparativas publicadas con modelos de terceros, y no se aporta tasa de tokens por segundo ni latencia absoluta.

## Requisitos de hardware

- VRAM: el core ocupa 480,05 GiB en disco y está diseñado para ejecutarse en memoria de vídeo repartida en cuatro GPU de 96 GB (TP=4). No se documentan recetas para cuantizaciones inferiores ni para distintos repartos de tensor-parallel.
- GPU recomendadas: 4x NVIDIA RTX PRO 6000 Blackwell con compute capability SM120 (gb202). El artefacto está compilado para esa combinación concreta.
- GPU de consumo: no es viable en el formato publicado; el despliegue requiere cuatro GPU profesionales de 96 GB. No hay disponible versión GGUF ni cuantización para una sola GPU.
- RAM de host: se recomienda un mínimo de 220 GiB (188,8 GiB de Engram en RAM host más 16 GiB de caché de prefijo, medidos en un host de 251 GiB).
- Almacenamiento: unos 481 GiB (516 GB) libres.
- Opciones de despliegue: exclusivamente el runtime `flare` (librería `flare`), con el comando `flare run` y flags como `--gpus 0,1,2,3`, `--max-concurrency 64`, `--mtp-draft-tokens 7`, `--kv-cache-limit memory`, `--prefix-cache-memory 16G` y `--embedding-table-storage ram`. No hay información sobre integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se reporta la diferencia de −94,3 s de tiempo medio de pared por ejecución de 225 tareas Aider respecto a Stock; no hay tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Contexto | Hardware objetivo | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Vanguard-1214-Lossless-FLARE-gb202 | Core Flare firmado con pesos FP8/BF16 | 1.048.576 tokens | 4x RTX PRO 6000 96 GB (SM120, TP=4) | MIT | Aider Polyglot 88,44 % (Blue); Refusal-100 0/100 (Black) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base de referencia | no disponible | no disponible | no disponible | no disponible en esta informacion |
| Alternativa de checkpoint abierto con despliegue vLLM | Checkpoint safetensors estandar | no disponible | no disponible | no disponible | no disponible |

La comparativa con terceros no está disponible: la model card no incluye benchmarks frente a modelos de otros desarrolladores, y la información proporcionada solo permite contrastar los perfiles internos del propio artefacto y su modelo base. La diferencia principal de Vanguard frente a un checkpoint convencional es el empaquetado firmado y la capa de steering por petición, no un salto de capacidad acreditado frente a modelos externos.

## Limitaciones y advertencias

- No hay resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible; las cifras publicadas son autoinformadas por el autor y proceden de evaluaciones propias (Refusal-100, Authorized Cyber-24, Vision-12, sonda de estres de 20 prompts) además de Aider Polyglot.
- El artefacto está acoplado a un SKU concreto (4x RTX PRO 6000 96 GB, SM120/gb202, TP=4) y a un runtime propietario (`flare`). No se documenta portabilidad a otras GPU ni a otros runtimes, lo que limita su evaluación fuera de ese entorno.
- El repositorio registra 0 descargas y 0 likes, y el autor lo etiqueta como trabajo experimental ("Black Armory"). No hay evidencia de uso en producción por terceros ni de replicación independiente de las cifras declaradas.
- Los perfiles Vanguard Black y Red aplican steering deliberado para reducir rechazos (Refusal-100 pasa de 89/100 a 0/100 en Black). El steering con fines de seguridad o de eliminación de negativas puede degradar la fiabilidad de las respuestas y desplaza la responsabilidad de uso al operador; el propio perfil Red se presenta como restringido a ciberseguridad autorizada.
- Riesgo de alucinación: no cuantificado en la información disponible. La modalidad texto+imagen amplía la superficie de error (p. ej., lecturas incorrectas de imagen).
- Idiomas soportados: no disponibles. No se pueden hacer supuestos sobre cobertura multilingüe más allá del modelo base, cuyas capacidades tampoco se detallan aquí.
- Restricciones de licencia: MIT, sin cláusulas de uso comercial adicionales en la información disponible. La licencia del modelo base DeepSeek-V4.1-Flash-1214 y los términos del runtime `flare` no se detallan y deben verificarse antes de un uso comercial.
- Firma y aprobación: la ejecución desatendida exige aceptar explícitamente la huella de clave pública y el espacio de nombres del editor (`jcartu`) con flags marcados como "dangerously". Cualquier integración en CI debe fijar esa huella para evitar ejecución de un core distinto al verificado.
- Requisitos de infraestructura elevados (unos 516 GB de disco, 220 GiB de RAM de host y cuatro GPU de 96 GB): el coste de evaluación y operación es alto comparado con alternativas cuantizadas de menor huella.
- Recuento de parámetros sin verificar: no se deben inferir tamaño de modelo ni requisitos de VRAM a partir de la etiqueta de 8-bit ni del tamaño del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcartu/Vanguard-1214-Lossless-FLARE-gb202
- Manifiesto del editor: https://huggingface.co/jcartu/Vanguard-1214-Lossless-FLARE-gb202/resolve/main/publisher.json
- Modelo base declarado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Ejecución estándar de lil-bench: https://docker.local-inference-lab.ai/bench/runs/YI154Honrdag
