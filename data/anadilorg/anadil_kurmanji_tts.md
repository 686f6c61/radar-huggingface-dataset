# Anadilorg/Anadil_Kurmanji_TTS

## Resumen

Anadil_Kurmanji_TTS es un adaptador LoRA de síntesis de voz (text-to-speech) para kurmancí (kurdo kurmanji, ISO 639-3 `kmr`), desarrollado por Anadilorg sobre el modelo base openbmb/VoxCPM2. El adaptador añade la capacidad de generar audio en una lengua de bajos recursos y considerada en riesgo, con una única voz de referencia identificada como `spk_tmp_001`. Se trata del modelo más entrenado de la familia "Anadil" de adaptadores TTS para lenguas en peligro (junto a hermanos para laz, zazaki y adigué).

El adaptador se ha entrenado con 65.102 segmentos de audio de un solo hablante, compilados a partir de conjuntos de datos abiertos de Mozilla, durante 10.000 pasos. El resultado es un fichero de aproximadamente 70 MB (384 tensores, unos 18,1 millones de parámetros en F32) que se carga sobre VoxCPM2 sin necesidad de reentrenar el modelo completo. La relevancia actual reside en la escasez de recursos TTS para kurmancí y en la pérdida de transmisión intergeneracional entre hablantes jóvenes de la diáspora turca.

El modelo trabaja con entrada de texto a 16 kHz y salida de audio a 48 kHz, emplea la librería `voxcpm` y se distribuye bajo licencia MIT. Su tamaño reducido y su naturaleza de adaptador lo hacen desplegable en hardware modesto, aunque depende del modelo base completo para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, α=32) sobre las capas LM y DiT de openbmb/VoxCPM2 |
| Parametros totales | ~18,1 M en el adaptador (384 tensores, F32); el modelo base VoxCPM2 no declara recuento en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador distribuido en F32; el modelo base no detalla cuantizaciones) |
| Idiomas soportados | kurmancí (`kmr`), turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`lora_weights.safetensors`) + `lora_config.json` |
| Frecuencia de muestreo | 16 kHz entrada / 48 kHz salida |
| Tamano del repositorio | 0,1 GB |
| Voz | unica (`spk_tmp_001`) |

## Arquitectura y entrenamiento

El adaptador aplica Low-Rank Adaptation con rango 32 y alpha 32 sobre las capas del modelo de lenguaje y del bloque DiT de VoxCPM2, el modelo base de síntesis de voz de OpenBMB. No se modifica la arquitectura subyacente: se inyectan matrices de bajo rango en las capas indicadas y se entrena únicamente ese subconjunto de pesos, lo que explica el tamano reducido del artefacto (~70 MB) frente al modelo completo. La inferencia requiere cargar VoxCPM2 con `load_denoiser=False`, aplicar la configuración LoRA y posteriormente cargar los pesos del adaptador.

El entrenamiento se realizó sobre 65.102 segmentos de audio de un solo hablante procedentes de conjuntos de datos abiertos de Mozilla, con 10.000 pasos de optimización. La model card no especifica la composición exacta del corpus, la duración total en horas, ni si hubo etapas de ajuste fino adicionales. Tampoco se documentan técnicas de alineación como RLHF o DPO, algo esperable en un adaptador TTS. La innovación principal es de tipo práctico: demostrar que un adaptador LoRA de bajo coste puede dotar a un modelo TTS multilingüe de una voz utilizable en una lengua de bajos recursos.

## Capacidades

