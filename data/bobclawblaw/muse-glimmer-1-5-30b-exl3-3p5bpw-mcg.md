# BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-3p5bpw-mcg

## Resumen

Muse-Glimmer-1.5-30B-EXL3-3p5bpw-mcg es una cuantización de precisión mixta EXL3 (3,504 bits por peso de media ponderada) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario BobClawblaw. El checkpoint ocupa 18,87 GiB repartidos en 6 shards safetensors, frente a los 65,5 GiB del modelo base en BF16, lo que supone una reducción de 3,5x. Está pensado para inferencia nativa con Metal 4 NAX en Apple Silicon y conserva en BF16 los embeddings, el `lm_head`, todas las RMSNorm y el encoder de visión ViT-G/14 de 50 capas.

El modelo base es un transformer multimodal de 30B con ventana de contexto nativa de 1.048.576 tokens, combinando atención deslizante de 2048 tokens con RoPE theta=500K (proporción 3:1) y atención completa NoPE con compuertas. La cuantización mantiene las proyecciones de atención (Q/K/V/Gate/O), `mlp.down_proj` y las capas de borde L00-L02 y L50-L51 a 4,0 bpw, y baja únicamente `mlp.gate_proj` y `mlp.up_proj` de las capas interiores L03-L49 a 3,0 bpw, con un SNR medio de reconstrucción de 20,14 dB.

