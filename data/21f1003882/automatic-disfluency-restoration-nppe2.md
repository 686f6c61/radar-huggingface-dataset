# 21f1003882/Automatic-Disfluency-Restoration-NPPE2

## Resumen

Automatic Disfluency Restoration NPPE2 es un ajuste fino de openai/whisper-large-v3-turbo para hindi, desarrollado por el usuario 21f1003882 en el marco del reto DLP-26T3-NPPE2 sobre procesamiento multimodal de voz y generacion de lenguaje natural. El modelo resuelve una tarea concreta y poco habitual: dado un audio y su transcripcion limpia (sin muletillas ni disfluencias), generar la transcripcion verbatim, es decir, recuperar las pausas, repeticiones y rellenos que el hablante produjo realmente.

La relevancia practica esta en la anotacion linguistica y en la evaluacion de sistemas de ASR: disponer de la version verbatim de un audio permite medir cuanto "limpia" un reconocedor automatico y entrenar modelos que preserven la fidelidad del habla espontanea. El modelo parte de la arquitectura encoder-decoder de Whisper (808.878.080 parametros, pesos en float16) y se distribuye con licencia MIT, lo que facilita su reutilizacion comercial.

Se trata de un modelo pequeno en esfuerzo de entrenamiento: solo 900 clips del fichero de competicion train.csv, 6 epocas y un learning rate de 1e-5, con las 16 primeras capas del encoder congeladas. Es, por tanto, una pieza especializada y de nicho, no un modelo generalista de reconocimiento de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; el autor no especifica) |
| Tipos de cuantizacion | pesos publicados en float16; cuantizaciones posteriores no disponibles |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-large-v3-turbo |
| Libreria | transformers |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Whisper large-v3-turbo: un encoder que procesa espectrogramas de audio y un decoder autorregresivo que genera tokens de texto condicionado por tokens especiales de idioma y tarea. El ajuste fino no altera la topologia, solo los pesos, y mantiene el formato de prompt nativo de Whisper mediante el token de contexto previo.

El entrenamiento se realizo sobre los 900 clips del fichero train.csv del reto. La entrada combina el audio y la transcripcion limpia, que se inyecta como prompt del decoder con el formato `startofprev` + texto limpio + `startoftranscript` + `hi` + `transcribe` + `notimestamps`, seguido del texto verbatim objetivo. La perdida se calcula unicamente sobre la parte verbatim, de modo que el modelo aprende a reconstruir las disfluencias condicionado por la version limpia. Se usaron 6 epocas, learning rate 1e-5, batch size 4 con 2 pasos de acumulacion y semilla 42, congelando las 16 primeras capas del encoder. No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Reconocimiento de voz en hindi con salida verbatim, incluyendo muletillas y disfluencias.
- Restauracion de disfluencias: dado un audio y su transcripcion limpia como prompt, genera la version verbatim correspondiente.
- Funcionamiento como ASR convencional en hindi cuando no se proporciona prompt, conservando las muletillas.
- Manejo del formato de tokens especiales de Whisper (idioma, tarea, ausencia de timestamps).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio mas alla de la entrada de voz propia de Whisper.
- Capacidad multilingue limitada al hindi; el resto de idiomas de Whisper no se han adaptado en este ajuste.

## Casos de uso

- Anotacion linguistica de corpus de habla espontanea: el modelo genera la transcripcion verbatim a partir de una transcripcion limpia ya existente, lo que acelera la creacion de corpus con disfluencias etiquetadas para estudios de linguistica de corpus.
- Evaluacion de sistemas ASR: comparar la salida de un reconocedor con la version verbatim permite cuantificar la tasa de eliminacion de muletillas y detectar sobre-normalizacion en la transcripcion.
- Entrenamiento de modelos de limpieza de transcripciones: la pareja limpio-verbatim generada sirve como dato supervisado para modelos que normalizan habla espontanea en hindi.
- Investigacion en reconocimiento de habla espontanea: util para estudiar como preservar pausas, repeticiones y rellenos en lenguas con pocos recursos como el hindi.
- Docencia y prototipado en procesamiento de voz: el modelo es pequeno (808 M de parametros), se carga con transformers y permite experimentar con prompts de contexto previo en un entorno controlado.
- Generacion de subtitulos fieles en hindi para contenido donde la literalidad importa (entrevistas, transcripciones judiciales o medicas), usando la transcripcion limpia como guia.
- Pipeline de anotacion semiautomatica: integrar el modelo en un flujo donde un transcriptor limpio alimenta el decoder y el modelo devuelve la version verbatim para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-2 GB en float16 para los pesos, mas el consumo del encoder de audio y el contexto del decoder; en la practica, 4-6 GB de VRAM son suficientes para inferencia en una sola GPU.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), vLLM no aplica de forma nativa a Whisper, llama.cpp y Ollama no soportan Whisper de forma estandar; TGI no soporta Whisper. La via documentada es transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Automatic Disfluency Restoration NPPE2 | 808.878.080 | no disponible | hi | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M (aprox.) | ventana de audio de Whisper | multilingue | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M (aprox.) | ventana de audio de Whisper | multilingue | MIT | Hugging Face |

La comparacion con whisper-large-v3-turbo es directa porque este modelo es un ajuste fino suyo: misma arquitectura y tamano, pero especializado en hindi y en la tarea de restauracion de disfluencias. Frente a whisper-large-v3, el modelo base turbo es mas ligero y rapido, a costa de menor capacidad en algunos idiomas. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con 900 clips de hindi; la generalizacion a otros dominios, acentos o registros es incierta.
- Solo funciona correctamente con el prompt de transcripcion limpia en el formato documentado; sin prompt se comporta como un ASR convencional y no restaura disfluencias.
- Riesgo de alucinacion en pasajes de audio ruidoso o con solapamiento de hablantes, comun en modelos Whisper.
- Sin datos publicados de sesgos; al estar entrenado con un corpus de competicion, puede reproducir sesgos del dataset de origen.
- Limitacion idiomatica: no se ha adaptado a otros idiomas distintos del hindi.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo no documenta limites de longitud de audio mas alla de los propios de Whisper; no se especifica el contexto maximo.
- Pesos en float16: la carga en float32 para mayor estabilidad requiere el doble de memoria.
- No apto para tareas de razonamiento, codigo o agentes; su alcance es exclusivamente ASR y restauracion de disfluencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/21f1003882/Automatic-Disfluency-Restoration-NPPE2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper en GitHub: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Documentacion de transformers para Whisper: https://huggingface.co/docs/transformers/model_doc/whisper
