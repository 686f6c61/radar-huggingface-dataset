# IndexTeam/Index-Translate-omni-2B

## Resumen

Index-Translate-Omni 2B es un modelo multimodal de traducción desarrollado por IndexTeam, construido sobre la arquitectura Qwen3-Omni-MoE. Forma parte de la familia Index-Translate y amplía las capacidades de traducción de texto con reconocimiento automático de voz, traducción de voz bidireccional chino-inglés y traducción de imágenes. El modelo está diseñado para resolver tareas de traducción con restricciones de terminología y formato, cubriendo múltiples modalidades de entrada en un único checkpoint de aproximadamente 2B de parámetros.

El modelo se presenta como la variante "omni" de menor tamaño de la familia, junto a versiones de 9B y 35BA3B. Su relevancia radica en que unifica traducción de texto, ASR y traducción de imagen en un solo modelo con un encoder de audio compartido, lo que simplifica los pipelines de traducción multimodal. Los resultados publicados muestran que la variante Omni iguala a la variante de texto pura en las tareas de traducción textual, añadiendo capacidades de voz e imagen sin degradar el rendimiento base.

La información disponible sobre el modelo es limitada: la model card se centra en resultados de evaluación y no detalla la composición del dataset de entrenamiento ni los hiperparámetros. La licencia no está especificada en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni-MoE (tag `qwen3_omni_moe`) |
| Parametros totales | 2B (según denominación del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch |
| Tamano del repo | 7.4 GB |
| Pipeline | translation |
| Modalidades | texto, imagen, audio |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-Omni-MoE, según la etiqueta de arquitectura declarada por el autor. Se trata de un modelo multimodal que integra procesamiento de texto, imagen y audio. La model card menciona que la variante 35BA3B utiliza "un encoder de audio y conector compartidos para las cuatro tareas" (ASR chino, ASR inglés, traducción inglés-chino y traducción chino-inglés), lo que sugiere que la familia Omni emplea un diseño con encoder de audio común integrado en la arquitectura base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que los resultados de benchmarks de texto proceden de los benchmarks publicados de la familia Index-Translate, y que las puntuaciones de imagen comparan cada modelo Omni con su baseline Qwen3.5 correspondiente en subconjuntos emparejados. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción de texto multilingüe con soporte de restricciones de terminología y formato (instrucciones de traducción).
- Reconocimiento automático de voz (ASR) en chino e inglés.
- Traducción de voz bidireccional chino-inglés.
- Traducción de imágenes (image-to-text): extracción y traducción de texto presente en imágenes.
- Procesamiento multimodal combinado (texto, imagen, audio) en un único modelo.
- Seguimiento de instrucciones de traducción con métricas específicas de calidad e IFscore.
- Soporte de formato de traducción con restricciones (IFMTBench).
- Idiomas: chino e inglés (bidireccional).

## Casos de uso

- Traducción de documentación técnica chino-inglés: el modelo permite aplicar restricciones de terminología y formato, adecuado para mantener glosarios consistentes en documentación de producto.
- Subtitulado y transcripción de audio: con ASR en chino e inglés, puede transcribir reuniones o grabaciones y generar traducciones cruzadas en un solo paso.
- Localización de interfaces y capturas de pantalla: la capacidad de traducción de imagen permite extraer y traducir texto embebido en imágenes, útil para localizar material gráfico de aplicaciones.
- Atención al cliente bilingüe: combinando ASR y traducción de voz, puede gestionar interacciones habladas entre hablantes de chino e inglés.
- Traducción de contenido audiovisual: la traducción de voz bidireccional facilita doblaje o subtitulado automático entre ambos idiomas.
- Procesamiento de documentos escaneados: la traducción de imagen permite digitalizar y traducir documentos con texto renderizado, como formularios o folletos.
- Evaluación de calidad de traducción con restricciones: el soporte de IFMTBench e instrucciones de formato lo hace adecuado para pipelines que requieren cumplimiento estricto de plantillas.

## Benchmarks y rendimiento

Traducción de texto (métricas COMET22 y juez):

| Modelo | FLORES COMET22 ↑ | WMT24++ COMET22 ↑ | WMT26 Judge ↑ | MEME ↑ |
|---|---:|---:|---:|---:|
| Index-Translate-Omni 2B | 0.8655 | 0.8489 | 60.26 | 0.6443 |
| Index-Translate 2B | 0.8655 | 0.8489 | 60.26 | 0.6443 |
| Index-Translate-Omni 9B | 0.8789 | 0.8601 | 75.35 | 0.7387 |
| Index-Translate-Omni 35BA3B | 0.8795 | 0.8593 | 78.01 | 0.7405 |

Seguimiento de instrucciones:

| Modelo | instTrans Quality / IFscore ↑ | instTrans_minor Quality / IFscore ↑ / Off-target ↓ | IFMTBench XCOMET-XXL / IFscore ↑ |
|---|---:|---:|---:|
| Index-Translate-Omni 2B | 0.5391 / 0.7569 | 0.3050 / 0.6586 / 3.97% | 0.7712 / 0.7584 |
| Index-Translate-Omni 9B | 0.6771 / 0.8209 | 0.5222 / 0.7725 / 3.47% | 0.7957 / 0.8760 |
| Index-Translate-Omni 35BA3B | 0.6867 / 0.8371 | 0.5163 / 0.7843 / 3.62% | 0.7934 / 0.9070 |

Voz (CER en %, menor es mejor; BLEU/chrF2 mayores es mejor):

| Modelo | ASR chino CER ↓ | ASR inglés CER ↓ | Inglés → chino | Chino → inglés |
|---|---:|---:|---:|---:|
| Index-Translate-Omni 2B | 13.8113 | 34.2560 | 36.982 / 30.357 / 43.3452 | 30.747 / 51.152 / 48.0670 |
| Index-Translate-Omni 9B | 17.8917 | 14.4097 | 43.507 / 36.312 / 41.3767 | 34.656 / 55.376 / 46.3720 |
| Index-Translate-Omni 35BA3B | 13.0053 | 15.4950 | 40.074 / 32.862 / 44.8097 | 32.411 / 53.452 / 46.1700 |

Traducción de imagen (COMET22 × 100, mayor es mejor):

| Modelo | MMTIT ↑ | FLORES-rendered ↑ | Vistra ↑ |
|---|---:|---:|---:|
| Qwen3.5-2B (baseline) | 52.164 | 50.187 | 55.326 |
| Index-Translate-Omni 2B | 65.809 | 53.612 | 65.596 |
| Index-Translate-Omni 9B | 77.604 | 68.438 | 71.815 |
| Index-Translate-Omni 35BA3B | 77.011 | 69.891 | 71.482 |

Nota: los resultados de voz usan 30 muestras fijas por tarea; el número de muestras varía entre tamaños de modelo. Un caso inglés → chino alcanzó el límite de 256 tokens sin traducción de destino y se mantiene en la puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7.4 GB en safetensors, por lo que en precisión completa (bf16/fp16) se requiere aproximadamente 8-10 GB de VRAM solo para pesos, más overhead de activaciones y encoder multimodal.
- GPU recomendadas: para inferencia cómoda en fp16, una GPU con 16 GB o más (RTX 4090, A100 40GB, H100). Para cuantización a 8 bits, una GPU de 12-16 GB podría ser suficiente; a 4 bits, potencialmente 8-10 GB.
- Cabe en GPU consumer: probablemente sí en RTX 4090 (24 GB) y posiblemente en RTX 4080/3080 (16 GB) con cuantización. No confirmado en la información disponible.
- Opciones de despliegue: la model card remite a una guía de inferencia nativa (NATIVE_INFERENCE.md) y usa PyTorch. No se mencionan vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Modalidades |
|---|---|---|---|---|---|
| Index-Translate-Omni 2B | 2B | no disponible | zh, en | no disponible | texto, imagen, audio |
| Index-Translate-Omni 9B | 9B | no disponible | zh, en | no disponible | texto, imagen, audio |
| Index-Translate-Omni 35BA3B | 35B (A3B activos) | no disponible | zh, en | no disponible | texto, imagen, audio |
| Qwen3.5-2B (baseline) | 2B | no disponible | no disponible | no disponible | texto (referencia de imagen) |

En rendimiento de traducción de texto, el modelo 2B obtiene COMET22 de 0.8655 en FLORES, por debajo del 9B (0.8789) y del 35BA3B (0.8795). En traducción de imagen, el 2B (65.809 en MMTIT) supera claramente a su baseline Qwen3.5-2B (52.164). En ASR, el 2B muestra un CER en inglés notablemente peor (34.2560) que el 9B (14.4097) y el 35BA3B (15.4950), aunque su CER en chino (13.8113) es competitivo.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es un riesgo importante para producción.
- Solo soporta chino e inglés; no hay evidencia de otros idiomas.
- El CER de ASR en inglés del modelo 2B (34.2560) es muy alto en comparación con las variantes mayores, lo que limita su uso en transcripción inglesa de calidad.
- Un caso de traducción inglés → chino alcanzó el límite de 256 tokens sin generar traducción, lo que sugiere posibles truncamientos en secuencias largas.
- Los benchmarks de voz usan solo 30 muestras por tarea y el número de muestras varía entre tamaños de modelo, lo que reduce la fiabilidad comparativa.
- No se dispone de información sobre sesgos, riesgo de alucinación ni composición del dataset de entrenamiento.
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con entradas largas.
- El modelo está etiquetado como `qwen3_omni_moe`; conviene verificar la compatibilidad con toolchains de Qwen3-Omni antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/IndexTeam/Index-Translate-omni-2B
- Guía de inferencia nativa: NATIVE_INFERENCE.md (referenciada en la model card, dentro del repo)
- Benchmarks publicados de Index-Translate-9B: https://huggingface.co/IndexTeam/Index-Translate-9B#evaluation
