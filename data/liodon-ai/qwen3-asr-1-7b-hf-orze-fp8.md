# liodon-ai/Qwen3-ASR-1.7B-hf-orze-FP8

## Resumen

Esta ficha describe `liodon-ai/Qwen3-ASR-1.7B-hf-orze-FP8`, una cuantizacion en FP8 del modelo `bosonai/Qwen3-ASR-1.7B-hf-orze`, que a su vez es una variante de Qwen3-ASR orientada a reconocimiento automatico del habla (ASR). El repositorio lo publica el usuario liodon-ai y no aporta model card propia: toda la informacion disponible proviene del README heredado, que documenta exclusivamente el proceso de cuantizacion, no las capacidades del modelo base.

El modelo pesa 2.350.168.064 parametros reales segun los safetensors y el repositorio ocupa 2,7 GB, coherente con pesos en float8 e4m3. La unica innovacion documentada es la cuantizacion de los pesos de las capas `nn.Linear` a float8 (e4m3, escala por canal de salida igual a amax(|w|)/448), replicando la matematica de `Float8WeightOnlyConfig` de torchao pero almacenando tensores planos para que `save_pretrained` y safetensors puedan serializarlos.

La relevancia practica es acotada: se trata de un artefacto de cuantizacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta util unicamente como ejemplo de empaquetado FP8 weight-only de un modelo ASR y como posible punto de partida para inferencia con menor huella de memoria, siempre que se valide la calidad de transcripcion frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag de Hugging Face es `qwen3_asr`; arquitectura interna no documentada) |
| Parametros totales | 2.350.168.064 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 weight-only (float8 e4m3, escala por canal de salida = amax(|w|)/448) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cada peso `nn.Linear` como `<key>` float8_e4m3fn mas `<key>_scale` float32) |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna del modelo base. El tag `qwen3_asr` sugiere una variante de la familia Qwen3 dedicada a reconocimiento de voz, pero la model card no describe capas, atencion, encoder de audio ni longitud de contexto. Tampoco hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

La unica innovacion tecnica documentada es la cuantizacion: los pesos de las capas lineales se convierten a float8 e4m3 con escala por canal de salida calculada como amax(|w|)/448, equivalente a `Float8WeightOnlyConfig` de torchao. Como la subclase `Float8Tensor` de torchao no puede serializarse con `save_pretrained` ni safetensors, los pesos se guardan como tensores planos acompanados de su escala. La carga requiere el script `load_fp8.py` incluido en el repositorio, que reconstruye el state dict y se aplica con `strict=True`. El autor declara una similitud coseno de 1,0 frente a la referencia previa a la cuantizacion, con igualdad de transcripcion para tareas ASR y misma duracion en TTS-2.

## Capacidades

- Reconocimiento automatico del habla (ASR): el nombre del modelo y la verificacion de "transcription equality" en la model card indican transcripcion de audio a texto.
- Tareas TTS: la model card menciona "TTS duration" y "TTS-2" en la comprobacion de recarga, lo que sugiere capacidades de sintesis de voz en el modelo base, aunque no se detallan.
- Generacion de texto, razonamiento, codigo, matematicas y vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio o vision adicionales: no disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede convertir audio en texto si se confirma que la variante ASR mantiene la calidad del original tras la cuantizacion FP8; conviene validar con un conjunto propio antes de usarlo en produccion.
- Subtitulado automatico de video: adecuado por su tamano contenido (2,7 GB de pesos), que permite desplegarlo en una sola GPU y procesar lotes de audio sin infraestructura grande.
- Dictado en aplicaciones de escritorio: la cuantizacion FP8 reduce la huella de memoria frente a pesos en BF16, lo que facilita ejecutarlo en estaciones de trabajo con GPU de gama media.
- Pipeline de atencion al cliente con transcripcion de llamadas: se puede encadenar ASR mas un modelo de lenguaje para resumir conversaciones; el modelo aporta la fase de transcripcion.
- Investigacion en cuantizacion: sirve como referencia reproducible para estudiar el impacto de FP8 weight-only en tareas de audio, dado que el autor documenta la receta exacta y el script de carga.
- Evaluacion comparativa de artefactos comunitarios: util para medir la diferencia entre el modelo original `bosonai/Qwen3-ASR-1.7B-hf-orze` y esta version cuantizada antes de adoptar pesos de terceros.
- Prototipado de TTS si se confirma la capacidad: la mencion a TTS-2 en la verificacion de recarga abre la puerta a pruebas de sintesis, aunque no hay documentacion que lo respalde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento es la comprobacion de recarga declarada por el autor: similitud coseno de 1,0 frente a la referencia previa a la cuantizacion, igualdad de transcripcion para tareas ASR y misma duracion para TTS-2. No se aportan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 2,7 GB en FP8; con overhead de activaciones y buffers de audio, se puede estimar un uso en torno a 4-6 GB, aunque no hay medicion publicada.
- GPU recomendadas: cualquier GPU con soporte de float8 e4m3 (Ada Lovelace o posterior, como RTX 4090, L40S, H100) o GPUs Ampere con de-cuantizacion en vuelo; el modelo es lo bastante pequeno para GPUs de 8 GB o mas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que el runtime soporte la carga FP8 documentada.
- Opciones de despliegue: la carga documentada es con `transformers` mas el script `load_fp8.py` incluido; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la naturaleza weight-only con escalas separadas complica su uso directo en esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Qwen3-ASR-1.7B-hf-orze-FP8 | 2.350.168.064 | no disponible | FP8 weight-only | no disponible | Hugging Face, 0 descargas |
| bosonai/Qwen3-ASR-1.7B-hf-orze | no disponible (modelo origen) | no disponible | pesos originales | no disponible | Hugging Face |
| Whisper large-v3 | 1.550 millones | 30 s de audio por ventana | FP16, INT8 | MIT | Amplia, multiples runtimes |
| Alternativas ASR de la familia Qwen3-ASR | no disponible | no disponible | varias | no disponible | Hugging Face |

No hay datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el modelo origen antes de desplegarlo.
- Artefacto de terceros: el publicador (liodon-ai) no es el autor del modelo base (bosonai), por lo que no hay garantia de mantenimiento ni soporte.
- Cero descargas y cero likes: no hay evidencia de uso real ni validacion independiente de la calidad de transcripcion.
- Carga no estandar: requiere el script `load_fp8.py` y un state dict con escalas separadas; no funciona con `from_pretrained` directo ni con la mayoria de runtimes de inferencia.
- Riesgo de alucinacion en ASR: no hay datos sobre WER ni sobre el comportamiento en audio con ruido, acentos o idiomas distintos del entrenado.
- Idiomas no especificados: no se puede confirmar cobertura multilingue.
- La similitud coseno de 1,0 es una comprobacion del propio autor y no sustituye una evaluacion con datos reales.
- El tag de fecha de creacion (2026-12-06) resulta anomalo y conviene verificar la procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/Qwen3-ASR-1.7B-hf-orze-FP8
- Modelo origen: https://huggingface.co/bosonai/Qwen3-ASR-1.7B-hf-orze
- Script de carga: `load_fp8.py`, incluido en el repositorio
- Referencia de la receta de cuantizacion: `Float8WeightOnlyConfig` de torchao (sin enlace directo en la model card)
- Papers, blogs y demos adicionales: no disponibles
