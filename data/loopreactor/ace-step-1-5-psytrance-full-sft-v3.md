# loopreactor/ACE-Step-1.5-Psytrance-Full-SFT-v3

## Resumen

ACE-Step 1.5 Psytrance Full-SFT v3 es un ajuste fino completo (full fine-tune) del modelo de generacion de audio a partir de texto ACE-Step 1.5 Base, publicado por el usuario loopreactor. Concretamente, sustituye los pesos del DiT (Diffusion Transformer) de 2B parametros de `ACE-Step/acestep-v15-base` por un modelo especializado en psytrance en sus subgeneros full-on y progressive, capaz de producir arreglos completos de intro a outro en ventanas de 180 segundos con lineas de bajo offbeat, leads acido y percusion definida.

El modelo resuelve un problema muy concreto: la generacion de musica electronica de nicho con estructura y coherencia estilistica, algo que los modelos text-to-audio generalistas suelen abordar de forma superficial. Al tratarse de un full fine-tune (1,575 miles de millones de parametros entrenables) y no de un LoRA, reemplaza por completo el DiT y se integra en el repositorio oficial ACE-Step 1.5 manteniendo el VAE y el codificador de texto originales.

Es relevante ahora porque demuestra un flujo de especializacion reproducible y documentado (informe de entrenamiento, curvas de perdida, discusion) ejecutado en una unica RTX 3090 en 4,5 horas, con licencia MIT heredada del modelo base. El proyecto pertenece a la familia ACE-Step 1.5 desarrollada por ACE Studio y StepFun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de ACE-Step 1.5, full fine-tune del decodificador |
| Parametros totales | 2B (modelo base); 1,575 B parametros entrenables en el ajuste |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; ventana de generacion de 180 s de audio |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF ni cuantizadas en la informacion) |
| Idiomas soportados | no disponible (entrada en texto, salida en audio; prompts en ingles en los ejemplos) |
| Licencia | MIT |
| Formato de pesos | safetensors (`ACE-Step-1.5_Psytrance_Full-SFT_v3.safetensors`, 4,79 GB / 4,46 GiB) |

## Arquitectura y entrenamiento

El modelo parte de ACE-Step 1.5 Base, cuyo componente generativo principal es un DiT de 2B parametros. El ajuste reemplaza unicamente los pesos del DiT; el VAE y el codificador de texto permanecen sin cambios respecto al modelo base. El repositorio ocupa 5,2 GB e incluye el archivo safetensors de 4,79 GB que debe colocarse como `model.safetensors` dentro de una copia de la carpeta `checkpoints/acestep-v15-base`.

El entrenamiento empleo un dataset de 900 ventanas extraidas de 234 pistas (541 de full-on/progressive y 359 de dark), cada una de 180 s con etiquetas de seccion, divididas en 851 de entrenamiento y 49 de validacion sin solapamiento de pistas entre conjuntos. Se ejecutaron 15 epocas y 3.180 pasos con tasa de aprendizaje de 1e-5 a 1e-6 con decaimiento cosino, en precision bf16, durante 4,5 horas en una RTX 3090. La perdida de validacion descendio de 0,8395 a 0,8282 en la ultima epoca, que fue la mejor, sin indicios de sobreajuste; cerca del 70% de la mejora se consiguio en las cuatro primeras epocas.

Como detalle tecnico relevante, el ajuste nunca vio codigos de audio generados por el modelo de lenguaje de 5 Hz (`acestep-5Hz-lm-4B`) durante el entrenamiento, por lo que el autor recomienda desactivarlo (`use_lm` en OFF): con el LM activo la generacion es aproximadamente 4,5 veces mas lenta (106 s frente a 24 s por pista), termina antes de tiempo (167-176 s en lugar de 175-180 s) y no aporta mejoras consistentes de estructura.

## Capacidades

