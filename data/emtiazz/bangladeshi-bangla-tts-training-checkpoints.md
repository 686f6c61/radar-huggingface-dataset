# EMTIAZZ/bangladeshi-bangla-tts-training-checkpoints

## Resumen

Este repositorio no es un modelo único, sino una colección de puntos de control de entrenamiento (checkpoints) para síntesis de voz (text-to-speech) en bengalí de Bangladés. Lo publica el usuario EMTIAZZ y contiene 1.296 archivos que suman 197,8 GB, con adaptadores LoRA entrenados sobre el modelo Chatterbox de ResembleAI, además de ejecuciones de StyleTTS 2 / Kokoro y experimentos de vocabulario, inicialización y ajuste fino por onset.

El objetivo es documentar de forma abierta todo el proceso de adaptación de un modelo TTS originalmente entrenado en inglés a un idioma de bajos recursos como el bengalí. La carpeta `deploy/` (3,49 GB, 77 archivos) es el único artefacto pensado para uso directo: un kit de inferencia autocontenido con el adaptador `checkpoint-14385-fixedALL`, vocabulario de 2.530 tokens y una configuración de decodificación concreta (temperatura 0,7, repetition penalty 1,3, cfg 0,5, exaggeration 0,5).

El interés del repositorio es doble: por un lado ofrece un adaptador LoRA listo para usar en producción de TTS en bengalí; por otro, expone la trazabilidad completa de un pipeline de investigación (comparativas de vocabulario de 2.530 frente a 4.246 tokens, inicialización por centroide, continuaciones por onset y comprobaciones cruzadas en hindi) que resulta difícil de encontrar publicado con este nivel de detalle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox T3 (modelo base ResembleAI/chatterbox) con adaptadores LoRA; tambien StyleTTS 2 / Kokoro en carpetas independientes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el adaptador LoRA se aplica sobre el modelo base) |
| Idiomas soportados | bn (bengali de Banglades, bangladeshi-bangla) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA y pesos T3 fusionados); checkpoints .pth de StyleTTS 2 / Kokoro; archivos .tar y .tgz auxiliares |

## Arquitectura y entrenamiento

El modelo base es Chatterbox de ResembleAI, un sistema TTS con un componente T3 (token-to-token) sobre el que se aplican adaptadores LoRA. El repositorio documenta múltiples estrategias de adaptación al bengalí: entrenamiento con vocabulario carácter a carácter de 2.530 tokens, ampliación a 4.246 tokens con distintas inicializaciones (centroide, composicional desde el modelo de 2.530, copia de caracteres desde T25 con unidades multicharacter en el centroide) y semillas 7 y 42 para evaluar varianza. Las ejecuciones de 4.246 tokens alcanzan 15.873 pasos (3 épocas) con checkpoints cada 500 pasos; la ejecución de clonación de voz llega a 14.385 pasos (3 épocas).

Además de los adaptadores LoRA sobre T3, se incluyen pesos T3 fusionados para las ejecuciones de clonación de voz, datos completos y un solo hablante, continuaciones de ajuste fino por onset (`checkpoint-1200`), y ejecuciones paralelas de StyleTTS 2 / Kokoro en etapas 1 y 2. La carpeta `chatterbox-final/` aporta el adaptador `checkpoint-14000-fixedV2` con una configuración de producción documentada (`PROD_CONFIG.txt`: temperatura 0,3, cfg 0,7, repetition penalty 2,0, exaggeration 0,5). Los checkpoints `-FIXED` y `-fixedALL` incorporan una reparación de grafemas. También hay un LoRA a nivel de carácter en hindi (5.000 y 10.000 pasos) como comprobación cruzada entre idiomas.

## Capacidades

- Síntesis de voz (text-to-speech) en bengalí de Bangladés a partir de texto escrito en ese idioma.
- Clonación de voz: la ejecución `chatterbox-cloning` y el kit de despliegue admiten un audio de referencia (`--ref voices/reference_merged.wav`) para condicionar la voz generada.
- Control de estilo mediante parámetros de decodificación: exaggeration, cfg (classifier-free guidance), temperatura y repetition penalty.
- Ajuste fino por onset para mejorar la pronunciación de ataques silábicos.
- Adaptación de vocabulario: soporte de vocabularios de 2.530 y 4.246 tokens, con unidades multicharacter.
- Comprobación multilingüe limitada: LoRA de carácter en hindi incluido como experimento, no como capacidad de producción.
- No se documentan tool calling, razonamiento multi-paso, visión ni audio de entrada (es un modelo TTS, no un LLM multimodal).

## Casos de uso

