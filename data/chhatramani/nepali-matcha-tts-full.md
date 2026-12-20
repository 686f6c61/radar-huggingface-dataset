# chhatramani/nepali-matcha-tts-full

## Resumen

Nepali Matcha-TTS es un modelo acústico de síntesis de voz (text-to-speech) para nepalí, entrenado desde cero por Chhatramani Yadav sobre la arquitectura Matcha-TTS (MIT). Convierte grafemas en escritura devanagari en espectrogramas mel de 80 bandas a 22,05 kHz, que posteriormente se convierten en audio mediante un vocoder HiFi-GAN externo. El modelo tiene 20,85 millones de parámetros y soporta dos voces (femenina y masculina).

El checkpoint publicado corresponde a la sesión 2 de entrenamiento (16.000 pasos, época 85) sobre un subconjunto de 12.000 filas del corpus AI4Bharat Rasa en nepalí (6.000 por hablante), con estilos no emocionales y enunciados de 1 a 15 segundos. Es un checkpoint de investigación, no una voz de producción: el vocoder es el HiFi-GAN universal preentrenado en inglés, y no se ha realizado evaluación formal de MOS o WER.

Su relevancia radica en ser una implementación ligera y ejecutable en CPU para un idioma con pocos recursos TTS, con licencia MIT y código de inferencia autocontenido, lo que facilita la experimentación y el desarrollo de voces nepalíes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching, basada en conformer) |
| Parametros totales | 20,85 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada por enunciado de 10 a 220 caracteres) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.ckpt`, ~251 MB) |
| Idiomas soportados | nepalí (ne) |
| Licencia | MIT (modelo); datos de entrenamiento CC BY 4.0; vocoder HiFi-GAN universal externo |
| Formato de pesos | PyTorch checkpoint (`.ckpt`), cargado con `weights_only=False`; vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un modelo acústico de flow matching con encoder basado en conformer que genera espectrogramas mel de 80 bandas a 22,05 kHz. La entrada son grafemas devanagari directos con un vocabulario de 177 símbolos (`vocab.json`), sin G2P ni fonemizador intermedio. La salida es un espectrograma mel que requiere un vocoder separado para producir audio; en este caso, el HiFi-GAN universal (`hifigan_univ_v1`, `g_02500000`) descargado de la release oficial de Matcha-TTS.

El entrenamiento se realizó en dos sesiones sobre Kaggle GPU T4 x2 con DDP, precisión mixta 16 y batch de 32 por GPU. La sesión 1 llegó a 8.000 pasos (época 42) y la sesión 2 se reanudó hasta 16.000 pasos (época 85). Los datos provienen del subconjunto nepalí de AI4Bharat Rasa (CC BY 4.0, gated): 1 hablante femenina y 1 masculina de estudio, con un subconjunto limitado a 12.000 filas (6.000 por hablante), estilos no emocionales, enunciados de 1 a 15 s y texto limpio de 10 a 220 caracteres, más 300 filas de test retenidas. El audio se remuestreó de 48 kHz a 22,05 kHz. El preprocesado de texto incluye normalización NFC, eliminación de caracteres de ancho cero, descarte de caracteres fuera de vocabulario y minúsculas para latinos. La comprobación auditiva del autor indicó que la salida de la sesión 2 era clara, mientras que la de 8.000 pasos contenía ruido apreciable. No se ha ejecutado evaluación formal de MOS o WER.

## Capacidades

- Síntesis de voz en nepalí a partir de texto en devanagari (entrada por grafemas, sin fonemizador).
- Dos voces seleccionables: femenina (`speaker_id=0`) y masculina (`speaker_id=1`).
- Control de velocidad mediante `--length-scale` (<1 más rápido, >1 más lento).
- Control de muestreo con `--temperature` (por defecto 0,667), `--ode-steps` (por defecto 10) y `--seed`.
- Ejecución en CPU sin necesidad de GPU.
- Salida en WAV a 22,05 kHz (requiere vocoder HiFi-GAN externo).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS acústico.

## Casos de uso

- Síntesis de voz para aplicaciones nepalíes en CPU: el modelo puede generar audio en entornos sin GPU gracias a su tamaño de 20,85 M de parámetros, adecuado para prototipos y pruebas de integración en servicios ligeros.
- Generación de audiolibros y contenido divulgativo en nepalí: con dos voces y control de velocidad (`--length-scale`), permite narrar textos en devanagari de 10 a 220 caracteres por enunciado, útil para prototipos de lectura asistida.
- Investigación en TTS de bajos recursos: sirve como línea base reproducible (checkpoint, vocabulario e `inference.py` incluidos) para comparar arquitecturas o entrenar vocoders específicos de nepalí.
- Sistemas de accesibilidad para hablantes de nepalí: conversión de texto a voz en dispositivos sin GPU para lectores de pantalla o avisos hablados, con la cautela de que es un checkpoint de investigación.
- Educación y aprendizaje de idiomas: generación de ejemplos de pronunciación en nepalí con dos timbres y velocidades ajustables para practicar escucha.
- Integración en pipelines de datos sintéticos: producción de audio nepalí para aumentar datasets de ASR o para pruebas de calidad de sistemas de reconocimiento de voz.
- Demostraciones y evaluación cualitativa: el script `inference.py` autocontenido permite generar muestras rápidas para validación auditiva antes de invertir en un vocoder o un modelo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se ha ejecutado evaluación formal de MOS ni WER; solo existe una comprobación auditiva subjetiva que califica la salida de la sesión 2 (16.000 pasos) como clara frente a la de 8.000 pasos, que presentaba ruido apreciable.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo declara ejecución en CPU sin GPU requerida. El checkpoint ocupa ~251 MB y el modelo tiene 20,85 M de parámetros, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en Kaggle GPU T4 x2. Para inferencia, cualquier GPU con suficiente memoria para el checkpoint y el vocoder HiFi-GAN es suficiente, aunque no hay cifras publicadas.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (20,85 M de parámetros), aunque no se detallan modelos concretos.
- Opciones de despliegue: script `inference.py` incluido en el repo, sobre un clon de Matcha-TTS (commit `bd4d90d93214b37f7a159cf205ae85762c2c10aa`) con PyTorch, Lightning, Hydra, conformer, diffusers, librosa, phonemizer y espeakng-loader. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos TTS en nepalí en la información disponible. Como referencia estructural, el modelo se apoya en Matcha-TTS (MIT, 20,85 M de parámetros) y en el vocoder HiFi-GAN universal; no hay cifras publicadas que permitan comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nepali Matcha-TTS (este) | 20,85 M | no disponible | sin MOS/WER publicados | MIT (datos CC BY 4.0) | Hugging Face, ejecución en CPU |
| Alternativas TTS en nepalí | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El vocoder es el HiFi-GAN universal preentrenado en inglés (`hifigan_univ_v1`), descargado aparte; el timbre y la calidad no son definitivos y se planea un vocoder entrenado en nepalí.
- Entrada por grafemas sin G2P: números, abreviaturas y palabras en inglés deben escribirse en devanagari (por ejemplo, नौ आठ चार para dígitos) para evitar errores de pronunciación.
- Entrenado sobre un subconjunto de 12.000 filas y solo estilos no emocionales; se esperan errores ocasionales de pronunciación, especialmente en conjuncts y préstamos lingüísticos.
- Checkpoint de investigación, no una voz de producción; no debe usarse para suplantar a personas reales.
- El checkpoint se carga con `weights_only=False` porque almacena una configuración de omegaconf; solo deben cargarse checkpoints de fuentes de confianza.
- Restricciones de licencia: el modelo es MIT, pero los datos de entrenamiento (AI4Bharat Rasa) son CC BY 4.0 y requieren atribución a AI4Bharat; el vocoder HiFi-GAN no se redistribuye en el repo.
- Sin evaluación formal de MOS o WER; la calidad solo está respaldada por una comprobación auditiva del autor.
- Sesgos conocidos: no disponibles explícitamente; al entrenarse con dos hablantes de estudio, la diversidad de voces y acentos es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nepali-matcha-tts-full
- Repositorio Matcha-TTS: https://github.com/shivammehta25/Matcha-TTS
- Commit de Matcha-TTS usado: https://github.com/shivammehta25/Matcha-TTS/commit/bd4d90d93214b37f7a159cf205ae85762c2c10aa
- Dataset AI4Bharat Rasa (CC BY 4.0, gated): no se proporciona URL directa en la información disponible; consultar la model card del dataset en Hugging Face.
- Release de checkpoints de Matcha-TTS (vocoder HiFi-GAN `g_02500000`): no se proporciona URL directa en la información disponible.