- Síntesis de voz en kurmancí a partir de texto escrito, con salida a 48 kHz.
- Control de idioma y hablante mediante prefijos en el texto de entrada (`[speaker:spk_tmp_001 language:kmr]`).
- Voz única predefinida (`spk_tmp_001`); no se documenta clonación de voz ni selección entre múltiples hablantes.
- Generación controlable mediante parámetros de inferencia: `inference_timesteps` (por defecto 10) y `cfg_value` (por defecto 2,0).
- Soporte de ejecución en CUDA, MPS (Apple Silicon) y CPU.
- Integración con la librería `voxcpm` y con una interfaz Gradio local (`demo.py`).
- Capacidad multilingüe limitada a kurmancí y turco según los metadatos del repositorio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Accesibilidad para hablantes de kurmancí: lectura en voz alta de textos, noticias o documentos para personas con discapacidad visual o dificultades lectoras, aprovechando la única voz disponible y la salida a 48 kHz.
- Preservación lingüística y archivo sonoro: generación de material audio para diccionarios, cursos y aplicaciones de aprendizaje de kurmancí, donde la escasez de grabaciones profesionales hace inviable contratar un estudio de locución.
- Audiolibros y contenido editorial en kurmancí: conversión de textos literarios o educativos a audio mediante un pipeline que trocee el texto y llame al modelo por fragmentos con el prefijo de hablante e idioma.
- Señalización y avisos en transporte o servicios públicos en regiones con población kurmancí: generación de anuncios pregrabados a partir de plantillas de texto, con la ventaja de que el adaptador es ligero y puede ejecutarse en local.
- Investigación en TTS de bajos recursos: el adaptador sirve como referencia reproducible (LoRA r=32, 10.000 pasos, 65.102 segmentos) para comparar estrategias de adaptación en lenguas con pocos datos.
- Prototipado de asistentes conversacionales en kurmancí: integración del modelo como capa de salida de voz en un asistente que gestione el diálogo con otro componente de texto, dado que el modelo solo cubre la síntesis.
- Dooblaje de contenido divulgativo para la diáspora: generación de pistas de audio en kurmancí para vídeos o pódcast dirigidos a comunidades fuera de Turquía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente comparaciones cualitativas mediante pares de audio original y sintetizado para seis frases de ejemplo, sin métricas objetivas como MOS, MCD o WER.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa ~70 MB en F32; el consumo dominante corresponde al modelo base VoxCPM2, cuyo tamano no se detalla en la información disponible.
- GPU recomendadas: no disponible. El modelo declara soporte para `cuda`, `mps` y `cpu`, sin especificar modelos concretos.
- GPU de consumo: no se puede confirmar qué tarjetas concretas son suficientes, dado que falta el dato de VRAM del modelo base.
- Opciones de despliegue: librería `voxcpm` (Python), interfaz Gradio local mediante `demo.py`, y scripts de inferencia (`inference.py`) y de prueba (`test_smoke.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Los parámetros `inference_timesteps=10` y `cfg_value=2.0` sugieren un proceso de generación iterativo, pero no se aportan cifras de tiempo por segundo de audio.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anadil_Kurmanji_TTS | Adaptador LoRA TTS sobre VoxCPM2 | kmr, tr | ~18,1 M (adaptador) | MIT | Hugging Face |
| openbmb/VoxCPM2 | Modelo TTS base | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Adaptadores hermanos de la familia Anadil (laz, zazaki, adigué) | Adaptadores LoRA TTS sobre VoxCPM2 | laz, zza, ady | no disponible | MIT (según la model card) | Hugging Face (Anadilorg) |

No se dispone de datos de benchmarks ni de parámetros del modelo base que permitan una comparación cuantitativa con alternativas TTS multilingües de propósito general.

## Limitaciones y advertencias

- Una sola voz (`spk_tmp_001`): no hay variedad de hablantes ni control de estilo, emoción o prosodia más allá de `cfg_value`.
- Dependencia total del modelo base VoxCPM2: el adaptador no es autónomo y requiere descargar y cargar el modelo completo, con el coste de VRAM y almacenamiento asociado.
- Cobertura lingüística restringida a kurmancí y turco; no se garantiza un comportamiento correcto con texto en otros idiomas o con mezcla de lenguas.
- Corpus de entrenamiento compilado a partir de conjuntos abiertos de Mozilla con un único hablante: puede arrastrar sesgos de pronunciación, vocabulario y registro propios de esa fuente, y no se documenta la distribución temática.
- Riesgo de errores de pronunciación en neologismos, nombres propios, siglas y números, habitual en sistemas TTS entrenados con datos limitados.
- No se han publicado métricas objetivas de calidad (MOS, MCD, WER) ni evaluaciones de inteligibilidad por parte de hablantes nativos, más allá de los ejemplos de audio de la model card.
- Ausencia de un Space alojado en Hugging Face: la demo Gradio debe ejecutarse en infraestructura propia.
- Licencia MIT: permite uso comercial, pero el modelo base VoxCPM2 puede tener condiciones propias que conviene verificar antes de un despliegue en producción.
- La model card está redactada en turco e inglés; la documentación en castellano no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/Anadil_Kurmanji_TTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Organización Anadilorg: https://huggingface.co/Anadilorg
- Paper de referencia de LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
