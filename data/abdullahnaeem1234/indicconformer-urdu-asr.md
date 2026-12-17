# abdullahnaeem1234/indicconformer-urdu-asr

## Resumen

IndicConformer Urdu ASR es un modelo de reconocimiento automático del habla (ASR) para urdu, desarrollado por el usuario abdullahnaeem1234 como un fine-tuning del modelo base ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large de AI4Bharat. El modelo emplea una arquitectura Conformer híbrida con dos cabezas de decodificación (CTC y RNNT) y está orientado a aplicaciones de baja latencia como agentes de voz en urdu, un idioma de bajos recursos.

El modelo se ha ajustado específicamente sobre un dataset propio de números, fechas y nombres en urdu (abdullahnaeem1234/urdu-numbers-dates-names-asr), lo que lo hace especialmente adecuado para tareas de reconocimiento de entidades numéricas y temporales en conversaciones de voz. Con un tamaño de repositorio de 1.0 GB y licencia MIT, representa una opción ligera y permisiva para despliegues en producción de ASR en urdu, aunque su acceso está restringido (gated) en Hugging Face.

Su relevancia actual radica en la escasez de modelos ASR de calidad para urdu y en la creciente demanda de pipelines de voz para aplicaciones de atención al cliente, asistentes telefónicos y transcripción en mercados de habla urdu (Pakistán, diáspora). El modelo se distribuye en formato NeMo y es compatible con el ecosistema NVIDIA NeMo para inferencia y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido con cabezas CTC y RNNT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | MIT |
| Formato de pesos | NeMo (.nemo), safetensors no confirmado |
| Libreria | NVIDIA NeMo |
| Tamano del repositorio | 1.0 GB |
| Acceso | Restringido (gated) en Hugging Face |
| Modelo base | ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large |

## Arquitectura y entrenamiento

El modelo se basa en IndicConformer, una arquitectura Conformer (transformer convolucional) diseñada por AI4Bharat para lenguas índicas. La variante utilizada es híbrida: combina una cabeza CTC (Connectionist Temporal Classification) y una cabeza RNNT (Recurrent Neural Network Transducer), lo que permite elegir entre decodificación rápida sin modelo de lenguaje (CTC) y decodificación más precisa con alineamiento secuencial (RNNT). El modelo base fue entrenado por AI4Bharat sobre datos de habla en urdu y otras lenguas índicas.

El fine-tuning realizado por abdullahnaeem1234 se llevó a cabo sobre el dataset abdullahnaeem1234/urdu-numbers-dates-names-asr, orientado a números, fechas y nombres propios en urdu. No se dispone de información sobre el número de tokens, horas de audio, composición exacta del dataset de ajuste ni sobre el uso de técnicas de aumento de datos o regularización. La model card no documenta detalles del proceso de entrenamiento (épocas, learning rate, esquema de congelación de capas, etc.).

## Capacidades

- Reconocimiento automático del habla en urdu (transcripción de audio a texto).
- Decodificación híbrida CTC y RNNT, seleccionable según el compromiso entre velocidad y precisión.
- Reconocimiento especializado de números, fechas y nombres propios en urdu gracias al fine-tuning específico.
- Adecuado para pipelines de voz de baja latencia y agentes conversacionales.
- Integración con el ecosistema NVIDIA NeMo para inferencia y despliegue.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática ni detección de emociones.

## Casos de uso

- Atención al cliente telefónica en urdu: el modelo puede transcribir llamadas entrantes en tiempo real para alimentar sistemas de enrutamiento o agentes virtuales, aprovechando la decodificación CTC para baja latencia.
- Extracción de entidades numéricas y temporales: gracias al fine-tuning sobre números, fechas y nombres, es adecuado para sistemas de reservas, citas o formularios por voz donde el usuario dicta fechas, importes o nombres.
- Asistentes de voz para banca y finanzas en urdu: transcripción de operaciones dictadas (transferencias, consultas de saldo) con reconocimiento fiable de cifras y nombres.
- Transcripción de reuniones y notas de voz en urdu: generación de actas o resúmenes a partir de audio grabado en entornos de habla urdu.
- Accesibilidad y subtitulado: generación de subtítulos automáticos para vídeo en urdu en plataformas educativas o de contenido.
- Pipelines de voz para IVR (respuesta de voz interactiva): integración en sistemas telefónicos que requieren comprender respuestas habladas del usuario en urdu.
- Investigación en ASR de bajos recursos: punto de partida para experimentos de fine-tuning adicional o evaluación de técnicas de adaptación en urdu.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | WER (normalizado) | CER (normalizado) | Verificado |
|---|---|---|---|
| Common Voice Urdu (40 hablantes held-out) | 12.98 | 4.34 | No |
| UrduSpeech (60 hablantes held-out) | 18.13 | 10.83 | No |

No se han publicado resultados de benchmarks adicionales (p. ej. MMLU, HumanEval) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 1.0 GB, por lo que la inferencia en fp16 requeriría aproximadamente 2-4 GB de VRAM, aunque no se confirma el número exacto de parámetros.
- GPU recomendadas: no disponible; por el tamaño del modelo, es probable que funcione en GPUs consumer como RTX 3060/4060 o superiores, pero no se documenta oficialmente.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio (1.0 GB), aunque no confirmado.
- Opciones de despliegue: NVIDIA NeMo (librería nativa), con posible exportación a ONNX o TensorRT no documentada. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR NeMo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicConformer Urdu ASR (este modelo) | no disponible | no disponible | WER 12.98 (CV Urdu), 18.13 (UrduSpeech) | MIT | Gated en HF |
| ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large | no disponible | no disponible | no disponible | no disponible | Público en HF |
| Whisper large-v3 (OpenAI) | 1.55B | 30 s audio | WER en urdu no disponible en esta ficha | MIT | Público en HF |

No se dispone de datos comparativos oficiales con otros modelos ASR en urdu en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar la integración automatizada en CI/CD.
- Resultados de benchmarks no verificados: los WER/CER declarados por el autor no están verificados de forma independiente.
- Sesgos conocidos: no documentados; al estar fine-tuneado sobre números, fechas y nombres, puede tener un rendimiento inferior en vocabulario general o dominios no cubiertos.
- Riesgo de alucinación: propio de modelos ASR en condiciones de ruido o audio degradado; no se documentan métricas en entornos ruidosos.
- Limitaciones de idioma: solo urdu; no soporta otros idiomas ni code-switching documentado (urdu/inglés).
- Restricciones de licencia: MIT permite uso comercial, pero el acceso gated puede requerir aceptar términos adicionales del autor.
- Caveats para producción: no se documentan requisitos de normalización de audio, sample rate esperado ni formato de entrada; conviene revisar la model card completa antes de desplegar.
- El modelo base es de AI4Bharat; conviene verificar la licencia y condiciones del modelo base para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahnaeem1234/indicconformer-urdu-asr
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large
- Dataset de fine-tuning: https://huggingface.co/datasets/abdullahnaeem1234/urdu-numbers-dates-names-asr
- Librería NVIDIA NeMo: https://github.com/NVIDIA/NeMo
