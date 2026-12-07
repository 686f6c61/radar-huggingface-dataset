# kalia-lm/kalia-v031

## Resumen

KALIA v0.3.1 es un modelo de lenguaje de 57.856.256 parámetros publicado por kalia-lm, entrenado desde cero y distribuido como una fusión en el espacio de pesos (*model soup*) de dos checkpoints previos: v0.2.0 y v0.3.0. No introduce arquitectura nueva ni entrenamiento adicional: aplica la combinación `theta_v031 = 0.30 * theta_v020 + 0.70 * theta_v030` tensor a tensor sobre dos checkpoints que, al ser v0.3.0 una continuación de v0.2.0, se sitúan sobre una trayectoria de entrenamiento conectada.

El objetivo declarado es recuperar parte de una regresión en la selección de checkpoint de v0.3.0: el mejor checkpoint intermedio de validación (2,7255 de pérdida en el paso 6.500) se sobrescribió y el checkpoint final (paso 6.770) quedó en 2,7743. La fusión alcanza 2,7579 sin coste de entrenamiento. El modelo es un decoder-only pre-norm con RMSNorm, SwiGLU, RoPE, QK-Norm y soft-cap de logits, contexto de 1.024 tokens y vocabulario GPT-2 BPE de 50.257 entradas.

Es relevante como ejemplo reproducible de recuperación de checkpoints mediante *weight merging* en modelos pequeños entrenados from scratch con el optimizador Muon, y como base de continuación de texto en inglés con fines de investigación. No es un modelo de instrucciones ni compite en la categoría de LLM de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only pre-norm: RMSNorm, SwiGLU, RoPE, QK-Norm, logit soft-cap (τ = 30), embeddings atados, sin sesgos |
| Parametros totales | 57.856.256 (la model card y el repo de safetensors difieren: 83.587.840 tensores serializados por la duplicación de los embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el autor solo publica safetensors en fp32/fp16 según export; no se documentan GGUF ni otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo PyTorch; también `best_merged.pt` en el repositorio de origen) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only pre-norm con 10 capas, 8 cabezas de atención, dimensión de modelo 512, vocabulario de 50.257 tokens (GPT-2 BPE) y embeddings de entrada/salida atados. Incorpora RMSNorm, activación SwiGLU, RoPE para posiciones, QK-Norm en las proyecciones query/key y un soft-cap sobre los logits con τ = 30. No usa sesgos en las capas lineales. El contexto máximo es de 1.024 tokens.

El checkpoint base (v0.3.0) se entrenó con 2.000 pasos de actualización sobre el corpus de 2,4B tokens de v0.2.0, sin replay, con recalentamiento coseno y semilla 1401, acumulando 3.550 millones de tokens vistos (1,42 épocas). La mezcla de datos es 60% FineWeb-Edu deduplicado, 20% TinyStories, 15% Cosmopedia v2 y 5% código Python de codeparrot-clean. El optimizador es Muon (Newton-Schulz) para las matrices ocultas y AdamW para embeddings, cabeza y normas. La versión v0.3.1 no entrena: fusiona v0.2.0 (30%) y v0.3.0 (70%) tensor a tensor, heredando contador de pasos, tokens y estado del optimizador de v0.3.0.

## Capacidades

- Generación de texto en inglés por continuación de prefijo (modelo base, sin ajuste de instrucciones).
- Continuación de narrativa breve y cuentos, favorecida por el 20% de TinyStories en la mezcla.
- Generación de texto expositivo y de estilo enciclopédico gracias al componente Cosmopedia.
- Generación de código Python sencillo, por el 5% de codeparrot-clean.
- Razonamiento de sentido común limitado, medido en tareas como PIQA, HellaSwag y WinoGrande.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso agéntico.
- No soporta visión, audio ni modo de pensamiento.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Continuación de cuentos infantiles: el modelo puede completar prefijos narrativos del estilo TinyStories con coherencia local, aprovechando que el 20% de su corpus son historias sintéticas de estructura simple.
- Generación de texto de relleno para pruebas de pipelines: sirve como modelo de sustitución barato en tests de integración de servidores de inferencia compatibles con OpenAI, dado su reducido tamaño y su endpoint de completions.
- Investigación sobre *model soups* y merging de pesos: es un caso reproducible de fusión lineal de checkpoints sobre una trayectoria conectada, con métricas de validación y sonda de retención publicadas.
- Estudio de optimizadores alternativos: permite analizar el comportamiento de Muon frente a AdamW en un régimen de 58M parámetros y 3,55B tokens.
- Enseñanza y demostración de entrenamiento from scratch: la receta completa (datos, semilla, pasos, mezcla) está documentada y el checkpoint es pequeño (0,3 GB), lo que facilita reproducirlo en un solo equipo.
- Generación de código Python de baja complejidad en entornos controlados: puede producir fragmentos cortos de script, aunque sin garantías de corrección.
- Baseline para evaluación de modelos pequeños en tareas de sentido común (ARC-Easy, HellaSwag, PIQA, WinoGrande, LAMBADA) con lm-evaluation-harness 0.4.9.

