# HarshSharma1212/RevealiQ-SWARA-v1

## Resumen

RevealiQ SWARA v1 es un modelo de síntesis de voz (text-to-speech) en hindi desarrollado por HarshSharma1212 a partir de OpenBMB VoxCPM2. Se trata de un ajuste fino mediante un adaptador LoRA de rango 64 (entrenado durante 3.000 pasos) que se ha fusionado en el checkpoint base, e incorpora 12 perfiles de voz sintéticos y 10 estilos de locución bajo un único conjunto de pesos. El problema que resuelve es la generación de voz en hindi con voces variadas y control de estilo a partir de texto en devanagari, en un idioma con menos recursos que el inglés o el castellano.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y aproximadamente 2.290 millones de parámetros según los metadatos del Hub. La salida es audio mono a 48 kHz. Es relevante ahora por su reciente publicación (30 de diciembre de 2026) y porque cubre una carencia habitual en TTS abierto: catálogos de voces diversos para hindi sin entrenar un modelo desde cero por cada hablante. El ajuste se realizó sobre el subconjunto en hindi del dataset AI4Bharat Rasa (CC BY 4.0).

La documentación disponible es limitada en cuanto a arquitectura interna, contexto, cuantizaciones y benchmarks, por lo que buena parte de las especificaciones de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de OpenBMB VoxCPM2; el repo publica el checkpoint fusionado con LoRA) |
| Parametros totales | 2.290.004.544 (~2,29 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | hindi (código `hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (decodificador de audio reserializado en SafeTensors) |

Especificaciones adicionales:

| Parametro | Valor |
|---|---|
| Pipeline | text-to-speech |
| Libreria | voxcpm (voxcpm==2.0.3) |
| Frecuencia de salida | 48 kHz, mono |
| Perfiles de voz | 12 voces sintéticas con grabación y transcripción de referencia propias |
| Estilos de locución | 10 |
| Tecnica de ajuste | LoRA rango 64, 3.000 pasos, fusionado en el checkpoint base |
| Modelo base | openbmb/VoxCPM2 |
| Dataset de entrenamiento | ai4bharat/Rasa (subconjunto hindi, CC BY 4.0) |
| Tamano del repo | 5,8 GB |
| Descargas / likes | 0 descargas, 1 like (en el momento de la consulta) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que parte de OpenBMB VoxCPM2, un sistema de TTS, y que los tensores del decodificador de audio original se han reserializado en formato SafeTensors dentro de este release. El ajuste consistió en entrenar un adaptador LoRA de rango 64 durante 3.000 pasos y fusionarlo después en el checkpoint base, de modo que no hay dos checkpoints separados sino un único conjunto de pesos compartido por las 12 voces y los 10 estilos. Cada perfil de voz dispone de su propia grabación de referencia y transcripción, lo que permite condicionar la síntesis a un timbre concreto.

El entrenamiento utilizó el subconjunto en hindi del dataset AI4Bharat Rasa, distribuido bajo CC BY 4.0. La evaluación del autor consistió en una prueba de humo: las voces se comprobaron con la misma frase de test en hindi mediante verificaciones automáticas de pronunciación y similitud de hablante. El propio autor advierte que el tono, el estilo interpretativo y la pronunciación pueden variar y que queda abierta una evaluación humana más amplia. No se documentan procesos de RLHF, DPO, número de tokens de entrenamiento ni composición detallada del dataset.

## Capacidades

- Síntesis de voz en hindi (devanagari) a partir de texto, con salida de audio mono a 48 kHz.
- Catálogo de 12 perfiles de voz sintéticos seleccionables por nombre.
- 10 estilos de locución (la lista concreta de nombres y estilos está en `VOICE_CATALOG.md` del repositorio).
- Condicionamiento por voz: cada perfil usa su grabación y transcripción de referencia propias.
- Flujo de inferencia local mediante el script `speak.py` incluido en el repositorio y la librería voxcpm 2.0.3.
- El pipeline de demostración usa archivos locales y desactiva el denoiser opcional.
- No disponible: soporte de tool calling, function calling, razonamiento agéntico, modo thinking, visión o audio de entrada, o multilingüismo más allá del hindi.

## Casos de uso

- Lectura de contenido en hindi para aplicaciones de accesibilidad: un lector de artículos, noticias o documentos en devanagari que selecciona entre 12 voces según el perfil del usuario, beneficiándose de la salida a 48 kHz para una reproducción nítida.
- Locución de vídeo y contenidos formativos en hindi: generación de narración con un estilo de locución fijo (por ejemplo, narración) para cursos, tutoriales o presentaciones corporativas, manteniendo coherencia de voz entre capítulos.
- Asistentes de voz en hindi para atención al cliente: integrar el modelo detrás de una API que devuelva audio de respuesta; la existencia de varios perfiles permite asignar voces distintas a marcas o departamentos.
- Prototipado de interfaces conversacionales para el mercado indio: dado que el modelo usa el mismo checkpoint para todas las voces, cambiar de locutor es un parámetro y no un modelo adicional, lo que simplifica la experimentación.
- Generación de avisos y mensajes automatizados en hindi: notificaciones de servicios públicos, recordatorios o alertas con un estilo neutro o informativo, usando las decenas de milisegundos de latencia que corresponden al runtime VoxCPM2 en CPU o GPU.
- Investigación en TTS de bajos recursos: el modelo sirve como baseline ajustado en hindi para comparar calidad de pronunciación y similitud de hablante frente a otros sistemas open source.
- Pruebas de evaluación de catálogos de voz: el archivo `voice-catalog.wav` y los ejemplos por voz facilitan comparar timbre y claridad antes de elegir un perfil en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evaluación mencionada en la model card es una prueba de humo con una frase de test en hindi usando verificaciones automáticas de pronunciación y similitud de hablante, sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la information proporcionada. Con ~2,29 mil millones de parámetros y pesos safetensors, una estimación orientativa en FP32 sería de aproximadamente 9 GB, y en FP16/bf16 de unos 4,6 GB, mas el overhead del decodificador de audio y del runtime VoxCPM2.
- GPU recomendadas: no disponibles en la documentación; por tamaño del modelo, GPU con al menos 8 GB de memoria serían adecuadas para bf16, sin datos de rendimiento publicados.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más, aunque el autor no lo confirma; la documentación nace como un Space de CPU privado y el script local requiere memoria suficiente para el runtime.
- Opciones de despliegue: inferencia local con Python 3.12, `requirements.txt` del repositorio y `voxcpm==2.0.3`, más el script `speak.py`; también se menciona un Space de CPU privado con una API propia documentada en `API.md`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repo ocupa 5,8 GB y la descarga se realiza con el CLI de Hugging Face.
- El pipeline de demostración desactiva un denoiser opcional, lo que reduce coste de cómputo a cambio de no aplicar limpieza de ruido.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RevealiQ SWARA v1 | ~2,29 mil millones | Hindi | no disponible | Apache 2.0 | Hugging Face (HarshSharma1212/RevealiQ-SWARA-v1) |
| OpenBMB VoxCPM2 (base) | no disponible en la información | no disponible en la información | no disponible | Apache 2.0 (según el NOTICE del release) | Hugging Face (openbmb/VoxCPM2) |
| Alternativas específicas de TTS en hindi | no disponible | Hindi | no disponible | no disponible | no disponible |

La comparación detallada con otros modelos de TTS en hindi no se puede elaborar con los datos disponibles; VoxCPM2 es el único punto de referencia cierto porque es el modelo base declarado.

## Limitaciones y advertencias

- El propio autor indica que la evaluación es solo una prueba de humo y que el tono, el estilo interpretativo y la pronunciación pueden variar; no hay evaluación humana a gran escala publicada.
- El modelo solo está entrenado o declarado para hindi; el texto debe estar preferentemente en devanagari y en enunciados cortos, según la recomendación de la model card.
- Riesgo de alucinación o artefactos de audio: no cuantificado en la información; al ser un modelo de síntesis de voz, los fallos se manifiestan como mala pronunciación o timbre variable, no como texto inventado.
- Sesgos conocidos: no disponibles. Las voces son sintéticas y no representan necesariamente la diversidad real de hablantes de hindi.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` y atribuir los componentes de OpenBMB VoxCPM2. El dataset AI4Bharat Rasa se distribuye bajo CC BY 4.0, lo que añade obligaciones de atribución del dato.
- El repositorio modifica el checkpoint base y su configuración y reserializa los tensores del decodificador de audio; conviene verificar `merge.json` (revisión de origen y checksums) para reproducibilidad.
- Las 12 voces comparten un único checkpoint, por lo que no se puede garantizar independencia total entre perfiles ni comportamiento idéntico al del VoxCPM2 original.
- El Space de demostración es privado; la API y el formato de petición están documentados en el repositorio, pero el acceso requiere permisos.
- Falta información sobre cuantizaciones, consumo de VRAM y latencia, lo que dificulta planificar despliegues en producción sin pruebas propias.
- No está claro el soporte multilingüe: todas las evaluaciones se hicieron en hindi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarshSharma1212/RevealiQ-SWARA-v1
- Modelo base OpenBMB VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Revisión concreta del base: https://huggingface.co/openbmb/VoxCPM2/tree/7936080b41163874f38610f46f438e2c0757f9fd
- Space privado de demostración: https://huggingface.co/spaces/HarshSharma1212/RevealIQ_ASR
- Documentación de la API: https://huggingface.co/spaces/HarshSharma1212/RevealIQ_ASR/blob/main/API.md
- Catálogo de voces comparado en un WAV: https://huggingface.co/HarshSharma1212/RevealiQ-SWARA-v1/blob/main/voice-catalog.wav
- Nombres de presets y muestras individuales: https://huggingface.co/HarshSharma1212/RevealiQ-SWARA-v1/blob/main/VOICE_CATALOG.md
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Licencia: https://huggingface.co/HarshSharma1212/RevealiQ-SWARA-v1/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/HarshSharma1212/RevealiQ-SWARA-v1/blob/main/NOTICE
- Metadatos de fusión: https://huggingface.co/HarshSharma1212/RevealiQ-SWARA-v1/blob/main/merge.json
