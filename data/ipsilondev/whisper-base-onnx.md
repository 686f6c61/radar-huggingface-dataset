# ipsilondev/whisper-base-onnx

## Resumen

Whisper base (ONNX) es una conversión al formato ONNX del modelo de reconocimiento automático del habla Whisper base de OpenAI, publicada por el usuario ipsilondev como espejo de la conversión original de onnx-community. El repositorio no contiene pesos nuevos ni un modelo entrenado desde cero: son copias sin modificar de los artefactos de onnx-community/whisper-base, empaquetadas específicamente para la aplicación Android WhoSaidNotes, que las carga como asset pack bajo demanda.

El modelo resuelve la transcripción de audio a texto (ASR) y está pensado para inferencia en dispositivo mediante ONNX Runtime, no para servidores de alto rendimiento. El paquete incluye únicamente los ficheros que consume la app: encoder en fp32, decoder fusionado en int8, tokenizer y configuraciones. El tamaño total del repositorio es de aproximadamente 0,1 GB.

Su relevancia es limitada y de nicho: sirve como referencia de despliegue de Whisper en entornos móviles con ONNX Runtime y como espejo reproducible de una conversión existente. No aporta mejoras de arquitectura ni de entrenamiento respecto al Whisper base original, y su adopción general fuera de la app mencionada es marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base de OpenAI) |
| Parametros totales | no disponible (Whisper base ronda los 74 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper original, no confirmado en la ficha) |
| Tipos de cuantizacion | encoder fp32 y decoder fusionado int8 (los unicos incluidos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base de OpenAI, un transformer encoder-decoder entrenado para transcripcion de audio y traduccion de voz. El repositorio no documenta el proceso de entrenamiento: no se indican tokens de audio, composicion del dataset, ni si hubo ajuste fino, RLHF o DPO. Toda esa informacion corresponde al modelo original de OpenAI y no se reproduce en esta ficha porque no aparece en la informacion proporcionada.

La innovacion tecnica de este repositorio es exclusivamente de empaquetado: se separan encoder y decoder en grafos ONNX, se fusiona el decoder y se cuantiza a int8 para reducir el peso y acelerar la inferencia en dispositivos Android a traves de ONNX Runtime. No hay decodificacion especulativa, atencion lineal ni modificaciones arquitectonicas respecto al original.

## Capacidades

- Transcripcion de audio a texto (ASR) mediante el pipeline de Whisper.
- Traduccion de voz a texto segun las capacidades del modelo Whisper base original (no verificado en esta ficha).
- Ejecucion en dispositivo con ONNX Runtime, orientada a entornos Android.
- Carga bajo demanda como asset pack en la app WhoSaidNotes.
- No se documenta soporte de tool calling, function calling ni comportamiento agente.
- No se documenta modo thinking, vision ni audio mas alla del propio ASR.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion local en Android: la app WhoSaidNotes carga el encoder fp32 y el decoder int8 desde el asset pack y ejecuta la inferencia con ONNX Runtime sin conexion, lo que encaja con el objetivo de privacidad y bajo consumo del paquete.
- Notas de voz a texto en movil: el tamano reducido del repositorio (0,1 GB) permite incluirlo como recurso descargable bajo demanda sin inflar el APK base.
- Prototipado de ASR en dispositivos de borde: sirve como punto de partida para validar un pipeline ONNX de Whisper en hardware con recursos limitados antes de escalar a variantes mayores.
- Integracion en apps de accesibilidad: transcripcion de audio en tiempo casi real en el propio dispositivo para subtitulado de conversaciones, aprovechando el decoder cuantizado.
- Referencia para conversiones ONNX: util para comparar el empaquetado de onnx-community/whisper-base con otras conversiones y verificar que los ficheros cargados por una app concreta son los esperados.
- Pruebas de regresion de pipelines moviles: al ser copias sin modificar, permite reproducir el comportamiento exacto de la app WhoSaidNotes en entornos de CI para Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) el modelo cabe holgadamente en memoria de dispositivos moviles y GPUs de gama baja.
- GPU recomendadas: no se especifican; el destino declarado es Android con ONNX Runtime, no GPU de servidor.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del paquete, aunque no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime (libreria declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ipsilondev/whisper-base-onnx | no disponible | no disponible | ONNX | Apache-2.0 | Hugging Face |
| onnx-community/whisper-base | no disponible | no disponible | ONNX | Apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible | no disponible | PyTorch | Apache-2.0 | Hugging Face |

La comparativa se limita a las tres variantes del mismo modelo base citadas en la model card; no se dispone de datos de rendimiento para contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- No es un modelo nuevo: son copias sin modificar de onnx-community/whisper-base, por lo que hereda todas las limitaciones del Whisper base original.
- Solo incluye los ficheros que carga la app WhoSaidNotes; puede faltar material necesario para otros pipelines (por ejemplo, variantes de cuantizacion adicionales).
- El decoder esta unicamente en int8 fusionado, lo que puede degradar la precision frente al fp32 en audio ruidoso o acentos marcados.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos ASR de Whisper en segmentos con silencio o ruido, no cuantificado en esta ficha.
- Uso comercial permitido por Apache-2.0, pero conviene verificar las condiciones del modelo original de OpenAI y de la conversion de onnx-community.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni de mantenimiento por parte de la comunidad.

## Enlaces

- https://huggingface.co/ipsilondev/whisper-base-onnx
- https://huggingface.co/onnx-community/whisper-base
- https://huggingface.co/openai/whisper-base
