# Allinsama/canberkkkkkk__ema-lightning

## Resumen

EMA Lightning es un sistema de sintesis de voz (text-to-speech) en turco desarrollado por el autor de Hugging Face Allinsama (con codigo y documentacion atribuidos al repositorio de canberk7). Se compone de un modelo acustico DiT (Diffusion Transformer) de 5,6 millones de parametros y un vocoder de 3 millones, lo que da un total de 8,6 millones de parametros y un tamano aproximado de 34 MB. Convierte texto en turco en audio a 48 kHz mediante generacion de latentes en cuatro pasos con flow matching.

Su relevancia reside en la combinacion de tamano minimo y velocidad: el autor declara un 0,92 % de WER en el conjunto Freya-TR-Eval, el valor mas bajo de todos los sistemas medidos en su comparativa, y un tiempo hasta el primer audio de 3,86 ms con una velocidad 440 veces superior al tiempo real en una RTX 4090 (1.316 veces con batching). Ademas, soporta streaming, inferencia en GPU o CPU sin conexion y atencion concurrente mediante un planificador propio llamado Playhead.

La licencia es Apache 2.0 y el modelo esta orientado exclusivamente al idioma turco (codigo `tr`). No se dispone de informacion sobre datos de entrenamiento ni de resultados estandarizados de benchmarks mas alla de los datos declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para el modelo acustico con flow matching, mas vocoder de 3 M de parametros; frontend de texto por caracter con predictor de duracion y alineador por ventana |
| Parametros totales | 8,6 millones (5,6 M acustico + 3 M vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch: `ema.pt` y `decoder.pt`) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), descargados automaticamente por el paquete `ema-lightning` |
| Frecuencia de muestreo | 48 kHz, mono |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El pipeline descrito en la model card procesa el texto por caracter, lo coloca en una linea temporal de palabras y letras mediante un predictor de duracion, y lo transforma en una condicion por frame con un alineador de ventana. Sobre esa condicion, un DiT genera latentes en cuatro pasos de flow matching y el vocoder los decodifica a audio de 48 kHz. El sistema se distribuya como paquete de Python (`ema-lightning`, compatible con CPython 3.11-3.14 y PyTorch 2.6 o superior) con dos interfaces: `say()` para generar el audio completo y `stream()` para emitir fragmentos de un segundo mientras se sintetiza el resto.

El planificador Playhead permite que multiples llamadas concurrentes compartan el modelo en GPU; la ruta optimizada `.lightning()` mide el mejor batch para la GPU, compila el modelo y registra CUDA graphs. El frontend de normalizacion de texto es `normalizer-tr` 0.8 o superior, de Erdem Tuna. No se ha publicado informacion sobre volumen de datos de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO. El tag `arxiv:2405.14867` apunta a una referencia tecnica, pero el contenido de dicho paper no forma parte de la informacion disponible.

## Capacidades

- Sintesis de voz en turco con audio a 48 kHz y salida mono en float32.
- Generacion en streaming: el primer fragmento (un segundo de audio) esta listo en aproximadamente 4 ms en GPU y el resto se produce a 4 segundos por bloque, mas rapido que la reproduccion.
- Generacion en lote con `say()`: una lista de textos se procesa en batches compartidos y devuelve un objeto `Speech` por texto, con opcion de guardar WAV.
- Inferencia concurrente multi-hilo: cada llamada a `stream()` usa su propio hilo y comparte el modelo; Playhead agrupa el trabajo en la GPU.
- Ajuste de velocidad (`speed`) y control de semilla (ejemplos con seed 0).
- Funcionamiento en GPU o CPU, completamente offline, sin API key ni salida de datos de la maquina.
- Normalizacion de texto en turco (numeros, fechas, cantidades) mediante `normalizer-tr`, tal y como muestran los ejemplos con fechas y cifras.
- No se mencionan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Atencion al cliente automatizada: con `stream()` el audio empieza a reproducirse en unos 4 ms (GPU) mientras el resto del texto se sintetiza, lo que permite respuestas habladas fluidas en llamadas telefonicas o asistentes en tiempo real.
- Lectura de notificaciones y avisos transaccionales: la normalizacion de fechas y cantidades (`15 Ekim 2026`, `1.250.000 TL`) permite leer recibos, recordatorios de pago y confirmaciones de pedidos sin preprocesado manual.
- Locucion de voz para contenidos en turco: `say()` genera el audio completo y lo guarda como WAV, adecuado para videos, audiolibros o avisos pregrabados con coste aproximado de 0,0085 USD por millon de caracteres en una RTX 4090 alquilada.
- Sistemas IVR y telefonia: el modelo cabe en CPU y en GPU de consumo, por lo que puede desplegarse en el propio servidor del centro de llamadas sin enviar texto ni audio a terceros.
- Aplicaciones de accesibilidad: lectura de pantalla para usuarios con discapacidad visual en dispositivos sin conexion, con inferencia local en CPU.
- Generacion por lotes de clips de audio: `say()` acepta una lista de textos y guarda `0.wav`, `1.wav`, etc., util para producir guiones de voz, prompts de entrenamiento o bancos de avisos de forma masiva (1.316x tiempo real con batching segun el autor).
- Integracion en pipelines de desarrollo: el paquete de PyPI y la API de Python permiten incorporar sintesis turca a tests de voz, prototipos de agentes conversacionales o generacion de datos sinteticos para evaluar sistemas ASR.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles en la model card son los siguientes (declarados por el autor, sin detalle del protocolo):

