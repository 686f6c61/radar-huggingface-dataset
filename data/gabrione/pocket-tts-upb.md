# gabrione/pocket-tts-upb

## Resumen

UPB (Universal Phonetic Backbone) es un modelo de síntesis de voz (text-to-speech) en fase de vista previa de investigación, publicado por el usuario gabrione sobre la base del modelo Pocket TTS de Kyutai. Su propuesta técnica consiste en sustituir el frontend de texto convencional por un codificador de rasgos fonéticos: los segmentos en IPA se describen mediante rasgos articulatorios (lugar, modo, sonoridad, altura, posterioridad, longitud) y se contextualizan con una pequeña red convolucional y condicionamiento por idioma antes de escribirse en los embeddings que espera el backbone acústico. La hipótesis de investigación es si los fonemas pueden alcanzarse por composición de rasgos en lugar de un símbolo aprendido por fonema, de modo que el conocimiento fonético se aprenda una vez y se reutilice entre idiomas y voces sin adaptadores en tiempo de inferencia.

El repositorio contiene dos líneas experimentales distintas que comparten la familia Pocket TTS y la idea del codificador de rasgos, pero sin genealogía de pesos entre ellas. La línea histórica (generación 0) son codificadores UPB sobre el backbone congelado Mixed23; la línea actual (UPB-native) son backbones completos entrenados desde la fundación inglesa de 24 capas de Kyutai Pocket TTS en siete idiomas (cs, en, hi, it, sw, xh, yo), con la variante A0 como vista previa recomendada y A1 como variante experimental de fronteras tipadas.

El modelo tiene 316.872.483 parámetros, un repositorio de 3,8 GB, licencia CC-BY-4.0 y cobertura declarada de 23 idiomas, lo que lo hace relevante para quienes investigan frontends fonéticos multilingües y síntesis de voz con recursos limitados por idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone acústico Pocket TTS (fundación inglesa de 24 capas) con frontend de codificador de rasgos fonéticos (red convolucional pequeña + condicionamiento por idioma) |
| Parámetros totales | 316.872.483 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 23: it, es, fr, de, en, nl, pt, pl, cs, ru, tr, et, hi, ko, sw, am, zu, yo, ha, lg, rw, xh, sn |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Librería | pocket-tts |
| Modelo base | kyutai/pocket-tts |
| Tamaño del repositorio | 3,8 GB |
| Entrada de inferencia | IPA (fonemas), no texto plano |

## Arquitectura y entrenamiento

La arquitectura combina un backbone acústico de Pocket TTS con un frontend fonético novedoso. En lugar de un vocabulario de fonemas aprendido por símbolo, el frontend UPB describe cada segmento IPA mediante un vector de rasgos articulatorios (lugar, modo, sonoridad, altura, posterioridad, longitud), lo contextualiza con una red convolucional pequeña y lo condiciona por idioma, escribiendo el resultado en los embeddings que el backbone acústico espera. La línea UPB-native parte de la fundación inglesa de 24 capas de Kyutai Pocket TTS (`languages/english_2026-09_24l`) y se entrena en siete idiomas: cs, en, hi, it, sw, xh y yo. La línea histórica (generación 0) monta codificadores UPB sobre el backbone congelado Mixed23 (`gabrione/pocket-tts-phonemes-multilang`, revisión `v3-mixed23-n-14250`), con variantes `upb-23`, `upb-23-seed2`, `upb-7` (de, es, fr, it, nl, pl, pt) y codificadores de holdout estricto.

La release G1.1 es una consolidación de frontend, no un reentrenamiento: los pesos son los exportados verificados de A0/A1 publicados en `v0.2.0-preview.2-rev3` (hashes idénticos, según `RELEASE.json`/`SHA256SUMS`). G1.1 añade la declaración de frontend por idioma: tablas de reglas MIT para sw/xh/yo en `frontend/` y rutas históricas explícitas de eSpeak-ng para cs/en/hi/it (no se redistribuye código ni datos de eSpeak; la entrada de inferencia es IPA). El estado del modelo sigue siendo vista previa de investigación.

## Capacidades

- Síntesis de voz a partir de transcripción IPA con condicionamiento por idioma y por voz (prompt de voz consentido en WAV).
- Codificación fonética por composición de rasgos articulatorios, con reutilización entre idiomas y voces sin adaptadores en tiempo de inferencia.
- Cobertura declarada de 23 idiomas, con frontend explícito para cs, en, hi, it, sw, xh y yo en la línea UPB-native.
- Variante A1 con contrato de fronteras tipadas (sidecars de eventos de frontera), que falla de forma cerrada si faltan.
- Flujo de evaluación opcional con STIT (Speech Training Integrity Toolkit) para comprobaciones de integridad del habla, diagnósticos de regresión y calibración de evaluadores; no es dependencia de ejecución.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del prompt de voz.

