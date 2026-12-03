# mlx-community/Ming-omni-tts-0.5B-bf16

## Resumen

Ming-omni-tts-0.5B-bf16 es la conversion a MLX del modelo de sintesis de voz Ming-omni-tts-0.5B desarrollado por inclusionAI. Se trata de un modelo denso de texto a voz construido sobre una base Qwen2.5-0.5B, orientado a la generacion de habla en chino e ingles a 44,1 kHz, con capacidad de clonacion de voz zero-shot, locucion con lecho musical o ambiental y generacion de efectos de sonido y musica cortos. Esta version concreta la mantiene la comunidad mlx-community y esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-audio.

El interes de esta ficha radica en que ofrece un pipeline TTS completo en un unico checkpoint de apenas 1.479 millones de parametros (1,48 B reales segun los safetensors), lo que lo situa en un rango manejable para equipos de sobremesa con GPU de consumo o incluso portatiles Mac. Frente a soluciones TTS clasicas de dos etapas (modelo acustico mas vocoder), Ming integra la generacion de audio en un modelo de lenguaje adaptado, lo que simplifica el despliegue y permite condicionar el estilo mediante captions de control.

La version MLX conserva los pesos en bfloat16 sin cuantizar (1.180 tensores identicos al checkpoint original) y elimina unicamente la cabeza de salida de texto del backbone, innecesaria para sintesis de voz. El repositorio ocupa 2,96 GB en disco, frente a los 3,23 GB del original, e incorpora el codificador de hablante CAM++ en formato safetensors para mejorar la clonacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen2.5-0.5B, adaptado para generacion de audio (text-to-speech) |
| Parametros totales | 1.479.454.868 (1,48 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (pesos sin cuantizar); no se documentan otras variantes en este repositorio |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `campplus.safetensors` para el codificador de hablante CAM++ |

## Arquitectura y entrenamiento

El modelo es un transformer denso que parte de Qwen2.5-0.5B como backbone y se adapta para producir audio en lugar de tokens de texto. La generacion se realiza a 44,1 kHz, una frecuencia de muestreo alta para TTS, lo que permite cubrir no solo voz sino tambien lechos musicales, efectos de sonido y fragmentos musicales cortos. La conversion a MLX elimina la cabeza de salida de texto del backbone, ya que la sintesis de voz no la utiliza; el resto de los 1.180 tensores mantiene los valores del checkpoint original sin cuantizacion.

El repositorio incorpora ademas el codificador de hablante CAM++ (procedente del modelo `speech_campplus_sv_zh-cn_16k-common` de 3D-Speaker, Apache-2.0), convertido desde el `campplus.onnx` del repositorio fuente. Este codificador se emplea para extraer embeddings de hablante que mejoran la similitud en la clonacion de voz. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de texto a voz en chino e ingles a 44,1 kHz.
- Clonacion de voz zero-shot a partir de un clip de referencia y su transcripcion exacta.
- Clonacion mejorada mediante embedding de hablante CAM++, con similitud reportada de 0,83 frente a 0,78 sin el embedding.
- Generacion de habla sobre lecho musical o ambiental.
- Generacion de efectos de sonido cortos y fragmentos musicales breves.
- Control de estilo mediante captions (velocidad, emocion, fondo), aunque no combinables con transcripcion de referencia.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de proposito general).
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Audiolibros y narracion automatizada: el modelo puede generar locuciones largas en chino o ingles a 44,1 kHz, con la posibilidad de fijar una voz concreta mediante clonacion para mantener consistencia entre capitulos.
- Doblaje y localizacion de contenido: usando un clip corto (4-10 segundos) del hablante original y su transcripcion, se puede replicar la voz en el idioma destino, util para videos y cursos.
- Asistentes de voz en aplicaciones moviles o de escritorio: al ser un modelo de 1,48 B en bf16, cabe en equipos Apple Silicon y permite inferencia local sin depender de servicios en la nube.
- Generacion de contenido para podcasts y demos: la capacidad de anadir lecho musical o ambiental permite producir piezas con voz y fondo en una sola pasada.
- Prototipado de videojuegos y experiencias interactivas: los efectos de sonido cortos y las locuciones de personajes se pueden generar bajo demanda con estilos controlados por captions.
- Investigacion en TTS y clonacion de voz: el checkpoint en MLX, sin cuantizar y con pesos identicos al original, sirve como referencia reproducible para experimentos de sintesis y evaluacion de similitud de hablante.
- Accesibilidad: lectura en voz alta de documentos y contenidos web en chino e ingles con voces personalizadas para usuarios que lo requieran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una metrica de similitud de hablante en clonacion (0,83 con embedding CAM++ frente a 0,78 sin el), medida sobre una linea de prueba, y la ausencia de errores de palabra en las dos lineas de ejemplo ejecutadas contra el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en bfloat16 (tamano del repositorio 2,96 GB), mas overhead de activaciones y del codificador CAM++.
- GPU recomendadas: cualquier Apple Silicon (M1 o superior) con MLX; en el ecosistema CUDA no se documenta soporte para esta conversion concreta.
- Cabe en GPU de consumo: si, en terminos de memoria; en Apple Silicon cabe en equipos con 8 GB de memoria unificada o superior, aunque se recomienda 16 GB para margen.
- Opciones de despliegue: mlx-audio (CLI `mlx_audio.tts.generate` y API Python), MLX Swift mediante `xocialize/mlx-ming-tts-swift`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / ecosistema |
|---|---|---|---|---|---|
| Ming-omni-tts-0.5B-bf16 (esta ficha) | 1,48 B | No disponible | zh, en | Apache-2.0 | MLX (safetensors) |
| inclusionAI/Ming-omni-tts-0.5B (original) | 1,48 B | No disponible | zh, en | Apache-2.0 | Safetensors (PyTorch) |
| Modelos TTS zero-shot de la familia Qwen (p. ej. variantes Qwen2.5-Omni) | No disponible en esta busqueda | No disponible | Multiples | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se documentan otros idiomas.
- La clonacion de voz funciona mejor con referencias cortas (4-10 segundos); clips mucho mas largos no dieron buen resultado en las pruebas del conversor.
- La transcripcion de referencia y el caption de control no se combinan: si se envia transcripcion, el caption se ignora. Los controles deben enviarse con embedding de hablante y sin transcripcion.
- Riesgo de uso indebido en suplantacion de voz: la clonacion zero-shot exige consentimiento explicito del hablante y cumplimiento de la normativa aplicable (por ejemplo, el AI Act en la UE).
- Riesgo de alucinacion acustica o artefactos en textos largos o fuera de dominio; no se documentan evaluaciones formales de robustez.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero al entrenarse en zh/en puede presentar peor calidad en acentos o variantes no representadas.
- Licencia Apache-2.0 permite uso comercial, pero el codificador CAM++ tambien es Apache-2.0 y conviene verificar las condiciones del modelo base Qwen2.5 subyacente.
- Conversion especifica para MLX: no es directamente utilizable en pipelines CUDA sin reconvertir al formato original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Ming-omni-tts-0.5B-bf16
- Modelo original: https://huggingface.co/inclusionAI/Ming-omni-tts-0.5B
- Repositorio del modelo original: https://github.com/inclusionAI/Ming-omni-tts
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
- Implementacion MLX Swift: https://github.com/xocialize/mlx-ming-tts-swift
- Codificador de hablante 3D-Speaker (CAM++): https://github.com/modelscope/3D-Speaker
