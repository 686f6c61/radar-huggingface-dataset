# kurcontko/Indorek-0.8B-Preview

## Resumen

Indorek-0.8B-Preview es un modelo base bilingüe polaco/inglés de 0,8B parámetros desarrollado por el usuario kurcontko mediante continuación de preentrenamiento (CPT) de parámetros completos sobre Qwen/Qwen3.5-0.8B-Base. El entrenamiento consumió 1.000 millones de tokens con una mezcla del 70 % polaco y 30 % inglés, e incorpora técnicas como document-isolated packing, máscara de pérdida en fragmentos sin cabeza, zero weight decay en embeddings y un enfriamiento WSD con perfil 1-sqrt (de 2,5e-5 a 1,25e-6).

El objetivo es mejorar el rendimiento en polaco manteniendo la capacidad original en inglés y en razonamiento matemático. Los resultados publicados muestran mejoras de +8,74 puntos porcentuales en MultiBLiMP-PL (86,71 % → 95,45 %), +3,99 pp en HellaSwag-PL, +2,00 pp en Belebele-PL y +0,64 pp en MMLU-PL, junto con una reducción del 15 % en bits-per-byte de validación (0,9270 → 0,7882 bpb) y +8,34 pp en GSM8K 8-shot (32,98 % → 41,32 %).

Es relevante ahora porque demuestra que un ajuste CPT de bajo coste (28,2 horas en 2× NVIDIA DGX Spark GB10) sobre un modelo base de 0,8B puede elevar sustancialmente el rendimiento en un idioma de recursos medios como el polaco sin degradar el inglés ni el razonamiento. La arquitectura subyacente de Qwen3.5 combina capas Gated DeltaNet y Gated Attention en proporción 3:1, con `hidden_size=1024` y embeddings atados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas con proporción 3:1 Gated DeltaNet + Gated Attention, `hidden_size=1024`, embeddings atados |
| Parametros totales | 852.985.920 (≈0,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; el modelo base Qwen3.5-0.8B-Base admite cuantizaciones estándar de la familia Qwen3.5, pero no se detallan en la información proporcionada) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, un transformer híbrido de 24 capas que alterna capas Gated DeltaNet (atención lineal con estado recurrente) y Gated Attention en proporción 3:1, con `hidden_size=1024` y embeddings atados. El vocabulario se mantiene sin cambios respecto al tokenizer de Qwen3.5, con 248.320 tokens. El checkpoint publicado corresponde al paso 3814, en BF16, tras 1.000 millones de tokens de CPT de parámetros completos.

El entrenamiento se realizó con AdamW y redondeo estocástico en BF16, tasa de aprendizaje de 2,5e-5 con 2 % de warmup y 20 % de decaimiento `wsd_sqrt` hasta 1,25e-6, y weight decay de 0,1 excluyendo los embeddings. Se aplicó document-isolated packing (empaquetado aislado por documento) y máscara de pérdida en fragmentos sin cabeza para evitar contaminación entre documentos. La mezcla de datos fue 70 % polaco y 30 % inglés de replay. El hardware fueron 2× NVIDIA DGX Spark (GB10) con DDP sobre ConnectX-7, con un throughput de ~9,9k–10,3k tok/s (`micro=4`, 262.144 tokens por paso) durante 28,2 horas.

## Capacidades

