# moonbox-dev/ACE-Step-1.5-MLX

## Resumen

ACE-Step 1.5 (turbo) MLX es una conversión a formato MLX del modelo ACE-Step 1.5 turbo, un sistema de generación de música y canciones a partir de texto y letras desarrollado originalmente por ACE-Music. Esta versión, publicada por moonbox-dev, está pensada específicamente para ejecutarse en Macs con Apple Silicon, aprovechando el framework MLX de Apple para inferencia nativa en hardware de la compañía.

El modelo resuelve el problema de la generación de audio musical completa a partir de descripciones textuales y letras, empleando una arquitectura de difusión combinada con un modelo de lenguaje que actúa como planificador (chain-of-thought) de la estructura musical. La pipeline incluye un text encoder, un modelo de lenguaje auxiliar, un DiT (Diffusion Transformer) y un VAE para la decodificación del audio.

La relevancia de esta ficha radica en que permite ejecutar generación musical de calidad en hardware de consumo Apple, sin depender de GPUs NVIDIA ni de servicios en la nube. El repositorio ocupa 20,2 GB e incluye múltiples precisiones (bf16 y 8bit) para adaptarse a distintos niveles de memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion con DiT (Diffusion Transformer), modelo de lenguaje auxiliar, text encoder y VAE |
| Parametros totales | no disponible (el repo contiene pesos por componentes: DiT 3,15 GB, LM 3,71 GB, text encoder 1,19 GB, VAE 674,7 MB en bf16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion para generacion de audio musical. La pipeline se compone de varios modulos: un text encoder que procesa la descripcion textual y las letras, un modelo de lenguaje que genera una cadena de razonamiento (chain-of-thought) para planificar la estructura de codigos musicales, un DiT (Diffusion Transformer) que realiza el proceso de difusion propiamente dicho sobre representaciones latentes, y un VAE que decodifica los latentes en audio. Esta separacion modular permite que la conversion a MLX se realice por componentes, manteniendo el resto de la pipeline del repositorio original.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La version "turbo" sugiere un proceso de destilacion para reducir el numero de pasos de difusion necesarios, aunque este dato no se confirma explicitamente en la informacion disponible. La conversion a MLX preserva la fidelidad respecto al modelo original: en bf16, la similitud coseno de latentes es mayor o igual a 0,993 (0,941 en el caso de rock), el CLAP frente al original es mayor o igual a 0,987, y el top-1 del LM chain-of-thought es mayor o igual a 98,3 % con un 100 % de codigos confiados.

## Capacidades

- Generacion de musica a partir de texto: produce audio musical completo a partir de descripciones textuales de estilo, instrumentacion y ambiente.
- Generacion de canciones con letras: acepta letras como entrada y las integra en la generacion musical.
- Planificacion estructurada mediante modelo de lenguaje: emplea chain-of-thought para organizar la estructura de codigos musicales antes de la difusion.
- Generacion de audio de alta fidelidad: el VAE decodifica latentes en audio, con diferencias de log-mel respecto al original de 0,35-0,63 dB en bf16.
- Multiples precisiones: ofrece bf16 y 8bit para adaptarse a distintos presupuestos de memoria.
- Ejecucion nativa en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Produccion musical asistida en Mac: compositores y productores pueden generar borradores musicales completos a partir de descripciones textuales directamente en su Mac con Apple Silicon, sin necesidad de GPU dedicada ni servicios en la nube.
- Generacion de bandas sonoras para videojuegos indie: estudios pequenos pueden crear musica de fondo adaptada a distintos ambientes (rock, electronica, orquestal) describiendo el estilo en texto, reduciendo costes de licencias musicales.
- Creacion de jingles y musica publicitaria: agencias pueden generar propuestas musicales rapidas con letras incluidas para campanas, iterando sobre el texto de entrada hasta obtener el resultado deseado.
- Prototipado rapido de canciones con letra: letristas y compositores pueden escuchar como suenan sus letras sobre una base musical generada, acelerando el ciclo creativo antes de entrar en estudio.
- Investigacion en generacion musical: academicos pueden experimentar con la pipeline de difusion y el modelo de lenguaje planificador en hardware Apple, comparando fidelidad entre precisiones bf16 y 8bit.
- Contenido musical para creadores de video: youtubers y streamers pueden generar musica libre de royalties (licencia MIT) adaptada a la tematica de sus videos directamente en local.
- Educacion musical: docentes pueden ilustrar conceptos de estructura musical generando ejemplos auditivos a partir de descripciones textuales.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la conversion MLX respecto al modelo original en PyTorch, no benchmarks de calidad musical absoluta:

| Metrica (bf16) | Valor |
|---|---|
| Diferencia primer paso | 0,040-0,069 (rock 0,19) |
| Diferencia log-mel | 0,35-0,63 dB (rock 1,45) |
| Similitud coseno de latentes | >= 0,993 (rock 0,941) |
| CLAP vs original | >= 0,987 |
| Coincidencia de prompt | 0,596 (original 0,603) |
| Top-1 del LM chain-of-thought | >= 98,3 % |
| Codigos confiados | 100 % |
| KL de codigos | <= 0,010 |

No se han publicado resultados de benchmarks de calidad musical (tipo MusicEval, FAD o similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo completo ocupa 20,2 GB, pero cada precision se descarga por separado. En bf16, los componentes suman aproximadamente 10,2 GB (DiT 3,15 GB + LM 3,71 GB + text encoder 1,19 GB + VAE 674,7 MB + condition 1,43 GB). La version 8bit reduce el espacio necesario.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con GPUs NVIDIA ni AMD de forma nativa.
- Cabe en consumer hardware: si, en Macs con memoria unificada de 16 GB o superior para la version 8bit; se recomienda 32 GB o mas para bf16 y margen de trabajo.
- Opciones de despliegue: MLX (framework nativo de Apple). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 (turbo) MLX | no disponible | no disponible | MIT | Apple Silicon (MLX) | Hugging Face |
| ACE-Step 1.5 (turbo) original | no disponible | no disponible | MIT (segun repo base) | GPU NVIDIA/AMD (PyTorch) | Hugging Face |
| MusicGen (Meta) | 300M-3.3B | no aplica (texto corto) | CC-BY-NC 4.0 (no comercial) | GPU NVIDIA | Hugging Face |
| Stable Audio Open | no disponible | no aplica | Stability AI Community License | GPU NVIDIA | Hugging Face |

La ventaja principal de esta version MLX frente a alternativas es la licencia MIT (frente a la CC-BY-NC de MusicGen) y la ejecucion nativa en Apple Silicon sin GPU dedicada. Como desventaja, el ecosistema MLX es menos maduro que el de PyTorch/CUDA y no dispone de servidores de inferencia estandarizados como vLLM o TGI.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo generativo de musica, puede reproducir sesgos estilisticos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: en generacion musical, puede producir estructuras incoherentes o letras mal alineadas con la melodia, especialmente en estilos poco representados (la model card reporta mayor desviacion en rock: 0,19 en primer paso, 1,45 dB en log-mel, coseno 0,941).
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud maxima de prompt o letras.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas, pero se debe verificar la licencia del modelo base ACE-Music/Ace-Step1.5 y de los componentes no convertidos que se descargan del repositorio original.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica falta de validacion por parte de la comunidad. La conversion MLX solo cubre los componentes listados; el resto de la pipeline proviene del repositorio original y debe descargarse por separado.
- Requiere hardware Apple Silicon exclusivamente; no es portable a otros entornos sin reconversion.
- La fidelidad respecto al original es alta pero no perfecta (diferencias de hasta 1,45 dB en log-mel para rock), lo que puede ser relevante en aplicaciones que exijan reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/ACE-Step-1.5-MLX
- Modelo base: https://huggingface.co/ACE-Music/Ace-Step1.5
- Paper de referencia (arxiv:2602.00744): https://arxiv.org/abs/2602.00744
- Framework MLX: https://github.com/ml-explore/mlx
