# EvolutiveX/dpdfnet2-48khz-hr-f16

## Resumen
dpdfnet2-48khz-hr-f16 es una conversión de pesos del modelo `dpdfnet2_48khz_hr` de Ceva-IP, diseñado para suprimir ruido de fondo en grabaciones de voz a 48 kHz (banda completa). El modelo original lo desarrolla Ceva-IP y se publica bajo licencia Apache-2.0. Esta versión, mantenida por EvolutiveX, solo cambia el formato (de ONNX a safetensors) y la precisión (matrices densas en 16 bits), sin reentrenar ni modificar la arquitectura. Con 2.582.609 parámetros según los metadatos del Hub, es un modelo compacto orientado a despliegue en dispositivos y pipelines de audio en tiempo real. Su relevancia actual radica en que ofrece una implementación de referencia en safetensors preparada para cargarse con código propio (como EvolutiveX Voice-InterConnector) y para integrarse en flujos de mejora de voz a alta frecuencia de muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para realce de voz y supresión de ruido (arquitectura DPDFNet; detalles internos no disponibles) |
| Parametros totales | 2.582.609 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana y salto en metadatos del archivo) |
| Tipos de cuantizacion | 16 bits (F16) en matrices densas, por grupos y recurrentes, y convoluciones de mezcla/entrada; 32 bits (F32) en sesgos, normalizaciones, escalas por canal y otras convoluciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se trata de una obra derivada del archivo `onnx/dpdfnet2_48khz_hr.onnx` de Ceva-IP/DPDFNet (revisión `dd6818d00f50c836fed43a6243ebe49116de5964`, SHA-256 `7f0575a5cec0ba4ffd8f8bd657e06d007e4ccdd955d76faab922b9d3291dc14b`). La conversión separa 63 tensores en 16 bits (2.556.032 valores, redondeados al más cercano) y 105 tensores en 32 bits (26.577 valores, sin cambios), manteniendo nombres y formas de PyTorch. Las celdas recurrentes ordenan sus puertas como `torch.nn.GRU` (olvido, actualización y candidato) y las convoluciones incorporan ya su normalización por lotes, igual que en el ONNX. Algunos tensores que en el ONNX eran constantes o metadatos (`erb_norm.std`, `erb_norm.init`, `spec_norm.init` y `erb_dec.conv0_out.0.bias`) se han materializado. El proceso es reproducible mediante `build_model.py` y `requirements.txt`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre si se aplicaron técnicas de RLHF/DPO. El modelo no se reentrenó ni se modificó en ninguna otra forma respecto al original. La diferencia de audio limpio frente al ONNX original queda más de 70 dB por debajo de la señal en dos grabaciones con ruido. Los datos de audio (frecuencia de muestreo, ventana y salto) se almacenan en los metadatos del archivo `model.safetensors` (SHA-256 `6cf3758b4f6d796696aebafabcb57b3be3bea3dbbe27083d6752991f73483a9e`).

## Capacidades
- Supresión de ruido de fondo en grabaciones de voz a 48 kHz (banda completa).
- Realce de voz (speech enhancement) mediante pipeline audio-to-audio.
- Procesamiento de audio a banda completa, adecuado para señales de alta fidelidad.
- No incluye grafo computacional: solo contiene pesos, por lo que requiere código de ejecución propio (por ejemplo, EvolutiveX Voice-InterConnector) o la conversión al formato del runtime elegido.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso
- Limpieza de grabaciones de voz para podcasting o locución: el modelo elimina ruido de fondo manteniendo la banda completa a 48 kHz, lo que permite conservar frecuencias altas que se pierden en modelos de 16 kHz.
- Preprocesado en pipelines de reconocimiento automático del habla (ASR): aplicar la supresión de ruido antes de la transcripción reduce errores en entornos ruidosos.
- Videollamadas y telefonía VoIP: integrado en el flujo de captura de audio, mejora la inteligencia de la voz del usuario antes de la codificación.
- Edición de audio en producción musical o de vídeo: como paso de restauración para eliminar ruido de sala o ruido ambiental en tomas de voz.
- Sistemas de atención al cliente con grabación de llamadas: mejora la calidad de las grabaciones almacenadas y de los audios enviados a análisis posteriores.
- Dispositivos embebidos o aplicaciones de escritorio: al tener solo 2,58 millones de parámetros y pesos F16, puede ejecutarse con código propio en equipos con recursos limitados.
- Investigación en procesamiento de audio: como referencia reproducible para comparar implementaciones de DPDFNet en distintos runtimes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 2.582.609 parámetros y pesos mayoritariamente F16, el modelo ocupa unos pocos megabytes, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo actual, aunque no se especifican modelos concretos.
- Opciones de despliegue: el repositorio contiene solo pesos en safetensors y no incluye grafo. Para ONNX Runtime, TensorFlow Lite o PyTorch debe acudirse al repositorio original de Ceva-IP/DPDFNet. La carga directa requiere código propio, como EvolutiveX Voice-InterConnector. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible.

## Limitaciones y advertencias
- Este repositorio no contiene el grafo del modelo; no puede ejecutarse directamente con ONNX Runtime, TensorFlow Lite o PyTorch sin acudir al original o disponer de código propio.
- Los pesos F16 introducen un redondeo en las matrices densas; el autor reporta diferencias de audio limpio más de 70 dB por debajo de la señal frente al ONNX original en dos grabaciones con ruido, pero no se documentan evaluaciones exhaustivas.
- No se especifican idiomas soportados ni sesgos conocidos.
- La licencia Apache-2.0 permite uso comercial, pero al ser una obra derivada conviene conservar la atribución a Ceva-IP y el aviso de licencia.
- No hay información sobre latencia, throughput ni comportamiento en tiempo real, aspectos críticos para producción.
- Al ser un modelo especializado en supresión de ruido, no debe emplearse para tareas fuera de audio-to-audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB según el Hub; conviene verificar la integridad del archivo con el SHA-256 indicado.

## Enlaces
- Hugging Face: https://huggingface.co/EvolutiveX/dpdfnet2-48khz-hr-f16
- Modelo original: https://huggingface.co/Ceva-IP/DPDFNet
- Código del modelo original: https://github.com/ceva-ip/DPDFNet
- Artículo: https://arxiv.org/abs/2512.16420
- Proyecto EvolutiveX Voice-InterConnector: https://github.com/EvolutiveX/Voice-InterConnector
- Formato safetensors: https://github.com/huggingface/safetensors
