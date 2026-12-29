# DiffSynth-Studio/acestep15xlsft-lora-piano

## Resumen

`acestep15xlsft-lora-piano` es un LoRA de 79.691.776 parametros publicado por DiffSynth-Studio que se aplica sobre el modelo base ACE-Step-v1.5-XL-sft, un modelo de generacion de musica a partir de texto y letra. El adaptador se entrena con la tecnica de entrenamiento diferencial (Differential LoRA) que proporciona DiffSynth-Studio y su objetivo concreto es reforzar la presencia de piano en la musica generada.

El modelo no es un generador autonomo: requiere cargar el pipeline `AceStepPipeline` de DiffSynth-Studio junto con los pesos del modelo base, un codificador de texto Qwen3-Embedding-0.6B y un VAE de audio, y despues aplicar el adaptador sobre el modulo DiT mediante `load_lora`. La relevancia practica esta en que permite especializar la timbrica y el arreglo instrumental de un modelo de difusion musical sin reentrenar los pesos completos, con un repositorio de 0,4 GB.

El base es un modelo de difusion de audio condicionado por texto, con letra estructurada en secciones `[Verse]`, `[Chorus]`, `[Bridge]` y controles de duracion, BPM, tonalidad, compas y edad vocal. La model card incluye dos clips comparativos (con LoRA y sin LoRA) sobre una misma letra en chino, pero no publica metricas objetivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el DiT de difusion de ACE-Step-v1.5-XL-sft; el pipeline incluye codificador de texto Qwen3-Embedding-0.6B y VAE de audio |
| Parametros totales | 79.691.776 (solo el adaptador LoRA; no incluye el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de inferencia usa `torch.bfloat16`) |
| Idiomas soportados | no disponible en los metadatos; el control explicito de idioma vocal acepta valores como `zh` (ejemplo de la model card) |
| Licencia | other (licencia no estandar; no se detalla el texto en los metadatos) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con entrenamiento diferencial (Differential LoRA) de DiffSynth-Studio sobre ACE-Step-v1.5-XL-sft. En la inferencia, el pipeline `AceStepPipeline` carga el DiT del modelo base (`model-*.safetensors`), el codificador de texto Qwen3-Embedding-0.6B y el VAE de audio (`vae/diffusion_pytorch_model.safetensors`), y despues inyecta los pesos del LoRA en `pipe.dit` con `pipe.load_lora`. El generador es un modelo de difusion que produce el audio condicionado por un prompt textual, una letra segmentada por estructura y parametros musicales explicitos (duracion, BPM, tonalidad, compas, idioma vocal y semilla).

El proceso de generacion documentado en la model card usa 50 pasos de inferencia, `cfg_scale=4.0` y `torch.bfloat16`. No se indica el numero de tokens, la composicion del dataset de entrenamiento, el rango del LoRA ni si hubo etapas de RLHF o DPO. Tampoco se informa de cuantas muestras se usaron ni del procedimiento de captura del dataset de piano.

## Capacidades

- Generacion de musica a partir de texto y letra, con etiquetas de estructura (`[Verse 1]`, `[Pre-Chorus]`, `[Chorus]`, `[Verse 2]`, `[Bridge]`).
- Control de parametros musicales durante la inferencia: `duration`, `bpm`, `keyscale`, `timesignature`, `vocal_language`, `seed`, `num_inference_steps` y `cfg_scale`.
- Voz cantada: el prompt de la model card solicita "clear female vocals", por lo que el pipeline admite control del tipo de voz mediante el prompt textual.
- Especializacion instrumental en piano: el LoRA refuerza el piano en el resultado final respecto al modelo base.
- Composicion de adaptador con el modelo base: el LoRA se carga y descarga dinamicamente sin reescribir los pesos del DiT.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision ni audio de entrada (no es un modelo de comprension).

## Casos de uso

