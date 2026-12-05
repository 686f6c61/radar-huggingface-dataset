# AmphionLive/AmphionLive-1.0-9B-FP8

## Resumen

AmphionLive-1.0-9B-FP8 es la versión prequantizada a FP8 del modelo AmphionLive-1.0-9B, un sistema de voz conversacional full-duplex desarrollado por AmphionLive. El modelo está pensado para servir conversaciones de voz en tiempo real sobre una única GPU, integrando percepción de audio, razonamiento (Thinker) y síntesis de voz (Talker) en un mismo pipeline. Esta variante FP8 reduce el peso del backbone de 16,68 GiB en BF16 a 10,23 GiB de tensores, lo que permite ejecutar el modelo completo en una GPU con 24 GiB de VRAM disponible.

El backbone subyacente es de tipo `qwen3_5_text` y deriva de Xiaomi MiMo-V2.6-Distill-Qwen-9B, con 8.953.803.264 parámetros totales. La cuantización afecta exclusivamente a las 248 matrices de proyección del Thinker, almacenadas en formato E4M3FN con una escala FP32 por matriz; los embeddings, la cabeza de salida y los pesos específicos de voz conservan su precisión original. El modelo se distribuye bajo licencia Apache 2.0, con los términos MIT del backbone MiMo y su plantilla de chat adjuntos.

La relevancia de esta ficha radica en que el checkpoint está diseñado para un stack de serving concreto: la integración de AmphionLive para SGLang-Omni. No se trata de un modelo autónomo que se pueda cargar con transformers o llama.cpp, sino de pesos que requieren un export completo de 9B de SGLang-Omni (encoder de streaming, Talker y referencias de voz) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (qwen3_5_text) integrado en un pipeline de voz full-duplex con etapas Perception, Thinker y Talker |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN weight-only (248 matrices de proyeccion, una escala FP32 por matriz); embeddings, cabeza de salida y pesos de voz en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (contribuciones de AmphionLive); backbone MiMo y plantilla de chat bajo MIT |
| Formato de pesos | safetensors (FP8); requiere conversion a bundle de serving SGLang-Omni |

## Arquitectura y entrenamiento

El modelo es un sistema de voz full-duplex compuesto por tres etapas que se ejecutan en la misma GPU: Perception (encoder de streaming de audio), Thinker (backbone de texto de 9B parámetros, base `qwen3_5_text` derivada de MiMo-V2.6-Distill-Qwen-9B) y Talker (generación de voz con pasos ODE, 10 pasos en la configuración de prueba). El checkpoint FP8 contiene únicamente los pesos prequantizados del Thinker; el resto de componentes se reutilizan desde un export completo de SGLang-Omni mediante enlaces simbólicos.

La cuantización se aplica a las 248 matrices de proyección del Thinker en formato E4M3FN con una escala FP32 por matriz, reduciendo los tensores del backbone de 16,68 GiB a 10,23 GiB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el backbone MiMo y su plantilla de chat conservan los términos MIT, lo que sugiere que el modelo parte de un destilado de Qwen-9B.

## Capacidades

- Conversación de voz full-duplex en tiempo real: el pipeline Perception-Thinker-Talker procesa audio de entrada y genera audio de salida (PCM a 48 kHz) en una sola llamada.
- Razonamiento y aritmética hablada: en la prueba documentada, una pregunta aritmética hablada de 3,33 segundos produjo la respuesta "Two plus three equals five." con 1,92 segundos de PCM generado.
- Generación de voz (Talker) con 10 pasos ODE en la configuración de prueba.
- Percepción de audio mediante encoder de streaming.
- Integración con SGLang-Omni mediante endpoint `/v1/realtime` y endpoint de salud `/health`.
- Soporte de sesión única (`max_sessions: 1`) en la configuración documentada.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede gestionar una conversación hablada completa (entrada de audio, razonamiento y respuesta de voz) en una sola GPU de 24 GiB, lo que lo hace adecuado para prototipos de asistentes conversacionales de baja latencia.
- Servicio de voz sobre una única GPU consumer o de centro de datos: con 22,83 GiB de pico medido en una A100 con 24 GiB disponibles, permite desplegar un pipeline de voz completo sin necesidad de múltiples GPUs.
- Preguntas y respuestas habladas con razonamiento aritmético: la prueba documentada con una pregunta de suma sugiere uso en escenarios de asistencia educativa o consultas rápidas por voz.
- Integración en aplicaciones con SGLang-Omni: el endpoint `/v1/realtime` facilita conectar clientes de voz en tiempo real a un backend compatible con el stack de SGLang.
- Evaluación de cuantización FP8 en pipelines de voz: sirve como referencia para medir el impacto de FP8 weight-only en latencia y calidad de respuesta de voz frente al export BF16.
- Despliegue de demostraciones de voz full-duplex: al requerir un export completo de SGLang-Omni y la integración de AmphionLive, es adecuado para entornos controlados de demo o investigación más que para producción abierta.

