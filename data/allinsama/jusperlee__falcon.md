# Allinsama/JusperLee__Falcon

## Resumen

Falcon es un modelo causal de extraccion de hablante objetivo (target speaker extraction) que combina audio y video, publicado por los autores del articulo *Efficient Streaming Audio-Visual Target Speaker Extraction for Real-World Acoustic Scenes* (NeurIPS 2026, Wendi Sang, Kai Li, Yifan Li, Jianqiang Huang y Xiaolin Hu). La model card del Hub lo aloja bajo la cuenta Allinsama con ID `Allinsama/JusperLee__Falcon`, mientras que la referencia original apunta al repositorio `JusperLee/Falcon`; el peso pesado es `falcon.pt`, un `state_dict` con 11,72 M de parametros totales de los cuales 11,2 M pertenecen a un encoder de lectura de labios FRCNN congelado, dejando solo 0,5 M de parametros entrenables.

El modelo resuelve un problema concreto de audio en escenarios reales: aislar la voz de un hablante determinado a partir de una mezcla mono de 16 kHz y de recortes de boca sincronizados a 25 fps en escala de grises de 96x96 pixeles. Frente a separadores clasicos que dependen de una clave de hablante (embedding de voz) o de un clustering no causal, Falcon explota la señal visual de los labios como pista de enrutamiento y esta disenado para funcionar en streaming de forma causal, lo que lo hace apto para videollamadas y captura en vivo.

