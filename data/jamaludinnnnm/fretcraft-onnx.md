# Jamaludinnnnm/fretcraft-onnx

## Resumen

FretCraft-Net Tiny es un modelo neuronal ligero para el reconocimiento automático de acordes de guitarra (guitar chord recognition), una tarea de recuperación de información musical (MIR). Lo desarrolla el usuario Jamaludinnnnm y se distribuye en formato ONNX listo para inferencia, con variantes cuantizadas int8, fp16 y fp32. El modelo resuelve el problema de detectar acordes a partir de audio de guitarra en entornos de bajos recursos, como el navegador mediante Web Audio, gracias a su tamano reducido (1.169.643 parámetros) y a su contrato de front-end DSP causal.

La arquitectura combina convoluciones 2D depthwise-separable con un Conformer Macaron de 4 capas con atención multi-cabeza implementada con MatMul explícito. El modelo se entrena desde cero (cleanroom) sin destilación de profesores con licencias restrictivas, lo que permite una licencia MIT limpia para uso comercial. Es relevante ahora porque ofrece una alternativa permisiva y desplegable en el cliente para una tarea tradicionalmente dominada por modelos con licencias no comerciales.

La información pública disponible es escasa: el repositorio tiene 0 descargas y 0 likes, no se especifican idiomas ni pipeline, y no se han publicado resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FretCraftNetTiny: Conv 2D depthwise-separable + Conformer Macaron de 4 capas con MHSA MatMul explícito |
| Parametros totales | 1.169.643 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana definida por el front-end DSP: sr=22050, hop=1024, 144 bins) |
| Tipos de cuantizacion | int8, fp16, fp32 |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (fretnet-int8.onnx, fretnet-fp16.onnx, fretnet-fp32.onnx) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida: una etapa convolucional 2D depthwise-separable que extrae características del espectrograma, seguida de un Conformer Macaron de 4 capas con atención multi-cabeza implementada de forma explícita mediante operaciones MatMul. El front-end DSP es un contrato híbrido asimétrico VQT (`hybrid_asym_vqt`) con frecuencia de muestreo de 22050 Hz, hop de 1024 muestras (46,44 ms), 144 bins, gamma=2.0, rho=0.25, W=32, L_a=2 y un retardo de grupo causal de 63,823 ms. Esta configuración está pensada para inferencia causal en streaming.

El entrenamiento es "cleanroom": se realizó estrictamente desde cero, sin destilación de conocimiento de BTC-ISMIR19 ni de ningún profesor preentrenado con licencia CC BY-NC-SA o restringida. Los corpus de entrenamiento son permisivos e incluyen GuitarSet, Guitar-TECHS, EGSet12, EGFxSet, Slakh2100, SPDMX/PDMX, MUSAN, un subconjunto CC0 de FSD50K, PaRIRset, AIR v1.4, SoundFonts Karoryfer y FreePats, y MuseScore_General.sf3. Se documenta una divulgación transparente de respuestas al impulso (RIR): durante la curación del shard Stage 02B (seed=42) se incluyeron 18 RIR RWCP_*, 10 RVB2014_* y 12 air_* en la submuestra de 40 RIR reales, con la posibilidad de re-sintetizar el Stage 02B excluyendo RWCP_* si se requiere indemnidad comercial estricta. No se detalla el número total de tokens ni la composición exacta del dataset más allá de la lista de corpus.

## Capacidades

- Reconocimiento automático de acordes de guitarra a partir de audio.
- Inferencia causal en streaming gracias al front-end DSP con retardo de grupo definido.
- Despliegue en navegador mediante Web Audio (tag `web-audio`).
- Ejecución en entornos de bajos recursos por su tamano reducido (1,17 M de parámetros).
- Tres niveles de precisión (int8, fp16, fp32) para adaptar latencia y memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio general ni multilingüismo.

## Casos de uso

- Afinador y asistente de acordes en el navegador: el modelo puede procesar audio de guitarra en streaming mediante Web Audio y mostrar el acorde detectado en tiempo real, gracias al front-end causal y al formato ONNX.
- Aplicación móvil de práctica de guitarra: con la variante int8 (1,383 MB) se puede empaquetar en apps de movil para detectar acordes sin conexión y sin servidor.
- Transcripción de acordes para tablaturas: integrado en una pipeline de MIR que segmenta el audio y etiqueta acordes para generar tablaturas automáticas.
- Herramienta educativa de armonía: análisis de progresiones de acordes en grabaciones de estudiantes para feedback automático sobre la ejecución.
- Etiquetado de datasets musicales: preanotación de acordes en corpus de guitarra para acelerar la curación manual de datos.
- Sistemas embebidos y edge computing: despliegue en dispositivos con poca memoria (Raspberry Pi, microcontroladores con runtime ONNX) para análisis musical local.
- Prototipado rápido en investigación MIR: modelo ligero y de licencia MIT para experimentar con arquitecturas Conformer en tareas de acordes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes; el modelo int8 ocupa 1,383 MB en disco y el fp32 4,557 MB, por lo que la memoria de inferencia es muy reducida.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer y en CPU: si, en cualquier GPU consumer y en CPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), Web Audio con ONNX Runtime Web, y runtimes ONNX embebidos.
- Latencia y throughput estimados: no disponibles; el retardo de grupo causal del front-end es de 63,823 ms y el hop es de 46,44 ms, lo que sugiere una latencia de ventana en el orden de decenas de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FretCraft-Net Tiny | 1.169.643 | hop 46,44 ms, 144 bins | MIT | ONNX | Hugging Face (0 descargas) |
| BTC-ISMIR19 | no disponible | no disponible | CC BY-NC-SA (referencia citada) | no disponible | no disponible |
| Alternativas MIR de acordes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de reconocimiento de acordes en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy escasa: 0 descargas, 0 likes, sin pipeline declarado ni idiomas especificados.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- El modelo está especializado en acordes de guitarra; no es un modelo de texto, visión ni audio general.
- La licencia MIT es permisiva, pero la divulgación de RIR incluye 18 RIR RWCP_* con términos históricos de investigación no comercial; si se requiere indemnidad comercial estricta, debe re-sintetizarse el Stage 02B excluyendo RWCP_*.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Limitaciones de contexto o idioma: no aplicables al ser un modelo de audio, pero no se detallan limitaciones de generalización a otros instrumentos o géneros.
- Caveat de producción: al ser un modelo de 1,17 M de parámetros, su capacidad de generalización puede ser limitada frente a modelos más grandes; se recomienda validación en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Jamaludinnnnm/fretcraft-onnx
- Documentación de licencias y procedencia: `docs/licenses/AUDIT.md` (referenciado en la model card, no enlazado directamente)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