- Generacion de audio a partir de texto (pipeline text-to-audio) especializada en psytrance full-on y progressive.
- Produccion de arreglos completos de 180 s de intro a outro con etiquetas de estructura por seccion (`[Intro]`, `[Build-up]`, `[Drop]`, `[Breakdown]`, `[Outro]`).
- Control de tempo (rango recomendado de 138 a 150 BPM) y tonalidad (por ejemplo, F# minor) mediante prompt y campos dedicados.
- Generacion de lineas de bajo offbeat rodantes, arpegios hipnoticos, leads acido psiquedelicos y percusion nitida.
- Salida en WAV a 48 kHz y 32 bits float sin mastering, limitador ni normalizacion de sonoridad.
- Reproducibilidad mediante semillas ("golden seeds" 1003, 1002, 1008, 1007, 1012 y 123).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio de entrada; es un modelo generativo de audio.

## Casos de uso

- Produccion musical de nicho: generacion de pistas completas de psytrance full-on o progressive con estructura definida en 180 s, util para productores que necesitan bocetos rapidos o referencias de arreglo.
- Prototipado de ideas en estudio: renderizar una pista de 3 minutos en unos 24 s en una RTX 3090 permite iterar sobre BPM y tonalidad con decenas de semillas en una sesion corta.
- Generacion de material para sellos y recopilatorios: el ajuste produce pistas con intro, build-up, drop, breakdown y outro, lo que reduce el trabajo de edicion posterior en contextos de musica de club.
- Creacion de fondos musicales para videojuegos o experiencias interactivas: el control de BPM y clave permite ajustar la energia y la armonia a escenas concretas.
- Investigacion sobre fine-tuning de modelos de difusion para audio: el repositorio incluye informe de entrenamiento, curvas de perdida, tablas CSV por epoca y un registro detallado de fallos de las versiones v1 y v2, util como caso de estudio reproducible.
- Evaluacion de integraciones en pipelines de generacion musical: al ejecutarse dentro del repositorio oficial ACE-Step 1.5 con VAE y text encoder sin modificar, sirve para comparar un modelo especializado frente al base en el mismo entorno.
- Generacion de demos y muestras para catalogos musicales: los ejemplos publicados (WAV a 48 kHz, 32 bits float) sirven como material de presentacion sin postproceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona una curva de perdida de entrenamiento y validacion por epoca (perdida de validacion de 0,8395 en la epoca 1 a 0,8282 en la epoca 15), pero no metricas estandar de evaluacion de audio como FAD, CLAP score o MOS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,6 GB de pico segun el autor, con 30 pasos, CFG 4,0, shift 3,0 y ADG activado.
- GPU recomendadas: RTX 3090 (medida de referencia del autor); cualquier GPU con 8 GB o mas de VRAM deberia ser suficiente, aunque no se han publicado pruebas con otras tarjetas.
- Cabe en GPU de consumo: si, con al menos unos 8 GB de VRAM; no se han documentado pruebas en tarjetas de gama de entrada.
- Opciones de despliegue: el flujo documentado usa el repositorio oficial ACE-Step 1.5 con `uv run acestep --config_path acestep-v15-psy-v3 --init_service true --init_llm false`; no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos de texto, no a este DiT de audio).
- Latencia y throughput estimados: unos 24 s por pista de 3 minutos en una RTX 3090 con el LM de 5 Hz desactivado; con el LM activo, unos 106 s por pista. No hay datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 Psytrance Full-SFT v3 | 2B DiT (1,575 B entrenables) | 180 s de audio | Psytrance full-on y progressive | MIT | Hugging Face y Civitai |
| ACE-Step 1.5 Base (`ACE-Music/acestep-v15-base`) | 2B DiT | 180 s de audio | Generacion de musica generalista | MIT (segun el modelo hijo) | Hugging Face |
| ACE-Step 5Hz LM 4B (`acestep-5Hz-lm-4B`) | 4B | no disponible | Modelo de lenguaje auxiliar para codigos de audio | no disponible | Hugging Face (dentro de ACE-Step) |

No se dispone de datos de otros modelos text-to-audio comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un full fine-tune, no un LoRA: no debe cargarse con un loader de LoRA. Sustituye los pesos del DiT y requiere el procedimiento de copia de carpeta descrito por el autor.
- Con el modelo de lenguaje de 5 Hz activado (`use_lm` en True), las pistas tienden a desvanecerse desde los 160 s y terminan entre los 167 y 176 s; el autor sugiere renderizar 195 s y recortar.
- Mas pasos no implican mejor calidad: 50-64 pasos o CFG 8,5 no aportaron beneficios frente a 30 pasos y CFG 4,0; recomienda mantenerse en CFG 5,0 o inferior.
- Los clips cortos con la etiqueta `[Instrumental]` suenan apagados; se recomienda mantener las etiquetas de seccion y la duracion de 180 s.
- Riesgo de alucinacion estructural y estilistica: el modelo esta entrenado solo con psytrance (full-on/progressive y dark) y no se ha evaluado su comportamiento fuera de ese dominio.
- No hay informacion sobre sesgos, idiomas de los prompts distintos del ingles o calidad fuera de los rangos de BPM (138-150) y tonalidades menores sugeridos.
- Licencia MIT, igual que el modelo base, permisiva para uso comercial, pero el usuario debe verificar las condiciones de ACE-Step 1.5 y de los datos de entrenamiento usados por el autor (234 pistas de procedencia no detallada).
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no existe validacion independiente de la calidad mas alla de los tres demos publicados por el propio autor.
- El hash SHA-256 aparece truncado en la model card (`7832b5a886e71783ab0af2f3be157147ba48a4fb9128cd8`), por lo que no se puede verificar la integridad del archivo con el dato disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loopreactor/ACE-Step-1.5-Psytrance-Full-SFT-v3
- Modelo base: https://huggingface.co/ACE-Step/acestep-v15-base
- Repositorio oficial ACE-Step 1.5: https://github.com/ACE-Step/ACE-Step-1.5
- Civitai (perfil del autor): https://civitai.com/user/boulderdash666
- Demo seed 123: https://huggingface.co/loopreactor/ACE-Step-1.5-Psytrance-Full-SFT-v3/resolve/main/demo_seed_123_raw.wav
- Demo seed 1003: https://huggingface.co/loopreactor/ACE-Step-1.5-Psytrance-Full-SFT-v3/resolve/main/demo_seed_1003_raw.wav
- Demo seed 1008: https://huggingface.co/loopreactor/ACE-Step-1.5-Psytrance-Full-SFT-v3/resolve/main/demo_seed_1008_raw.wav
- Tablas de datos: https://huggingface.co/loopreactor/ACE-Step-1.5-Psytrance-Full-SFT-v3/tree/main/data
- Informe de entrenamiento: `TRAINING_REPORT.md` en el repositorio de Hugging Face
- Discusion: `DISCUSSION.md` en el repositorio de Hugging Face
