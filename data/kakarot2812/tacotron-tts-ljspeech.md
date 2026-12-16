# Kakarot2812/tacotron-tts-ljspeech

## Resumen

Tacotron TTS (LJSpeech-1.1) es un sistema de sintesis de voz en dos etapas desarrollado por el usuario Kakarot2812. Combina un modelo acustico Tacotron entrenado desde cero en PyTorch sobre el corpus LJSpeech-1.1 durante 150 epocas con un vocoder HiFi-GAN preentrenado de NVIDIA (mas un denoiser espectral) para convertir los espectrogramas en forma de onda. El resultado es un pipeline de text-to-speech de un solo hablante en ingles, con voz femenina y frecuencia de muestreo de 22,05 kHz.

El modelo resuelve el problema clasico de conversion texto-a-voz para un hablante concreto y sirve como referencia reproducible de entrenamiento distribuido (DDP con `torchrun`) y evaluacion objetiva mediante UTMOS. Su relevancia es practica y educativa: el checkpoint de la epoca 150 alcanza un UTMOS de 3,651 con HiFi-GAN + Denoiser, frente a 2,373 con Griffin-Lim en la epoca 104, lo que ilustra el impacto del vocoder neural en la calidad percibida. El repositorio de pesos ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los ficheros pueden no estar subidos o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tacotron (modelo acustico seq2seq con atencion) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; limitado por la longitud de la secuencia de texto de entrada) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, `tacotron_ljspeech_ep150.pt`); vocoder HiFi-GAN cargado via `torch.hub` |

## Arquitectura y entrenamiento

El modelo acustico sigue la arquitectura Tacotron: un encoder de texto y un decoder autorregresivo con atencion que predicen marcos de espectrograma mel a partir de la secuencia de caracteres o fonemas. El entrenamiento se realizo desde cero sobre LJSpeech-1.1 (voz femenina unica en ingles, 22,05 kHz) durante 150 epocas, usando PyTorch con `torchrun` y Data Parallel Distribuido (DDP). No se indica el numero de tokens ni la composicion exacta del dataset mas alla de LJSpeech-1.1, ni si hubo tecnicas de ajuste tipo RLHF o DPO (no aplicables en TTS clasico).

La sintesis de forma de onda se delega en un vocoder HiFi-GAN preentrenado de NVIDIA (`NVIDIA/DeepLearningExamples:torchhub`, variante `nvidia_hifigan` para LJSpeech) acompanado de un denoiser espectral. Como linea base se evalua tambien Griffin-Lim, un vocoder clasico basado en iteraciones de fase. La innovacion destacable es la separacion limpia entre modelo acustico entrenado por el autor y vocoder neural de terceros, lo que permite comparar calidad objetiva (UTMOS) entre configuraciones.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles para un unico hablante femenino.
- Generacion de espectrogramas mel mediante Tacotron y conversion a audio mediante HiFi-GAN o Griffin-Lim.
- Evaluacion objetiva de calidad mediante UTMOS (Predicted MOS) reportada por el autor.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingues: solo ingles.
- No dispone de vision, audio de entrada ni modo de razonamiento extendido.
- No dispone de control de prosodia, emocion ni clonacion de voz.

## Casos de uso

- Locucion de articulos y boletines en ingles: el modelo convierte texto plano en audio con una voz femenina consistente, adecuado para generar versiones en audio de contenido escrito de forma automatizada.
- Prototipado de asistentes de voz: permite construir un pipeline TTS completo en local sin depender de APIs externas, util para validar interfaces conversacionales antes de integrar voces comerciales.
- Generacion de audiolibros de dominio publico: al estar entrenado sobre LJSpeech-1.1 y bajo licencia MIT, puede usarse para narrar textos largos en ingles con un unico timbre estable.
- Investigacion en sintesis de voz: sirve como linea base reproducible para comparar vocoders (Griffin-Lim frente a HiFi-GAN) y tecnicas de entrenamiento distribuido con DDP.
- Accesibilidad web: integrado en un backend que reciba texto de una pagina o aplicacion, puede generar avisos hablados en ingles para usuarios con discapacidad visual.
- Pruebas de regresion de calidad TTS: el UTMOS reportado por epoca permite montar un benchmark interno que detecte degradaciones al cambiar vocoder, denoiser o hiperparametros.
- Educacion y demos: el codigo y los checkpoints permiten reproducir el entrenamiento completo en un entorno docente, incluyendo la comparativa de vocoders.