## Casos de uso

- Investigación en frontends fonéticos multilingües: el modelo permite experimentar con codificadores de rasgos articulatorios sobre un backbone TTS congelado o entrenado, evaluando si la composición de rasgos generaliza a idiomas con pocos datos.
- Síntesis de voz para idiomas de bajos recursos: las tablas MIT de sw, xh y yo y las rutas eSpeak-ng para cs, en, hi e it permiten generar voz en idiomas africanos e indios sin modelos dedicados por idioma.
- Evaluación de integridad del habla en pipelines de investigación: el flujo opcional con STIT permite ejecutar comprobaciones independientes del modelo y diagnósticos de regresión antes de publicar checkpoints.
- Reproducción de experimentos: las etiquetas inmutables (`v0.1.0`, `v0.2.0-preview.1`, `v0.2.0-preview.2-rev3`) y los ficheros `RELEASE.json`/`SHA256SUMS` permiten reproducir resultados concretos con pesos verificados.
- Estudio de contratos de frontera tipada: la variante A1 sirve para investigar el control de pausas y fronteras mediante sidecars de eventos, con fallo cerrado si faltan.
- Prototipado de voces con consentimiento: la inferencia acepta un WAV de voz consentido como prompt, adecuado para demos controladas en investigación, no para clonación de hablantes de corpus sin consentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas internas de un panel emparejado con semilla 11 (127 filas, cfg 2.0, temperatura 0.3):

| Métrica | G1 | A0 | A1 |
|---|---|---|---|
| Tasa de cap-hit | 2,36 % | 0,79 % | 0 % |
| Tasa de cola larga (>1,5 s de energía post-habla estimada) | 8,66 % | 11,02 % | 11,81 % |

La escucha humana fue positiva pero exploratoria y no ciega. No se declara control semántico de puntuación o fronteras, parada fiable, composición universal ni adquisición zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 316,9 M de parámetros y el repositorio ocupa 3,8 GB.
- GPU recomendadas: no disponible; el ejemplo de la model card ejecuta en CPU (`--device cpu`).
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: inferencia mediante el script `inference/upb_tts.py` de la librería `pocket-tts`; descarga con `hf download gabrione/pocket-tts-upb --revision main --local-dir ./upb-g11`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gabrione/pocket-tts-upb | 316,9 M | no disponible | 23 | CC-BY-4.0 | Hugging Face, vista previa de investigación |
| kyutai/pocket-tts (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| gabrione/pocket-tts-phonemes-multilang (backbone Mixed23) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Estado de vista previa de investigación: no es un modelo listo para producción.
- No se declara control semántico de puntuación o fronteras; la prueba dirigida de reubicación de pausas de A1 fue negativa en la forma probada.
- No se declara parada fiable, composición universal ni adquisición zero-shot.
- La escucha humana de evaluación fue exploratoria y no ciega.
- Las dos líneas (generación 0 y UPB-native) no comparten genealogía de pesos; no deben tratarse como versiones sucesivas.
- La entrada de inferencia es IPA, no texto plano; requiere un frontend de conversión a fonemas.
- Uso de voces: solo deben usarse prompts de voz consentidos; los derechos de entrenamiento del dataset no constituyen consentimiento global para clonar hablantes del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el estado de investigación y las advertencias anteriores limitan su uso en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero no se documentan tasas de error fonético por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/gabrione/pocket-tts-upb
- Variante A1: https://huggingface.co/gabrione/pocket-tts-upb/tree/main/variants/a1
- Release v0.2.0-preview.2-rev3: https://huggingface.co/gabrione/pocket-tts-upb/tree/v0.2.0-preview.2-rev3/v0.2.0-preview.2-rev3
- Release v0.2.0-preview.1 (G1-original): https://huggingface.co/gabrione/pocket-tts-upb/tree/v0.2.0-preview.1/v0.2.0-preview.1
- Release v0.2.0-preview.1-repro.1: https://huggingface.co/gabrione/pocket-tts-upb/tree/v0.2.0-preview.1-repro.1/reproducibility/v0.2.0-preview.1-repro.1
- Release v0.1.0 (generación 0): https://huggingface.co/gabrione/pocket-tts-upb/tree/v0.1.0
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Backbone Mixed23: https://huggingface.co/gabrione/pocket-tts-phonemes-multilang
- STIT (Speech Training Integrity Toolkit): https://github.com/mynah-org/mynah-stit
