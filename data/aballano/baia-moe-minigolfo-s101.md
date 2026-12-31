# Aballano/baia-moe-minigolfo-s101

## Resumen

baia-moe-minigolfo-s101 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Aballano en el marco del proyecto CervantesLabs "Parámetro Minigolfo". Se trata de una implementación nativa en Hugging Face de la arquitectura `Qwen3MoeForCausalLM`, sin necesidad de `trust_remote_code`, lo que facilita su integración en pipelines estándar de transformers y su conversión a GGUF para inferencia local.

El modelo cuenta con 258 millones de parámetros totales, de los cuales 88 millones están activos por token, y ha sido entrenado sobre aproximadamente 500 millones de tokens en cuatro idiomas: español, catalán, gallego y euskera. Su relevancia radica en que es un modelo pequeño y eficiente (entrenado en una única GPU de consumo AMD Radeon RX 6800 XT en menos de 9 horas) orientado a lenguas peninsulares, un nicho poco cubierto por los modelos generalistas.

La ficha se basa exclusivamente en la información pública disponible en Hugging Face; muchos datos (licencia, benchmarks estándar, cuantizaciones publicadas) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3MoeForCausalLM): 12 capas, d=768, GQA 12/4 (head_dim=64), QK-Norm, RMSNorm, RoPE, 8 expertos SwiGLU top-2 (moe_intermediate_size=1024), embeddings atados |
| Parametros totales | 258.044.160 |
| Parametros activos | 88.174.848 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica que es "GGUF-ready", pero no se publican cuantizaciones concretas) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 MoE: 12 capas transformer con dimensión oculta de 768, atención con grouped-query attention (12 cabezas de consulta y 4 de clave/valor, head_dim=64), QK-Norm, RMSNorm, RoPE y embeddings atados entre entrada y salida. La capa MoE utiliza 8 expertos SwiGLU con enrutamiento top-2 y tamaño intermedio por experto de 1024. El repositorio ocupa 5,2 GB, coherente con los 258 millones de parámetros en precisión de entrenamiento.

El entrenamiento se realizó sobre 499.968.000 tokens del dataset `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`), con 1,0 época y 0 filas repetidas. El cómputo total fue de 2,645e17 FLOPs (estimado como 6 × N_active × D), ejecutado en una única AMD Radeon RX 6800 XT a 1800 MHz y 158 W durante 8,71 horas. El optimizador combina Muon (5 pasos de Newton-Schulz sobre pesos lineales y de expertos) con AdamW (embeddings, norms y router), y un schedule WSD con decaimiento `1 - sqrt(t)` en el último 20 % hasta 0,05x. El autor indica que cumple las reglas estrictas del proyecto "Parámetro Minigolfo" (500.000 filas / 3e17 FLOPs).

## Capacidades

- Generación de texto en español, catalán, gallego y euskera.
- Modelado de lenguaje autoregresivo con arquitectura MoE eficiente en cómputo activo.
- Compatibilidad nativa con `transformers` (sin `trust_remote_code`) y preparado para conversión a GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingüe fuera de los cuatro idiomas indicados.

## Casos de uso

- Modelado y autocompletado en lenguas peninsulares: el modelo puede emplearse para completar texto y generar borradores en español, catalán, gallego y euskera, aprovechando que ha sido entrenado específicamente sobre esas cuatro lenguas.
- Experimentación académica en arquitecturas MoE pequeñas: con 88 millones de parámetros activos y entrenamiento reproducible en una GPU de consumo, es adecuado como banco de pruebas para estudiar enrutamiento de expertos, optimizadores Muon/WSD y eficiencia de cómputo.
- Evaluación de perplejidad (BPB) en lenguas minoritarias: el autor publica métricas BPB por idioma, por lo que el modelo sirve como referencia para medir calidad de modelado lingüístico en ca, gl y eu.
- Prototipado de asistentes de texto ligeros en local: al ser un modelo de 258 M de parámetros totales, puede ejecutarse en hardware modesto para tareas de generación de texto sin requisitos de nube.
- Investigación sobre destilación y currículos de entrenamiento: el checkpoint intermedio (`ck_010` a `ck_100`) permite analizar la evolución del BPB durante el entrenamiento y estudiar dinámicas de convergencia.
- Base para fine-tuning específico de dominio en lenguas ibéricas: su tamaño reducido y su licencia no especificada (a verificar antes de uso comercial) lo hacen candidato para ajuste fino en tareas como clasificación o generación de texto especializado.

## Benchmarks y rendimiento

El autor publica métricas oficiales de BPB v1.2 (`lm-eval==0.4.13`, `max_length=1000`) por checkpoint e idioma:

| Checkpoint | ES | CA | GL | EU | Weighted BPB |
|---|---:|---:|---:|---:|---:|
| ck_010 | 1,3277 | 1,4955 | 1,5679 | 1,7320 | 1,4901 |
| ck_025 | 1,1395 | 1,2862 | 1,3475 | 1,4945 | 1,2814 |
| ck_050 | 1,0628 | 1,1899 | 1,2519 | 1,3827 | 1,1900 |
| ck_075 | 1,0211 | 1,1439 | 1,2059 | 1,3305 | 1,1445 |
| ck_100 | 0,9566 | 1,0627 | 1,1206 | 1,2301 | 1,0653 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 258 M de parámetros totales, en fp16/bf16 se requieren aproximadamente 0,5 GB de pesos, más overhead de activaciones y KV cache; en cuantizaciones de 4 bits el peso bajaría a unos 0,13 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; el propio autor entrenó el modelo en una AMD Radeon RX 6800 XT, y para inferencia cabría en GPUs como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, con amplio margen, incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` de forma nativa (sin `trust_remote_code`); el autor indica que es "GGUF-ready", por lo que sería compatible con llama.cpp y Ollama tras conversión, aunque no se publican archivos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos publicados por el autor. Como referencia estructural, se puede comparar con otros modelos MoE pequeños de la familia Qwen3 y con modelos densos de tamaño similar, pero sin cifras de rendimiento equiparables:

| Modelo | Parametros totales / activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baia-moe-minigolfo-s101 | 258 M / 88 M | no disponible | es, ca, gl, eu | no disponible | Hugging Face |
| Qwen3 MoE (familia base) | variable (p. ej. 30B-A3B) | no disponible en esta ficha | multilingüe | según versión | Hugging Face |
| Modelos densos ~250 M (p. ej. GPT-2 small, Pythia-160M) | 124-160 M densos | 1024-2048 | principalmente inglés | variable | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia antes de desplegarlo en producción.
- Longitud de contexto no documentada: se desconoce la ventana máxima de entrenamiento, lo que limita el diseño de aplicaciones con contexto largo.
- Riesgo de alucinación: al ser un modelo pequeño (258 M totales) entrenado con ~500 M de tokens, la calidad factual y la coherencia en generaciones largas serán limitadas en comparación con modelos de mayor escala.
- Cobertura lingüística restringida a es, ca, gl y eu; no se documenta rendimiento en otros idiomas.
- Sesgos conocidos: no se documentan sesgos específicos, pero el dataset de entrenamiento (`parametro-golfo-train`) no está descrito en composición ni procedencia en la información disponible.
- Sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K), lo que dificulta evaluar su rendimiento frente a alternativas.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su soporte en producción.
- El repositorio no incluye archivos GGUF pese a la afirmación "GGUF-ready"; la conversión debe realizarse manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/Aballano/baia-moe-minigolfo-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Repositorio transformers (librería): https://github.com/huggingface/transformers
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