## Benchmarks y rendimiento

La model card proporciona mediciones de memoria GPU, no benchmarks de calidad:

| Configuracion | Memoria GPU pico |
|---|---|
| Este checkpoint FP8, orden de etapas por defecto, 24 GiB disponibles | 22,83 GiB (1.195 MiB libres en el pico) |
| Export BF16 cuantizado a FP8 durante la carga, 24 GiB disponibles | Out of memory al cargar el Thinker |
| Export BF16 cuantizado a FP8 durante la carga, A100 sin restriccion | 28,09 GiB |

La prueba se realizó en una A100-SXM4-80GB con Marlin weight-only FP8, una sesión, las tres etapas en la misma GPU y 10 pasos ODE del Talker. Las fracciones de etapa se escalaron a 0,03028251 (Perception), 0,16655382 (Thinker) y 0,07570628 (Talker) para respetar los presupuestos de 24 GiB. La comparación usó el export V4.3 9B step-14.000 de SGLang. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,83 GiB de pico en la configuración de una llamada con 24 GiB disponibles; el export BF16 cuantizado en carga necesita 28,09 GiB en una A100 sin restricción.
- GPU recomendadas: A100-SXM4-80GB (probada); se requiere una GPU con al menos 24 GiB disponibles para el checkpoint FP8 en la configuración documentada.
- GPU consumer: no se documenta compatibilidad con GPUs consumer; el requisito de 24 GiB deja fuera a la mayoría de tarjetas de consumo, y no se confirma funcionamiento en ellas.
- Opciones de despliegue: SGLang-Omni con la integración de AmphionLive (repositorio de acceso controlado), configuración `quantization: fp8` y `max_sessions: 1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la prueba, una pregunta hablada de 3,33 segundos produjo 1,92 segundos de PCM a 48 kHz y la respuesta se completó; no se proporcionan cifras de throughput ni latencia media.
- Nota: el arranque en frío requiere un timeout extendido (`SGLANG_OMNI_STARTUP_TIMEOUT=2400`) por la compilación de kernels Marlin en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B-FP8 | 8.953.803.264 | no disponible | FP8 E4M3FN weight-only | Apache 2.0 (backbone MIT) | Hugging Face; requiere integracion SGLang-Omni de acceso controlado |
| AmphionLive-1.0-9B (BF16) | 8.953.803.264 | no disponible | BF16 | Apache 2.0 (backbone MIT) | Hugging Face; export completo SGLang-Omni |
| Xiaomi MiMo-V2.6-Distill-Qwen-9B | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no es autónomo: requiere un export completo de 9B de SGLang-Omni (encoder de streaming, Talker y referencias de voz) y la integración de AmphionLive, que se encuentra en un repositorio de acceso controlado.
- La cuantización solo cubre el Thinker; el resto de etapas mantienen su precisión original, por lo que el ahorro de memoria es parcial.
- La prueba documentada cubre una única locución en Ampere; el cómputo FP8 nativo en otras arquitecturas, las llamadas concurrentes y los benchmarks de calidad más amplios aún no se han evaluado.
- La configuración documentada limita a una sesión (`max_sessions: 1`), lo que restringe el uso en producción multiusuario.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El backbone MiMo y la plantilla de chat están bajo MIT, no Apache 2.0; es necesario revisar ambos archivos de licencia para uso comercial.
- El arranque en frío puede tardar por la compilación de kernels Marlin en A100; se debe ajustar el timeout en despliegues automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Modelo base BF16: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Revision del export BF16 fuente: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/2c529ffd7d18c0dff8442f2b7ecd6263fee15501
- Modelo de origen MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
