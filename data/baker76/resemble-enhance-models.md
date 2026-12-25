# baker76/resemble-enhance-models

## Resumen

`baker76/resemble-enhance-models` es un repositorio de pesos ONNX que empaqueta el checkpoint `enhancer_stage2` de Resemble Enhance, un sistema de mejora y restauración de voz desarrollado por Resemble AI. No se trata de un modelo entrenado por `baker76`: el autor ha convertido los pesos originales de PyTorch a ONNX mediante la herramienta `tools/export_onnx.py` del proyecto `benbaker76/resemble-enhance`, un CLI y librería en C++ que elimina la dependencia de Python en inferencia.

El pipeline completo consta de cinco redes: un denoiser UNet que opera sobre magnitud y fase STFT, un encoder y un decoder IRMAE que mapean entre espectrograma mel y espacio latente, un modelo de flow matching condicional que predice el campo de velocidades y un vocoder UnivNet que reconstruye audio a 44,1 kHz. El objetivo es doble: eliminar ruido de grabaciones de voz y reparar audio degradado (banda limitada, distorsión, sonido apagado).

Su relevancia es de despliegue: permite ejecutar la mejora de voz en ONNX Runtime sobre CPU, CUDA o WebGPU sin stack Python, con pesos en float16 y cómputo en float32. El repo ocupa 2,1 GB y los ficheros individuales van de 22 MB (denoiser) a 351 MB (vocoder).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: UNet sobre STFT (denoiser) + IRMAE (encoder/decoder) + flow matching condicional + vocoder UnivNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Pesos almacenados en float16; cómputo en float32 |
| Idiomas soportados | no disponible (independiente del idioma; procesa señal de voz) |
| Licencia | MIT |
| Formato de pesos | ONNX (float16 en disco, float32 en carga) + `model.json` con ajustes de audio (formato 2) |

Desglose de ficheros del repositorio:

| Fichero | Tamano | Funcion |
|---|---|---|
| `resemble-enhance/denoiser.onnx` | 22 MB | UNet del denoiser (magnitud y fase STFT) |
| `resemble-enhance/encoder.onnx` | 102 MB | Encoder IRMAE: espectrograma mel a latente |
| `resemble-enhance/cfm.onnx` | 138 MB | Campo de velocidades del modelo de flow matching condicional |
| `resemble-enhance/decoder.onnx` | 102 MB | Decoder IRMAE: latente a características de vocoder |
| `resemble-enhance/univnet.onnx` | 351 MB | Vocoder UnivNet |
| `resemble-enhance/model.json` | no disponible | Ajustes de audio y constantes (formato 2) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline en dos etapas heredado de Resemble Enhance. La etapa de denoising usa una UNet que trabaja directamente sobre la representación STFT, prediciendo magnitud y fase; es la única red necesaria si solo se quiere eliminar ruido. La etapa de enhancement encadena un autoencoder IRMAE (encoder y decoder) con un modelo de flow matching condicional que modela la distribución de audio limpio a partir de la condición de la señal degradada, y termina en un vocoder UnivNet que sintetiza la forma de onda a 44,1 kHz. El vocoder se apoya en LVCNet y BigVGAN, con activaciones alias-free procedentes de `alias-free-torch`.

Los pesos corresponden al checkpoint `enhancer_stage2` publicado por Resemble AI en `ResembleAI/resemble-enhance`; `baker76` no ha entrenado ni ajustado el modelo. No se dispone de información sobre número de tokens, composición del dataset de entrenamiento, uso de RLHF/DPO ni detalles del proceso de flow matching en la información proporcionada. La conversión a ONNX mantiene la precisión float16 original en disco y ONNX Runtime promueve los pesos a float32 al cargar cada red, de modo que el resultado es equivalente a una exportación en float32. Según la documentación del CLI, frente al PyTorch upstream sobre la misma entrada y ruido, la salida se mantiene dentro de 100 dB SNR en denoising y 65 dB SNR en enhancement (diferencias de redondeo en coma flotante).

## Capacidades