Su relevancia practica radica en la relacion entre tamano y coste: al mantener solo 0,5 M de parametros entrenables sobre un encoder visual congelado, la inferencia es muy ligera y puede ejecutarse en tiempo real en CPU o GPU de consumo, algo inusual en modelos audio-visuales de separacion que suelen requerir decenas de millones de parametros entrenables y procesamiento por ventanas no causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal audio-visual causal; separador multi-escala de una sola pasada (`FalconSpeakerContrastive`) con encoder de lectura de labios FRCNN congelado |
| Parametros totales | 11,72 M (incluye el encoder FRCNN congelado de 11,2 M) |
| Parametros activos | 0,5 M entrenables (no es MoE) |
| Longitud de contexto | No disponible; el modelo es causal y procesa ventanas de audio (el ejemplo de uso emplea 2 s a 16 kHz, es decir, 32000 muestras) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en `falcon.pt` en precision original de PyTorch) |
| Idiomas soportados | No disponible (el modelo opera sobre señal de voz, no sobre texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` en `falcon.pt` (claves `audio_model.*` y `video_model.*`), cargable con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

Falcon es un separador causal audio-visual de una sola pasada y multi-escala. La rama de audio se entrena con una funcion de perdida contrastiva de hablante en el espacio del encoder (encoder-space speaker contrastive loss), tecnica que empuja las representaciones del hablante objetivo hacia su clave y las aleja de las de los interferentes sin necesidad de un modulo separado de extraccion de embedding de hablante. La rama visual es un encoder de lectura de labios FRCNN congelado de 11,2 M de parametros que recibe recortes de boca en escala de grises de 96x96 pixeles a 25 fps, centrados a 88x88 y normalizados dentro del runtime.

El entrenamiento se realizo sobre los conjuntos de datos `JusperLee/RealSSA-Real` y `JusperLee/RealSSA-Sim`, orientados a escenas acusticas reales y simuladas respectivamente. La model card indica que el `falcon.pt` distribuido almacena el `state_dict`, el nombre de la arquitectura y la epoca de entrenamiento. No se proporcionan en la informacion disponible el numero de tokens o de horas de audio de entrenamiento, la composicion exacta de las mezclas, ni si se aplico RLHF o DPO (procesos no aplicables a un modelo de senal de este tipo). Tampoco se detallan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal mas alla de la naturaleza causal del separador.

## Capacidades

- Extraccion de hablante objetivo (target speaker extraction) a partir de una mezcla mono de audio y de la region de la boca del hablante.
- Separacion de voz en flujo continuo (streaming) gracias a su diseno causal.
- Procesamiento audio-visual sincronizado: audio a 16 kHz mono y video a 25 fps con recortes de boca de 96x96 en escala de grises.
- Salida audio-a-audio de la voz aislada del hablante objetivo (pipeline `audio-to-audio`).
- Inferencia sobre clips completos (`infer_file.py`) y en modo en vivo (separacion en navegador y en Zoom / Tencent Meeting segun el README del repositorio de codigo).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingue textual; su dominio es exclusivamente la senal de audio y video.

## Casos de uso

- Videollamadas en vivo (Zoom, Tencent Meeting): el modelo aislaria en tiempo real la voz del participante cuyo recorte de boca se proporcione, aprovechando su caracter causal para mantener latencia baja y extraer solo al hablante activo de la mezcla.
- Captura de voz para ASR en entornos ruidosos: integrando Falcon como preprocesador, se obtendria una pista de voz limpia a 16 kHz lista para alimentar un sistema de reconocimiento de voz, con la ventaja de que el encoder visual congelado no necesita reentrenamiento.
- Sistemas de atencion selectiva en dispositivos personales (gafas, auriculares con camara): el modelo es lo bastante ligero (0,5 M parametros entrenables) para ejecutarse en hardware embebido y seguir la boca del hablante que el usuario mira o senala.
- Grabacion de reuniones con multiples hablantes: aislando la voz de cada asistente mediante sus recortes de boca, se obtendrian pistas individuales para transcripcion por hablante sin necesidad de diarizacion a posteriori.
- Produccion de audio post-produccion para video: los clips completos se procesan con `infer_file.py` sobre `mix.wav` y `mouth.npy`, generando una pista objetivo aislada que se mezcla o se usa como referencia.
- Investigacion en separacion audio-visual: el modelo sirve como linea base causal y como punto de partida para comparar perdidas contrastivas en espacio de encoder frente a enfoques con modulo de hablante separado.
- Demos y evaluacion en navegador: el repositorio incluye una carpeta `studio` con utilidades para probar la separacion en directo desde el navegador, util como escaparate de la separacion causal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; con 11,72 M de parametros totales en precision original, el peso en memoria de los tensores es de decenas de megabytes (orden de 45-50 MB en float32), por lo que la inference cabe sobradamente en cualquier GPU de consumo.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con al menos 2 GB de VRAM (RTX 2060, RTX 3050, RTX 4090) es suficiente, y tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, dado el reducido numero de parametros; no se da una lista oficial de tarjetas soportadas.
- Opciones de despliegue: el runtime propio `FalconRuntime.from_pretrained("JusperLee/Falcon")` de la libreria `falcon_runtime` del repositorio `JusperLee/Falcon`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio-video).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el ejemplo usa 2 s de audio (32000 muestras a 16 kHz) con 50 recortes de boca a 25 fps, lo que da idea de la ventana tipica de procesamiento, pero no se publican cifras de latencia ni de RTF.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de extraccion de hablante objetivo audio-visual con esta configuracion. Como orientacion cualitativa:

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Falcon (este modelo) | 11,72 M totales, 0,5 M entrenables | Causal; ventana de streaming, sin longitud de contexto textual | Apache-2.0 | Hub (`Allinsama/JusperLee__Falcon`) y repo `JusperLee/Falcon` |
| Alternativas de extraccion audio-visual | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere una entrada visual alineada: recortes de boca de 96x96 en escala de grises a 25 fps sincronizados con el audio; si la boca no es visible o hay desalineacion temporal, el rendimiento puede degradarse.
- El modelo esta restringido a audio mono de 16 kHz y video a 25 fps; no admite otras frecuencias de muestreo ni resoluciones sin preprocesado adicional.
- Al ser causal y trabajar por ventanas, la longitud de contexto no se especifica y no hay cifras publicadas de degradacion a medida que crece la ventana.
- No se publican evaluaciones de sesgo ni de robustez en acentos, idiomas o condiciones acusticas concretas; la model card no detalla el idioma de entrenamiento.
- El repo del Hub aparece con 0 descargas y 0 likes y un tamano de 0.0 GB en el momento de la consulta, lo que sugiere que los archivos de pesos pueden no estar aun subidos o ser de muy pequeno tamano; conviene verificar la disponibilidad de `falcon.pt` antes de integrarlo.
- El peso distribuido es solo un `state_dict`; es necesario cargarlo con el codigo del repositorio `JusperLee/Falcon` y la configuracion `configs/Falcon.yml`, de modo que la portabilidad a otros runtimes no es directa.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan obligaciones adicionales especificas del proyecto; se recomienda revisar el repositorio de codigo para condiciones de uso del encoder FRCNN congelado.
- El articulo asociado esta fechado en NeurIPS 2026 y el identificador arXiv 2610.32749; debe verificarse la vigencia de esos enlaces antes de citarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Allinsama/JusperLee__Falcon
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/JusperLee/Falcon
- Articulo (arXiv): https://arxiv.org/abs/2610.32749
- Dataset RealSSA-Real: https://huggingface.co/datasets/JusperLee/RealSSA-Real
- Dataset RealSSA-Sim: https://huggingface.co/datasets/JusperLee/RealSSA-Sim
