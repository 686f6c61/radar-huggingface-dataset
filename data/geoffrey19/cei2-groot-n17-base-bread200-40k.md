# Geoffrey19/cei2-groot-n17-base-bread200-40k

## Resumen

cei2-groot-n17-base-bread200-40k es un ajuste fino (post-entrenamiento completo) del modelo fundacional de robotica GR00T N1.7 de NVIDIA, desarrollado por el usuario Geoffrey19. Parte del checkpoint base nvidia/GR00T-N1.7-3B y se ha entrenado sobre 200 episodios reales de demostracion teleoperada para una tarea concreta de pick-and-place: recoger dos trozos de pan de una mesa y depositarlos en una bandeja de bambu, usando un brazo UR7e de seis ejes y una mano Inspire de seis actuadores. El modelo tiene 3.144.016.000 parametros (3,14 B) en 1.030 tensores, almacenados en float32, y el repositorio ocupa 12,6 GB.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso realista de GR00T N1.7 como modelo de politica visomotora (vision-language-action) para manipulacion robotica de un solo brazo con mano antropomorfa. Por otro, expone con detalle poco habitual el proceso de adaptacion: configuracion de modalidades, normalizacion por percentiles, chunking de acciones relativas de 16 pasos y una curva de perdida de entrenamiento completa. Es un ejemplo de como se especializa un modelo fundacional de robotica en un embodiment concreto.

El modelo no incluye evaluacion de politica: los 200 episodios se usaron integramente para entrenamiento, sin split de validacion, y el resultado de la tarea no se evaluo en ningun episodio. Por tanto, la perdida reportada mide ajuste a los datos de entrenamiento, no calidad de la politica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (vision-language-action, transformer multimodal con cabeza de acciones por flow matching); detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 3.144.016.000 (3,14 B), 1.030 tensores |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el entrenamiento uso bfloat16 en precision mixta) |
| Idiomas soportados | no disponible (modelo de robotica; la anotacion de tarea es texto, idioma no especificado) |
| Licencia | NVIDIA License (license_name: nvidia-license), uso limitado a investigacion y evaluacion no comercial |
| Formato de pesos | safetensors (model-0000{1,2,3}-of-00003.safetensors, float32) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del checkpoint nvidia/GR00T-N1.7-3B, un modelo fundacional de robotica de NVIDIA orientado a generar acciones motoras a partir de observaciones visuales y estado propioceptivo. El ajuste activa `--tune-llm --tune-visual` junto con el proyector y la cabeza de acciones, es decir, se reentrena el backbone de lenguaje, el codificador visual y las cabezas, no solo un adaptador. La configuracion de modalidades (`cei2_groot_config.py`) define los campos `arm` (dimensiones 0-5) y `hand` (dimensiones 6-11), con anchos tomados del `meta/modality.json` del dataset; ambas acciones son relativas.

Los datos de entrenamiento son 200 episodios teleoperados reales (40.629 fotogramas a 15 Hz, entre 110 y 321 fotogramas por episodio, media de 13,5 s) con una camara RGB exterior de 640x480. El estado y la accion son vectores de 12 dimensiones: seis articulaciones del UR7e en radianes y seis actuadores de la mano Inspire normalizados a 0-1. Las acciones se modelan como chunks de 16 pasos de objetivos articulares relativos al estado actual, normalizados por percentiles q01/q99 mapeados a -1/+1 y recortados. El entrenamiento uso 40.000 pasos con batch de 32 en una sola GPU, learning rate pico de 2e-5 tras 1.000 pasos de calentamiento (2,5 %), decaimiento coseno hasta 0 en el paso 40.000 y weight decay de 1e-5, en bfloat16 con pesos float32.

La perdida media de entrenamiento (objetivo de flow matching del propio modelo) cae desde 1,0537 en los pasos 0-100 hasta 0,0114 en los pasos 39.000-40.000 partiendo del checkpoint base. Al partir del mid-training CEI, la perdida inicial es mucho menor (0,1701) y finaliza en 0,0085, lo que sugiere que el mid-training ya adapta el modelo al embodiment. Estas cifras son ajuste a los episodios de entrenamiento, no medidas de calidad de politica.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica de un brazo UR7e de seis ejes con mano Inspire de seis actuadores.
- Politica visomotora: consume una imagen RGB de 640x480 y el estado de 12 dimensiones, y produce chunks de 16 acciones relativas.
- Ejecucion de tareas de pick-and-place guiadas por descripcion textual (por ejemplo, "Pick up both pieces of bread from the table and place them in the bamboo tray.").
- Aprendizaje por imitacion a partir de demostraciones teleoperadas reales.
- Soporte de multiples embodiments en la arquitectura base GR00T N1.7; este checkpoint esta especializado en `NEW_EMBODIMENT` con arm + hand.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger pan y depositarlo en una bandeja sobre un UR7e con mano Inspire, adecuado para prototipos de manipulacion de objetos deformables o de forma irregular.
- Base para ajuste fino adicional: al estar entrenado sobre un embodiment concreto (UR7e + Inspire), sirve como punto de partida para tareas relacionadas en el mismo hardware, reduciendo pasos de entrenamiento frente al checkpoint base.
- Investigacion en aprendizaje por imitacion: permite estudiar como la perdida de flow matching converge con 200 episodios y 40.000 pasos, y comparar el efecto de partir del checkpoint base frente al mid-training CEI.
- Benchmarking de pipelines de robotica: util para validar infraestructura de entrenamiento y despliegue GR00T/LeRobot en un caso real con datos teleoperados y estadisticas de normalizacion documentadas.
- Docencia y reproduccion: la ficha de entrenamiento incluye configuracion, orden de articulaciones y estadisticas, lo que facilita reproducir el proceso con el mismo dataset.
- Integracion en entornos simulados o gemelos digitales: la politica puede evaluarse en simulacion antes de desplegarse en el robot fisico, aunque requiere mapear los seis actuadores de la mano Inspire al modelo de robot correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta evaluacion de politica ni tasa de exito; todos los episodios se usaron para entrenamiento y el `task_outcome` de cada episodio figura como `not_assessed`. Unicamente se documenta la perdida de entrenamiento:

