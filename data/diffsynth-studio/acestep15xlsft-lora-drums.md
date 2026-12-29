# DiffSynth-Studio/acestep15xlsft-lora-drums

## Resumen
Este repositorio contiene un LoRA (adaptador de bajo rango) para el modelo de generación de música ACE-Step-v1.5-XL-sft, publicado por el equipo de DiffSynth-Studio. Su función concreta es reforzar el componente de percusión (batería) en las pistas de música generadas por el modelo base. Se trata, por tanto, de un artefacto de ajuste fino especializado, no de un modelo de lenguaje: no procesa texto libre como tarea principal, sino que condiciona el modelo de difusión subyacente que sintetiza audio a partir de una descripción textual, una letra y metadatos musicales (duración, BPM, tonalidad, compás).

El adaptador pesa 79.691.776 parámetros en safetensors y el repositorio ocupa 0,4 GB. Se aplica sobre el modelo completo ACE-Step-v1.5-XL-sft mediante la técnica de entrenamiento diferencial (Differential LoRA) documentada por DiffSynth-Studio, y se carga con la función `load_lora` de `AceStepPipeline`. Su relevancia es acotada pero útil para quien ya trabaja con la familia ACE-Step: ofrece un ajuste listo para usar que mejora la definición del ritmo sin necesidad de reentrenar el modelo base.

