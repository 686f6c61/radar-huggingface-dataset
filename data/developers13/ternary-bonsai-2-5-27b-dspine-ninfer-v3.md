# Developers13/Ternary-Bonsai-2.5-27B-DSpine-NInfer-v3

## Resumen

Ternary-Bonsai-2.5-27B-DSpine-NInfer-v3 es un modelo borrador (draft model) para decodificación especulativa, desarrollado por el usuario Developers13 y publicado en Hugging Face. No es un modelo de lenguaje completo, sino un drafter DSpine de 5 capas destilado específicamente contra el modelo ternario PrismML Ternary Bonsai 2.5 27B (PTQ1_0), que a su vez deriva de tencent/Qwen3.8-27B-DSpine-b16. Su función es acelerar la inferencia del modelo grande prediciendo tokens que el modelo principal verifica en paralelo.

El problema que resuelve es concreto: los pesos ternarios de Bonsai 2.5 27B (1,75 bpw en base Hadamard por bloques) provocan una deriva de activaciones respecto a Qwen3.8-27B denso, de modo que un drafter genérico como tencent/Qwen3.8-27B-DSpine-b16 cae a una tasa de aceptación del 12,9-19,0 % en texto general. Este drafter, destilado directamente sobre Bonsai 2.5 27B a 4K de contexto con QAT LSQ, recupera aceptación útil y permite ejecutar 116K de contexto más MTP adaptativo en una GPU de 12 GB.

La relevancia actual está en que habilita decodificación especulativa de alto rendimiento en hardware de consumo: según el autor, alcanza 107,57 tok/s en SPEED-Bench frente a 100,04 tok/s del MTP3 integrado (+7,5 %), y 228,09 tok/s en tool calling SWE con `--draft-tokens 7` (+58,3 %). Se distribuye en formato propietario `.ninfer` para el runtime NInfer-all v3, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpine (drafter de decodificacion especulativa), 5 capas, con proyecciones MLP y atencion cuantizadas; destilado contra profesor ternario |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 116.032 tokens en el escenario de referencia (entrenado a max_seq_len=4096) |
| Tipos de cuantizacion | Q4/Q8 mixta: `q4_g64_fp16` en MLP, `q8_g32_fp16` en atencion y proyecciones, `bf16` en normas y bridges; variante q8 completa (`q8_g32_fp16` + `bf16`) |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (runtime NInfer-all v3); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo es un drafter DSpine de 5 capas concebido para decodificación especulativa, no un transformer generativo completo. Se entrena contra el profesor ternario `lsq_r3_600_gdn32` (Ternary Bonsai 2.5 27B en PTQ1_0) mediante truncamiento de pérdida Spec-AUF, destilación KL Top-20 y 600 pasos de QAT LSQ con escalas aprendibles por fila en grupos de 64 aplicadas a las 15 proyecciones MLP. La ronda 3 (`r3-q4mid`) es la recomendada por el autor y sustituye a las rondas 2 anteriores.

El layout de cuantización mezcla precisión: las proyecciones MLP (`gate`, `up`, `down`) van en `q4_g64_fp16`, mientras que `feature_projection`, `attention/query` y `attention/output` van en `q8_g32_fp16`, con normas y bridges en `bf16`. El resultado pesa 1,61 GiB en disco y en VRAM de pesos en runtime para la variante recomendada. La motivación del entrenamiento dedicado es la deriva de activaciones del modelo ternario: un drafter Qwen3.8 zero-shot solo acepta entre el 12,9 % y el 19,0 % en texto general, y además consume 2,27 GiB, lo que impide combinar MTP adaptativo con caché KV de 116K en GPUs de 12 GB.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Ternary Bonsai 2.5 27B (no genera texto de forma autónoma).
- Aceleración de decodificación verificada por el modelo principal, con tasas de aceptación optimizadas mediante destilación específica.
- Soporte de MTP adaptativo (`--adaptive-mtp`) junto con ventana de contexto de 116K en GPUs de 12 GB.
- Rendimiento medido en tool calling de tipo SWE (3 probes) y en conversación multirretorno (SPEED-Bench qualitative_s60).
- Capacidades multilingües limitadas a en, zh, ru según la model card.
- No soporta visión, audio ni tool calling por sí mismo; esas capacidades pertenecen al modelo principal.

## Casos de uso

- Aceleración de agentes de código en producción: el drafter eleva el throughput de tool calling SWE a 228,09 tok/s con `--draft-tokens 7` (+58,3 % frente a MTP3), lo que reduce la latencia percibida en pipelines de edición y ejecución de parches.
- Despliegue en GPU de consumo: con 1,61 GiB de pesos permite ejecutar Bonsai 2.5 27B con 116K de contexto y MTP adaptativo en una RTX 4070 de 12 GB, dejando 1,21 GiB de VRAM libre.
- Servicio de chat de largo contexto: mantiene 111,10 tok/s (3,593 tok/ronda) más allá de 100K tokens, adecuado para asistentes con historial extenso o RAG de documentos largos.
- Razonamiento matemático interactivo: la categoría `math` alcanza 167,6 tok/s/user (+15,0 % frente a MTP3), útil en tutores o verificadores paso a paso.
- Generación de código en CI/CD: la categoría `coding` sube a 128,2 tok/s/user (+10,0 % frente a MTP3), apropiada para revisión automática de parches y generación de tests en pipelines.
- Documentación y atención al cliente con recuperación: la categoría `rag` llega a 169,8 tok/s/user (+8,0 % frente a MTP3), favorable para respuestas sobre base documental con contexto largo.
- Evaluación comparativa de drafters: sirve como referencia para medir aceptación especulativa sobre modelos ternarios en entornos de investigación con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

