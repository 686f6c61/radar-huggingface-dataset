# Hooshaai/qwen-2.5-0.5b-samba-m3-wikitext2

## Resumen

`qwen-2.5-0.5b-samba-m3-wikitext2` es un checkpoint experimental publicado por Hooshaai (colectivo de investigación open source Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente 18 de sus 24 bloques de atención por el módulo `samba_m3` del registro `ATTENTION_REGISTRY` de NeuralOps. El módulo combina atención local de ventana deslizante con una componente Mamba espectral, dentro de un patrón híbrido 3:1 que conserva 6 capas de atención cuadrática completa como anclas en los índices `[3, 7, 11, 15, 19, 23]`. El objetivo es explorar alternativas subcuadráticas a la atención estándar en modelos pequeños, no ofrecer un modelo listo para producción.

El checkpoint se ha destilado en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación): tras la cirugía, la perplejidad causal en zero-shot era de 2553,41 y bajó a 219,15 tras 49 pasos de destilación de conocimiento por capas (MSE y similitud coseno sobre estados ocultos). El repositorio solo contiene los pesos de atención (`attention_weights.safetensors`, 143,49 MB) y requiere reconstruir el modelo base Qwen2.5-0.5B y aplicar la cirugía antes de cargarlos. La licencia es MIT y el único idioma declarado es inglés.

