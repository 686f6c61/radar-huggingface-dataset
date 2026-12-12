# arisha07/stem-separator

## Resumen

Stem Separator es una exportación a ONNX del checkpoint preentrenado HTDemucs v4 de Meta Research (variante base, sin fine-tuning), publicada por el usuario arisha07 en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo generativo de audio: es un modelo de separación de fuentes musicales que divide una mezcla estéreo en cuatro pistas (batería, bajo, otros y voz). Su relevancia radica en que está empaquetado específicamente para ejecutarse en el navegador mediante ONNX Runtime Web con aceleración WebNN (NPU/GPU), con retroceso a WebGPU y WASM.

El repositorio contiene únicamente el grafo ONNX (aproximadamente 2,3 MB) y los pesos externos (aproximadamente 168 MB), lo que da un total de unos 0,3 GB. La exportación es de solo pasada directa (fwd-only): las etapas de STFT e iSTFT, que `torch.onnx.export` no puede trazar por el uso de operaciones con tensores complejos, se reimplementan en JavaScript en el cliente.

El modelo forma parte de la demo Stem Separator del WebNN Developer Preview de Microsoft y está pensado para inferencia 100 % local en el navegador, sin enviar audio a ningún servidor. La licencia es MIT, heredada de facebookresearch/demucs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HTDemucs v4 (híbrido transformer + dominio de frecuencia/tiempo), exportado a ONNX |
| Parámetros totales | no disponible (checkpoint base `955717e8-8726e21a.th`; pesos externos ~168 MB en fp16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; segmentos de 343.980 muestras (~7,8 s a 44,1 kHz) con 50 % de solapamiento |
| Tipos de cuantización | exportación en fp16 (MAE 9e-4 frente a referencia fp32); no se documentan otras |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`htdemucs_fwd.onnx` + `htdemucs_fwd.onnx.data`) |

## Arquitectura y entrenamiento

HTDemucs v4 es una arquitectura híbrida que combina una rama en el dominio de la frecuencia (espectrograma CAC normalizado) con una rama en el dominio del tiempo (forma de onda estéreo). La entrada `x` tiene forma `[1, 4, 2048, 336]` y la entrada `xt` tiene forma `[1, 2, 343980]`; las salidas son `x_out` de forma `[1, 16, 2048, 336]` (4 pistas × 4 canales CAC) y `xt_out` de forma `[1, 8, 343980]` (4 pistas × estéreo). Los segmentos se procesan con `SEGMENT_LENGTH=343980` y `OVERLAP=171990`, y se reensamblan con suma solapada ponderada triangularmente.

No se realizó ningún entrenamiento ni fine-tuning: es una conversión de formato del checkpoint base de Meta Research (firma `955717e8`, archivo `955717e8-8726e21a.th`), entrenado originalmente sobre MusDB18 según la configuración `config_musdb18_htdemucs.yaml`. La conversión se hizo con `convert_htdemucs_fwd_only.py`, derivado de las utilidades de conversión del fork RyanMetcalfeInt8/Music-Source-Separation-Training, con el objetivo de producir un ONNX limpio y con opset fijado para consumo web. La validación frente a una pipeline de referencia en Python fp32 reporta diferencias máximas de 9,5e-7 en STFT, 7,6e-6 en pre_forward, 1,8e-7 en post_forward y un MAE de 9e-4 en el paso ONNX en fp16.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: batería, bajo, otros y voz.
- Procesamiento de audio estéreo a 44,1 kHz por segmentos de aproximadamente 7,8 s con solapamiento del 50 %.
- Inferencia 100 % en el cliente mediante ONNX Runtime Web, con aceleración WebNN (NPU/GPU) y retroceso a WebGPU y WASM.
- Preprocesado y postprocesado (STFT/iSTFT) implementados en JavaScript, fuera del grafo ONNX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión o audio generativo; es un modelo puramente de audio-a-audio.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Edición musical en el navegador: un usuario carga una canción y obtiene las cuatro pistas por separado sin subir el audio a un servidor, lo que es adecuado por la ejecución local vía WebNN y el tamaño contenido del modelo.
- Karaoke y eliminación de voz: se usa la pista de voz como referencia para atenuarla o eliminarla de la mezcla, aprovechando la separación de cuatro pistas del checkpoint base.
- Remezclas y producción musical: productores que necesitan aislar la batería o el bajo para samplear o construir nuevas versiones, con segmentos de 7,8 s reensamblados por suma solapada.
- Herramientas educativas de análisis musical: visualización y estudio de componentes de una mezcla en aplicaciones web, sin infraestructura de servidor.
- Aplicaciones de accesibilidad auditiva: aislamiento de voz para mejorar la inteligibilidad en grabaciones musicales o contenido mixto.
- Prototipado de demos web de IA en el dispositivo: integración en el WebNN Developer Preview para mostrar aceleración NPU/GPU en el navegador con un modelo de audio realista.
- Procesamiento por lotes en el cliente: separación de varias pistas en una aplicación web progresiva, con la ventaja de que no hay coste de ancho de banda ni de cómputo en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (SDR, SIR, SAR sobre MusDB18 u otros) en la información disponible. La model card solo incluye métricas de validación numérica de la conversión frente a la referencia fp32:

