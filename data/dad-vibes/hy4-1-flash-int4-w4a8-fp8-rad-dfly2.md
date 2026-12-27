# dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2

## Resumen

`dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2` es una conversion comunitaria del checkpoint `tencent/Hy4.1-flash-INT4`, empaquetada en un unico contenedor RAD para el motor de inferencia Radiance. La conversion, publicada el 24 de diciembre de 2026 por el usuario dad-vibes, agrupa en un solo fichero de 215,4 GB los pesos INT4 de los expertos enrutados, las capas de atencion en FP8 con escalado por bloques, las tablas Engram en BF16, la torre de vision y los pesos del drafter DFly2.1, de forma que no se necesita un fichero de draft separado para la decodificacion especulativa.

El modelo base procede de Tencent y pertenece a la familia Hy4.1 Flash, disenada para inferencia de bajo coste por token. El empaquetado esta orientado de forma explicita a hardware AMD Radeon AI PRO R9700 (32 GiB por tarjeta): viene con un perfil `hy41-4card` verificada por el autor con cuatro tarjetas en TP4 y un limite de contexto de 32.768 tokens, atendiendo hasta ocho peticiones activas y cuatro tokens de draft adaptativos. La relevancia de esta entrada radica en que demuestra inferencia nativa con decodificacion especulativa DFly2.1 en Windows sobre GPU AMD no NVIDIA, un escenario poco cubierto por los ecosistemas habituales.