El modelo no publica resultados de benchmarks cuantitativos; la única evidencia de calidad son dos muestras de audio comparativas (con y sin el LoRA) incluidas en la model card. La licencia se declara como "other", sin detalles concretos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de audio ACE-Step-v1.5-XL-sft |
| Parametros totales | 79.691.776 (solo los parametros del adaptador LoRA, segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el modelo base consume prompt, letra y metadatos, no una ventana de contexto en tokens |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors y la card usa `torch.bfloat16` en inferencia |
| Idiomas soportados | No disponibles; el ejemplo de inferencia usa `vocal_language="zh"` y letra en chino |
| Licencia | other (sin detalle de terminos en la informacion disponible) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA entrenado sobre el modelo ACE-Step-v1.5-XL-sft con la técnica de entrenamiento diferencial de DiffSynth-Studio, un procedimiento que aprende la diferencia entre dos modelos (o dos estados del modelo) para reorientar el comportamiento del generador. El adaptador se inyecta en el módulo DiT del pipeline (`pipe.dit`) mediante `pipe.load_lora`, de modo que la red principal no se modifica y el efecto se concentra en la vertiente percusiva del audio generado.

No se dispone de datos sobre el conjunto de entrenamiento (número de pistas, horas de audio, composición), el número de pasos de optimización, la tasa de aprendizaje ni el rango del LoRA. La generación en la que se apoya sigue un esquema de difusión con decodificación VAE: el ejemplo de la card indica `num_inference_steps=50` y `cfg_scale=4.0`, lo que confirma el esquema de clasificador libre (CFG) con 50 pasos de difusión y un factor de guiado de 4,0.

## Capacidades
- Refuerzo del componente de batería y percusión en pistas generadas por ACE-Step-v1.5-XL-sft.
- Generación de música condicionada por descripción textual libre (`prompt`), letra estructurada con secciones (`[Verse]`, `[Pre-Chorus]`, `[Chorus]`, `[Bridge]`) y metadatos musicales.
- Control de parámetros musicales en la inferencia: duración (ejemplo con 160 s), BPM (ejemplo con 100), armadura y escala (`keyscale="B minor"`), compás (`timesignature="4"`), idioma vocal (`vocal_language="zh"`) y semilla (`seed=42`) para reproducibilidad.
- Reproducción determinista mediante semilla fija.
- Compatibilidad con `save_audio` y con el muestreo del VAE (`pipe.vae.sampling_rate`) para exportar a WAV.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada (speech-to-speech); su ámbito es exclusivamente la generación musical.

## Casos de uso
- Producción musical asistida: aplicar el LoRA sobre ACE-Step-v1.5-XL-sft para obtener pistas con percusión más definida en maquetas orientadas a géneros con base rítmica marcada, sin entrenar un modelo propio.
- Generación de música con letra cantada en chino: el ejemplo de la card combina prompt en inglés con letra en chino y `vocal_language="zh"`, un escenario útil para contenido editorial o demos musicales en ese idioma.
- Bucle de iteración rápido en composición: fijar `seed`, `bpm`, `keyscale` y `timesignature`, y variar sólo la letra o el prompt para comparar variantes manteniendo la sección rítmica estable.
- Generación de pistas de duración controlada: con `duration=160` se pueden producir piezas de aproximadamente dos minutos y medio ajustadas a un BPM y compás concretos, adecuadas para vídeo, podcast o fondos musicales.
- Investigación en adaptadores de difusión: sirve como caso práctico reproducible para estudiar cómo el entrenamiento diferencial de LoRA modifica atributos concretos del audio sin reentrenar el modelo base.
- Evaluación A/B de ajustes: el repositorio incluye muestras comparativas (`assets/music_drums.wav` frente a `assets/music_base.wav`) que permiten partir de una referencia cualitativa antes de integrar el adaptador en un pipeline propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente adjunta dos audios cualitativos (con y sin el adaptador) sin métricas objetivas como FAD, CLAP score, MOS u otros indicadores de evaluación musical.

## Requisitos de hardware
- El adaptador LoRA pesa 79,7 M de parámetros y el repositorio ocupa 0,4 GB; el requisito dominante no es el adaptador sino el modelo base ACE-Step-v1.5-XL-sft, cuyos pesos se descargan aparte (modelo DiT, Qwen3-Embedding-0.6B como codificador de texto y VAE de difusión).
- La VRAM necesaria depende en gran medida del modelo base y de la duración de la pista: el ejemplo usa `duration=160` con 50 pasos de difusión, lo que implica memorias de activación considerables.
- El código de ejemplo fija `torch.bfloat16` y `device="cuda"`; no se documentan pesos cuantizados ni requisitos mínimos de VRAM.
- No se especifican GPU recomendadas ni cifras de latencia o throughput. Tampoco se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no son motores aplicables a este tipo de modelo de difusión de audio; el despliegue soportado es vía DiffSynth-Studio (`AceStepPipeline`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DiffSynth-Studio/acestep15xlsft-lora-drums | LoRA sobre ACE-Step-v1.5-XL-sft | 79,7 M (adaptador) | No aplica | Sin benchmarks; sólo audio cualitativo | other | Hugging Face |
| ACE-Step/acestep-v15-xl-sft | Modelo base de difusión de audio | No disponible | No aplica | No disponible | No disponible en la información dada | ModelScope (referenciado en la card) |
| Ace-Step1.5 (componentes Qwen3-Embedding-0.6B y VAE) | Codificador de texto y VAE | Qwen3-Embedding-0.6B (0,6 B) + VAE | No aplica | No disponible | No disponible | ModelScope (referenciado en la card) |

No hay en la información proporcionada datos de benchmarks ni de otros adaptadores equivalentes que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Licencia "other": no se detallan los términos de uso, por lo que no puede confirmarse si el uso comercial del adaptador está permitido. Debe revisarse la licencia del modelo base ACE-Step-v1.5-XL-sft y de los componentes de Ace-Step1.5 antes de cualquier despliegue productivo.
- Ámbito muy reducido: es un LoRA especializado sólo en percusión; no debe esperarse que mejore otras dimensiones (voz, armonía, mezcla) y puede alterar el balance general respecto al modelo base.
- No se documenta el conjunto de entrenamiento, por lo que se desconoce el sesgo de género musical, estilo o instrumentación de las pistas usadas para el ajuste diferencial.
- Riesgo de artefactos de audio: como todo modelo de difusión de audio, puede producir percusión inestable o repeticiones, sin métricas publicadas que acoten la tasa de fallos.
- Repositorio sin señales de adopción: 0 descargas y 0 likes en el momento de la consulta, y sólo dos ficheros de audio como evidencia de resultados.
- Idioma no documentado fuera del chino del ejemplo; la calidad vocal y de letra en otras lenguas no está verificada en la información disponible.
- No se declara idioma, pipeline ni etiqueta de tarea en los metadatos del Hub, lo que complica la integración automática en herramientas que dependan de esos campos.

## Enlaces
- Hugging Face: https://huggingface.co/DiffSynth-Studio/acestep15xlsft-lora-drums
- Modelo base en ModelScope: https://modelscope.cn/models/ACE-Step/acestep-v15-xl-sft
- Documentación de Differential LoRA de DiffSynth-Studio: https://diffsynth-studio-doc.readthedocs.io/zh-cn/latest/Training/Differential_LoRA.html
- Repositorio DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Componentes de texto y VAE referenciados en la card (ModelScope): https://modelscope.cn/models/ACE-Step/Ace-Step1.5