| Etapa | Diferencia máxima |
|---|---|
| STFT | 9,5e-7 |
| pre_forward | 7,6e-6 |
| ONNX fwd (fp16) | MAE 9e-4 |
| post_forward | 1,8e-7 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos externos ocupan aproximadamente 168 MB en fp16, por lo que la huella de memoria es moderada y compatible con GPUs de consumo.
- GPU recomendadas: no disponible; al ejecutarse en navegador, depende del backend WebNN/WebGPU del dispositivo (NPU o GPU integrada/discreta compatible).
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime Web con WebNN, WebGPU o WASM; también es posible usar ONNX Runtime nativo con el grafo exportado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pistas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stem Separator (este) | HTDemucs v4 base, fwd-only | 4 (drums, bass, other, vocals) | ONNX | MIT | Hugging Face |
| HTDemucs v4 original (Meta) | HTDemucs v4 base | 4 | PyTorch `.th` | MIT | facebookresearch/demucs |
| Demucs v3 | Demucs | 4 | PyTorch | MIT | facebookresearch/demucs |

No se dispone de datos de rendimiento comparativo (SDR u otras métricas) en la información proporcionada para establecer diferencias cuantitativas con las alternativas.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda las limitaciones del checkpoint base de HTDemucs v4, sin fine-tuning.
- Solo pasada directa: las etapas de STFT/iSTFT no están en el grafo y deben implementarse en el cliente; un uso incorrecto del pre/postprocesado degrada la calidad.
- Procesamiento por segmentos de 7,8 s con solapamiento: la calidad en los bordes depende del reensamblado por suma solapada triangular.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre MusDB18 puede tener un rendimiento desigual según género musical y calidad de grabación.
- Riesgo de artefactos y separación imperfecta (sangrado entre pistas), inherente a los modelos de separación de fuentes.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y la atribución a facebookresearch/demucs.
- La fecha de creación indicada (2026-09-23) y las cero descargas sugieren un repositorio muy reciente y sin validación comunitaria; úsese con cautela en producción.

## Enlaces

- Hugging Face: https://huggingface.co/arisha07/stem-separator
- Repositorio original de Demucs: https://github.com/facebookresearch/demucs
- Checkpoint base: https://dl.fbaipublicfiles.com/demucs/hybrid_transformer/955717e8-8726e21a.th
- WebNN Developer Preview: https://github.com/microsoft/webnn-developer-preview
- Demo Stem Separator: https://github.com/microsoft/webnn-developer-preview/tree/main/demos/stem-separator
- Fork de conversión: https://github.com/RyanMetcalfeInt8/Music-Source-Separation-Training