Medidos en una RTX 4070 de 12 GB con `Ternary-Bonsai-2.5-27B-PTQ1_0` a CTX=116.000, `kv-dtype=rk4v4-e8`, `--draft-tokens 7 --adaptive-mtp`, temperatura 1,0, top_p 0,95, top_k 20.

| Metrica | MTP3 integrado | R2 `r2-q4` | R2 `r2-q4mid` | R3 `r3-q4mid` (LSQ) | R3 vs. MTP3 |
|---|---:|---:|---:|---:|---:|
| Throughput cliente (tok/s) | 100,04 | 101,40 | 104,11 | 107,57 | +7,5 % |
| Decode activo medio (tok/s/user) | 118,21 | 120,23 | 123,37 | 126,93 | +7,4 % |
| Decode respuesta completa (tok/s/user) | 117,75 | 119,93 | 123,03 | 126,65 | +7,6 % |
| Latencia inter-token media (ms) | 9,00 | 8,85 | 8,64 | 8,41 | -6,6 % |
| Tiempo total de pared (s) | 517,64 | no disponible | 505,21 | 493,02 | -4,8 % |
| VRAM libre a CTX=116.000 | 1,33 GiB | 1,33 GiB | 1,21 GiB | 1,21 GiB | no aplica |

Desglose por categoría (`tok/s/user`; MTP3 → R2 `r2-q4mid` → R3 `r3-q4mid`):

| Categoria | MTP3 | R2 `r2-q4mid` | R3 `r3-q4mid` | R3 vs. MTP3 |
|---|---:|---:|---:|---:|
| math | 145,8 | 166,3 | 167,6 | +15,0 % |
| qa | 105,7 | 111,3 | 116,8 | +10,5 % |
| coding | 116,5 | 112,3 | 128,2 | +10,0 % |
| rag | 157,2 | 158,6 | 169,8 | +8,0 % |
| humanities | 86,3 | 95,4 | no disponible | no disponible |

Tool calling SWE: 228,09 tok/s con `--draft-tokens 7` (+58,3 % frente a 144,1 tok/s de MTP3) y 268,88 tok/s con `--draft-tokens 11 --adaptive-mtp` (+86,6 % frente a MTP3). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM de pesos en runtime: 1,61 GiB para `r3-q4mid` y `r2-q4mid`; 1,49 GiB para `r2-q4`; 2,27 GiB para `r2-q8`.
- GPU de referencia del autor: RTX 4070 de 12 GB, con 1,21 GiB libres a CTX=116.000 usando la variante recomendada.
- Cabe en GPU de consumo de 12 GB; la variante q8 se recomienda para GPUs de 16 GB o más.
- Despliegue mediante el runtime NInfer-all v3 (formato `.ninfer`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia inter-token media de 8,41 ms y throughput de 107,57 tok/s en el escenario de referencia.
- Demo del autor: 5.481 tokens en 35 s (154,63 tok/s) en RTX 4070 de 12 GB con la ronda 2.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (tok/s cliente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-DSpine-NInfer-v3 (R3) | Drafter DSpine 5 capas, Q4/Q8 mixta | 116K en referencia | 107,57 | apache-2.0 | Hugging Face, formato `.ninfer` |
| MTP3 integrado en Bonsai 2.5 27B | Módulo MTP nativo | 116K en referencia | 100,04 | la del modelo base | Integrado en el modelo |
| tencent/Qwen3.8-27B-DSpine-b16 | Drafter DSpine genérico | no disponible | aceptación 12,9-19,0 % sobre Bonsai | no disponible | Hugging Face |
| Variante `r2-q8` de este repo | Drafter DSpine Q8 | 116K en referencia | no disponible | apache-2.0 | Hugging Face, 2,27 GiB |

## Limitaciones y advertencias

- Es un drafter, no un modelo autónomo: requiere el modelo principal Ternary Bonsai 2.5 27B y el runtime NInfer-all v3 para funcionar.
- Entrenado a `max_seq_len=4096`; el uso a 116K depende de la verificación del modelo principal y del MTP adaptativo, no de la ventana nativa del drafter.
- Solo se declaran los idiomas en, zh, ru; el rendimiento fuera de ellos no está caracterizado.
- La aceptación depende del dominio: los datos publicados cubren math, qa, coding, rag y humanities, sin garantías fuera de esos ejes.
- El formato `.ninfer` es propietario y no hay pesos en safetensors ni GGUF en este repositorio, lo que limita la portabilidad a otros motores de inferencia.
- Los benchmarks proceden del propio autor y de una única GPU (RTX 4070 de 12 GB); no hay validación independiente.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredables del modelo base y del dataset de destilación (mlabonne/open-perfectblend).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ternario y del runtime.
- El repositorio tiene 629 descargas y 1 like en el momento de la consulta, con actualización del 6 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Developers13/Ternary-Bonsai-2.5-27B-DSpine-NInfer-v3
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Demo en vídeo: https://huggingface.co/Developers13/Ternary-Bonsai-2.5-27B-DSpine-NInfer-v3/resolve/main/assets/demo_4070.mp4
- Modelo base ternario (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base DSpine: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Dataset de destilación: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Paper referenciado (arxiv:2609.36173): https://arxiv.org/abs/2609.36173
