# MATLOWAI/chimera-moss-l7-prosody-probe-d10

## Resumen

Chimera D10 / D10-v2 es una sonda lineal de prosodia y paralingüística de 3,15 MiB desarrollada por MATLOWAI, diseñada para extraer señales de tono, sarcasmo, urgencia o susurro directamente de audio `.wav` de 16 kHz. No es un modelo de lenguaje generativo: es un clasificador multi-etapa que lee representaciones internas de cuatro capas de `MOSS-Audio-8B-Instruct` (Apache-2.0) y emite una etiqueta textual `[VOCAL_DELIVERY: ...]` que puede consumir cualquier LLM de texto aguas abajo.

La propuesta técnica es un "oído" de prosodia que permite a un LLM de texto acceder a información paralingüística que las transcripciones pierden, sin modificar los pesos del LLM y con una deriva KL nula (`0.000000`) sobre habla neutra. Utiliza una técnica denominada Reverse-REAP con α=0 para mantener silencio estricto en tono calmado (0/6 falsos positivos en calma).

Su relevancia radica en que ofrece una alternativa de bajo coste (3,15 MiB) a pipelines cascados de ASR + clasificador de emoción, con precisión reportada de 83,33% (20/24) en validación leave-one-out y 0,9583 de Macro-AUROC, además de generalización a salas reverberantes (93,8% con RT60 hasta 0,65 s) y consistencia cruzada de género (AUROC 0,8692).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal multi-etapa sobre features de 4 vistas de MOSS-Audio-8B-Instruct (encoder L32 + capas L2, L7, L15) |
| Parametros totales | 826.390 (metadatos del Hub); tamaño del repo 3,15 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa frames de audio de 28 ms) |
| Tipos de cuantizacion | No disponible (pesos en float32 en `model.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cargable con `safetensors.numpy.load_file`) |

## Arquitectura y entrenamiento

La sonda D10-v2 fusiona cuatro etapas complementarias de `MOSS-Audio-8B-Instruct`: el encoder de audio en su capa 32 y las capas internas L2, L7 y L15. El análisis del autor indica que la capa L7 aislada permanece muy acoplada a la entrada (`mean cos(H[L7], H[L0]) = 0.9722`), lo que limitaba a D10-v1 a un 75,0% de precisión (0,9005 AUROC). La fusión multi-etapa con Reverse-REAP (α=0) eleva la precisión a 83,33% (20/24) en leave-one-out anidado y 0,9583 Macro-AUROC.

El entrenamiento y la evaluación se realizaron sobre audio real sin fugas (leak-free), con controles ciegos y aleatorizados que arrojan 0% de línea base frente al +77,8 pp de mejora en afecto en vivo (p = 1,22e-4). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación principal es el mecanismo Reverse-REAP con α=0, que fuerza salida vacía en habla calmada y garantiza `KL = 0.000000` sobre tono neutro, evitando inyectar ruido en el LLM de texto aguas abajo.

## Capacidades

- Clasificación de tono paralingüístico: distingue urgente, sarcástico, susurrado y calmado a partir de audio crudo.
- Emisión de etiquetas `[VOCAL_DELIVERY: ...]` consumibles por cualquier LLM de texto (Qwen4-35B, Gemma-4-12B/31B, etc.).
- Silencio estricto en habla neutra: 0/6 falsos positivos en calma con deriva KL exacta de 0,000000.
- Generalización a salas reverberantes: 93,8% con RT60 hasta 0,65 s mediante comprobación de micrófono de 3 segundos (D10-v3, sin reentrenamiento).
- Consistencia cruzada de género (2M+2F): AUROC 0,8692 (p = 0,0001).
- Inferencia en 28 ms por frame de audio de 16 kHz.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües propias; esas funciones residen en el LLM de texto aguas abajo.

## Casos de uso

- Atención al cliente automatizada: la sonda detecta urgencia o frustración en la voz del cliente y la etiqueta `[VOCAL_DELIVERY: urgent]` se inyecta en el prompt del LLM de texto, que ajusta su respuesta sin necesidad de un ASR intermedio ni de reentrenar el modelo.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción enriquecida con marcas de prosodia (sarcasmo, susurro) para que el texto refleje la intención real del hablante.
- Análisis de llamadas de emergencia: detección de tono de pánico o susurro en tiempo real (28 ms por frame) para priorizar colas de atención o activar protocolos.
- Moderación de contenido en audio: identificación de tono agresivo o sarcástico en grabaciones de usuario antes de publicar, con falsos positivos nulos en calma.
- Asistentes de voz en entornos ruidosos: la comprobación de micrófono de 3 segundos permite calibrar la sonda en salas con reverberación (RT60 hasta 0,65 s) sin reentrenamiento.
- Investigación en paralingüística: herramienta ligera (3,15 MiB) para anotar corpus de audio con etiquetas de entrega vocal sin coste de GPU de inferencia de un LLM completo.
- Integración en pipelines de agentes conversacionales: la etiqueta de prosodia se antepone al prompt del LLM de texto, mejorando la coherencia entre lo que se dice y cómo se dice en diálogos multi-turno.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión leave-one-out anidado | 83,33% (20/24) |
| Macro-AUROC | 0,9583 |
| Falsos positivos en calma (FAR) | 0/6 (KL = 0,000000) |
| Mejora de afecto en vivo | +77,8 pp (p = 1,22e-4) |
| Generalización en sala reverberante (RT60 ≤ 0,65 s) | 93,8% |
| Consistencia cruzada de género (2M+2F) | AUROC 0,8692 (p = 0,0001) |
| D10-v1 (L7 aislada, referencia) | 75,0% / 0,9005 AUROC |
| Proyector Audio-KV tag-free [L2,L7,L15] sobre Qwen4-35B-A3B | 70,83% / 0,9051 AUROC en para24; 56,25% / 0,7552 AUROC en ood_vctk16 |
| Latencia por frame | 28 ms |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para la sonda (3,15 MiB de pesos) más la memoria necesaria para ejecutar `MOSS-Audio-8B-Instruct` como extractor de features.
- GPU recomendadas: cualquier GPU consumer con suficiente VRAM para el modelo base MOSS-Audio-8B (RTX 3090/4090 en cuantización adecuada); la sonda en sí se ejecuta en CPU con NumPy.
- Cabe en GPU consumer: sí, siempre que el modelo base de extracción quepa en VRAM.
- Opciones de despliegue: carga directa con `safetensors.numpy.load_file` y forward NumPy (documentado en el quickstart); integración en KVDeck (`matlowai/KVDeck`) y `matlowai/hyperflare-inference`.
- Latencia y throughput: 28 ms por frame de audio; no se reportan cifras de throughput global.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Chimera D10-v2 (este) | Sonda lineal de prosodia | 826.390 | No disponible (frames 28 ms) | 83,33% LOO, 0,9583 AUROC | Apache-2.0 |
| D10-v1 (L7 aislada) | Sonda lineal de prosodia | No disponible | No disponible | 75,0%, 0,9005 AUROC | Apache-2.0 |
| Proyector Audio-KV tag-free [L2,L7,L15] | Proyector causal sobre Qwen4-35B-A3B | 911,62 KB | No disponible | 70,83% / 0,9051 AUROC (para24) | Apache-2.0 |
| PlatoEar (MOSS-0.6B → Qwen4-35B) | Adaptador de audio a LLM | 52 MB | No disponible | 87,50%–93,75% C2a QA | Apache-2.0 |

## Limitaciones y advertencias

- La sonda solo clasifica tono paralingüístico; no genera texto ni razona por sí misma, por lo que depende de un LLM de texto aguas abajo para cualquier tarea generativa.
- El rendimiento reportado (83,33% en 24 muestras) se basa en un conjunto de evaluación pequeño; la varianza estadística puede ser significativa en producción.
- La generalización a salas reverberantes requiere una comprobación de micrófono de 3 segundos al inicio de cada sesión (D10-v3); sin ella, el rendimiento puede degradarse.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- El uso comercial está permitido por la licencia Apache-2.0, pero el modelo base `MOSS-Audio-8B-Instruct` debe verificarse por separado.
- La etiqueta `[VOCAL_DELIVERY: ...]` inyectada en el prompt del LLM puede ser ignorada o malinterpretada por modelos de texto poco alineados; se recomienda validar el comportamiento aguas abajo.
- El proyecto se encuentra en fase alpha (etiqueta "Alpha Direct Neural Audio Organ"), con repositorios referenciados en commits concretos (`a2a6e9f`, `bac220a1`), lo que implica posible inestabilidad de API.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/chimera-moss-l7-prosody-probe-d10
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Repositorio hyperflare-inference: https://github.com/matlowai/hyperflare-inference
- PlatoEar (MOSS-0.6B → Qwen4-35B): https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Adaptador QSA self-gated para Qwen4-35B: https://huggingface.co/MATLOWAI/chimera-qsa-self-gated-adapter-qwen4-35b
- Vídeo de demostración (emotion carry): https://huggingface.co/MATLOWAI/chimera-moss-l7-prosody-probe-d10/resolve/main/assets/card2_single_kv_emotion_cure.mp4
- Vídeo de demostración (acting mouth): https://huggingface.co/MATLOWAI/chimera-moss-l7-prosody-probe-d10/resolve/main/assets/card1_h3_32x32_vs_moss_acting.mp4
