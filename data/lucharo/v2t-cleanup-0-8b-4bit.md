# lucharo/v2t-cleanup-0.8B-4bit

## Resumen

`lucharo/v2t-cleanup-0.8B-4bit` es un modelo de limpieza de transcripciones de voz (text cleanup) basado en un ajuste fino con LoRA de Qwen/Qwen3.5-0.8B, desarrollado por lucharo como backend por defecto de la aplicacion de dictado local para Mac voice2text (v2t). Su tarea es convertir un borrador bruto de speech-to-text en el texto que el usuario pretendia escribir (puntuacion, mayusculas, numeros, correos y simbolos dictados) sin reformular el contenido.

Deriva de un modelo base de 0.8B parametros de la familia Qwen3.5 con arquitectura transformer. Se ha fusionado el adaptador LoRA y convertido a formato MLX cuantizado a 4 bits (4.5 bits por peso, 0.44 GB), lo que permite ejecutarlo localmente en un Mac con baja latencia: 0.21 s de mediana y 0.57 s en el percentil 90 para 60 dictados reales.

Su relevancia radica en que mejora la tasa de borradores que no requieren edicion manual en un conjunto publico de 151 clips de dictado (Voice Arena): 53.6 % frente al 47.7 % del transcript crudo y al 49.7 % del Qwen3.5 0.8B sin ajustar, con una ganancia de +6.0 puntos porcentuales sobre el transcript crudo (intervalo del 95 %: +2.0 a +10.6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), fine-tune LoRA fusionado y convertido a MLX |
| Parametros totales | 0.8B (modelo base); recuento del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (4.5 bits por peso, 0.44 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), tambien incluye `lora-adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0.8B parametros. Se ha ajustado con LoRA de rango 16, alpha 32 y dropout 0.05 aplicado a todas las capas lineales, optimizer AdamW, learning rate 2e-4 y 3 epocas entrenadas en CPU, conservando la epoca 2 como mejor checkpoint en los conjuntos sinteticos de desarrollo. Tras el entrenamiento, el adaptador se fusiono con los pesos base y el resultado se convirtio a MLX cuantizado a 4 bits (4.5 bits por peso, 0.44 GB).

El conjunto de entrenamiento consta de 192 borradores sinteticos de dictado extraidos de los splits de entrenamiento de los dos conjuntos sinteticos de v2t. Los objetivos se generaron con un modelo mayor y se conservaron unicamente aquellos que el "word guard" de v2t dejaba sin cambios. No se utilizo ningun clip de Voice Arena ni dictado real para entrenar ni para seleccionar el checkpoint. El codigo de entrenamiento es `utils/asr_grid/cleanup_distil.py` y la receta y el registro de perdida estan en `training/`.

## Capacidades

- Limpieza de borradores de speech-to-text: anade puntuacion, mayusculas, numeros, direcciones de correo y simbolos dictados.
- Preserva la formulacion original del usuario: no reescribe el contenido.
- Funciona con el prompt especifico de limpieza casual de v2t (`v2t/backends.py`).
- Generacion de texto en formato conversacional.
- Inferencia local en Mac via MLX.
- Solo soporta ingles.
- Disenado para integrarse en la app voice2text (v2t), que lo descarga y ejecuta automaticamente.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision ni audio.

## Casos de uso

- Dictado local en macOS: la app voice2text ejecuta este modelo como backend por defecto para convertir el transcript crudo del ASR en texto listo para pegar en cualquier aplicacion, con latencia mediana de 0.21 s en 60 dictados reales.
- Redaccion de correos por voz: el modelo corrige mayusculas y anade direcciones de correo y simbolos dictados, de modo que el usuario puede dictar un email sin retoques manuales.
- Notas dictadas y documentacion: convierte borradores con muletillas de puntuacion en frases legibles manteniendo las palabras originales, util en flujos de trabajo donde reescribir el contenido no es aceptable.
- Mensajeria y chat: integrable en apps de mensajeria del escritorio para dictado rapido con puntuacion y numeros correctos.
- Transcripcion de reuniones y entrevistas: postprocesado de los transcripts ASR antes de archivarlos o compartirlos, mejora la legibilidad sin alterar el contenido literal.
- Escritura de formularios y campos: normaliza numeros, correos y simbolos dictados para introducirlos en campos de formulario con menos errores.
- Privacidad en entornos sensibles: al ejecutarse localmente en MLX no requiere envio de datos a la nube, adecuado para dictados con informacion confidencial.

## Benchmarks y rendimiento

Sobre los 151 clips publicos de dictado de Voice Arena (conjunto retenido, nunca usado en entrenamiento ni ajuste), con el word guard de v2t, porcentaje de borradores que no requieren ninguna edicion:

| Limpieza | Necesita edicion: no |
|---|---|
| Ninguna (transcript crudo) | 47.7 % |
| Qwen3.5 0.8B, mismo prompt | 49.7 % |
| Qwen3.5 2B, mismo prompt | 52.3 % |
| Este modelo | 53.6 % |

- Frente al crudo: +6.0 puntos (intervalo del 95 %: +2.0 a +10.6).
- Frente a Qwen3.5 0.8B emparejado en los mismos clips: +4.0 puntos (+0.7 a +7.9; 7 clips mejor, 1 peor).
- Latencia: 0.21 s de mediana y 0.57 s en el percentil 90 en 60 dictados reales en Mac.

## Requisitos de hardware

- El repo ocupa 0.5 GB; los pesos cuantizados del modelo son 0.44 GB (4.5 bits por peso).
- Disenado para ejecucion local en Mac mediante MLX (Apple Silicon).
- No se dispone de datos sobre requisitos de VRAM en GPU NVIDIA ni consumo de memoria exacto en Mac.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI); el modelo esta en formato MLX.
- Latencia medida: 0.21 s de mediana y 0.57 s en el percentil 90 para limpieza de 60 dictados reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado (necesita edicion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v2t-cleanup-0.8B-4bit (este) | 0.8B | no disponible | 53.6 % | Apache 2.0 | Hugging Face (formato MLX) |
| Qwen3.5 0.8B (mismo prompt) | 0.8B | no disponible | 49.7 % | Apache 2.0 | Hugging Face |
| Qwen3.5 2B (mismo prompt) | 2B | no disponible | 52.3 % | no disponible | Hugging Face |
| Transcript crudo (sin limpieza) | n/a | n/a | 47.7 % | n/a | n/a |

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- La evaluacion procede de un unico conjunto publico de 151 clips; la ganancia frente al crudo es de +6.0 puntos con un intervalo del 95 % que llega a +2.0, por lo que el efecto es modesto y sensible al conjunto.
- El prompt esta acoplado a v2t (`v2t/backends.py`): usarlo fuera de ese prompt puede degradar la calidad de limpieza.
- No esta entrenado con dictados reales; solo con 192 borradores sinteticos, lo que puede limitar la generalizacion a dominios o acentos no vistos.
- Al ser un modelo de 0.8B de generacion de texto, existe riesgo de alterar palabras o introducir correcciones no solicitadas; el word guard de v2t mitiga parte de este efecto.
- Formato MLX orientado a Mac: no es directamente portable a servidores NVIDIA ni a frameworks como vLLM o TGI sin conversion.
- No se documentan sesgos conocidos; la licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucharo/v2t-cleanup-0.8B-4bit
- Modelo base Qwen3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de la app voice2text (v2t): https://github.com/lucharo/voice2text
- Benchmark de dictado Voice Arena: https://voicearena.com/dictation-bench
- Archivos de entrenamiento y codigo incluidos en el repo: `training/train-examples.jsonl`, `training/`, `lora-adapter/`, `utils/asr_grid/cleanup_distil.py`