## Benchmarks y rendimiento

Pérdida determinista en held-out: 100 lotes × 8 secuencias × 1.024 tokens = 819.200 tokens, semilla 1234.

| Modelo | Val loss | bpB |
|---|---:|---:|
| v0.2.0 | 2,8248 | 0,9244 |
| v0.3.0 | 2,7743 | 0,9070 |
| v0.3.1 | 2,7579 | 0,9016 |

Precisión zero-shot con lm-evaluation-harness 0.4.9, 0-shot, 2.000 muestras por tarea (error estándar aproximado de 1,0–1,4 puntos porcentuales):

| Tarea | v0.2.0 | v0.3.0 | v0.3.1 | Δ vs v0.3.0 |
|---|---:|---:|---:|---:|
| ARC-Easy | 46,40 | 47,55 | 48,00 | +0,45 |
| HellaSwag | 35,60 | 37,20 | 37,65 | +0,45 |
| LAMBADA | 23,90 | 26,30 | 27,00 | +0,70 |
| PIQA | 61,37 | 61,59 | 61,97 | +0,38 |
| WinoGrande | 50,75 | 51,30 | 52,25 | +0,95 |

Sonda de retención CL-0: v0.2.0 2,798875; v0.3.0 2,756648; v0.3.1 2,740949 (mejora de 0,0157 frente a v0.3.0).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (≈232 MB de pesos a 58M parámetros), alrededor de 120 MB en fp16 y menos de 70 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer con más de 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en GPU consumer (GTX 1650, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: el autor proporciona `serve_kalia.py` con endpoint compatible con OpenAI; al ser un transformer estándar en safetensors, es convertible a llama.cpp, Ollama o vLLM, aunque el autor no documenta estas rutas.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| KALIA v0.3.1 | 57,9M | 1.024 | Apache-2.0 | Base, inglés, sin instrucciones; fusión de pesos |
| KALIA v0.3.0 | 57,9M | 1.024 | Apache-2.0 | Checkpoint base previo; val 2,7743 |
| KALIA v0.2.0 | 57,9M | 1.024 | Apache-2.0 | Checkpoint anterior; val 2,8248 |
| TinyStories-33M (Eldan et al.) | ≈33M | 512 | Modelo de investigación | Referencia del corpus TinyStories; no disponible comparación directa de benchmarks en esta ficha |

No se dispone de datos comparativos con modelos de la misma categoría (SmolLM-135M, Pythia-70M, GPT-2 small) en la información proporcionada; la comparación se limita a las versiones previas del propio modelo.

## Limitaciones y advertencias

- Es una fusión en el espacio de pesos, no un resultado arquitectónico: no introduce ningún mecanismo nuevo.
- Las ganancias en benchmarks son modestas (entre 0,38 y 0,95 puntos, todas por debajo de 2σ); solo la pérdida de validación y la sonda CL-0 son resultados sólidos.
- Con 58M parámetros y 1.024 tokens de contexto, no es un LLM de frontera ni apto para tareas complejas de razonamiento.
- No tiene ajuste de instrucciones: no responde a formato conversacional ni a instrucciones directas de forma fiable.
- Solo inglés; otros idiomas y dominios quedan fuera de alcance.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas por el tamaño reducido y el contexto corto.
- La fusión no corrige la causa raíz (no guardar el mejor checkpoint durante el entrenamiento); es una recuperación de coste cero.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- El repo de safetensors declara 83.587.840 parámetros por la duplicación de los embeddings atados en el export; el modelo instanciado comparte esos pesos y tiene 57.856.256 parámetros reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalia-lm/kalia-v031
- Repositorio de código: https://github.com/subhajitlucky/kalia
- Guía de serving: https://github.com/subhajitlucky/kalia/blob/main/docs/serve/README.md
- Release anterior v0.1.2: https://huggingface.co/kalia-lm/kalia-v012
- Release anterior v0.2.0: https://huggingface.co/kalia-lm/kalia-v020
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
