# aga7on/AuK-ru

## Resumen

AuK-ru v1.0 es un conjunto de adaptadores LoRA para la adaptación al ruso de la familia de modelos de audio Tencent AuK (Flux2Edit + Qwen2.5-Omni-3B + BigVGANFlowVAE). Lo publica el usuario independiente aga7on como proyecto de investigación y educación, no como producto: el autor documenta explícitamente qué funciona, qué funciona a medias y qué no funciona. El repositorio contiene adaptadores PEFT (196 MB cada uno) y pesos ya fusionados con la base (6,1 GB), además de configuraciones y sumas de verificación.

El modelo resuelve la síntesis de voz en ruso a partir de texto, incluyendo clonación de voz con referencia de audio y normalización de números, fechas, teléfonos y unidades. Su interés práctico está en la transparencia metodológica: el autor publica una evaluación honesta que retira afirmaciones previas sobre emociones, documenta el colapso de clasificadores automáticos y advierte de que el fine-tuning continuado desde v1.0 degrada el modelo.

La relevancia actual es doble. Por un lado, demuestra un pipeline completo de adaptación LoRA por etapas (s0 transliteración, s1 ruso, s7 refinamiento) sobre una base multimodal de audio. Por otro, sirve como caso de estudio sobre la fiabilidad de las métricas automáticas en TTS: el "auto-juez" que reportaba un 48,3% de emociones válidas mostraba solo un 21% de concordancia con escucha humana.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Tencent AuK: Flux2Edit + Qwen2.5-Omni-3B + BigVGANFlowVAE |
| Parametros totales | No disponible (adaptadores de 196 MB; pesos fusionados de 6,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru); code-switching RU/EN no funcional |
| Licencia | MIT |
| Formato de pesos | `.pt` (adaptadores LoRA), `.safetensors` (pesos fusionados) |

## Arquitectura y entrenamiento

El modelo base es Tencent AuK, una arquitectura compuesta que combina Flux2Edit, el modelo multimodal Qwen2.5-Omni-3B y un decodificador vocacional BigVGANFlowVAE. Sobre esta base, AuK-ru añade adaptadores LoRA entrenados en una cadena de etapas: s0 aplica transliteración con rango r16 y alpha 32, s1 introduce la síntesis de ruso con r32/alpha 64, y s7@5750 refina el resultado final. Los adaptadores de v1.0 y de la rama de clonación (s5@4500) se fusionan sobre la misma base intermedia `auk_ru_10000.safetensors`, que no se distribuye en el repositorio y debe reconstruirse desde los pesos originales de Tencent.

El autor documenta que el fine-tuning continuado desde v1.0 no es viable: cinco experimentos independientes produjeron degradación. La equivalencia entre el adaptador fusionado y el archivo pre-fusionado está verificada byte a byte mediante sha256 (`7faf25cf…`). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El pipeline incluye normalización de texto y marcado de acentos tónicos (`ru_frontend.py`), enrutamiento de inferencia (`route_infer.py`) y reordenación compuesta (`rerank_composite.py`).

## Capacidades

- Síntesis de voz en ruso a partir de texto con calidad buena en texto simple e inestable en texto difícil.
- Clonación de voz mediante audio de referencia (adaptador específico s5@4500).
- Normalización automática de números, fechas, teléfonos y unidades en la entrada de texto.
- Herramientas DSP de posprocesado: control de volumen, velocidad y tono.
- Acepta instrucciones de emoción en el prompt ("say with a happy tone"), pero no produce emoción audible: la separabilidad acústica medida es indistinguible del azar.
- No soporta susurro, intensidad emocional ni code-switching ruso/inglés.
- No dispone de tool calling, function calling ni capacidades de agente.

## Casos de uso