- Generación de texto en polaco e inglés con calidad mejorada en polaco respecto al modelo base.
- Razonamiento matemático básico (GSM8K 8-shot: 41,32 %).
- Comprensión de lenguaje natural en polaco (MultiBLiMP-PL: 95,45 %; HellaSwag-PL: 41,61 %; Belebele-PL: 39,56 %; MMLU-PL: 38,50 %).
- Modelo base: no está ajustado con instrucciones ni RLHF, por lo que no dispone de modo conversacional afinado ni de alineación de seguridad.
- Soporte de tool calling / function calling: no disponible (al ser un checkpoint base, no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; depende del prompting.
- Capacidades multilingües limitadas a polaco e inglés.
- Capacidad de visión: el tag `image-text-to-text` aparece en los metadatos del Hub, pero la model card no documenta capacidades multimodales; debe tratarse como no confirmada.

## Casos de uso

- **Continuación de preentrenamiento para polaco**: usar Indorek-0.8B-Preview como punto de partida para ajustes posteriores (SFT, DPO) en tareas polacas, aprovechando su mejora de +8,74 pp en MultiBLiMP-PL respecto al base.
- **Generación de texto en polaco en dispositivos con recursos limitados**: el tamaño de 0,8B y el checkpoint en BF16 (~1,7 GB) permiten ejecutarlo en GPUs de consumo o incluso en CPU con cuantización, para tareas de autocompletado o generación de borradores en polaco.
- **Evaluación lingüística y morfológica**: como modelo base con buen rendimiento en MultiBLiMP-PL (95,45 %), es adecuado para experimentos de evaluación de concordancia y morfología polaca.
- **Razonamiento matemático elemental**: con 41,32 % en GSM8K 8-shot, puede emplearse en pipelines de resolución de problemas aritméticos simples en contextos educativos o de prototipado.
- **Modelo de referencia para investigación en CPT bilingüe**: la receta documentada (document-isolated packing, WSD 1-sqrt, zero WD en embeddings) sirve como caso de estudio reproducible para experimentos de adaptación de idioma con presupuesto de cómputo reducido.
- **Generación de datos sintéticos en polaco**: como base para generar corpus polacos que luego se filtren y se usen en el entrenamiento de modelos mayores.
- **Clasificación y puntuación por log-likelihood**: el modelo puede emplearse para puntuar secuencias en polaco (por ejemplo, en tareas de elección múltiple o filtrado de calidad), dado su buen rendimiento en Belebele-PL y MultiBLiMP-PL.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-0.8B-Base | Indorek 750M Plateau | Indorek 1.00B WSD | Delta vs Base |
|---|---|---|---|---|
| MultiBLiMP-PL | 86,71 % | 95,39 % | 95,45 % | +8,74 pp |
| GSM8K (8-shot) | 32,98 % | 37,00 % | 41,32 % | +8,34 pp |
| HellaSwag-PL | 37,62 % | 41,06 % | 41,61 % | +3,99 pp |
| Belebele-PL (log-likelihood) | 37,56 % | no disponible | 39,56 % | +2,00 pp |
| MMLU-PL | 37,86 % | no disponible | 38,50 % | +0,64 pp |
| Validación bpb (held-out) | 0,9270 | no disponible | 0,7882 | -15,0 % |

Además, la model card indica que 19 de 22 benchmarks mejoraron o se mantuvieron respecto al checkpoint de plateau de 750M durante el enfriamiento WSD.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en BF16, aproximadamente 1,7 GB de pesos más overhead de activaciones; en cuantización de 8 bits, ~0,9 GB; en 4 bits, ~0,5 GB (estimaciones basadas en el número de parámetros, no publicadas por el autor).
- **GPU recomendadas**: cualquier GPU con ≥4 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes. El entrenamiento se realizó en 2× NVIDIA DGX Spark (GB10).
- **Cabe en GPU de consumo**: sí, en la mayoría de GPUs consumer con 4 GB o más en BF16 y con 2 GB o más en cuantización de 4 bits.
- **Opciones de despliegue**: transformers (librería declarada); al ser un modelo de la familia Qwen3.5, es compatible con vLLM, llama.cpp, Ollama y TGI, aunque no se documenta explícitamente en la información proporcionada.
- **Latencia y throughput**: no se publican cifras de inferencia; solo se documenta el throughput de entrenamiento (~9,9k–10,3k tok/s en 2× DGX Spark).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indorek-0.8B-Preview | 0,8B | No disponible | MultiBLiMP-PL 95,45 %; GSM8K 41,32 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | No disponible | MultiBLiMP-PL 86,71 %; GSM8K 32,98 % | Apache 2.0 | Hugging Face |
| Indorek 750M Plateau | 0,8B | No disponible | MultiBLiMP-PL 95,39 %; GSM8K 37,00 % | Apache 2.0 | Checkpoint intermedio del mismo autor |

No se dispone de datos de otros modelos comparables de 0,8B específicamente orientados al polaco en la información proporcionada.

## Limitaciones y advertencias

- **Modelo base sin alineación**: no ha pasado por SFT ni RLHF, por lo que no sigue instrucciones de forma fiable y puede generar contenido inapropiado; requiere ajuste posterior para uso en producción conversacional.
- **Riesgo de alucinación**: como todo modelo base de 0,8B, la factualidad es limitada; los benchmarks de conocimiento (MMLU-PL 38,50 %) indican un conocimiento factual moderado-bajo.
- **Idiomas**: solo polaco e inglés; no se garantiza un rendimiento aceptable en otros idiomas.
- **Longitud de contexto**: no documentada; no debe asumirse una ventana larga sin verificación.
- **Capacidad multimodal no confirmada**: el tag `image-text-to-text` aparece en los metadatos, pero la model card no describe visión; no debe usarse como modelo multimodal sin validación.
- **Licencia**: Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-0.8B-Base conviene verificar las condiciones de la licencia del modelo base.
- **Checkpoint preview**: la etiqueta "Preview" indica que es un checkpoint de investigación, no una versión final estable.
- **Datos de benchmarks limitados**: solo se publican seis métricas; no hay datos de HumanEval, MMLU completo en inglés, ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/kurcontko/Indorek-0.8B-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
