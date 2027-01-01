# mrfakename/GroovaMusic

## Resumen

GroovaMusic es un sistema de generacion de musica de extremo a extremo desarrollado por inclusionAI que convierte peticiones multimodales del usuario (texto, imagenes o ambas) en canciones completas y coherentes. El sistema se compone de dos piezas: Composer, que traduce la intencion del usuario en condiciones musicales estructuradas, y Producer, un modelo autorregresivo que sintetiza audio de alta fidelidad a partir de esas condiciones.

En este repositorio de Hugging Face (publicado por el usuario mrfakename) se distribuyen los pesos preentrenados y el codigo de inferencia de **Producer**, el componente autorregresivo que opera sobre representaciones musicales continuas y genera canciones estereo completas a 48 kHz a partir de un prompt de estilo y una letra estructurada. Los componentes de planificacion y orquestacion de agentes del sistema GroovaMusic completo no estan incluidos en esta publicacion.

El modelo es relevante porque propone una arquitectura autorregresiva sobre representaciones acusticas continuas (en lugar de tokens discretos) para generacion musical de larga duracion con estructura a nivel de seccion, algo poco comun en los sistemas text-to-music publicados. Su licencia es exclusivamente academica y prohibe el uso comercial y el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: modelo de lenguaje de condicionamiento (estilo + letra), modelo autorregresivo sobre representaciones acusticas continuas y decodificador MSVAE (BigVGAN v2 48 kHz, 25 Hz, VAE64) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible (el ejemplo de la model card usa un prompt en mandarin, pero no se declara lista de idiomas) |
| Licencia | GroovaMusic Academic Research License (uso comercial y despliegue en produccion prohibidos) |
| Formato de pesos | safetensors (repo PyTorch, ~12.4 GB) |

## Arquitectura y entrenamiento

Producer se ejecuta en tres etapas de inferencia. Primero, un modelo de lenguaje condiciona la generacion a partir de un prompt de estilo y la letra (con etiquetas de seccion como `[intro]`, `[verse]`, `[chorus]`, `[bridge]` y `[outro]`). Despues, un modelo autorregresivo genera representaciones acusticas continuas ("parches acusticos") en lugar de tokens discretos. Finalmente, un decodificador MSVAE basado en BigVGAN v2 (48 kHz, 25 Hz, VAE64) convierte esas representaciones en una forma de onda estereo a 48 kHz.

El repositorio contiene dos subdirectorios de checkpoint: `groova/` con el modelo autorregresivo de Producer, configuracion y tokenizador, y `msvae/` con el decodificador de forma de onda. El sistema completo GroovaMusic anade capas de planificacion y orquestacion de agentes sobre Producer, pero esas piezas no se publican en esta release. La model card agradece a los equipos de VoxCPM, Qwen2.5/Qwen, Transformers y MSVAE, lo que sugiere que el condicionamiento por lenguaje se apoya en la familia Qwen2.5, aunque no se especifica el detalle de datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

La inferencia admite un modo opcional de planificacion intermedia en formato ABC (`--cot`), que produce un plan simbolico antes de la sintesis.

## Capacidades

- Generacion de musica condicionada por estilo y por letra (`text-to-music` y `lyrics-to-song`).
- Generacion de canciones de larga duracion con estructura a nivel de seccion mediante etiquetas en la letra.
- Entrada multimodal en el sistema completo (texto, imagenes o ambas), gestionada por el componente Composer, que no se distribuye aqui.
- Representaciones acusticas continuas autorregresivas como espacio intermedio de generacion.
- Salida de audio estereo a 48 kHz en formato WAV.
- Modo opcional de planificacion intermedia en ABC a traves de la interfaz de inferencia.
- No se documenta soporte de tool calling, function calling, agentes multi-paso en esta release, ni capacidades de vision o audio entrada en el checkpoint publicado.
- Capacidades multilingues no declaradas; el unico ejemplo de la model card emplea un prompt de estilo en mandarin.

## Casos de uso

