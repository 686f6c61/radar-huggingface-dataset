# Akshaymp/Muse-Glimmer-1.5-30B-OpenFrontier

## Resumen

Muse-Glimmer-1.5-30B-OpenFrontier es un ajuste fino completo (checkpoint fusionado en BF16) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario Akshaymp en Hugging Face. Está entrenado con un pipeline de cuatro etapas de post-entrenamiento (SFT, DPO, GRPO offline y GRPO online con recompensas verificables) sobre el dataset OpenFrontier-10K, con el objetivo de mejorar el razonamiento, la generación de código y el cumplimiento de formato respecto al modelo base.

El modelo tiene 29.776.626.688 parámetros (unos 30B) y un tamaño de repositorio de 59,6 GB en pesos BF16. Su pipeline declarado es `image-text-to-text`, lo que indica capacidades de entrada de imagen y texto, aunque la model card no detalla la arquitectura ni la longitud de contexto. La licencia es Apache 2.0, que permite uso comercial y modificación.

Su relevancia reside en que documenta mejoras medibles sobre el modelo base en benchmarks de código y matemáticas: HumanEval pass@1 pasa del 80,49% al 93,90% y MATH-500 del 77,00% al 81,00%, además de reducir el tiempo de generación en HumanEval de 342,2 s a 201,1 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible (los entrenamientos usaron secuencias de 8K) |
| Tipos de cuantizacion | No disponible en el repo principal; existe una variante MLX 4-bit (`oQ4e`-matched, 19,17 GiB) publicada aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variante MLX 4-bit en el repo hermano |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de su naturaleza multimodal (`image-text-to-text`) y su librería `transformers`. El checkpoint publicado es una fusión completa en BF16 del modelo base tras un post-entrenamiento en cuatro etapas:

1. **SFT** sobre 10.000 muestras durante 2 épocas: warmup con QLoRA (`r=32`, pasos 0→550) seguido de un acabado nativo en BF16 con longitud 8K (pasos 550→640), obteniendo `eval_loss=0.8026` y `token_acc=77,68%` en `sft_val`.
2. **DPO** sobre 642 pares de `preferences_clean` durante 2 épocas en BF16 a 8K, con `eval_rewards/accuracies=87,5%`, margen medio `+1,027` y `eval_loss=0,4078`.
3. **GRPO offline** sobre 2.070 filas de `rollouts` en BF16 a 8K, con referencia regularizada por KL exacta mediante `disable_adapter()` sobre la base fusionada (`kl=0,002304`).
4. **GRPO online** con 800 rollouts en política en vivo, usando como recompensas tests unitarios de Python ejecutados en vivo (MBPP saneado) y equivalencia matemática con SymPy en vivo (`OpenFrontier ml_math`).

La innovación destacable es el uso de recompensas verificables ejecutadas en vivo (tests de código y comprobación simbólica) en la fase de RL, en lugar de recompensas basadas solo en modelo.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat propia (`chat_template.jinja`, con fases `to=self` para razonamiento y `to=user` para la respuesta final).
- Razonamiento explícito en modo `reasoning` (la model card menciona etiquetas think y `reasoning_effort` con valores `high` y `xhigh`).
- Generación de código: HumanEval pass@1 del 93,90% (154/164) en BF16 con decodificación greedy.
- Matemáticas: MATH-500 pass@1 del 81,00% (81/100) en el subconjunto estratificado evaluado.
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado, aunque no se documentan detalles ni evaluación de tareas de visión.
- Soporte de tool calling y agentes multi-paso: la model card recomienda límites de tokens por turno de 8.192–16.384 en harnesses agénticos con herramientas.
- Formato limpio: tasa de bucles (`loop_rate`) y de etiquetas think sueltas del 0,00% en la evaluación de higiene de formato.

## Casos de uso

- **Generación de código en producción**: integrar el modelo en un pipeline que recibe especificaciones en lenguaje natural y devuelve funciones con tests; su 93,90% en HumanEval y el ajuste con tests unitarios en vivo lo hacen adecuado para sugerencias de código de alta precisión.
- **Asistente de razonamiento matemático**: resolver problemas paso a paso con modo de razonamiento `high`; el 75% en nivel L5 de MATH-500 (frente al 55% del base) indica mejoras concretas en problemas difíciles.
- **Agente con tool calling multi-paso**: orquestar llamadas a APIs y herramientas en bucles agénticos con ventanas de 8.192–16.384 tokens por turno, gracias a la plantilla de chat que separa razonamiento y respuesta final.
- **Atención al cliente automatizada**: gestionar conversaciones multi-turno con separación explícita entre borrador interno y respuesta al usuario mediante `to=self` y `to=user`.
- **Evaluación y destilación de datos**: usar el modelo como generador de trayectorias de razonamiento y rollouts para construir datasets de RL con recompensas verificables, replicando el pipeline OpenFrontier.
- **Análisis de documentos con imagen y texto**: aprovechar la entrada multimodal para responder preguntas sobre capturas, diagramas o documentos escaneados acompañados de texto (sin evaluación pública de visión disponible).
- **Despliegue en Apple Silicon**: usar la variante MLX 4-bit de 19,17 GiB para inferencia local en Mac con memoria unificada de 24 GB o más.

## Benchmarks y rendimiento

Evaluación en BF16 nativo, decodificación greedy (`do_sample=False`), `reasoning_effort='high'` y `max_new_tokens=2048`, con ajustes idénticos para base y optimizado.

