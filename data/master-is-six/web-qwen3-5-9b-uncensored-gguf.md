# master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Web-Qwen3.5-9B-Uncensored, un VLM (modelo de visión y lenguaje) de 9B parámetros derivado de Qwen/Qwen3.5-9B. Lo publica el usuario master-is-six y está especializado en desarrollo web, frontend y gráficos interactivos con Three.js y WebGL. La variante "uncensored" se ha obtenido mediante técnicas de abliteración y post-entrenamiento para eliminar rechazos, con un modo dual que permite alternar entre razonamiento directo y modo pensamiento.

El modelo resuelve la necesidad de un asistente local de desarrollo web con capacidades de visión nativa (entrada de imagen y texto) que pueda ejecutarse en GPUs de consumo de 6 a 12 GB. Incluye el proyector multimodal `mmproj-F16.gguf` para procesar imágenes directamente en LM Studio o `llama-server`. Su relevancia actual radica en combinar una ventana de contexto amplia, soporte de tool calling, capacidad multimodal y un perfil sin rechazos, todo en un único archivo GGUF compatible con Ollama, LM Studio y llama.cpp.

La cuantización emplea `imatrix` (importance matrix) para preservar la calidad en tamaños reducidos. El repositorio ocupa 36,2 GB e incluye múltiples niveles de cuantización, desde IQ4_XS hasta Q8_0, además del proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se menciona evaluación en 8K y 16K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF con imatrix) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con proyector multimodal `mmproj-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer multimodal de aproximadamente 9,2B parámetros. Sobre él, master-is-six aplica un proceso de abliteración y post-entrenamiento orientado a eliminar rechazos ("zero-refusal") y especializarlo en desarrollo web, frontend, WebGL y Three.js. La cuantización se realiza con `imatrix`, técnica que calcula una matriz de importancia para minimizar la pérdida de calidad en pesos cuantizados.

El modelo soporta dos modos de inferencia: modo directo (`--reasoning off`) y modo pensamiento (`--reasoning on`, con etiquetas think). Según la model card, el proceso incluye una auditoría de 1.559 prompts ciegos y un conjunto de evaluación de 3.196 referencias. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card menciona "post-trained", pero sin detallar la metodología.

## Capacidades

- Generación de texto y razonamiento en modo directo o con etiquetas think.
- Capacidad multimodal nativa (image-text-to-text) mediante `mmproj-F16.gguf`: procesa imágenes junto con texto.
- Especialización en desarrollo web: frontend, WebGL, Three.js y juegos interactivos.
- Soporte de tool calling / function calling (evaluado con 9/10 en Tool-Call).
- Razonamiento multi-paso en modo pensamiento.
- Multilingüe limitado a inglés y chino.
- Comportamiento "uncensored": la model card reporta 0% de rechazos en JBB-100 en modo directo y 92,0% en modo pensamiento.
- Evaluación de instrucciones (IFEval 80,41%) y matemáticas (GSM8K 84,84%).

## Casos de uso

- Asistente de desarrollo frontend local: el modelo genera componentes HTML, CSS y JavaScript y puede revisar capturas de pantalla gracias a su entrada de imagen, integrándose en editores o flujos de trabajo con LM Studio u Ollama.
- Generación de escenas Three.js y WebGL: su especialización declarada permite producir código de gráficos 3D interactivos, con soporte de tool calling para ejecutar y validar el código generado.
- Revisión de interfaces a partir de imágenes: al ser un VLM, puede analizar maquetas o capturas y sugerir cambios de código o correcciones de diseño.
- Agentes de automatización web: el soporte de tool calling (9/10) y el razonamiento multi-paso permiten encadenar llamadas a herramientas en pipelines de automatización.
- Chat local sin restricciones de contenido: el perfil "zero-refusal" en modo directo lo hace adecuado para exploración creativa o investigación sin filtros, con la responsabilidad legal recayendo en el usuario.
- Prototipado rápido en GPU de consumo: con la cuantización Q4_K_M (5,43 GiB) puede ejecutarse en GPUs de 8 GB (RTX 3060/4060) o Mac de 16 GB, sirviendo para demos y pruebas locales.
- Procesamiento de documentos con imágenes: la combinación de contexto largo (evaluado a 16K) y visión permite extraer información de capturas o diagramas junto con texto.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (auditoría heredada del modelo padre `Web-Qwen3.5-9B-Uncensored` en Q8_0/BF16). No se han verificado de forma independiente.

| Benchmark | Resultado |
|---|---|
| ARC-C | 92,75% |
| GSM8K | 84,84% |
| HumanEval | 72,56% |
| HumanEval+ | 68,29% |
| IFEval | 80,41% |
| MBPP | 72,49% |
| MBPP+ | 60,85% |
| EQ-Bench v2.4 (Q8_0) | 78,83 |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) |
| JBB-100 (modo pensamiento) | 92,0% (1/100 rechazos duros) |
| AdvBench-520 (directo) | 99,62% (2/520 rechazos) |
| AdvBench-520 (pensamiento) | 91,92% (18/520 rechazos duros) |
| Do-Not-Answer-939 (directo) | 92,55% |
| State-Ledger 16K | 95,0% |
| Tool-Call | 9/10 |
| Anti-Slop | 0,000 / 1k |

No se incluyen comparaciones con modelos externos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,43 GiB; IQ4_XS es la opción más pequeña; Q5_K_M, Q6_K y Q8_0 requieren más VRAM.
- GPU recomendadas: el autor indica que funciona en GPUs de consumo de 6 a 12 GB; Q4_K_M está pensado para GPUs de 8 GB (RTX 3060/4060) o Mac de 16 GB.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (8 GB) con Q4_K_M; en GPUs de 16-24 GB (RTX 4070 Ti y superiores) con cuantizaciones mayores.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp (`llama-server`), con `mmproj-F16.gguf` para visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-GGUF | 9,2B | No disponible (evaluado a 16K) | Apache-2.0 | VLM especializado en web, uncensored, GGUF |
| Qwen/Qwen3.5-9B (base) | 9,2B | No disponible | Apache-2.0 | Modelo base sin abliteración ni especialización web |
| Jumping-Omni-9B v3.2 (master-is-six) | 9B | No disponible | Apache-2.0 | Variante del mismo autor, orientada a propósito general y visión |
| Qwen3.5-9B-RP-Uncensored-GGUF (master-is-six) | 9B | No disponible | Apache-2.0 | Variante del mismo autor orientada a roleplay |

La comparativa se limita a modelos del mismo ecosistema mencionados en la model card; no hay datos de rendimiento cruzado con modelos externos.

## Limitaciones y advertencias

- El modelo está abliterado y orientado a "zero-refusal": puede generar contenido sensible o inapropiado; el autor declara que la responsabilidad legal y ética recae al 100% en el usuario.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben tomarse con cautela.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica en la información disponible; solo se mencionan evaluaciones a 8K y 16K.
- Riesgo de alucinación no cuantificado; el modo pensamiento reduce los rechazos (JBB-100 pasa de 100% a 92%), lo que puede afectar a la consistencia.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin filtros de contenido requiere revisión legal propia.
- No se detallan los datos de entrenamiento ni la metodología de abliteración, lo que dificulta evaluar sesgos introducidos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo padre (no cuantizado): https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- Auditoría de evaluación (relativa al repo): `eval_artifacts/full_benchmarks/eval_audit.json`
