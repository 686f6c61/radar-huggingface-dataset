# DiffSynth-Studio/acestep15xlsft-lora-guitar

## Resumen

`DiffSynth-Studio/acestep15xlsft-lora-guitar` es un adaptador LoRA para el modelo de generacion de musica ACE-Step-v1.5-XL-sft, desarrollado por DiffSynth-Studio. Su funcion concreta es reforzar la presencia y calidad de la guitarra (incluida la guitarra electrica) en las pistas generadas por el modelo base, sin necesidad de reentrenar los pesos completos.

Tecnicamente no es un modelo de lenguaje, sino un modulo de ajuste fino de bajo rango aplicado sobre el componente DiT (Diffusion Transformer) de un pipeline de difusion de audio condicionado por texto y letra. Se entrena mediante la tecnica de "differential LoRA" documentada por DiffSynth-Studio, y se distribuye como un unico `model.safetensors` de aproximadamente 0,4 GB, con 79.691.776 parametros registrados en los metadatos del Hub.

Su relevancia es practica: permite a estudios y desarrolladores especializar un generador de musica ya existente hacia un instrumento concreto sin asumir el coste de un fine-tuning completo, y encaja en flujos de trabajo de produccion musical asistida por IA donde el control timbrico del arreglo es un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (differential LoRA) sobre el DiT de ACE-Step-v1.5-XL-sft; pipeline de difusion de audio condicionado por texto y letra |
| Parametros totales | 79.691.776 (metadatos del Hub, correspondientes al adaptador LoRA) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; el ejemplo oficial usa `torch.bfloat16` |
| Idiomas soportados | no disponible en la ficha del adaptador; el pipeline base admite letras en chino (`vocal_language="zh"`) y el prompt de ejemplo esta en ingles |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `pipe.dit` del pipeline `AceStepPipeline`, es decir, sobre el Diffusion Transformer que modela el audio latente dentro de un esquema de difusion. La generacion esta condicionada por tres entradas: un prompt textual de estilo, una letra estructurada con marcas de seccion (`[Verse 1]`, `[Pre-Chorus]`, `[Chorus]`, etc.) y parametros musicales explicitos como duracion, BPM, tonalidad (`keyscale`), compas (`timesignature`) y semilla.

El entrenamiento emplea la tecnica de differential LoRA documentada por DiffSynth-Studio, orientada a introducir capacidades nuevas sobre un modelo ya ajustado sin degradar sus habilidades previas. La model card no detalla el numero de tokens, la composicion del dataset musical ni si hubo etapas de optimizacion adicionales; esos datos figuran como no disponibles. El ejemplo de inferencia emplea 50 pasos de difusion y `cfg_scale=4.0`, lo que indica el regimen de muestreo recomendado por el autor.

## Capacidades

- Generacion de musica a partir de texto y letra, con estructura de cancion por secciones.
- Refuerzo especifico del timbre y la presencia de guitarra, incluida guitarra electrica, en la mezcla generada.
- Control de parametros musicales explicitos: duracion, BPM, tonalidad, compas y semilla.
- Soporte de voz cantada con seleccion de idioma vocal (`vocal_language`), segun el ejemplo oficial en chino.
- Composicion con el modelo base ACE-Step-v1.5-XL-sft: el LoRA se carga sobre el pipeline y no funciona de forma aislada.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente; no es un modelo de texto.

## Casos de uso

- Produccion de maquetas de rock o pop con protagonismo de guitarra: se carga el LoRA sobre el pipeline y se generan pistas de duracion configurable (el ejemplo usa 160 s) con BPM y tonalidad fijados, obteniendo arreglos donde la guitarra tiene mas peso que en la salida del modelo base.
- Generacion de bases para guitarra electrica en publicidad y bandas sonoras: el prompt de estilo y la tonalidad permiten orientar el resultado hacia un registro concreto, y la semilla fija hace reproducible la toma para iterar sobre variaciones.
- Acompanamiento vocal con letra estructurada: el pipeline acepta letras con marcas de seccion, de modo que el LoRA anade guitarra a una cancion completa con voz, util para demos de autores que no tocan el instrumento.
- Prototipado rapido en estudios de grabacion: el adaptador ocupa 0,4 GB y se carga con `pipe.load_lora`, por lo que puede activarse y desactivarse para comparar arreglos con y sin refuerzo de guitarra en la misma sesion.
- Generacion de audio para videojuegos y contenido interactivo: la combinacion de duracion, BPM y tonalidad permite producir bucles y temas de fondo con un caracter instrumental consistente.
- Investigacion sobre adaptacion de modelos de difusion de audio: el adaptador sirve como caso de estudio reproducible de differential LoRA aplicado a un dominio instrumental concreto, comparable contra la salida del modelo base incluida en la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye dos muestras de audio comparativas (`assets/music_guitar.wav` frente a `assets/music_base.wav`) sin metricas objetivas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en disco; el requisito real lo determina el modelo base ACE-Step-v1.5-XL-sft, cuyos pesos no se detallan en la informacion disponible.
- El ejemplo oficial se ejecuta en `device="cuda"` con `torch_dtype=torch.bfloat16`, lo que requiere una GPU con soporte de bfloat16 (Ampere o posterior).
- No se especifica VRAM minima ni GPU recomendada; no disponible.
- Opciones de despliegue: DiffSynth-Studio (`AceStepPipeline`), instalado desde el repositorio oficial. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El ejemplo de referencia emplea 50 pasos de inferencia con `cfg_scale=4.0` para una pista de 160 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffSynth-Studio/acestep15xlsft-lora-guitar | LoRA sobre DiT de audio | 79.691.776 (adaptador) | no aplica | other | Hugging Face |
| ACE-Step-v1.5-XL-sft | Modelo base de generacion de musica | no disponible | no aplica | no disponible | ModelScope |
| ACE-Step/Ace-Step1.5 (componentes Qwen3-Embedding-0.6B y VAE) | Componentes del pipeline | 0,6 B (embedding de texto) | no aplica | no disponible | ModelScope |

No se dispone de datos de rendimiento comparado con otros adaptadores LoRA de refuerzo instrumental, por lo que la comparativa se limita a tipo de artefacto, tamano y disponibilidad.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan los terminos concretos, por lo que el uso comercial debe verificarse antes de adoptarlo en produccion.
- El adaptador no es autonomo: requiere el modelo base ACE-Step-v1.5-XL-sft y los componentes auxiliares (Qwen3-Embedding-0.6B y VAE) alojados en ModelScope.
- El refuerzo de guitarra puede alterar el balance de la mezcla y desplazar otros instrumentos; la model card solo aporta una comparacion cualitativa.
- No hay informacion sobre sesgos del dataset musical de entrenamiento ni sobre la representacion de generos o estilos poco frecuentes.
- El idioma vocal y el repertorio de letras estan condicionados por el modelo base; los idiomas soportados no estan documentados en la ficha del adaptador.
- No se han publicado evaluaciones objetivas (FAD, CLAP, MOS) que respalden la mejora declarada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DiffSynth-Studio/acestep15xlsft-lora-guitar
- Modelo base en ModelScope: https://modelscope.cn/models/ACE-Step/acestep-v15-xl-sft
- Repositorio DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Documentacion de differential LoRA: https://diffsynth-studio-doc.readthedocs.io/zh-cn/latest/Training/Differential_LoRA.html
