# Fayad11/Masry_VoxCpm2

## Resumen

Masry_VoxCpm2 es un modelo de síntesis de voz (text-to-speech) obtenido al fusionar el adaptador LoRA `MLOpsMENA/Masry-Speech` (r=32, alpha=16, aplicado tanto al módulo de lenguaje como al DiT) sobre los pesos del modelo base `openbmb/VoxCPM2`. Lo publica el usuario Fayad11 con licencia Apache 2.0 y está especializado en árabe egipcio coloquial (egipto-arábigo), un dialecto con escasa representación en los sistemas TTS comerciales.

El resultado es un checkpoint autónomo de 2.290.004.544 parámetros (aproximadamente 2,29 mil millones) que se carga directamente sin necesidad de configuración LoRA adicional. El repositorio ocupa 5,0 GB en formato safetensors y se distribuye con el pipeline `text-to-speech` de Hugging Face.

Su relevancia radica en que permite generar voz en un dialecto árabe específico manteniendo la arquitectura y las capacidades del VoxCPM2 original, e incluye soporte de despliegue mediante vLLM-Omni, lo que facilita su uso en producción. El modelo es muy reciente (creado el 30 de noviembre de 2026) y cuenta con solo 12 descargas, por lo que su validación comunitaria es todavía mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (modelo base openbmb/VoxCPM2) con módulo de lenguaje y DiT; adaptador LoRA fusionado |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (árabe, con especialización en árabe egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura VoxCPM2, que combina un módulo de lenguaje (LM) con un bloque DiT (Diffusion Transformer) para la generación de audio. Sobre esa base se ha aplicado un adaptador LoRA con rango 32 y alpha 16, entrenado por MLOpsMENA sobre el conjunto `Masry-Speech`, y posteriormente fusionado en los pesos del modelo base. El resultado es un checkpoint único que no requiere cargar el adaptador por separado.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición exacta del corpus `Masry-Speech`, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card solo indica la configuración del LoRA y el procedimiento de fusión. La innovación principal es, por tanto, la adaptación dialectal del TTS base a árabe egipcio mediante ajuste fino eficiente en parámetros.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en árabe, con especialización en el dialecto egipcio.
- Clonación de voz mediante referencia: acepta un `prompt_wav_path` y un `prompt_text` para condicionar la voz generada.
- Control de calidad y velocidad de inferencia mediante parámetros de configuración (`cfg_value`, `inference_timesteps`).
- Generación de audio con el denoiser opcional desactivado (`load_denoiser=False`), lo que reduce requisitos de carga.
- Despliegue como servicio HTTP mediante vLLM-Omni.
- Capacidades multilingües: limitadas al árabe según los metadatos del modelo.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Locución de contenidos en árabe egipcio: generación de narraciones para vídeos, pódcast o audiolibros dirigidos a audiencias de Egipto, usando el texto y una muestra de voz de referencia para fijar el timbre.
- Atención al cliente por voz: integración en sistemas IVR o asistentes telefónicos que necesiten responder en dialecto egipcio, con despliegue en vLLM-Omni para servir peticiones concurrentes.
- Doblaje y localización de material audiovisual: sustitución de voces originales por voces sintéticas en árabe egipcio manteniendo el estilo mediante clonación con `prompt_wav`.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual que operen en árabe coloquial.
- Prototipado de asistentes conversacionales: pruebas rápidas de interacción por voz en árabe egipcio antes de invertir en un TTS comercial, gracias a la licencia Apache 2.0.
- Investigación en dialectología y TTS: base para experimentos de adaptación dialectal, comparación de calidad entre dialectos árabes o evaluación de técnicas LoRA en síntesis de voz.
- Generación de material educativo: creación de audios en dialecto egipcio para cursos de idiomas o contenidos divulgativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,29 mil millones de parámetros en safetensors, una carga en fp16 requeriría del orden de 4,6 GB solo para pesos, más memoria para el proceso de generación de audio.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090 de 24 GB), aunque no hay confirmación del autor.
- Cabe en GPU de consumo: probable por el tamaño del modelo, pero no confirmado.
- Opciones de despliegue: vLLM-Omni (`vllm serve Fayad11/Masry_VoxCpm2 --omni --port 8000`) y la librería `voxcpm` mediante `VoxCPM.from_pretrained`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Fayad11/Masry_VoxCpm2 | 2.290.004.544 | no disponible | ar (egipcio) | Apache 2.0 | Disponible en HF |
| openbmb/VoxCPM2 (base) | no disponible | no disponible | no disponible | no disponible | Disponible en HF |
| MLOpsMENA/Masry-Speech (LoRA) | adaptador LoRA r=32 | no aplica | ar (egipcio) | no disponible | Disponible en HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy reciente y con escasa validación: 12 descargas y 0 likes en el momento de la consulta.
- Especializado únicamente en árabe egipcio; el rendimiento en árabe estándar moderno u otros dialectos no está documentado.
- No se han publicado evaluaciones de calidad de audio, inteligibilidad ni naturalidad.
- Riesgo de alucinación o artefactos en la síntesis, habitual en modelos TTS ajustados con corpus limitados, sin datos que lo cuantifiquen.
- Posibles sesgos derivados del corpus `Masry-Speech`: voces, registros y estilos sobrerrepresentados.
- La clonación de voz plantea riesgos de uso indebido (suplantación); la licencia Apache 2.0 no impone restricciones éticas adicionales, por lo que la responsabilidad recae en el desplegador.
- No se documentan requisitos de atribución más allá de la licencia Apache 2.0.
- No hay información sobre cuantizaciones disponibles ni sobre el comportamiento en precisión reducida.

## Enlaces

- Hugging Face: https://huggingface.co/Fayad11/Masry_VoxCpm2
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Adaptador LoRA de origen: https://huggingface.co/MLOpsMENA/Masry-Speech