- Lectura de contenido en bengalí: convertir artículos, noticias o documentación a audio con el kit `deploy/`, adecuado porque el adaptador está entrenado específicamente sobre el vocabulario de 2.530 tokens del kit.
- Locución para vídeo y pódcast: generar voces sintéticas en bengalí de Bangladés con la voz de referencia incluida, útil para productores que necesitan narración sin hablante nativo disponible.
- Accesibilidad: convertir texto en pantalla a voz para usuarios bengalíes con discapacidad visual, aprovechando que el modelo es ligero en inferencia (adaptador LoRA sobre el base).
- Clonación de voz consentida para doblaje: la ejecución `chatterbox-cloning` permite condicionar la salida a la voz de un hablante concreto, aplicable a doblaje de contenido formativo con permiso del hablante.
- Investigación en TTS de bajos recursos: las carpetas `v2-*` y `v3-K100-s7` sirven para reproducir experimentos de vocabulario e inicialización y comparar resultados con los archivos de puntuaciones de `results_v2/` y `results_v3/`.
- Evaluación de ASR/TTS en cadena: los resultados ASR-3 de `results_v3/` permiten medir inteligibilidad de las síntesis generadas dentro de un pipeline de evaluación automática.
- Integración en asistentes de voz para bengalí: el modelo puede actuar como etapa final de un pipeline ASR-LLM-TTS, generando la respuesta hablada a partir del texto producido por el LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye archivos de puntuaciones (`results_v2/*.tgz`, `results_v3/*` con resultados ASR-3), pero la model card no presenta cifras concretas de MMLU, WER, MOS ni métricas equivalentes.

## Requisitos de hardware

- El kit de despliegue ocupa 3,49 GB, pero requiere además los pesos del modelo base `ResembleAI/chatterbox` para aplicar el adaptador LoRA; el espacio en disco total del repositorio (197,8 GB) no es necesario para inferencia.
- VRAM estimada: no disponible de forma explícita; al ser un adaptador sobre Chatterbox, la VRAM depende del modelo base y de la precisión elegida.
- GPU recomendadas: no disponible; por el tamaño del adaptador, es plausible su ejecución en GPU consumer (RTX 3090/4090), pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: el repositorio proporciona `infer.py` con `requirements.txt` dentro de `deploy/bangla_chatterbox_v1/`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bangladeshi Bangla TTS (este repo) | LoRA sobre Chatterbox T3 + StyleTTS 2 / Kokoro | bn | MIT | Hugging Face, 0 descargas |
| ResembleAI/chatterbox (base) | TTS | en (principal) | no disponible en la informacion | Hugging Face |
| StyleTTS 2 (upstream) | TTS | en (principal) | no disponible en la informacion | Repositorio academico |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas. La comparación se limita a tipo de arquitectura, idioma y licencia.

## Limitaciones y advertencias

- El repositorio es una colección de checkpoints de investigación, no un modelo pulido; solo `deploy/` está pensado para uso directo.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre datos de voz bengalíes, es esperable un sesgo hacia los hablantes y estilos del corpus, pero no se cuantifica.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas o artefactos en texto fuera del dominio de entrenamiento; la reparación de grafemas (`-FIXED`, `-fixedALL`) sugiere problemas conocidos en ese aspecto.
- Limitación de idioma: solo bengalí de Bangladés; el LoRA de hindi es un experimento, no una capacidad de producción.
- Restricciones de licencia: MIT permite uso comercial, pero debe respetarse la licencia del modelo base `ResembleAI/chatterbox`, que no se detalla en la información disponible.
- Clonación de voz: requiere consentimiento explícito del hablante cuya voz se use como referencia; el uso indebido puede vulnerar derechos de imagen y voz.
- Advertencia de producción: la configuración de decodificación recomendada varía entre carpetas (por ejemplo, temperatura 0,7 en `deploy/` frente a 0,3 en `chatterbox-final/`), por lo que conviene fijar y validar una configuración concreta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EMTIAZZ/bangladeshi-bangla-tts-training-checkpoints
- Hub de inicio: https://huggingface.co/spaces/EMTIAZZ/bangladeshi-bangla-tts-hub
- Colección BanglaBox: https://huggingface.co/collections/EMTIAZZ/banglabox-bangladeshi-bangla-tts-6b0d97172f6a1d4f6c086f81
- Colección de modelos: https://huggingface.co/collections/EMTIAZZ/bangladeshi-bangla-tts-models-6b0d97175c1b5c9c938d15aa
- Colección de datasets: https://huggingface.co/collections/EMTIAZZ/bangladeshi-bangla-tts-datasets-6b0d9718e2c810a7026a8450
- Colección de demos: https://huggingface.co/collections/EMTIAZZ/bangladeshi-bangla-tts-demos-6b0d9718c36da65b88947689
- Repositorios del autor: https://huggingface.co/EMTIAZZ
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
