# LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-Super

## Resumen

Temple-Tiny-Qwen3-1.7B-Super es un ajuste fino (post-entrenamiento) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario LeonidasTGBU bajo licencia Apache 2.0. El autor lo describe como el "campeón BF16" de un pipeline propio denominado Temple 5-Phase Scientific Pipeline, que combina destilación ortogonal de cuatro pilares a partir de un modelo denominado DeepSeek-V4.1-Flash-1214, composición de subespacios mediante Gram-Schmidt con normalización 1/sqrt(4), y una fase de refuerzo auto-supervisado (RSI) con los algoritmos Dr.GRPO, DAPO y N3.

El modelo mantiene la arquitectura y el tamaño del Qwen3-1.7B original: 1.720.574.976 parámetros en precisión BF16, con un repositorio de 3,5 GB en formato safetensors. Su relevancia práctica radica en que el autor reporta mejoras sustanciales en perplejidad sobre datos retenidos (de 60,900 a 31,593, una reducción del 48,1 %) y una pérdida de destilación reducida a la mitad (de 1,935 a 0,932), además de una variante ternaria de 1,58 bits con un tamaño empaquetado de 1,664 GiB.

La información pública disponible es escasa: el modelo no tiene descargas ni "likes" en el momento de la consulta, no se declaran idiomas soportados y no se documentan benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos de rendimiento proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles internos no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona una prueba con 1.945 tokens, pero no declara la ventana máxima) |
| Tipos de cuantizacion | BF16 (modelo principal); variante ternaria de 1,58 bits (SuperTern); la model card cita KV cache en INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,5 GB |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y aplica un post-entrenamiento en cinco fases según la descripción del autor. La primera fase es una destilación ortogonal de cuatro pilares desde un modelo denominado DeepSeek-V4.1-Flash-1214, cuyos vectores se componen mediante una ortonormalización de Gram-Schmidt con normalización 1/sqrt(4) para preservar la norma. La segunda fase es un proceso de refuerzo auto-supervisado (RSI) con crédito de proceso, que combina Dr.GRPO, DAPO y N3; el autor reporta 40 de 40 actualizaciones con una pérdida que baja de 0,100 a 0,074 y un merge_kl de 5,14e-09.

La model card también documenta una variante ternaria de 1,58 bits (SuperTern) obtenida por cuantización, con un KLD de validación de 0,0650 frente a 3,9889 de la cuantización post-entrenamiento (PTQ) convencional, lo que supone una reducción del 98,37 %, y una concordancia top-1 del 90,67 %. Se menciona además un borrador especulativo denominado Temple-LoopDraft / DFly3 con 2,29 tokens por turno y un 38,3 % de aceptación, con paridad exacta en decodificación greedy. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO clásicos.

## Capacidades

- Generación de texto en el rango de parámetros de 1,7 B, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matemáticas: el modelo base Qwen3 incluye modo de razonamiento con etiquetas think; no se documenta si el ajuste preserva o modifica este comportamiento.
- Generación de código: capacidad esperable por herencia de Qwen3, aunque no se aportan benchmarks que la cuantifiquen.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el autor no declara idiomas.
- Capacidad especial destacada: el autor reporta una prueba de aguja en un pajar (needle-in-a-haystack) con 1.945 tokens superada sin repeticiones ni degeneración, y compresión de KV cache de 4x al pasar de BF16 (114,7 KB por token) a INT4 (28,7 KB por token).
- Decodificación especulativa mediante el borrador Temple-LoopDraft / DFly3, con paridad exacta en modo greedy.

## Casos de uso

- Despliegue en entornos con recursos limitados: con 1,72 B de parámetros en BF16 (3,5 GB) o en la variante ternaria de 1,664 GiB, el modelo cabe en GPU de consumo y en equipos con poca VRAM, lo que lo hace adecuado para prototipos locales y entornos de desarrollo sin infraestructura dedicada.
- Evaluación de técnicas de destilación y refuerzo: el modelo sirve como caso de estudio reproducible para investigadores que quieran analizar el efecto de la composición de subespacios con Gram-Schmidt y de la combinación Dr.GRPO + DAPO + N3 sobre un modelo base conocido.
- Experimentos de cuantización ternaria: la variante SuperTern, con un KLD de 0,0650 y un 90,67 % de concordancia top-1, es un punto de partida para estudiar cuantización de 1,58 bits en modelos pequeños.
- Decodificación especulativa: el borrador Temple-LoopDraft / DFly3, con 2,29 tokens por turno y paridad greedy exacta, permite experimentar con aceleración de inferencia en modelos de 1,7 B.
- Generación de texto en tareas de contexto medio: la prueba de aguja en un pajar con 1.945 tokens superada sin degeneración sugiere un comportamiento estable en ventanas de unos pocos miles de tokens, útil para resúmenes y extracción de información en documentos cortos.
- Investigación sobre compresión de KV cache: la reducción de 114,7 KB/token en BF16 a 28,7 KB/token en INT4 permite probar estrategias de memoria en servidores de inferencia con GPUs modestas.
- Base para ajustes posteriores: al estar bajo licencia Apache 2.0 y en safetensors, puede utilizarse como punto de partida para fine-tuning específico de dominio sin restricciones de licencia comercial.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor y comparan el modelo base con la versión Super en BF16 y la variante ternaria SuperTern:

| Metrica | Base Qwen3-1.7B | Super (BF16) | SuperTern (1,58-bit) | Delta |
|---|---|---|---|---|
| Perplejidad en datos retenidos | 60,900 | 31,593 | No disponible | -48,1 % |
| Perdida de destilacion | 1,935 (paso 1) | 0,932 | No disponible | -51,8 % |
| Fase 2 RSI (Dr.GRPO+DAPO+N3) | No disponible | 40/40 actualizaciones, perdida 0,100 a 0,074 | Integrada | merge_kl 5,14e-09 |
| Aguja en un pajar (1.945 tokens) | No disponible | PASS | PASS | 0 repeticiones |
| KV cache por token | 114,7 KB (BF16) | 114,7 KB (BF16) | 28,7 KB (INT4) | 4x compresion |
| Borrador especulativo | 1,00 tok/turno | No disponible | 2,29 tok/turno (38,3 % aceptacion) | Paridad greedy exacta |
| KLD de cuantizacion ternaria | 3,9889 (PTQ) | 0,0 (referencia BF16) | 0,0650 | -98,37 % frente a PTQ |
| Huella empaquetada | 3,44 GiB (BF16) | 3,44 GiB (BF16) | 1,664 GiB | -51,6 % |
| Paridad tras recarga en frio | No disponible | merge_kl 7,15e-12 | export_max_abs_diff 0,0 | Exacta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son autoinformados por el autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los pesos ocupan aproximadamente 3,44 GiB, por lo que se necesitan en torno a 4-6 GB de VRAM contando activaciones y KV cache. En la variante ternaria SuperTern, el empaquetado es de 1,664 GiB, lo que reduce el requisito a unos 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16 (RTX 3060, RTX 4060, RTX 4070). Para la variante ternaria, GPUs de 4 GB o incluso inferencia en CPU con llama.cpp si se dispone de los pesos convertidos.
- Cabe en GPU de consumo: sí, tanto en BF16 como en la variante ternaria.
- Opciones de despliegue: no se documentan explícitamente; al estar en safetensors y derivar de Qwen3, es compatible con vLLM, TGI y transformers, y previsiblemente con llama.cpp y Ollama si se generan pesos GGUF, aunque el autor no lo confirma.
- Latencia y throughput estimados: no disponibles. La model card solo reporta 2,29 tokens por turno con el borrador especulativo Temple-LoopDraft / DFly3 y un 38,3 % de aceptación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Qwen3-1.7B-Super | 1,72 B | No disponible | PPL 31,593 en datos retenidos (autoinformado) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible en esta ficha | PPL 60,900 en datos retenidos (autoinformado) | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Temple-Tiny-Qwen3-1.7B-SuperTern | 1,72 B (1,58 bits) | No disponible | KLD 0,0650, 90,67 % concordancia top-1 | Apache 2.0 | Hugging Face, companion del modelo |

No se dispone de datos suficientes para comparar con otros modelos de 1,7 B de la misma categoría (por ejemplo, Llama 3.2 1B o Gemma 2 2B) porque la información proporcionada no incluye sus métricas en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación. La única prueba de robustez reportada es una aguja en un pajar de 1.945 tokens.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está declarada y los idiomas soportados no se especifican. La prueba de aguja en un pajar se realizó con 1.945 tokens, lo que no garantiza un buen comportamiento en ventanas mucho mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo tiene 0 descargas y 0 "likes", no cuenta con benchmarks estándar verificados y todos los datos de rendimiento son autoinformados por el autor. La nomenclatura del pipeline (DeepSeek-V4.1-Flash-1214, Temple 5-Phase, Dr.GRPO, DAPO, N3) no está respaldada por publicaciones revisadas por pares en la información disponible. No se recomienda su uso en producción sin una evaluación independiente previa.
- La variante SuperTern de 1,58 bits es un modelo companion separado; no forma parte del repositorio principal y debe descargarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-Super
- Variante ternaria companion: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-SuperTern
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