- Investigacion academica en generacion musical: el modelo sirve como linea base reproducible para estudiar representaciones acusticas continuas frente a enfoques basados en tokens discretos, dentro del marco de la licencia academica.
- Prototipado de canciones con estructura definida: un investigador puede introducir etiquetas de seccion (`[verse]`, `[chorus]`, `[bridge]`) en la letra y obtener una pista completa estereo de 48 kHz para analizar coherencia estructural.
- Generacion condicionada por estilo para experimentos de control: el prompt de estilo permite fijar genero, instrumentacion y timbre vocal (el ejemplo oficial usa un estilo de balada folk acustica en mandarin con guitarra punteada y voz masculina) y evaluar la fidelidad al condicionamiento.
- Estudios de alineacion letra-audio: combinando el condicionamiento por letra con metricas como MuQ-MuLan (mencionada en la seccion de evaluacion, aun sin datos), se pueden disenar experimentos sobre sincronizacion y correspondencia semantica entre texto y audio.
- Planificacion simbolica con modo ABC: el flag `--cot` permite generar un plan intermedio en notacion ABC, util para investigar generacion jerarquica (plan simbolico y luego sintesis) y para auditar el proceso de composicion.
- Evaluacion de decodificadores neuronales de audio: el subdirectorio `msvae/` puede aislarse para estudiar la reconstruccion de forma de onda a 48 kHz a partir de parches acusticos continuos.
- Benchmarking comparativo en laboratorio: el modelo se puede integrar en pipelines de evaluacion (GroovaScore, SongBench, SongEval, MuQ-MuLan, AudioBox mencionados en la model card) para comparar con otros sistemas text-to-music, siempre en entorno no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de evaluacion de la model card esta comentada y contiene valores "TBD" para GroovaScore, SongBench, SongEval, MuQ-MuLan (alineacion texto) y AudioBox (PQ), sin cifras definitivas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 12.4 GB en safetensors, lo que da una cota inferior orientativa del orden de 12-14 GB en precision de entrenamiento solo para cargar los pesos; el pico real dependera de la longitud de la cancion generada, del coste del modelo de lenguaje de condicionamiento y del decodificador MSVAE.
- GPU recomendadas: no disponibles en la documentacion. Por el tamano del checkpoint, son razonables GPUs de datacenter (A100 40/80 GB, H100) o GPUs de consumo de gama alta con al menos 16-24 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 24 GB o mas (por ejemplo RTX 3090/4090) si la carga del checkpoint en precision nativa cabe sin cuantizacion adicional; no se confirma en la documentacion y no se ofrecen cuantizaciones GGUF/4-bit.
- Opciones de despliegue: el autor proporciona codigo de inferencia en el repositorio GitHub (`infer.py`) con requisitos en `requirements.txt`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que el contenido generado puede variar segun hardware, versiones de dependencias, kernels de atencion y backends de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados comparativos con otros sistemas text-to-music ni especificaciones de modelos alternativos (por ejemplo MusicGen, AudioLDM o Stable Audio), mas alla de la mencion de las lineas base "TBD" en la tabla de evaluacion comentada.

## Limitaciones y advertencias

- Licencia estrictamente academica: la GroovaMusic Academic Research License prohibe el uso comercial y el despliegue en produccion. Cualquier uso fuera de investigacion no comercial requiere autorizacion expresa.
- Los componentes Composer y de orquestacion de agentes del sistema completo no se incluyen; el checkpoint publicado cubre solo Producer (generacion condicionada por estilo y letra).
- El modelo no garantiza correccion factual, estilistica, de letra ni de derechos de autor; los usuarios son responsables de los prompts, letras, referencias y audio generado que utilicen o distribuyan.
- Los resultados pueden variar entre ejecuciones segun hardware, versiones de dependencias, kernels de atencion y backend de inferencia, lo que complica la reproducibilidad exacta.
- No se declaran idiomas soportados ni metricas de sesgo; no hay evaluacion publicada de sesgos.
- Riesgo de alucinacion y de contenido musical o lirico no verificado: no existe filtro documentado ni evaluacion de seguridad.
- No se dispone de cuantizaciones oficiales ni de soporte de backends de alta eficiencia, lo que limita el despliegue en entornos con recursos ajustados.
- La fecha de publicacion del repositorio (31 de diciembre de 2026) y el estado inicial (0 descargas, 0 likes) indican que es una release muy reciente y sin validacion comunitaria.
- El autor del repositorio de Hugging Face (mrfakename) difiere del autor original del modelo (inclusionAI); conviene verificar la procedencia y la integridad de los pesos antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mrfakename/GroovaMusic
- Repositorio original en Hugging Face: https://huggingface.co/inclusionAI/GroovaMusic
- Codigo fuente en GitHub: https://github.com/inclusionAI/GroovaMusic
- Demo web: https://www.inclusion-ai.org/GroovaMusic/
- Informe tecnico de GroovaMusic (arXiv:2612.48515): https://arxiv.org/abs/2612.48515
- Paper de GroovaScore (arXiv:2612.11348): https://arxiv.org/abs/2612.11348
- Paper de MSVAE (arXiv:2610.17187): https://arxiv.org/abs/2610.17187
- Licencia: https://huggingface.co/inclusionAI/GroovaMusic/blob/main/LICENSE.txt
- VoxCPM: https://github.com/OpenBMB/VoxCPM
- Qwen2.5: https://github.com/QwenLM/Qwen3/tree/v2.5
- Transformers: https://github.com/huggingface/transformers
- MSVAE: https://github.com/ASLP-lab/MSVAE