## Benchmarks y rendimiento

| Checkpoint | Vocoder | UTMOS (Predicted MOS) |
|---|---|---|
| Epoca 56 | Griffin-Lim | 1,990 |
| Epoca 104 | Griffin-Lim | 2,373 |
| Epoca 150 | NVIDIA HiFi-GAN + Denoiser | 3,651 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a TTS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; Tacotron y HiFi-GAN son modelos ligeros y suelen ejecutarse en GPU consumer, pero no se aporta una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento uso DDP con `torchrun`, lo que implica multiples GPU, pero no se especifica el modelo.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; por la naturaleza de Tacotron + HiFi-GAN es probable que quepa en GPU consumer, pero no hay dato verificado.
- Opciones de despliegue: carga manual del checkpoint `.pt` con PyTorch y del vocoder via `torch.hub` (`NVIDIA/DeepLearningExamples:torchhub`, `nvidia_hifigan`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tacotron TTS (LJSpeech-1.1) | no disponible | no aplica | UTMOS 3,651 (ep. 150, HiFi-GAN + Denoiser) | MIT | Hugging Face + GitHub |
| Tacotron 2 (NVIDIA, referencia) | no disponible | no aplica | no disponible en esta ficha | no disponible | no disponible |
| VITS (referencia TTS end-to-end) | no disponible | no aplica | no disponible en esta ficha | no disponible | no disponible |
| Coqui TTS (suite) | no disponible | no aplica | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos verificados de los modelos alternativos en la informacion proporcionada; la comparativa se limita a senalar que Tacotron TTS (LJSpeech-1.1) es un pipeline en dos etapas con licencia MIT y un UTMOS publicado, frente a alternativas end-to-end como VITS o suites como Coqui TTS, cuyas cifras no se han contrastado aqui.

## Limitaciones y advertencias

- Un solo hablante: entrenado exclusivamente con LJSpeech-1.1, por lo que no permite cambiar de voz ni clonar hablantes.
- Solo ingles: no soporta otros idiomas ni mezcla de idiomas.
- Riesgo de alucinacion acustica: como todo modelo autorregresivo con atencion, puede producir repeticiones, omisiones o artefactos en textos largos o fuera de dominio.
- Calidad limitada: el UTMOS de 3,651 es moderado; con Griffin-Lim baja a 2,373, lo que indica dependencia fuerte del vocoder neural para una calidad aceptable.
- Licencia MIT: permite uso comercial, pero el vocoder HiFi-GAN de NVIDIA se carga desde `torch.hub` y su licencia y terminos deben verificarse por separado antes de produccion.
- Repositorio con 0,0 GB y 0 descargas: no hay evidencia de que los pesos esten efectivamente publicados en Hugging Face; conviene comprobar la disponibilidad de `tacotron_ljspeech_ep150.pt` antes de integrar.
- Sin soporte de control de prosodia, emocion ni marcas SSML documentadas.
- No se documentan sesgos especificos del dataset LJSpeech-1.1 en la informacion disponible, aunque al tratarse de una unica voz femenina en ingles los sesgos de genero y acento estan implicitos.

## Enlaces

- Hugging Face: https://huggingface.co/Kakarot2812/tacotron-tts-ljspeech
- Repositorio de codigo: https://github.com/Kakarot2812/tacotron-tts-ljspeech
- Vocoder HiFi-GAN de NVIDIA: https://github.com/NVIDIA/DeepLearningExamples (via `torch.hub`, `NVIDIA/DeepLearningExamples:torchhub`, `nvidia_hifigan`)
- Dataset LJSpeech-1.1: https://keithito.com/LJ-Speech-Dataset/
