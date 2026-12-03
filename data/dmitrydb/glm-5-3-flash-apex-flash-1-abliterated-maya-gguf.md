# DmitryDB/GLM-5.3-Flash-apex-flash-1-abliterated-Maya-GGUF

## Resumen

GLM-5.3-Flash-apex-flash-1-abliterated-Maya-GGUF es una coleccion de cinco cuantizaciones GGUF de precision mixta (denominadas Project Maya: Maya-XS, Maya-S24, Maya-S-v2, Maya-M y Maya-L) del modelo `cantina-security/apex-flash-1-abliterated`, publicadas por el usuario DmitryDB. El modelo base es a su vez un derivado "abliterated" de `cantina-security/apex-flash-1`, un post-entrenamiento por refuerzo del `zai-org/GLM-5.3-Flash` orientado a investigacion de seguridad (lectura de codigo, uso de herramientas, explotacion y verificacion de efectos en un objetivo en ejecucion). La arquitectura es un transformer de mezcla de expertos (MoE) con 46 bloques, 288 expertos enrutados (8 activos mas 1 compartido) y una longitud de contexto de 1.048.576 tokens.

La particularidad de esta publicacion no es el modelo en si, sino el sistema de despliegue Project Maya: un esquema de tiering que coloca los expertos "calientes" en VRAM de GPU, los "templados" en RAM del sistema fijada (pinned) y los "frios" en SSD NVMe, de modo que el modelo completo de aproximadamente 321.000 millones de parametros puede ejecutarse de forma interactiva en hardware de consumidor o estacion de trabajo. Las cinco variantes cubren desde 73,41 GB (Maya-XS, pensada para 64 GB de RAM mas una GPU de 24 GB) hasta 156,32 GB (Maya-L, la de mayor precision).

El modelo es relevante ahora por dos motivos: por un lado, demuestra que es viable servir un MoE de gran escala en hardware modesto mediante cuantizacion agresiva por capas y offload por niveles; por otro, la variante abliterated elimina de forma amplia el comportamiento de rechazo, lo que la hace atractiva para investigacion de seguridad ofensiva autorizada pero tambien peligrosa para uso general sin salvaguardas. La licencia es MIT y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm5-next): 46 bloques, 3 bloques densos iniciales, 288 expertos enrutados, 8 activos + 1 compartido, capa NextN/MTP en blk.45 |
| Parametros totales | Aproximadamente 321.000 millones (modelo completo); el repo de safetensors declara 1.171.080.448 como dato del checkpoint base cuantizado |
| Parametros activos | 8 de 288 expertos enrutados + 1 compartido por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF de precision mixta: IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ4_XS, Q3_K, Q4_K, Q5_K, Q6_K (segun variante) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (5 variantes Maya), con artefactos complementarios: DFlash 2 drafter, proyector de vision F16 + vocab, vector de control de rechazo |

Variantes Maya publicadas:

| Variante | Shards | Tamano total | `file_type` GGUF | Perfil |
|---|---:|---:|---|---|
| Maya-XS | 2 | 73,41 GB (68,37 GiB) | `MOSTLY_IQ3_M (24)` | 64 GB RAM + 1 GPU 24 GB, KV cache int8 |
| Maya-S24 | 2 | 94,70 GB (88,20 GiB) | `MOSTLY_IQ2_XXS (19)` | Ajustada a 24 GB VRAM (RTX 3090/4090) |
| Maya-S-v2 | 3 | 96,47 GB (89,84 GiB) | `MOSTLY_IQ2_XXS (19)` | Equilibrada compacta |
| Maya-M | 3 | 116,00 GB (108,04 GiB) | `MOSTLY_IQ2_M (28)` | Precision media |
| Maya-L | 4 | 156,32 GB (145,58 GiB) | `MOSTLY_IQ4_XS (26)` | Maxima precision de la serie |

## Arquitectura y entrenamiento