- Locución de contenidos en ruso para prototipos y demos: el modelo sintetiza frases simples con articulación aceptable, adecuado para validar interfaces de voz antes de contratar un servicio comercial.
- Audiolibros y narración de texto plano: con normalización de fechas y números integrada, permite generar borradores de narración para revisión editorial, aunque requiere control de calidad manual en pasajes difíciles.
- Clonación de voz para accesibilidad: el adaptador s5@4500 permite generar voz personalizada a partir de una referencia corta, útil en prototipos de comunicación asistida.
- Investigación en adaptación LoRA de TTS: el repositorio documenta la cadena s0→s7 y los scripts de fusión, lo que lo convierte en material didáctico para estudiar el entrenamiento por etapas.
- Evaluación de métricas automáticas en TTS: los informes de separabilidad emocional y la comparación entre auto-juez y escucha humana sirven como referencia metodológica para diseñar validaciones propias.
- Generación de material de prueba para pipelines de ASR en ruso: las muestras sintéticas permiten construir conjuntos de test controlados con vocabulario y estructura conocidos.
- Posprocesado DSP en flujos de audio: los scripts de control de volumen, velocidad y tono se pueden reutilizar en cadenas de producción independientemente del modelo.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| WER (s7@5750) | 0,077 | Métrica citada por el autor para la ruta de TTS estándar |
| η² (separabilidad emocional) | < 0,10 en 6 de 7 métricas | 60 archivos, 5 emociones × 2 voces × 6 |
| Clasificación LOO de emoción | 0,017 | Azar = 0,2; no mejor que aleatorio |
| Test de permutación | p = 1,0 | 200 permutaciones |
| Cohen's d (happy vs sad) | ≈ 0 | Sin contraste en ninguna métrica |
| Concordancia auto-juez / escucha humana | 21% | El "48,3% válido" previo se retiró |
| Variación de volumen atribuida a emoción | Hasta 3,4 dB | El modelo cambia volumen, no expresión |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; los pesos fusionados ocupan 6,1 GB en disco, por lo que se requiere al menos una GPU con 8-12 GB para cargar el modelo base más el decodificador vocacional.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3090 o RTX 4090 de 24 GB debería ser suficiente para inferencia en precisión nativa.
- Cabe en GPU de consumo: probablemente sí en tarjetas de 12 GB o más, aunque no está verificado en la documentación.
- Opciones de despliegue: los scripts del repositorio GitHub (`generate_v1.py`, `route_infer.py`) son el único método documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de arquitectura de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuK-ru v1.0 | Adaptadores sobre base de ~3B (Qwen2.5-Omni-3B) | No disponible | Ruso | MIT | Hugging Face, pesos fusionados y adaptadores |
| XTTS-v2 (Coqui) | ~467M | No disponible | Multilingüe (incluye ruso) | Coqui Public Model License (no comercial) | Hugging Face |
| Silero TTS | No disponible | No disponible | Ruso entre otros | MIT (modelos comunitarios) | GitHub / PyTorch Hub |
| F5-TTS | ~336M | No disponible | Multilingüe | MIT (código), CC-BY-NC (pesos) | Hugging Face |

La comparación es orientativa: AuK-ru es un proyecto de investigación con licencia MIT permisiva, mientras que alternativas como XTTS-v2 o F5-TTS tienen restricciones no comerciales en sus pesos. Silero TTS es la alternativa más ligera y consolidada para ruso, aunque sin clonación de voz en su versión abierta. No hay datos de benchmarks comparativos directos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Las emociones no funcionan: la documentación original que afirmaba lo contrario fue retirada tras medición acústica independiente.
- El susurro, la intensidad emocional y el code-switching ruso/inglés no están soportados.
- La articulación es inestable en texto difícil, aunque aceptable en texto simple.
- El fine-tuning continuado desde v1.0 degrada el modelo en los cinco experimentos realizados por el autor.
- Las muestras publicadas son todas de un mismo hablante masculino y solo dos frases únicas; los nombres de archivo originales que sugerían voces femeninas y emociones eran falsos y fueron corregidos.
- Riesgo de alucinación en la pronunciación de palabras poco frecuentes y nombres propios, dado el dominio limitado del corpus de entrenamiento.
- El clasificador emocional Aniemore no es válido sobre estas generaciones (colapso hacia "disgust" al 99,3% en el corpus de referencia RESD).
- La licencia MIT permite uso comercial, pero el autor declara el proyecto como investigación y no como producto; no hay garantías de calidad para producción.
- El repositorio no incluye la base intermedia `auk_ru_10000.safetensors`; para usar los adaptadores hay que reconstruirla desde los pesos de Tencent o usar los archivos fusionados.
- No hay soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines conversacionales complejos.

## Enlaces

- Hugging Face: https://huggingface.co/aga7on/AuK-ru
- Repositorio GitHub: https://github.com/aga7on/AuK-ru
- Modelo base Tencent AuK: https://github.com/Tencent-Hunyuan/AuK
- Muestras de audio: https://huggingface.co/aga7on/AuK-ru/resolve/main/samples/sample_01_male.wav (y sample_02 a sample_05 en la misma ruta)
- Configuración: `config.yaml` en el repositorio de Hugging Face
- Sumas de verificación: `sha256.json` y `release_sha256.json` en el repositorio de Hugging Face