Su relevancia práctica reside en que permite ejecutar un modelo multimodal de 30B con contexto de un millón de tokens en hardware Apple Silicon de gama alta (M5 Ultra), con decodificación especulativa DFlash-2 bit-exacta (0 ULP) que multiplica por 3,11 la velocidad de generación (46,4 tok/s en modo plano frente a 144,1 tok/s con el drafter oficial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (atención deslizante 2048 tokens + atención completa NoPE con compuertas, proporción 3:1), encoder de visión ViT-G/14 de 50 capas |
| Parametros totales | 10.129.552.384 (según metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 `mcg` con precisión mixta: 4,0 bpw en atención, `mlp.down_proj` y capas de borde; 3,0 bpw en `mlp.gate_proj`/`mlp.up_proj` de capas interiores; media ponderada 3,504 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (6 shards, 18,87 GiB); librería `tensorfold` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con 52 capas y un esquema de atención híbrido: tres de cada cuatro capas usan atención deslizante de 2048 tokens con RoPE theta=500K, y la restante emplea atención completa sin RoPE (NoPE) con compuertas. Esta combinación permite sostener un contexto nativo de 1.048.576 tokens sin degradar el rendimiento en ventanas cortas. El encoder de percepción es un ViT-G/14 de 50 capas con adaptador y proyección, mantenido íntegramente en BF16.

La cuantización se realizó capa por capa con el cuantizador TensorFold EXL3 v3 para Metal 4 (Viterbi TG-SRAM de 16 bits exactos, `per_group_g=true`, `block_actorder=true`, `intra_tile_weights=true`, QEP con `alpha=0.25` y `damp=0.05`) sobre 131.072 tokens de datos de calibración agenticos (128 secuencias de 1.024 tokens), en 60,1 minutos en una Apple M5 Ultra. Los SNR medios por tipo de proyección van de 20,77 dB (`self_attn.o_proj`) a 21,60 dB (`self_attn.q_proj`) en las capas a 4 bpw, y de 16,05-16,06 dB en las proyecciones Gate/Up a 3 bpw. Los vectores compartidos `suh` son bit-idénticos, lo que permite kernels fusionados QKVG (`k4`) y Gate+Up (`k3`/`k4`) en Metal 4 NAX.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Procesamiento de visión y vídeo con el encoder ViT-G/14 en BF16 (soporte de PDF con visión según la receta de verificación).
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa DFlash-2 bit-exacta (0 ULP) con el drafter oficial `Muse-Glimmer-1.5-30B-assistant`, con 0/64 discrepancias verificadas.
- Razonamiento con modo de pensamiento (etiquetas think), evaluado con 10/10 en Logic tanto con y sin modo thinking.
- Capacidades matemáticas: 49/50 (98,0%) en GSM8K-50.
- Conocimiento general: 47/57 (82,5%) en MMLU-57.
- Generación de código y texto estructurado (220,2 tok/s en dominio estructurado, 140,3 tok/s en código, 4/4 EXACT).
- Uso agentico: la prueba Agentic Hermes (12K a 22K tokens) pasa con 1.349,5 tok/s de prefill en frío en el primer turno y 88,4% de acierto de caché en caliente.
- Soporte de tool calling / function calling: no disponible de forma explícita en la documentación.

## Casos de uso

- Análisis de documentos extensos con imágenes: el contexto de 1.048.576 tokens permite procesar manuales, informes o expedientes completos con figuras y tablas en una sola pasada, sin troceado ni recuperación externa.
- Asistente de código en local para Apple Silicon: con 140,3 tok/s en dominio de código y decodificación especulativa DFlash-2, es viable integrarlo en editores o pipelines de CI/CD en equipos M5 Ultra sin depender de la nube.
- Atención al cliente multimodal multi-turno: la ventana de un millón de tokens y el soporte de imagen permiten mantener historiales largos con capturas o documentos adjuntos, manteniendo coherencia entre turnos.
- Flujos agenticos de varias etapas: la prueba Agentic Hermes con 12K a 22K tokens y 88,4% de acierto de caché en caliente demuestra su idoneidad para agentes que encadenan herramientas y razonamiento intermedio.
- Extracción estructurada de información: los 220,2 tok/s en dominio estructurado y el resultado 4/4 EXACT lo hacen adecuado para generar JSON, formularios o registros normalizados a partir de texto e imágenes.
- Razonamiento matemático y lógico en entornos educativos o de auditoría: 98,0% en GSM8K-50 y 10/10 en Logic permiten usarlo como tutor o verificador de problemas con trazas de razonamiento.
- Procesamiento de PDF con visión en local: la receta verificada incluye `--vision-pdf`, lo que habilita la extracción de contenido de documentos escaneados sin salida a servicios externos.
- Despliegue en estaciones de trabajo con memoria unificada: al ocupar 18,87 GiB, cabe en configuraciones de Apple Silicon de gama alta junto con el resto del sistema y el drafter.

## Benchmarks y rendimiento

Los datos disponibles provienen de la verificación `recipe-harness --plan quick` en Apple M5 Ultra (contexto 1.048.576, paralelismo 2, visión y PDF activados, drafter Muse-Glimmer-1.5-30B-assistant, muestreo por defecto temperature=1.0, top_p=0.95, top_k=64).

| Benchmark | Resultado |
|---|---|
| Logic (sin thinking) | 10/10 |
| Logic (con thinking) | 10/10 |
| GSM8K-50 | 49/50 (98,0%) |
| MMLU-57 | 47/57 (82,5%) |
| Vision | 6/6 |
| Story | 2/2 |
| Agentic Hermes (12K a 22K tok) | PASS, 88,4% de caché en caliente, 19,9 s totales |

| Métrica de rendimiento | Valor |
|---|---|
| Velocidad en modo plano (M5 Ultra) | 46,4 tok/s |
| Velocidad con DFlash-2 Q4 NAX | 144,1 tok/s (3,11x, 22,5 ms de verificación, 0/64 discrepancias) |
| Velocidad servida con DFlash-2 (media de 4 dominios) | 133,4 tok/s |
| Dominio estructurado | 220,2 tok/s |
| Dominio de código | 140,3 tok/s |
| Dominio de prosa | 92,5 tok/s |
| Logic (servido) | 93,5 tok/s (pico 144,9) |
| GSM8K (servido) | 91,0 tok/s |
| Prefill en frío (4K a 35K tok) | 1.336-1.479 tok/s, estable en todo el rango |
| Prefill en frío Agentic Hermes (turno 1) | 1.349,5 tok/s |

No hay datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: 18,87 GiB para el checkpoint en EXL3 3,5 bpw, más el drafter DFlash-2 y la caché KV para el contexto seleccionado. El modelo base en BF16 requiere 65,5 GiB.
- Hardware objetivo: Apple Silicon con Metal 4 NAX; las pruebas se realizaron en una Apple M5 Ultra. No se documenta soporte para GPUs NVIDIA o AMD en esta receta.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el destino son equipos Apple Silicon de gama alta con memoria unificada suficiente.
- Opciones de despliegue: motor TensorFold (`cantkow/TensorFold`, rama `feat/muse-glimmer-metal-exl3`, commit `58491d3f6a67403aea786559ae40fb5ce5db4e3a`), con la receta `cantkow/muse-glimmer-15-30b-exl3-m5-ultra`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,4 tok/s en modo plano y 144,1 tok/s con DFlash-2; prefill de 1.336-1.479 tok/s entre 4K y 35K tokens; 22,5 ms por paso de verificación especulativa.
- Checkpoints hermanos para ajustar el equilibrio memoria/calidad: 4,0 bpw (20,32 GiB, recomendado como uso diario), 3,0 bpw (17,39 GiB) y 2,5 bpw (15,94 GiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-3p5bpw-mcg (este) | 10.129.552.384 según metadatos (30B nominal) | 1.048.576 | EXL3 mcg 3,504 bpw, 18,87 GiB | Apache-2.0 | Hugging Face, librería tensorfold |
| Muse-Glimmer-1.5-30B (base) | 30B nominal | 1.048.576 | BF16, 65,5 GiB | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg | 30B nominal | 1.048.576 | EXL3 mcg 4,0 bpw, 20,32 GiB | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg | 30B nominal | 1.048.576 | EXL3 mcg 3,0 bpw, 17,39 GiB | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-EXL3-2p5bpw-mcg | 30B nominal | 1.048.576 | EXL3 mcg 2,5 bpw, 15,94 GiB | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de otras familias en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Dependencia de hardware: la receta está construida específicamente para Metal 4 NAX en Apple Silicon; no se documenta funcionamiento en GPUs NVIDIA, AMD ni en CPU.
- Dependencia de motor: requiere el motor TensorFold en la rama `feat/muse-glimmer-metal-exl3`; no hay soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- Calidad de cuantización desigual: las proyecciones Gate/Up de las capas interiores L03-L49 bajan a 3,0 bpw con SNR de 16,05-16,06 dB, frente a 20,77-21,60 dB en las capas a 4 bpw; el mínimo global es 14,93 dB. Esto puede afectar tareas sensibles a la precisión en esas capas.
- Reputación del repositorio: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y procede de un autor individual; conviene validar su comportamiento antes de usarlo en producción.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinación.
- Sesgos: no hay información sobre sesgos conocidos del modelo base ni del proceso de cuantización.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y el drafter tienen la misma licencia; conviene revisar los términos del modelo base por si hubiera condiciones adicionales no reflejadas en la model card.
- Contexto largo: aunque la ventana nativa es de 1.048.576 tokens, no se han publicado pruebas de recuperación en el rango completo; los benchmarks se ejecutaron con ventanas de 4K a 35K tokens.
- Benchmarks limitados: MMLU-57 y GSM8K-50 son subconjuntos reducidos; los resultados no son directamente comparables con evaluaciones completas.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-3p5bpw-mcg
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Receta Apple Silicon: https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/muse-glimmer-metal-exl3
- Registro de benchmarks y transcripciones: https://recipes.c21r.com/target/muse-glimmer-15-30b-exl3-3p5bpw-mcg-m5/20261219-082937-quick/
- Página de la receta: https://recipes.c21r.com/recipe/muse-glimmer-15-30b-exl3-m5-ultra/
- Checkpoint hermano 4,0 bpw: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg
- Checkpoint hermano 3,0 bpw: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg
- Checkpoint hermano 2,5 bpw: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-2p5bpw-mcg