El modelo base `apex-flash-1` es un post-entrenamiento por aprendizaje por refuerzo (RL) sobre `zai-org/GLM-5.3-Flash`, que emplea la arquitectura `glm5-next`: un transformer de mezcla de expertos con 46 bloques, de los cuales los 3 primeros son densos, seguidos de 288 expertos enrutados con 8 activos y 1 experto compartido por token. Incluye una capa NextN/MTP (multi-token prediction) en el bloque `blk.45` que actua como draft layer para decodificacion especulativa. El contexto nativo alcanza 1.048.576 tokens.

La variante `apex-flash-1-abliterated` aplica tecnicas de abliteration (ablacion de direcciones de rechazo en el espacio de activaciones) que modifican de forma amplia el comportamiento de negativa del modelo, no solo en tareas de seguridad. Sobre esta variante, el autor de la publicacion aplica cuantizacion GGUF de precision mixta por capas: los expertos enrutados reciben cuantizaciones muy agresivas (IQ1_S a IQ4_XS segun variante) mientras que atencion, expertos compartidos y capas densas conservan mayor precision (Q4_K a Q6_K). Las capas MoE de los extremos (`blk.3..6` y `blk.41..44`) reciben tratamiento especial de sensibilidad con mayor precision en las proyecciones down. Cada variante contiene 1.412 tensores. El repo incluye ademas un drafter DFlash 2, un proyector de vision en F16 con su vocab y un vector de control de rechazo, asi como configuraciones de lanzamiento y telemetria de runtime en `recipes/`. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y resolucion de problemas, heredado del post-entrenamiento RL del modelo base.
- Generacion y lectura de codigo, orientada a investigacion de seguridad (analisis de vulnerabilidades, desarrollo de exploits).
- Uso de herramientas (tool calling / function calling) y razonamiento multi-paso orientado a agentes.
- Capacidades de vision: el checkpoint conserva la arquitectura `image-text-to-text`, con proyector de vision F16 incluido; el rendimiento en imagen y video no ha sido evaluado para esta variante.
- Decodificacion especulativa mediante la capa NextN/MTP y el drafter DFlash 2 incluido.
- Multilingue limitado a ingles y chino.
- Comportamiento de rechazo atenuado de forma amplia (variante abliterated), pensado para investigacion de seguridad autorizada.

## Casos de uso

- Investigacion de seguridad ofensiva autorizada: el modelo puede leer codigo fuente, razonar sobre posibles vulnerabilidades, construir un exploit y verificar su efecto en un objetivo en ejecucion, que es exactamente el flujo para el que fue post-entrenado `apex-flash-1`. Requiere entorno propio o con permiso explicito.
- Analisis de codigo a gran escala: con 1M de tokens de contexto puede ingerir repositorios completos o grandes bases de codigo en una sola pasada para auditoria, revision o deteccion de patrones inseguros.
- Despliegue en estacion de trabajo con GPU de consumo: la variante Maya-XS (73,41 GB) permite ejecutar un MoE de aproximadamente 321.000 millones de parametros en un equipo con 64 GB de RAM y una GPU de 24 GB gracias al tiering de expertos entre VRAM, RAM fijada y NVMe.
- Servicio de inferencia con 24 GB de VRAM: Maya-S24 esta calibrada especificamente para RTX 3090/4090, dejando margen de VRAM para slots de expertos, lo que permite montar un endpoint conversacional local sin GPU de datacenter.
- Asistente de agentes con tool calling: la combinacion de contexto largo, uso de herramientas y capa MTP para decodificacion especulativa lo hace adecuado para pipelines de agentes que encadenan varias llamadas y necesitan mantener estado.
- Evaluacion de robustez y red-teaming de salvaguardas: al ser una variante abliterated, sirve para estudiar como se comportan los filtros de rechazo y para construir defensas frente a modelos sin alineamiento.
- Prototipado de pipelines multimodales: el proyector de vision incluido permite experimentar con entradas imagen-texto, aunque sin garantias de calidad al no haberse evaluado esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente de que la variante abliterated no ha pasado una evaluacion completa independiente, que los resultados de `apex-flash-1` estandar no deben atribuirse a este derivado y que los benchmarks de cuantizacion de las builds Maya de `GLM-5.3-Flash` estandar no deben asumirse transferibles sin evaluacion propia.