- Eliminación de ruido en voz mediante `denoiser.onnx` y `model.json`, sin necesidad de cargar el resto del pipeline.
- Restauración de audio degradado: recuperación de grabaciones con banda limitada, distorsión y timbre apagado.
- Salida de audio a 44,1 kHz mediante el vocoder UnivNet.
- Procesado audio-a-audio (pipeline `audio-to-audio`) con entrada y salida de forma de onda.
- Ejecución multiplataforma en ONNX Runtime sobre CPU, CUDA o WebGPU sin Python.
- Integración como librería C++ mediante el proyecto `benbaker76/resemble-enhance`.
- No dispone de capacidades de texto, tool calling, agentes ni visión; es un modelo puramente de audio.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: aplicar `denoiser.onnx` sobre audio con ruido de fondo ambiental o zumbido eléctrico antes de la publicación, manteniendo la voz natural a 44,1 kHz.
- Restauración de archivo histórico: recuperar cintas o grabaciones digitalizadas con respuesta en frecuencia limitada o distorsión, usando el pipeline completo (denoiser + IRMAE + flow matching + UnivNet).
- Preprocesado para reconocimiento de voz: pasar audio ruidoso por el denoiser antes de enviarlo a un ASR, reduciendo errores de transcripción en entornos con ruido.
- Mejora de audio en llamadas y VoIP: integrar el CLI C++ o la librería como paso de postprocesado en un servidor de comunicaciones, ejecutando en CPU con ONNX Runtime.
- Postproducción de vídeo y doblaje: limpiar tomas de voz grabadas en localizaciones no tratadas acústicamente antes de mezclarlas con música y efectos.
- Aplicaciones de escritorio o web sin Python: distribuir el CLI en C++ y los pesos ONNX para procesar audio localmente en el equipo del usuario, con soporte de WebGPU en el navegador.
- Generación de datasets de voz limpia: usar el pipeline para normalizar la calidad de grabaciones dispersas antes de entrenar modelos de TTS o de identificación de locutor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo aportado por el autor es la fidelidad numérica respecto al PyTorch upstream: la salida se mantiene dentro de 100 dB SNR en denoising y 65 dB SNR en enhancement sobre la misma entrada y ruido, atribuido a diferencias de redondeo en coma flotante.

## Requisitos de hardware

- Tamaño total del pipeline completo: 715 MB en disco sumando las cinco redes (`denoiser.onnx` 22 MB, `encoder.onnx` 102 MB, `cfm.onnx` 138 MB, `decoder.onnx` 102 MB, `univnet.onnx` 351 MB); el repositorio completo ocupa 2,1 GB.
- VRAM estimada: no disponible de forma explícita; los pesos se cargan en float32 en runtime, por lo que la memoria de trabajo depende del tamaño de los tensores intermedios STFT/mel.
- Modo solo denoising: únicamente requiere `denoiser.onnx` (22 MB) y `model.json`, por lo que es apto para equipos con recursos muy limitados.
- GPU recomendadas: no disponible; el runtime soporta CPU, CUDA y WebGPU.
- Cabe en GPU de consumo: previsiblemente sí para el denoiser aislado; no hay datos confirmados para el pipeline completo.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU) mediante el CLI C++ `resemble-enhance`; descarga de pesos con `hf download baker76/resemble-enhance-models --local-dir models`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Formato | Licencia | Ejecucion sin Python |
|---|---|---|---|---|---|
| `baker76/resemble-enhance-models` | Speech enhancement y denoising | 2,1 GB (ONNX, ~715 MB de redes) | ONNX float16 | MIT | Si (CLI C++ y ONNX Runtime) |
| `ResembleAI/resemble-enhance` (upstream) | Speech enhancement y denoising | no disponible | PyTorch | MIT | No (requiere stack Python) |
| no disponible | - | - | - | - | - |

La única alternativa comparable documentada en la información disponible es el checkpoint original de Resemble AI, del que este repositorio es una conversión directa a ONNX con fidelidad numérica verificada (100 dB SNR en denoising y 65 dB SNR en enhancement).

## Limitaciones y advertencias

- El modelo no ha sido entrenado ni ajustado por `baker76`; cualquier limitación del checkpoint `enhancer_stage2` de Resemble AI se hereda sin cambios.
- Riesgo de artefactos o alucinación de contenido en el audio reconstruido por el flow matching y el vocoder, especialmente en señales con ruido extremo o degradaciones fuera de la distribución de entrenamiento.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en lenguas concretas.
- La conversión ONNX introduce diferencias numéricas mínimas respecto al PyTorch upstream (dentro de 100 dB SNR en denoising y 65 dB SNR en enhancement), atribuidas al redondeo en coma flotante.
- Licencia MIT: permite uso comercial, pero conviene revisar las atribuciones de los componentes del vocoder (LVCNet, BigVGAN y alias-free-torch, este último con Apache-2.0) que arrastra el modelo base.
- La ejecución completa del pipeline requiere 715 MB de redes ONNX; el modo denoising aislado solo necesita 22 MB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baker76/resemble-enhance-models
- Modelo base: https://huggingface.co/ResembleAI/resemble-enhance
- Resemble Enhance upstream: https://github.com/resemble-ai/resemble-enhance
- CLI y librería C++ con soporte ONNX: https://github.com/benbaker76/resemble-enhance
