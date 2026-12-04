# jayshah5696/qwen3-tts-jay-voice-280

## Resumen

Jay voice 280 es un adaptador LoRA de un solo hablante para el modelo de síntesis de voz Qwen3-TTS en su variante Base de 0,6B parámetros, publicada por Qwen (Alibaba). Lo desarrolla el usuario jayshah5696 y su propósito es clonar una voz concreta (la del propio autor, con su permiso explícito) para generar audio en inglés de forma local. El adaptador se entrena sobre el modelo base y se distribuye junto con el embedding de hablante y un script de inferencia en Python.

El interés técnico reside en que demuestra un flujo de ajuste fino de TTS de extremo a extremo sobre hardware AMD con ROCm, algo menos habitual que el ecosistema CUDA. El adaptador tiene un tamaño de repositorio prácticamente nulo (0.0 GB), lo que confirma que solo se publican los pesos delta de LoRA y no el modelo completo. El entrenamiento se realizó durante tres épocas sobre 280 grabaciones (unos 117 minutos de voz) y 117 pasos de optimizador.

La relevancia actual es acotada: se trata de un artefacto personal de clonación de voz, con cero descargas y cero likes en el momento de la consulta, orientado a experimentación local más que a producción. Aun así, sirve como referencia reproducible de cómo adaptar Qwen3-TTS 0.6B con PEFT y validar la similitud de hablante con WavLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-TTS 12Hz 0.6B Base (text-to-speech) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base es de 0,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en); inferencia con `language=Auto` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) + embedding de hablante |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (PEFT) que se fusiona en el componente "talker" del modelo Qwen3-TTS 12Hz 0.6B Base. El modelo base es un sistema de texto a voz de Qwen que opera a una tasa de frame de 12 Hz; el adaptador no modifica la arquitectura del base, sino que ajusta sus pesos para condicionar la identidad vocal. La inferencia se realiza cargando el base en la revisión `5d83992436eae1d760afd27aff78a71d676296fc`, fusionando el LoRA y suministrando el embedding de hablante incluido en el repositorio.

El entrenamiento usó 280 grabaciones del hablante (aproximadamente 117 minutos de audio) durante tres épocas, con un total de 117 pasos de optimizador. La receta "corregida" alinea los objetivos de código de voz con las posiciones usadas en inferencia, un detalle relevante para la estabilidad del ajuste. No se documenta el uso de RLHF ni DPO. La evaluación se hizo con ocho prompts emparejados y cuatro extractos reservados del entrenamiento, midiendo similitud de hablante con WavLM y errores de palabra con Whisper.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con la identidad vocal del hablante objetivo.
- Clonación de voz de un solo hablante mediante embedding incluido.
- Inferencia local en CPU o en GPU AMD con ROCm.
- Ejecución con `language=Auto`, que replica el formato de prompt usado en entrenamiento.
- Generación de audio a fichero WAV mediante script de Python (`generate.py`).
- Integración con el ecosistema PEFT/Transformers (`qwen-tts==0.1.1`, `transformers==4.57.3`, `peft==0.18.1`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Pruebas de concepto de clonación de voz: permite generar muestras con una identidad vocal concreta a partir del adaptador y el embedding, útil para validar pipelines de TTS personalizados antes de invertir en infraestructura.
- Desarrollo y depuración de aplicaciones TTS locales: el script de inferencia y las dependencias fijadas permiten reproducir el entorno exacto y aislar problemas de integración con Transformers y PEFT.
- Evaluación de hardware AMD para TTS: al soportar ROCm, sirve para medir viabilidad de síntesis de voz en GPUs Radeon frente a alternativas CUDA.
- Generación de narración en inglés para prototipos: con 117 minutos de entrenamiento, es adecuado para audiolibros o demos internas donde la naturalidad se valida por escucha.
- Benchmark de similitud de hablante: la metodología con WavLM y Whisper descrita en la model card puede reutilizarse para comparar adaptadores de voz entre sí.
- Investigación sobre ajuste fino de TTS con LoRA: el repositorio documenta pasos, épocas y receta de alineación de códigos de voz, útil como referencia metodológica.

## Benchmarks y rendimiento

| Métrica | Adaptador época 3 | Qwen Base (mismo embedding) |
|---|---|---|
| Similitud de hablante WavLM (8 prompts) | 0,926 | 0,910 |
| Ediciones de palabra Whisper (sobre 110 palabras) | 2 | 2 |

Los resultados provienen de un conjunto diagnóstico pequeño (ocho prompts emparejados y cuatro extractos reservados); el autor recomienda pruebas de escucha para juzgar el parecido y la entrega.

## Requisitos de hardware

- El modelo base es de 0,6B parámetros y el adaptador ocupa prácticamente nada (repo de 0.0 GB), por lo que la VRAM necesaria es moderada y dominada por el base.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del base, cabe en GPUs de consumo actuales.
- GPU recomendadas: no disponibles en la información; el autor documenta soporte para AMD con ROCm y también inferencia en CPU (`--device cpu`).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del base, aunque no se especifican modelos concretos.
- Despliegue: script de Python propio con PyTorch, `qwen-tts`, Transformers y PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jay voice 280 (este) | Adaptador sobre base 0,6B | No disponible | Clonación de voz LoRA | Apache 2.0 | Hugging Face |
| Qwen3-TTS 12Hz 0.6B Base | 0,6B | No disponible | TTS base multiuso | No disponible en la información | Hugging Face (Qwen) |
| Alternativas TTS de código abierto | No disponible | No disponible | TTS / clonación | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza calidad en otros idiomas.
- Un solo hablante: no generaliza a otras voces sin reentrenar.
- Evaluación sobre un conjunto diagnóstico muy pequeño (ocho prompts), por lo que las cifras de similitud no deben extrapolarse a producción.
- Riesgo de artefactos y errores de pronunciación no medidos más allá de las dos ediciones de Whisper por 110 palabras.
- La clonación de voz exige consentimiento explícito del hablante; el autor lo declara, pero el uso por terceros debe respetar normativa de protección de datos y derechos de imagen.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar la licencia del modelo base Qwen3-TTS antes de uso comercial.
- Cero descargas y cero likes: sin validación comunitaria ni mantenimiento garantizado.
- Dependencias fijadas a versiones concretas (`transformers==4.57.3`, `peft==0.18.1`, `qwen-tts==0.1.1`), lo que puede complicar la integración en entornos con otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayshah5696/qwen3-tts-jay-voice-280
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Receta de entrenamiento y evaluación: https://github.com/jayshah5696/finetuning-labs/pull/2