## Requisitos de hardware

- VRAM estimada: depende de la variante. Maya-XS esta pensada para 1 GPU de 24 GB con KV cache int8; Maya-S24 para 24 GB VRAM (RTX 3090/4090); las variantes S-v2, M y L requieren mas VRAM o mayor dependencia del offload a RAM y NVMe.
- RAM del sistema: Maya-XS asume 64 GB de RAM. Las variantes mayores necesitan mas RAM fijada para los expertos templados.
- Almacenamiento: NVMe SSD para los expertos frios; el tamano del repo es de 1,8 GB de metadatos pero las variantes completas ocupan entre 73,41 GB y 156,32 GB.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para las variantes XS y S24; A100/H100 para servir sin offload.
- Cabe en GPU de consumo: si, mediante el esquema Project Maya de tiering de expertos entre VRAM, RAM y SSD.
- Opciones de despliegue: el ecosistema Project Maya (repositorio `mw00/project-maya`) con configuraciones de lanzamiento y telemetria en `recipes/`; al ser GGUF, es compatible con el ecosistema llama.cpp, aunque el autor no detalla otros backends.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via NextN/MTP y DFlash 2 deberia reducir la latencia por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-apex-flash-1-abliterated-Maya (este) | ~321B totales, 8+1 expertos activos | 1.048.576 | MIT | GGUF, 5 variantes | Abliterated, tiering Project Maya |
| zai-org/GLM-5.3-Flash | ~321B totales (misma arquitectura glm5-next) | 1.048.576 | no disponible en la informacion | Pesos originales | Modelo upstream sin post-entrenamiento de seguridad |
| cantina-security/apex-flash-1 | ~321B totales | 1.048.576 | no disponible en la informacion | Pesos originales | Version estandar con rechazo intacto |
| cantina-security/apex-flash-1-abliterated | ~321B totales | 1.048.576 | no disponible en la informacion | Pesos originales | Base directa de estas cuantizaciones |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated modifica el comportamiento de rechazo de forma amplia, no solo en tareas de seguridad: puede producir contenido que el modelo estandar rechazaria, lo que exige revision humana en produccion.
- No ha pasado una evaluacion completa independiente; los benchmarks de `apex-flash-1` estandar no son atribuibles a este derivado.
- El rendimiento en imagen y video no ha sido evaluado para esta variante, pese a conservar la arquitectura `image-text-to-text`.
- Las cuantizaciones agresivas (IQ1_S, IQ2_XXS) de las variantes XS y S24 pueden degradar la calidad respecto al checkpoint original; no se han publicado evaluaciones de las builds Maya de este derivado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva en las variantes de menor tamano.
- Idiomas limitados a ingles y chino; el castellano no figura como idioma soportado oficialmente.
- El uso previsto es investigacion de seguridad autorizada en entornos propios o con permiso; el uso ofensivo sin autorizacion puede infringir legislacion.
- La licencia MIT permite uso comercial, pero la ausencia de salvaguardas de rechazo traslada al desplegador toda la responsabilidad sobre el contenido generado.
- El esquema Project Maya depende de hardware especifico (NVMe, RAM suficiente) y de su propio runtime; no es un despliegue estandar de llama.cpp sin configuracion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/DmitryDB/GLM-5.3-Flash-apex-flash-1-abliterated-Maya-GGUF
- Modelo base: https://huggingface.co/cantina-security/apex-flash-1-abliterated
- Modelo base estandar: https://huggingface.co/cantina-security/apex-flash-1
- Modelo upstream: https://huggingface.co/zai-org/GLM-5.3-Flash
- Project Maya (repositorio): https://github.com/mw00/project-maya
- Pagina Apex de Cantina Security: https://www.cantina.security/apex
- Post de lanzamiento de Apex Flash: https://www.cantina.security/apex-flash
- Yeta (partner): https://yeta.ai/