| Benchmark | Metrica | Base | Optimizado | Delta |
|---|---|---:|---:|---:|
| HumanEval (164 tareas) | pass@1 | 80,49% (132/164) | 93,90% (154/164) | +13,41 pp |
| HumanEval (164 tareas) | finalización `to_user` / tiempo | 82,32% (342,2 s) | 100,00% (201,1 s) | +17,68 pp (1,7x más rápido) |
| MATH-500 (100 estratificadas) | pass@1 | 77,00% (77/100) | 81,00% (81/100) | +4,00 pp |
| MATH-500 (100 estratificadas) | finalización `to_user` / tiempo | 87,00% (224,9 s) | 99,00% (194,1 s) | +12,00 pp |
| OpenFrontier `sft_val` (200) | eval_loss | 0,9770 | 0,8085 | -0,1685 |
| OpenFrontier `sft_val` (200) | token_acc | 74,38% | 77,63% | +3,26 pp |
| OpenFrontier `dpo_val` (32) | pref_acc (mean LP) | 56,25% | 71,88% | +15,63 pp |
| OpenFrontier `dpo_val` (32) | mean LP margin | -0,0154 | +0,0709 | +0,0862 |
| Higiene de formato | loop_rate / etiquetas think sueltas | 0,00% / 0,00% | 0,00% / 0,00% | Limpio |

Desglose de MATH-500 por nivel (20 tareas por nivel):

| Nivel | Base | Optimizado | Delta |
|---|---:|---:|---:|
| L1 | 90,00% | 90,00% | +0,00 pp |
| L2 | 90,00% | 80,00% | -10,00 pp |
| L3 | 90,00% | 95,00% | +5,00 pp |
| L4 | 60,00% | 65,00% | +5,00 pp |
| L5 (más difícil) | 55,00% | 75,00% | +20,00 pp |

## Requisitos de hardware

- **VRAM para inferencia**: los pesos BF16 ocupan unos 59,6 GB en disco, por lo que la inferencia en BF16 requiere del orden de 60–65 GB de VRAM (pesos más caché KV y activaciones). No se proporciona una estimación oficial de VRAM.
- **GPU recomendadas**: para BF16, GPU de centro de datos como A100 80 GB, H100 80 GB o H200; no es viable en GPUs de consumo de 24 GB en BF16.
- **Variante para consumo**: la versión MLX 4-bit de 19,17 GiB permite ejecutar en Mac con memoria unificada de 24 GB o más; no se declara compatibilidad GGUF ni una versión cuantizada para GPU de consumo NVIDIA.
- **Opciones de despliegue**: el repo usa `transformers` y declara `endpoints_compatible`; para la variante 4-bit, el runtime MLX de Apple. No se documentan configuraciones de vLLM, lama.cpp, Ollama ni TGI.
- **Latencia y throughput**: en la evaluación BF16 con greedy, HumanEval tardó 201,1 s para 164 tareas y MATH-500 194,1 s para 100 tareas, es decir, aproximadamente 0,8–2 s por tarea según el benchmark; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MATH-500 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-OpenFrontier | ~30B | No disponible | 93,90% (pass@1) | 81,00% (pass@1) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | ~30B | No disponible | 80,49% (pass@1) | 77,00% (pass@1) | No disponible en los datos | Hugging Face |
| Modelos de ~30B comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos de ~30B (por ejemplo, familias tipo Qwen o Llama de 32B) con datos verificables para incluir en la comparativa, por lo que sus cifras se dejan como no disponibles en lugar de estimarlas.

## Limitaciones y advertencias

- **Sesgos e idiomas**: los idiomas soportados no están documentados, y la evaluación (HumanEval, MATH-500, OpenFrontier) se concentra en inglés y código; el comportamiento en castellano no está medido.
- **Riesgo de alucinación**: aunque la higiene de formato es del 0,00% en bucles y etiquetas think sueltas, no hay evaluación de tasa de alucinación factual; el modo de razonamiento largo puede aumentar generaciones largas en problemas simples.
- **Contexto**: la longitud de contexto efectiva no se declara; el entrenamiento usó ventanas de 8K, y la model card aconseja límites por turno de 8.192–16.384 tokens en harnesses agénticos con herramientas.
- **Rendimiento en matemáticas**: la puntuación en nivel L2 de MATH-500 empeoró (-10 pp), lo que indica regresiones en problemas de dificultad baja o media; conviene validar antes de usar en tareas sencillas.
- **Evaluación de visión**: pese al pipeline `image-text-to-text`, no hay benchmarks ni ejemplos de uso con imágenes en la model card; el rendimiento multimodal es desconocido.
- **Uso comercial**: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero deberían revisarse las tendencias del dataset OpenFrontier-10K y de la base `meta-models/Muse-Glimmer-1.5-30B` antes de distribuir el modelo.
- **Madurez del repositorio**: 0 descargas y 0 likes en el momento de la consulta; la evaluación del autor no ha sido replicada externamente.
- **Reproducibilidad**: los benchmarks se realizaron en decodificación greedy con `max_new_tokens=2048`; resultados en otros harness o con muestreo pueden diferir.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Akshaymp/Muse-Glimmer-1.5-30B-OpenFrontier
- Dataset de entrenamiento: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Variante MLX 4-bit: https://huggingface.co/Akshaymp/Muse-Glimmer-1.5-30B-OpenFrontier-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Informe de benchmarks (citado en la model card, no enlazado): `BENCHMARK_REPORT.md` y `benchmark_results.json` dentro del repositorio
- Resultado de búsqueda web irrelevante (blog de moda sobre Vivianne Lapointe): https://au.amusesociety.com/blogs/blog/society-vivianne-lapointe-live-fast-mag