Su relevancia es metodológica: documenta de forma reproducible una topología de sustitución de atención, la telemetría de recuperación tras la cirugía y el contrato del adaptador (`QwenAttentionAdapter` con 14 cabezas query, 2 KV, `head_dim=64`, `hidden_size=896` y expansión GQA 7x). Es material útil para quien investiga atención subcuadrática, no como base para aplicaciones conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con cirugía de atención híbrida 3:1 (`samba_m3`: atención local deslizante + Mamba espectral; 18/24 capas sustituidas, 6/24 capas cuadráticas ancla) |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B; no se declara recuento exacto tras la cirugía) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`; la ventana nativa de Qwen2.5-0.5B no se indica en la información proporcionada) |
| Tipos de cuantizacion | No disponible (los pesos publicados están en safetensors; la carga de ejemplo usa FP16 con parámetros maestros en FP32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, 143,49 MB); requiere `config.json` y `tokenizer.json` del repo |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (arquitectura Qwen2, 24 capas, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y aplica una cirugía de atención con patrón `hybrid_3_1`: se intercalan bloques `samba_m3` en 18 de las 24 capas mediante `QwenAttentionAdapter`, con expansión automática de cabezas KV (7x) y contrato de bypass de una sola `o_proj`. Las 6 capas restantes mantienen atención cuadrática completa como anclas. El bloque `SAMBAM3Block` declara soporte causal autorregresivo, bidireccional, cross-attention y GQA nativo, con operador de atención personalizado; no declara soporte RoPE.

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2, con `seq_len=512`, `grad_accum=4` y `topk=64`. La etapa 1 (alineación con backbone congelado) ejecutó 15 pasos en 55,5 s con el `lm_head` puenteado, usando MSE y coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecutó 34 pasos en 127,0 s con peso 0,50. En total, 49 pasos y 182,9 s, con un pico de VRAM de 15 875 MB en autocast FP16 y parámetros maestros del estudiante en FP32. La perplejidad causal de validación pasó de 2553,41 (baseline post-cirugía en zero-shot) a 219,15, un delta de -2334,26.

## Capacidades

- Generación de texto causal autorregresiva en inglés, con soporte declarado para modo bidireccional y cross-attention a nivel de bloque.
- Soporte nativo de GQA en el módulo de atención sustituido.
- Operador de atención personalizado (`is_custom_attention`) con atención local de ventana deslizante combinada con Mamba espectral.
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o reconstruyendo manualmente el modelo base y aplicando `apply_qwen_attention_surgery`.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible; solo inglés declarado.

## Casos de uso

- Investigación en atención subcuadrática: reproducir la cirugía `hybrid_3_1` sobre Qwen2.5-0.5B y comparar la perplejidad en WikiText-2 frente a la atención cuadrática original; el repo documenta el baseline post-cirugía (2553,41) y el resultado tras destilación (219,15) para que la comparación sea trazable.
- Validación de módulos del registro NeuralOps: usar el checkpoint como banco de pruebas para verificar el contrato de `QwenAttentionAdapter` (expansión GQA 7x, bypass de `o_proj`) antes de integrar `samba_m3` en modelos mayores.
- Estudio de destilación de conocimiento por capas: el repositorio publica la telemetría de las dos etapas (pasos, tiempos, pesos de MSE/coseno, pico de VRAM), lo que permite replicar o ajustar el protocolo en un entorno de una sola GPU.
- Experimentos de eficiencia de memoria en GPUs de gama media: con un pico de 15 875 MB durante el entrenamiento en FP16 y pesos de 143,49 MB, el flujo completo cabe en tarjetas de 16-24 GB, útil para laboratorios con recursos limitados.
- Evaluación de perplejidad como métrica de recuperación tras cirugía: el par baseline/resultado sirve para medir cuánto daño introduce una sustitución de atención y cuánto recupera la destilación en un modelo de 0,5B.
- Docencia y divulgación técnica: ejemplo autocontenido de sustitución modular de bloques de atención en un transformer real, con código de carga y métricas verificables.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validación) | Perplejidad | 219,15 | Resultado final tras destilación en dos etapas |
| WikiText-2 (baseline post-cirugía, zero-shot) | Perplejidad | 2553,41 | Antes de la destilación |
| Delta de perplejidad | Diferencia | -2334,26 | Recuperación tras 49 pasos de KD |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; con pesos de 143,49 MB en safetensors y modelo base de 0,5B en FP16, la huella esperada es de aproximadamente 1-2 GB, aunque el autor no lo declara.
- VRAM para entrenamiento/destilación: pico de 15 875 MB en autocast FP16 con parámetros maestros en FP32.
- GPU recomendadas: no disponibles; el pico de entrenamiento de ~16 GB sugiere tarjetas de 16 GB o superiores (RTX 4080/4090, A100, H100) para reproducir la destilación.
- GPU de consumo: no se confirma compatibilidad explícita; la inferencia de un modelo de 0,5B en FP16 debería caber en GPUs de consumo con 8 GB o más, pero no está verificado en la información proporcionada.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o reconstrucción manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el operador de atención personalizado probablemente impida su uso directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-samba-m3-wikitext2` | 0,5B | No disponible | 219,15 (validación) | MIT | Hugging Face (73 descargas, 0 likes) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face |
| Alternativas de 0,5B con atención subcuadrática | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al baseline post-cirugía del propio repo (2553,41 → 219,15). No se dispone de perplejidad de referencia del Qwen2.5-0.5B original en la información proporcionada, por lo que no se puede afirmar cuánto se aleja el checkpoint destilado del modelo base.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: no es un modelo listo para producción ni para conversación; el pipeline declarado es `text-generation` pero el entrenamiento se limita a WikiText-2 en inglés.
- Solo se publican los pesos de atención; es obligatorio descargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía antes de cargar `attention_weights.safetensors`, lo que añade fragilidad al despliegue.
- Perplejidad de 219,15 en WikiText-2: es un valor alto para un modelo de 0,5B, coherente con un proceso de recuperación parcial tras la cirugía; no hay garantía de calidad en generación abierta.
- Sesgos: no se documentan análisis de sesgo; al entrenarse solo con WikiText-2, el modelo puede reflejar los sesgos del corpus y degradarse fuera de ese dominio.
- Riesgo de alucinación: no evaluado; no hay benchmarks de fidelidad ni de instrucciones.
- Limitación de idioma: solo inglés declarado; no se garantiza comportamiento en castellano.
- Limitación de contexto: el entrenamiento usó `seq_len=512` y no se declara la ventana efectiva tras la cirugía; no se recomienda asumir el contexto nativo de Qwen2.5-0.5B.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- Dependencia de código externo: requiere el repositorio NeuralOps (`apply_qwen_attention_surgery`, `neuralops.hub`) y el módulo `samba_m3`; sin ellos los pesos no son utilizables.
- Inconsistencia de identificador: la model card cita el repo como `tahamajs/qwen-2.5-0.5b-samba-m3-wikitext2` mientras que el ID de Hugging Face es `Hooshaai/qwen-2.5-0.5b-samba-m3-wikitext2`; conviene verificar cuál resuelve correctamente.
- Métricas no verificadas: el `model-index` marca la perplejidad como `verified: false`; los resultados son declarados por el autor.
- Divulgación de uso de IA: la model card indica que la documentación y el formato contaron con asistencia de IA (`AIP-2`, TM-AIP v1.1).

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-samba-m3-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