Se trata de un modelo multimodal (texto y vision) con soporte de razonamiento y tool calling, aunque los detalles de arquitectura y entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos enrutados (MoE) segun los pesos descritos; arquitectura exacta no disponible |
| Parametros totales | No disponible (el repositorio contiene 43.621 tensores de pesos; el numero de parametros no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (limite del perfil `hy41-4card`; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | INT4 (expertos enrutados W4A8 con escalas BF16 en grupos de 128), FP8 con escalado por bloques (atencion), BF16 (tablas Engram y torre de vision), FP8 en cabeza de salida del drafter e INT4 en la correccion de logits del drafter |
| Idiomas soportados | Ingles y chino verificados en las pruebas del autor; lista completa no disponible |
| Licencia | Tencent Hy License (identificador `tencent-hy-license`, campo `license: other`), incluida la Seccion 10 |
| Formato de pesos | Contenedor RAD (unico fichero `.rad` de 200,61 GiB, repartido en 21 partes y reensamblado con SHA-256); consumo mediante libreria `radiance` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura completa del modelo base ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que si describe es la composicion del contenedor: 43.621 tensores que incluyen los expertos enrutados cuantizados a INT4 con escalas BF16 en grupos de 128, atencion en FP8 con escalado por bloques, tablas Engram en BF16, torre de vision y 87 tensores del drafter. La presencia de expertos enrutados confirma una arquitectura de mezcla de expertos, y la de tablas Engram y torre de vision indica un modelo multimodal.

La innovacion tecnica destacable es el sistema de decodificacion especulativa DFly2.1 empaquetado en el mismo fichero: el drafter cuenta con su propia cabeza de salida en FP8 y una correccion de logits en INT4, y el servidor verifica propuestas aceptadas durante la decodificacion (el autor registra aceptacion de propuestas DFly2.1 en ambas configuraciones). El perfil de cuatro tarjetas mantiene todos los expertos en VRAM, ejecuta la torre de vision desde RAM del sistema y lee bajo demanda 118 GiB de tablas Engram BF16 desde SSD, con KV en BF16.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de razonamiento en modo extendido (las pruebas incluyeron generacion de 256 tokens por prompt, razonamiento incluido).
- Aritmetica basica y seguimiento de conversaciones multi-turno (los 19 casos de prueba cubrieron follow-ups).
- Recuperacion de informacion del contexto (pruebas de recall).
- Llamadas a herramientas (tool calling), verificadas en la bateria de pruebas del autor.
- Reconocimiento de imagenes mediante torre de vision.
- Procesamiento de video H.264.
- Decodificacion especulativa con DFly2.1 integrada en el contenedor.
- Atencion concurrente: hasta ocho peticiones activas en el perfil de cuatro tarjetas (probado con una rafaga de ocho peticiones de prompts cortos; no se probaron ocho contextos completos simultaneos).
- Capacidades de agentes y razonamiento multi-paso: no documentadas de forma explicita en la informacion disponible.

## Casos de uso

- Inferencia multimodal en entornos Windows con GPU AMD: el paquete permite ejecutar un modelo de texto y vision sobre Radeon AI PRO R9700 sin depender de CUDA, con un script `serve.ps1` que descarga y verifica las 21 partes.
- Asistentes conversacionales en chino e ingles: el modelo cubre conversaciones multi-turno con follow-ups y ventanas de hasta 32.768 tokens en el perfil de cuatro tarjetas, suficiente para hilos de atencion al cliente con historial largo.
- Automatizacion con tool calling: las llamadas a funciones verificadas permiten integrar el modelo en flujos que consultan APIs o ejecutan acciones estructuradas.
- Analisis y descripcion de imagenes: la torre de vision habilitada permite clasificar o describir imagenes en pipelines de revision de contenido.
- Procesamiento de video H.264: el soporte verificado de video permite resumir o etiquetar clips cortos en tareas de moderacion o indexado.
- Calculo y razonamiento de apoyo: las pruebas de aritmetica y razonamiento indican utilidad como asistente interno para resolucion de problemas sencillos con traza de razonamiento visible.
- Servicio de alta concurrencia con prompts cortos: el perfil admite ocho peticiones activas, adecuado para endpoints con muchas consultas breves aunque no se hayan validado ocho contextos completos a la vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se han publicado mediciones de velocidad de decodificacion en servidor para peticiones unicas:

| Configuracion | Primer prompt | Mediana de tres | Ubicacion de expertos |
|---|---:|---:|---|
| 4 x 32 GiB R9700 (TP4) | 126,94 tokens/s | 133,97 tokens/s | Todos los expertos en VRAM |
| 2 x 32 GiB R9700 (TP2, solo prueba local) | 64,03 tokens/s | 87,67 tokens/s | Streaming adaptativo desde un pool de RAM fijada de 30 GiB |

Cada ejecucion uso tres prompts distintos no cacheados de 5.000 tokens y genero 256 tokens por prompt, razonamiento incluido. Ajustes aplicados: techo de nucleo a 3.200 MHz (-400 MHz), limite de placa a 255 W (-15%), -50 mV y VRAM a 2.700 MHz; un proceso, paralelismo de tensores exacto y sin acceso entre GPU. La prueba de dos tarjetas permitio dos peticiones activas y encolo el resto; la de cuatro tarjetas reservo 2 GiB extra en la cuarta GPU. Los resultados dependen del prompt, del hardware y de la memoria disponible.

## Requisitos de hardware

- Almacenamiento: 402 GiB libres en SSD durante el reensamblado de las 21 partes; el fichero resultante ocupa 215.406.645.248 bytes (200,61 GiB). Para reensamblado manual con `cat` se necesitan otros 201 GiB libres adicionales.
- VRAM: minimo verificado con 2 x 32 GiB (usando streaming adaptativo de expertos desde un pool de RAM fijada de 30 GiB); configuracion recomendada con 4 x 32 GiB con todos los expertos residentes en VRAM.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GiB en configuraciones de dos o cuatro tarjetas en TP2/TP4. No hay datos de ejecucion en GPU NVIDIA ni en GPU de consumo.
- RAM del sistema: el perfil de cuatro tarjetas ejecuta la torre de vision desde RAM y lee 118 GiB de tablas Engram BF16 desde SSD; el perfil de dos tarjetas usa un pool de 30 GiB de RAM fijada. El total de RAM no se detalla.
- Almacenamiento en NVMe/SSD rapido: necesario por la lectura bajo demanda de las tablas Engram en el perfil de cuatro tarjetas.
- Despliegue: motor Radiance con el perfil `hy41-4card`; en Windows, mediante `serve.ps1 hy41-4card -Fetch` con una build compatible de Brilliance (la release publica 2026.12.24 es anterior a este soporte). No se requiere plugin KTQ. La compatibilidad con Radiance estandar no esta verificada.
- Latencia y throughput: 133,97 tokens/s (mediana, cuatro tarjetas) y 87,67 tokens/s (mediana, dos tarjetas) en decodificacion de peticion unica, con los ajustes descritos arriba.
- No hay estimaciones de VRAM para cuantizaciones alternativas (GGUF, 8 bits) en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2 | No disponible (43.621 tensores; MoE INT4) | 32.768 tokens (perfil `hy41-4card`) | 133,97 tokens/s con 4 x R9700 (TP4) | Tencent Hy License | Hugging Face, Radiance/Brilliance |
| Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD | No disponible | No disponible | Recomendado por el autor para cuatro tarjetas; cifras no disponibles | No disponible | Hugging Face |
| Dyluhn/Hy4.1-flash-KTQ-3.5bpw-radiance | No disponible | No disponible | Recomendado por el autor para dos tarjetas; cifras no disponibles | No disponible | Hugging Face |
| tencent/Hy4.1-flash-INT4 (base) | No disponible | No disponible | No disponible | Tencent Hy License | Hugging Face |

Los dos perfiles alternativos citados usan ficheros de modelo distintos y van orientados a configuraciones de cuatro y dos tarjetas respectivamente; el paquete de dad-vibes se distingue por incluir el drafter DFly2.1 integrado y el soporte nativo en Brilliance. La conversion anterior de dad-vibes carece de los pesos de draft.

## Limitaciones y advertencias

- El modelo base no documenta arquitectura completa, conjunto de entrenamiento, numero de parametros ni procesos de alineamiento, lo que dificulta evaluar sesgos y calidad fuera de los casos de prueba del autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el autor solo verifico 19 peticiones concretas y el modelo no tiene benchmarks publicados.
- Idiomas: solo se acreditan ingles y chino; el rendimiento en castellano no ha sido probado ni documentado.
- Contexto limitado a 32.768 tokens en el perfil de cuatro tarjetas; no se probaron ocho contextos completos simultaneos.
- Licencia: Tencent Hy License con `license: other`; revisar la Seccion 10 y las condiciones de uso comercial antes de desplegar, ya que no es una licencia permisiva estandar.
- El soporte depende de una build de Brilliance posterior a la release 2026.12.24; la compatibilidad con Radiance estandar no esta verificada y la verificacion se hizo solo en Windows.
- Las comprobaciones de integridad del autor cubren unicamente la integridad de fichero (SHA-256 de los pesos y 85.758 ubicaciones del plano de datos), no la calidad ni la seguridad del modelo.
- El perfil de dos tarjetas es una prueba local del autor, no una configuracion soportada de forma general.
- El rendimiento medido depende del prompt, del hardware y de la memoria disponible; las cifras con caps de nucleo, potencia y VRAM reducidos no representan el maximo del hardware.

## Enlaces

- Hugging Face: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2
- Checkpoint base: https://huggingface.co/tencent/Hy4.1-flash-INT4/tree/511b3709fccd1889fbc2f5abb8b957fbdbaf1872
- Licencia: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2/blob/main/LICENSE
- NOTICE: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2/blob/main/NOTICE
- Brilliance (releases): https://github.com/adamczhang/Brilliance/releases
- Brilliance 2026.12.24: https://github.com/adamczhang/Brilliance/releases/tag/v2026.12.24
- Perfil alternativo para cuatro tarjetas: https://huggingface.co/Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD
- Perfil alternativo para dos tarjetas: https://huggingface.co/Dyluhn/Hy4.1-flash-KTQ-3.5bpw-radiance
