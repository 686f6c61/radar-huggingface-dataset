# brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v3-GGUF

## Resumen
Qwen4-35B-A3B-Coding-PQEP50-v3-GGUF es una cuantización y poda de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la serie Qwen4, publicada por el usuario brijksharma. El trabajo deriva de la poda PQEP50 (una variante de poda de expertos tipo REAP) sobre el modelo base Qwen/Qwen4-35B-A3B, seguida de una etapa adicional de ajuste con datos de código verificados (STaR Hard-380 Cured) y una matriz de importancia (imatrix) específica para coding, empaquetada en formato GGUF con cuantizaciones de la familia `q4_0` para la PLE.

El modelo está orientado a generación de código y evaluación EvalPlus, con resultados reportados de 93,9% en HumanEval, 89,6% en HumanEval+, 85,4% en MBPP y 73,3% en MBPP+ para la variante Q5_K_M en un perfil de 16 GB de VRAM. Su relevancia radica en ofrecer una alternativa de menor huella de memoria que el Qwen4-35B-A3B sin podar manteniendo un rendimiento competitivo en benchmarks de programación, con soporte para `llama.cpp` y una receta de despliegue documentada.

La arquitectura base es MoE (según las etiquetas del repositorio y la denominación A3B, con parámetros activos del orden de 3 miles de millones), aunque la model card no detalla la configuración interna, la longitud de contexto nativa ni el número exacto de expertos tras la poda.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen/Qwen4-35B-A3B, con poda PQEP50 |
| Parametros totales | 39.401.452.672 (metadatos del Hub); el nombre comercial indica 35B; tras poda el número exacto de expertos no está disponible |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B, sin cifra oficial) |
| Longitud de contexto | No disponible en la model card; la receta de lanzamiento usa `-c 65536` |
| Tipos de cuantizacion | GGUF con `q4_0` para PLE; variantes citadas Q5_K_M (16 GB) y perfiles de 24 GB; imatrix específica de coding |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Dataset de entrenamiento | brijksharma/Qwen4-Coding-Verified-Dataset (etapa de curación STaR Hard-380) |
| Pipeline | No disponible |
| Tamaño del repositorio | 107.2 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de la serie Qwen4 con alrededor de 39,4 mil millones de parámetros totales según los metadatos. Sobre esa base se aplica una poda de expertos PQEP50 (variante de REAP al 50%), lo que reduce la huella de memoria manteniendo un subconjunto de expertos original. Posteriormente se aplica una etapa de ajuste supervisado con datos de código verificados (STaR: Self-Taught Reasoner) etiquetada como Hard-380 Cured, orientada a mejorar la corrección funcional en problemas difíciles, y se construye una imatrix centrada en código para guiar la cuantización GGUF.

La model card documenta una comparación directa con las variantes previas (v1 zero-shot, REAP50-v1, REAP25-v1 y unpruned en distintas cuantizaciones) bajo el mismo arnés EvalPlus con decodificación greedy no-thinking. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset, ni si hubo RLHF o DPO en la etapa base; las etiquetas incluyen `dpo`, pero la model card no describe el procedimiento. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades
- Generación de código en Python y otros lenguajes evaluados por EvalPlus (HumanEval, HumanEval+, MBPP, MBPP+).
- Razonamiento de código en modo no-thinking y con formato de razonamiento compatible con `--reasoning-format deepseek` en `llama.cpp`.
- Conversación multi-turno (etiqueta `conversational`) y compatibilidad con endpoints.
- Integración con herramientas de inferencia local: `llama.cpp` (llama-server), con soporte de mmap, lazy mode y flash attention.
- Capacidad de ejecución en GPU consumer de 16 GB y 24 GB mediante cuantización Q5_K_M.
- No se documentan capacidades de visión, audio, ni tool calling explícito en la model card.

## Casos de uso
- Evaluación local de modelos de código: sirve para reproducir el arnés EvalPlus (HumanEval/MBPP) en una RTX 4090 de 24 GB o una GPU de 16 GB y comparar variantes podadas con el modelo base.
- Asistente de autocompletado y generación de funciones en el editor: con 65.536 tokens de contexto en la configuración recomendada, puede manejar ventanas de código extensas y conversaciones de depuración.
- Despliegue self-hosted en estaciones de trabajo con 16 GB de VRAM: permite servir código con `llama-server` sin depender de la nube, útil para equipos con requisitos de privacidad.
- Generación de tests unitarios: dado que se ha ajustado con datos verificados (STaR Hard-380) y evaluado con EvalPlus, es adecuado para producir funciones y sus pruebas asociadas.
- Migración y refactorización de código: el contexto ampliado y el modo conversacional permiten pasar fragmentos extensos y obtener reescrituras razonadas.
- Investigación sobre poda de MoE: el repo y la card documentan la receta PQEP50 y la comparación con REAP25/REAP50, útil como referencia experimental.
- Integración en pipelines de evaluación de código en CI: mediante el servidor local y los parámetros documentados (`-ngl 99`, flash attention) para comprobar la tasa de aprobación de soluciones generadas.

