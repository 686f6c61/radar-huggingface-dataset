# MaxMillion404/MaxGPT-1

## Resumen

MaxGPT-1 es un modelo de lenguaje de tipo decoder-only transformer de 23,4 millones de parametros, desarrollado desde cero por Maxwell Brohm (MaxMillion404) en PyTorch, sin pesos preentrenados y sin utilizar la libreria `transformers`. Forma parte de una familia de modelos educativos (MaxGPT-1, MaxGPT-2, MaxGPT-3, MaxGPT-3.5 y MaxGPT-Mini) disenada para mostrar como emerge la coherencia linguistica a medida que crece el tamano del modelo.

El modelo consta de 6 bloques transformer con dimension oculta de 384, 6 cabezas de atencion y una ventana de contexto de solo 256 tokens. Utiliza un tokenizador BPE propio de 16.000 tokens entrenado sobre una muestra de los datos. Se entreno en aproximadamente 30 minutos sobre una unica GPU RTX 5070 de 12 GB, durante 15.000 pasos, con una mezcla de TinyStories y OpenAssistant.

Su relevancia es fundamentalmente didactica y de investigacion: es el escalon mas pequeno de la serie y su proposito declarado es servir como linea base para observar la progresion de coherencia en modelos construidos integramente a mano. No esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 6 bloques, hidden size 384, 6 cabezas |
| Parametros totales | 23.427.072 (23M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

MaxGPT-1 es un transformer decoder-only clasico con 6 bloques, dimension oculta de 384 y 6 cabezas de atencion, lo que da un total de 23.427.072 parametros. No emplea tecnicas modernas como grouped-query attention, RoPE o SwiGLU (esas se reservan para MaxGPT-Mini, de la serie Neo). El tokenizador es un BPE propio de 16.000 tokens entrenado sobre una muestra del corpus.

El entrenamiento se realizo durante unos 30 minutos en una RTX 5070 (12 GB) con 15.000 pasos, sobre una mezcla de TinyStories y OpenAssistant, la misma que usa MaxGPT-2 para que la unica variable entre ambos sea el tamano. El formato de prompt de entrenamiento es `USER: pregunta\nASSISTANT: respuesta`; el tokenizador aprendio `ASSISTANT: ` (con espacio) como una sola pieza, por lo que el prompt debe terminar exactamente con ese espacio para evitar respuestas incoherentes. No se documenta el uso de RLHF ni DPO en este modelo (si en MaxGPT-Mini).

## Capacidades

- Generacion de texto en ingles con formato de conversacion USER/ASSISTANT.
- Capacidad muy limitada: el propio autor la describe como "word salad with English shape", es decir, texto con apariencia de ingles pero baja coherencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- Sin vision, audio ni modo de razonamiento extendido.
- Inferencia en CUDA, Apple MPS o CPU mediante el script `run.py` incluido en el repositorio.

## Casos de uso

- Experimentacion educativa sobre escalado: sirve para comparar cualitativamente la coherencia de MaxGPT-1 (23M) frente a MaxGPT-2 (110M) y MaxGPT-3 (235M) usando el mismo corpus y formato de prompt.
- Estudio de tokenizadores BPE: permite analizar como un tokenizador de 16.000 tokens entrenado sobre TinyStories/OpenAssistant fragmenta prompts y respuestas.
- Docencia de transformers desde cero: el codigo (`config.py`, `model.py`, `tokenizer.py`, `sample.py`) es un ejemplo minimo y legible de un GPT completo en PyTorch sin dependencias de alto nivel.
- Pruebas de inferencia en hardware modesto: con 23M de parametros y pesos de ~0,1 GB cabe en CPU, Apple MPS o cualquier GPU consumer, lo que permite validar pipelines de generacion a bajo coste.
- Validacion de formatos de prompt: util para demostrar experimentalmente el impacto de un espacio al final del prompt (`ASSISTANT:` frente a `ASSISTANT: `) en la coherencia de la salida.
- Linea base de referencia en investigacion de escalado: permite medir perplejidad y calidad de muestras frente a modelos mas grandes entrenados con la misma mezcla de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en precision completa (pesos de ~0,1 GB en safetensors); menos aun si se cuantiza.
- GPU recomendadas: cualquier GPU consumer moderna; el entrenamiento se realizo en una RTX 5070 de 12 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (incluso integradas) y tambien en CPU y Apple MPS.
- Opciones de despliegue: el repositorio incluye scripts propios (`run.py`, `sample.py`) basados en PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor indica 120 tokens muestreados con temperatura 0,8 y top-k 50, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaxGPT-1 | 23M | 256 | Transformer decoder-only, 6x384 | Apache 2.0 | Hugging Face |
| MaxGPT-2 | 110M | 512 | Transformer decoder-only, 12x768 | No disponible | Hugging Face (serie MaxGPT) |
| MaxGPT-3 | 235M | 1024 | Transformer decoder-only, 16x1024 | No disponible | Hugging Face (serie MaxGPT) |
| MaxGPT-Mini (Neo) | 113M | 1024 | GQA, RoPE, SwiGLU, SFT + DPO | No disponible | Hugging Face (serie MaxGPT) |

Dentro de la serie, MaxGPT-1 es el modelo mas pequeno y el menos capaz; MaxGPT-2 y MaxGPT-Mini comparten aproximadamente el mismo tamano (110M frente a 113M) pero este ultimo incorpora arquitectura moderna y ajuste con SFT y DPO. No se dispone de datos de benchmarks que permitan comparar con modelos externos de tamano similar.

## Limitaciones y advertencias

- Calidad de salida muy baja: el autor la describe explicitamente como "word salad with English shape"; no es apto para produccion.
- Contexto muy corto (256 tokens), insuficiente para conversaciones multi-turno o documentos.
- Solo ingles; no hay soporte multilingue.
- Sensibilidad al formato de prompt: si el prompt no termina en `ASSISTANT: ` (con espacio), las respuestas empiezan a mitad de frase.
- Sesgos desconocidos: no se documenta analisis de sesgos; los datos incluyen OpenAssistant, por lo que puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: alto, derivado de su baja capacidad y de su entrenamiento parcial con TinyStories (texto sintetico infantil).
- Licencia Apache 2.0: permite uso comercial, pero el modelo no tiene calidad suficiente para ello.
- No se documentan variantes cuantizadas ni integracion con motores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/MaxMillion404/MaxGPT-1
- Repositorio GitHub (codigo y write-up): https://github.com/MaxwellBrohm/MaxGPT
- Web del autor: https://maxwellbrohm.com
