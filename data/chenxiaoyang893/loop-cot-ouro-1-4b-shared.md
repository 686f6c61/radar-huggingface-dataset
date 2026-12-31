# chenxiaoyang893/Loop-CoT-Ouro-1.4B-Shared

## Resumen

Loop-CoT-Ouro-1.4B-Shared es un checkpoint experimental de 1.434.652.673 parámetros derivado de Ouro-1.4B-Base, un transformer con pesos compartidos entre pasadas recurrentes (weight-tied looped transformer). Lo publica Xiaoyang Chen y un equipo de diez autores como parte de los 16 modelos de SFT de cadena de pensamiento larga (long-CoT) controlados que acompañan al artículo "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939).

El modelo resuelve un problema de investigación concreto: medir si el bucle recurrente reduce la longitud del razonamiento en modelos de razonamiento. Este checkpoint corresponde al protocolo "Method 1" (Pretrained Looped LLM · Weight-Tied Shared SFT): se parte del modelo base con pesos compartidos y se aplica SFT sobre trazas de razonamiento largas en matemáticas del subconjunto matemático de SII-GAIR-NLP/801. El resultado son cadenas de pensamiento muy largas (media de 26.056 tokens en la macro de seis benchmarks) con una precisión macro del 27,80 %.

Es relevante como pieza reproducible de una comparativa controlada: el mismo recetario de SFT se aplica a variantes con y sin bucle, con semilla fija y partición disjunta por problema, lo que permite aislar el efecto de la arquitectura recurrente frente al de los datos. Solo soporta inglés y se distribuye bajo Apache 2.0 en safetensors BF16 (2,9 GB de repositorio), con código personalizado (`trust_remote_code=True`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos y bucle recurrente (weight-tied looped transformer): núcleo de 24 capas × 4 pasadas recurrentes = 96 capas efectivas |
| Parametros totales | 1.434.652.673 (1,44B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita en la model card; el entrenamiento usa $L \le 32.768$ y la evaluación `max_tokens=32.768` |
| Tipos de cuantizacion | No disponible (checkpoint publicado en `bfloat16`; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors`, precisión `bfloat16`, requiere `trust_remote_code=True` |

Otros metadatos: ID `chenxiaoyang893/Loop-CoT-Ouro-1.4B-Shared`, tamaño de repositorio 2,9 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-31. Pipeline no disponible en el Hub.

## Arquitectura y entrenamiento

La arquitectura es un transformer de pesos compartidos con bucle: un único núcleo de 24 capas se aplica cuatro veces de forma recurrente, lo que produce un equivalente de 96 capas efectivas con solo 1,44B de parámetros. El checkpoint es el resultado de aplicar long-CoT SFT sobre el modelo base Ouro-1.4B-Base (convertido a BF16), es decir, no hay fusión de pesos independientes por pasada: los mismos parámetros se reutilizan en cada ciclo.

El recetario de entrenamiento está documentado con precisión: subconjunto de matemáticas de `SII-GAIR-NLP/801`, con secuencias de hasta 32.768 tokens y una partición disjunta por problema de 13.324 ejemplos de entrenamiento, 656 de validación y 1.304 de test. Se entrenaron 5 épocas con tamaño de lote global 128, AdamW con tasa de aprendizaje coseno de 4×10⁻⁵ a 4×10⁻⁶, 10 pasos de warmup y semilla 42. No se menciona RLHF, DPO ni razonamiento reforzado en la información disponible; el objetivo declarado del experimento es evaluar el efecto del bucle sobre la longitud de la cadena de pensamiento.

## Capacidades

- Generación de texto en inglés con razonamiento explícito en formato de cadena de pensamiento larga (medias de 23.000 a 29.720 tokens por respuesta en los benchmarks del artículo).
- Resolución de problemas de matemáticas de competición: los benchmarks evaluados incluyen AIME26, HMMT 25F, HMMT 25N, HMMT 26F e IMO-Ans.
- Razonamiento científico de nivel de posgrado: GPQA-D se incluye en la evaluación con inferencia repetida (`avg@8`).
- Modo de razonamiento largo con presupuesto de hasta 32.768 tokens de generación (parámetros de muestreo recomendados por el autor: `temperature=1.0`, `top_p=0.7`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso general: no disponible más allá del razonamiento en cadena dentro de un único turno.
- Multilingüe: no; la model card declara únicamente inglés.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Reproducción del experimento del artículo: cargar el checkpoint con `transformers` y `trust_remote_code=True` y generar sobre la partición de test disjunta por problema (1.304 ejemplos) para verificar las cifras de precisión y longitud con `math-verify==0.8.0`. Es adecuado porque la partición y la semilla están documentadas.
- Análisis del efecto del bucle: comparar este checkpoint con las variantes sin pesos compartidos (los otros 15 modelos del release) midiendo longitud media de la cadena de pensamiento y precisión, para aislar la contribución de la recurrencia.
- Investigación sobre presupuestos de cómputo en razonamiento: al requerir ~26.000 tokens por respuesta, sirve para estudiar la relación entre longitud de CoT, coste de inferencia y precisión en un modelo de 1,44B.
- Evaluación de arquitecturas recurrentes con pesos compartidos: el modelo es un caso de estudio de una familia poco habitual (looping con weight tying) frente a transformers densos de tamaño comparable.
- Generación de trazas de razonamiento matemático para destilación o minería de datos: se pueden filtrar las trayectorias que coinciden con la respuesta verificada (`math-verify`) para construir datos de entrenamiento de modelos más pequeños.
- Integración experimental en pipelines de evaluación académica: el formato safetensors BF16 y el tamaño de 2,9 GB permiten cargarlo en una sola GPU de gama alta para campañas de evaluación reproducibles.

## Benchmarks y rendimiento

Resultados de las tablas 1 y 2 del artículo (arXiv:2612.45939), con `temperature=1.0`, `top_p=0.7`, `max_tokens=32.768`, 8.720 trayectorias en total y corrección con `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Accuracy (%) | 38,23 | 27,81 | 29,27 | 27,46 | 17,38 | 26,64 | 27,80 |
| Longitud media (tokens) | 23.062 | 26.810 | 26.024 | 26.620 | 29.720 | 24.098 | 26.056 |

No se publican en la información disponible resultados comparativos con modelos de otros desarrolladores.

## Requisitos de hardware

- Inferencia en BF16: el checkpoint ocupa aproximadamente 2,9 GB de pesos (1.434.652.673 parámetros × 2 bytes), más memoria para el grafo de activaciones y la caché KV durante generaciones de hasta 32.768 tokens; la caché KV puede dominar el consumo con contextos tan largos.
- GPU recomendadas: una GPU con 24 GB o más (RTX 4090/A6000/L40S) permite cargar los pesos en BF16 con espacio para activaciones y caché a contextos moderados; a contextos de ~32.000 tokens es probable necesitar una A100 40/80 GB, H100 o configuraciones multi-GPU.
- Uso en GPU de gama de consumo: cabe en tarjetas de 8-16 GB si se recurre a cuantización a 8 o 4 bits, pero el autor no publica cuantizaciones (GGUF ni AWQ/GPTQ) y el tamaño pequeño de los pesos frente a la caché KV a 32.768 tokens sigue siendo el factor limitante.
- Opciones de despliegue: carga documentada vía `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` usando `trust_remote_code=True` y `device_map="auto"`. La model card no menciona soporte de vLLM, llama.cpp, Ollama ni TGI, y el código personalizado (`custom_code` en las etiquetas) condiciona la compatibilidad directa con esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos de terceros en la información disponible. Los únicos términos de comparación explícitos son las demás variantes publicadas en el mismo release (modelos long-CoT de 1,4B del repositorio GitHub del proyecto), sobre las que no se han detallado cifras individuales en la información proporcionada.

| Modelo | Parametros | Contexto | Precisión macro (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Loop-CoT-Ouro-1.4B-Shared | 1,44B | no disponible (hasta 32.768 en entrenamiento) | 27,80 % | Apache 2.0 | Checkpoint publicado en Hugging Face; navegador del Hub no disponible en la búsqueda |
| Otras variantes long-CoT del release (15 checkpoints) | 1,44B (familia Ouro-1.4B) | no disponible | No disponible individualmente en la información proporcionada | Apache 2.0 | Publicadas en el mismo release |
| Modelos densos de 1,4B de otros desarrolladores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación en problemas de matemáticas: la precisión macro es del 27,80 %, lo que implica que aproximadamente siete de cada diez respuestas evaluadas son incorrectas en los benchmarks de competición; no debe usarse como oráculo matemático sin verificación.
- Coste de generación elevado: la longitud media de 26.056 tokens por respuesta multiplica el coste de inferencia y la latencia, y exige `max_tokens` altos para no truncar el razonamiento.
- Idiomas: solo inglés; no hay datos de calidad en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el checkpoint requiere ejecutar código personalizado del autor con `trust_remote_code=True`, lo que introduce un vector de confianza en el código situado fuera de `transformers`.
- Sesgos conocidos: no disponibles en la información proporcionada.
- No es un modelo instruido general: el recetario es SFT sobre matemáticas en cadena de pensamiento larga; el comportamiento fuera de ese dominio (chat general, tool calling, agentes) no está documentado.
- Advertencia para producción: sin cuantizaciones oficiales ni soporte confirmado en motores de servicio estándar (vLLM, TGI, llama.cpp), el despliegue fuera de `transformers` exige trabajo adicional de ingeniería.
- Modelo experimental con 0 descargas y 0 likes en el Hub y creado el mismo día de la consulta: trátese como artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Ouro-1.4B-Shared
- Artículo: https://arxiv.org/abs/2612.45939
- Código del proyecto: https://github.com/Lankshdj/Loop
- Dataset de referencia: `SII-GAIR-NLP/801` (identificador citado en la model card; sin URL proporcionada en la información disponible)