## Benchmarks y rendimiento
Resultados reportados en la model card (arnés EvalPlus, greedy, no-thinking):

| Variante | Perfil VRAM | VRAM GPU | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---:|---:|---:|---:|---:|
| Qwen4-PQEP50-v3 (Q5_K_M, STaR Hard-380 Cured) | 16 GB | 18,10 GiB | 93,9% | 89,6% | 85,4% | 73,3% |
| Qwen4-PQEP50-v1 (Q5_K_M, Zero-Shot) | 16 GB | 13,09 GiB | 90,2% | 85,4% | 84,9% | 72,0% |
| Qwen4-REAP50-v1 (Q5_K_M, 1-Shot FP8) | 16 GB | 13,09 GiB | 87,8% | 84,8% | 83,9% | 70,6% |
| Qwen4-Unpruned (UD-IQ2_XS, 2-bit) | 16 GB | 12,13 GiB | 92,7% | 88,4% | 85,2% | 67,7% |
| Qwen4-REAP25-v1 (Q5_K_M, 24 GB) | 24 GB | 18,43 GiB | 92,1% | 87,2% | 87,3% | 73,5% |
| Qwen4-Unpruned (UD-Q3_K_XL, 24 GB) | 24 GB | 18,10 GiB | 91,5% | 89,0% | 88,1% | 73,3% |

Los deltas indicados en la card respecto a PQEP50-v1 zero-shot son +3,7 puntos en HumanEval, +4,2 en HumanEval+, +0,5 en MBPP y +1,3 en MBPP+. No se han publicado resultados de benchmarks en otros dominios (razonamiento general, matemáticas, multilingüe).

## Requisitos de hardware
- VRAM estimada: el perfil documentado para Q5_K_M indica 18,10 GiB de VRAM y se clasifica en el tier de 16 GB; el resto de cuantizaciones GGUF del repo (familia `q4_0` para PLE) no tienen cifras específicas.
- GPU recomendadas: GPU consumer de 16 GB o 24 GB (RTX 4090, RTX 4080/4080 Super para tier 16-24 GB); no se documentan cifras para A100/H100 en la model card.
- Cabe en GPU consumer: sí, según el tier declarado de 16 GB con Q5_K_M y la receta con `-ngl 99 -ot per_layer_token_embd=CPU` que descarga la PLE a CPU.
- Opciones de despliegue: `llama.cpp` (llama-server con `-hf`), explícitamente documentado. vLLM, TGI u Ollama no se mencionan en la card.
- Latencia y throughput: no disponibles en la información proporcionada.
- Comando de lanzamiento recomendado (16 GB VRAM, Q5_K_M):
  `llama-server -hf brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v3-GGUF:Q5_K_M -ngl 99 -ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on -c 65536 -fa on --reasoning-format deepseek --port 8080`

## Comparativa con modelos similares
La información disponible compara la propia familia de variantes derivadas de Qwen4-35B-A3B:

| Modelo | Parámetros | Contexto | Licencia | Fortaleza en código (HumanEval / HumanEval+) | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-PQEP50-v3 (este) | 39,4B totales (MoE) | 65.536 en la receta | Apache 2.0 | 93,9% / 89,6% | GGUF en HF |
| Qwen4-PQEP50-v1 | 39,4B totales (MoE) | No disponible | Apache 2.0 | 90,2% / 85,4% | GGUF en HF |
| Qwen4-REAP50-v1 | No disponible | No disponible | Apache 2.0 | 87,8% / 84,8% | GGUF en HF |
| Qwen4-REAP25-v1 | No disponible | No disponible | Apache 2.0 | 92,1% / 87,2% | GGUF en HF |
| Qwen4-Unpruned (2-bit y 3-bit) | 39,4B totales (MoE) | No disponible | Apache 2.0 | 91,5-92,7% / 88,4-89,0% | GGUF en HF |

No se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no evaluado en la card; las métricas reportadas son exclusivamente funcionales de código (EvalPlus).
- Contexto e idioma: los idiomas soportados no se declaran; la ventana de 65.536 tokens aparece en la receta de lanzamiento, no como especificación oficial del modelo.
- Licencia: Apache 2.0, uso comercial permitido conforme a esa licencia, pero deben respetarse las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Repositorio experimental: 0 descargas y 0 likes en el momento de la consulta; la card describe etapas internas (Stage 6.4) y un "Go/No-Go gate", lo que indica un uso de investigación más que de producción consolidada.
- Tamaño del repositorio elevado (107,2 GB) con múltiples cuantizaciones; el consumo de disco puede ser considerable.
- Los resultados de benchmarks son los declarados por el autor en la propia card, no verificados de forma independiente.
- La receta de lanzamiento depende de opciones concretas de `llama.cpp` (`-ot per_layer_token_embd=CPU`, `--reasoning-format deepseek`); cambios en versiones de `llama.cpp` pueden afectar al comportamiento.

## Enlaces
- Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v3-GGUF
- Variante anterior v2: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/brijksharma/Qwen4-Coding-Verified-Dataset
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