| Metrica | Resultado | Contexto |
|---|---|---|
| WER en Freya-TR-Eval | 0,92 % | El mas bajo de todos los sistemas medidos segun el autor, incluyendo ElevenLabs v4, Gemini 3.8 y Trendyol-TTS (2,38 B de parametros) |
| Tiempo hasta primer audio | 3,86 ms | GPU (RTX 4090) |
| Velocidad de sintesis | 440x tiempo real | RTX 4090 sin batching |
| Velocidad de sintesis | 1.316x tiempo real | RTX 4090 con batching |
| Coste estimado | ~0,0085 USD por millon de caracteres | RTX 4090 alquilada |
| Primer fragmento en streaming | ~4 ms | Un segundo de audio en GPU |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que su tarea es text-to-speech.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,6 M de parametros y unos 34 MB de pesos, la huella es minima y cabe en cualquier GPU con unos pocos cientos de MB libres (el peso del codigo y de los buffers de CUDA graphs no se detalla).
- GPU recomendadas: RTX 4090 para los datos de velocidad publicados; funciona en cualquier GPU NVIDIA con la ruta `.lightning()` (compila el modelo y registra CUDA graphs).
- Cabe en GPU de consumo: si, con toda probabilidad, dado el tamano de 34 MB; no hay una lista oficial de GPUs verificadas.
- Tambien funciona en CPU: el autor indica que sin `.lightning()` o en CPU "todo funciona igual, solo que mas lento"; no se publican cifras de latencia en CPU.
- Opciones de despliegue: paquete `pip install ema-lightning` con PyTorch 2.6+ y `normalizer-tr` 0.8+; no se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (los pesos son `.pt` de PyTorch, no GGUF).
- Latencia y throughput: 3,86 ms hasta el primer audio y 440x tiempo real en RTX 4090; 1.316x con batching; primer chunk de streaming en ~4 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Dato comparativo |
|---|---|---|---|---|
| EMA Lightning | 8,6 M (5,6 M + 3 M) | Turco | Apache 2.0 | 0,92 % WER en Freya-TR-Eval; 440x tiempo real en RTX 4090 |
| Trendyol-TTS | 2,38 B | Turco | no disponible en la informacion | Citado como sistema de referencia; el autor lo situa por detras en WER |
| ElevenLabs v4 | no disponible | Multilingue | Propietaria | Citado como sistema de referencia en la comparativa de WER del autor |
| Gemini 3.8 | no disponible | Multilingue | Propietaria | Citado como sistema de referencia en la comparativa de WER del autor |

La unica comparacion con datos es la de WER en Freya-TR-Eval, y esta declarada por el autor sin desglose ni enlace al conjunto de evaluacion. No hay datos comparativos publicados de contexto, cuantizacion o throughput para los modelos de referencia.

## Limitaciones y advertencias

- El modelo solo soporta turco (`tr`); no hay datos sobre otros idiomas.
- Los resultados de WER y velocidad provienen de la propia model card y no se ha verificado de forma independiente; el conjunto Freya-TR-Eval no esta detallado.
- El repositorio de Hugging Face aparece con 0 descargas, 0 likes y tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar alojados en este espacio o que el modelo es muy reciente o de prueba; la instalacion descarga `ema.pt` y `decoder.pt`, pero no se indica su ubicacion exacta en la informacion disponible.
- El identificador `Allinsama/canberkkkkkk__ema-lightning` no coincide con el de la model card (`canberkkkkkk/ema-lightning`), lo que puede indicar un espejo o una copia de terceros; conviene verificar la procedencia antes de usarlo en produccion.
- Riesgo de alucinacion en el sentido de errores de pronunciacion, prosodia o normalizacion de texto en casos no cubiertos por `normalizer-tr`; no se documentan sesgos concretos.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones sobre los datos de entrenamiento ni sobre la voz sintetizada (no hay clonacion de voz documentada).
- No se especifica el comportamiento en textos muy largos, la longitud maxima de entrada ni el numero de altavoces disponibles.
- Requiere Python 3.11-3.14 y PyTorch 2.6 o superior, lo que puede limitar entornos legacy.

## Enlaces

- Hugging Face: https://huggingface.co/Allinsama/canberkkkkkk__ema-lightning
- Repositorio de codigo (GitHub): https://github.com/canberk7/ema-lightning
- Paquete en PyPI: https://pypi.org/project/ema-lightning/
- Referencia al frontend de texto (normalizer-tr): https://github.com/erdemtuna/normalizer-tr
- Documentacion de la API: https://github.com/canberk7/ema-lightning/blob/main/docs/api.md
- Compatibilidad con normalizer-tr: https://github.com/canberk7/ema-lightning/blob/main/docs/compatibility.md
- Politica de seguridad: https://github.com/canberk7/ema-lightning/blob/main/SECURITY.md
- Referencia tecnica citada en tags (arXiv): https://arxiv.org/abs/2405.14867