| Ventana de pasos | GR00T desde base | GR00T desde mid-training CEI |
|---|---|---|
| 0-100 | 1,0537 | 0,1701 |
| 9.900-10.000 | 0,0400 | 0,0251 |
| 19.000-20.000 | 0,0220 | 0,0152 |
| 29.900-30.000 | 0,0131 | 0,0095 |
| 39.000-40.000 | 0,0114 | 0,0085 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 12,6 GB; en bfloat16 o float16 se reducirian a unos 6,3 GB, y en cuantizacion de 8 bits a unos 3,1 GB. No se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: el entrenamiento se realizo en una sola GPU con bfloat16 en precision mixta; para inferencia se recomienda una GPU con al menos 16 GB de VRAM si se usa float32, o 8-12 GB en precision reducida. Modelos como A100, H100 o RTX 4090 son adecuados; una RTX 3090 o 4080 tambien deberia bastar en precision reducida.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas, en funcion de la precision y del resto del pipeline (codificador visual, procesadores).
- Opciones de despliegue: la libreria indicada es `gr00t`; el ecosistema Isaac-GR00T de NVIDIA y LeRobot son las vias documentadas. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cei2-groot-n17-base-bread200-40k | 3,14 B | no disponible | 200 episodios, 40.000 pasos, desde GR00T N1.7 base | NVIDIA License (no comercial) | Hugging Face, 20 descargas |
| Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-bread200-40k | no disponible | no disponible | mismos 200 episodios, desde mid-training CEI | NVIDIA License (no comercial) | Hugging Face |
| Geoffrey19/cei2-pi05-base-bread200-fp32 | no disponible | no disponible | mismos 200 episodios, desde pi05 base | no disponible | Hugging Face |
| nvidia/GR00T-N1.7-3B (modelo base) | 3 B aprox. | no disponible | modelo fundacional de robotica de NVIDIA | NVIDIA License | Hugging Face |

La comparativa directa con otros modelos fundacionales de robotica (por ejemplo, pi0 o pi05 de Physical Intelligence) no esta disponible en la informacion proporcionada mas alla de la mencion al checkpoint pi05 del mismo autor.

## Limitaciones y advertencias

- Licencia NVIDIA: uso limitado a investigacion y evaluacion no comercial; el uso comercial requiere revisar los terminos de la NVIDIA License.
- Sin evaluacion de politica: no hay split de validacion ni tasa de exito; la perdida reportada es ajuste a entrenamiento y no garantiza comportamiento correcto en el robot.
- Especializacion estrecha: entrenado exclusivamente para la tarea de pan en un UR7e con mano Inspire; no se espera generalizacion a otras tareas, objetos o robots sin reentrenamiento.
- Orden de articulaciones fijo: la mano usa seis actuadores normalizados, no las 12 articulaciones del modelo de robot CEI `ur7e_inspirehand`; sin un mapeo explicito, una politica entrenada solo con renders CEI no puede controlarse con estos valores.
- Dependencia de la normalizacion: el modelo espera las estadisticas de `statistics.json` (percentiles q01/q99); usar otras normalizaciones degradara el rendimiento.
- Riesgo de alucinacion y sesgo: no documentado especificamente, pero al ser un modelo de politica condicionado por lenguaje, descripciones de tarea ambiguas o fuera de distribucion pueden producir acciones incorrectas.
- Estado del optimizador no incluido: no se publican optimizador, scheduler ni estado del RNG, lo que dificulta reanudar el entrenamiento exactamente.
- Idiomas y contexto: no disponibles; el soporte multilingue de la anotacion de tareas no esta verificado.
- Fecha de creacion del repositorio (2026-12-02) y datos descargados el 2026-12-01: verificar la vigencia de los enlaces y del dataset asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geoffrey19/cei2-groot-n17-base-bread200-40k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Checkpoint desde mid-training CEI: https://huggingface.co/Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-bread200-40k
- Checkpoint pi05 sobre los mismos datos: https://huggingface.co/Geoffrey19/cei2-pi05-base-bread200-fp32
- Dataset de entrenamiento: `cei/bread_zwx_pi05_top200` (referenciado en la model card; no se proporciona URL directa)