- Acompanamiento de piano para produccion musical: aplicar el LoRA sobre el pipeline base para generar pistas con piano claramente audibles, fijando `keyscale`, `bpm` y `timesignature` para encajar en una produccion existente.
- Generacion de demos con letra estructurada: pasar una letra con secciones marcadas y una duracion objetivo para obtener una maqueta con voz en el idioma indicado y arreglo de piano.
- Prototipado rapido de canciones en produccion de contenido: generar pistas completas de hasta varios minutos con semilla fija (`seed`) para reproducir el resultado y versionar las variables del prompt.
- Bandas sonoras de fondo para aplicaciones: pistas instrumentales con piano y controles de BPM para adaptar el tempo a la escena.
- Investigacion sobre adaptadores de bajo rango en difusion de audio: usar este LoRA como caso controlado para medir el efecto de un adaptador especializado en un instrumento concreto frente al modelo base.
- Comparativas de calidad subjetiva en A/B: los clips `assets/music_piano.wav` y `assets/music_base.wav` permiten configurar pruebas de evaluacion con la misma letra y el mismo poder de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye dos clips de audio (con LoRA y con el modelo base) sobre la misma letra, sin metricas objectivas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en el repositorio; el grueso del consumo lo determinan el DiT de ACE-Step-v1.5-XL-sft, el codificador Qwen3-Embedding-0.6B y el VAE de audio, cuyo tamano no se detalla en la informacion disponible.
- El ejemplo oficial solicita `device="cuda"` y `torch_dtype=torch.bfloat16`; se recomienda GPU con soporte bfloat16 (Ampere o posterior).
- No se proporciona la VRAM exacta necesaria ni la lista de GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible.
- No se indica si el pipeline cabe en GPU de consumo; no disponible.
- Opciones de despliegue: DiffSynth-Studio (`AceStepPipeline`) es la unica via documentada. No se mencionan Ollama, llama.cpp, vLLM ni TGI.
- Latencia y throughput: no disponibles. La unica referencia de coste computacional es la configuracion de 50 pasos de inferencia con `cfg_scale=4.0` para una duracion de 160 segundos.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. La unica referencia directa es el modelo base ACE-Step-v1.5-XL-sft, del que este repositorio es un adaptador especializado en piano.

| Modelo | Parametros | Tipo | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `acestep15xlsft-lora-piano` | 79.691.776 (adaptador) | LoRA | Refuerzo de piano sobre ACE-Step-v1.5-XL-sft | other | Hugging Face |
| ACE-Step-v1.5-XL-sft | no disponible | DiT de difusion | Modelo base de generacion musical | no disponible | ModelScope |

Otros modelos comparables: no disponible.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: sin el pipeline de DiffSynth-Studio y los pesos del modelo base, el codificador Qwen3-Embedding-0.6B y el VAE, no hay inferencia.
- La licencia es "other" y no se detalla su texto en los metadatos: antes de un uso comercial hay que revisar las condiciones del autor y las del modelo base ACE-Step-v1.5-XL-sft.
- No hay datos publicados de sesgos, calidad multilingue, tasa de alucinacion ni evaluacion objetiva; las evidencias son dos clips de audio en chino.
- La especializacion en piano puede sesgar el arreglo instrumental hacia ese instrumento en generos o prompts donde no se desea.
- El control de idioma vocal se demuestra solo con `zh`; no se confirma la cobertura de otros idiomas.
- No se documenta la longitud maxima de la letra, el rango de duracion admitido ni el coste de memoria del pipeline completo.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, por lo que no existe validacion social de la calidad del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/acestep15xlsft-lora-piano
- Modelo base (ModelScope): https://modelscope.cn/models/ACE-Step/acestep-v15-xl-sft
- Documentacion de Differential LoRA: https://diffsynth-studio-doc.readthedocs.io/zh-cn/latest/Training/Differential_LoRA.html
- Repositorio DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Clips de audio: `assets/music_piano.wav` (con LoRA) y `assets/music_base.wav` (modelo base), referenciados en la model card del repositorio.
