# Ethan33X/Tractus-decision-9B

## Resumen

Tractus-decision-9B es un modelo de decisión de pase único desarrollado por Ethan33X, obtenido mediante post-entrenamiento a partir de Qwen/Qwen3.5-9B-Base. Su propósito no es la generación de texto libre, sino resolver un problema distinto: dado un estado de entrada (texto, JSON estructurado, tablas o contexto multimodal) y un conjunto de opciones candidatas, el modelo devuelve probabilidades calibradas sobre cada opción en un único forward pass, sin generar tokens. Esto lo sitúa en la categoría de modelos de enrutamiento y clasificación con calibración explícita.

El modelo tiene 8.953.803.264 parámetros (el autor lo describe como 9.24B en la model card) y se distribuye en formato safetensors con un repositorio de 17,9 GB. Su relevancia actual radica en que propone una alternativa de baja latencia a los grandes modelos generativos en tareas de decisión: según los datos declarados por el autor, resuelve 831 ítems con cero tokens generados y una latencia mediana de 47,4 ms, frente a los 26 s y 2.925 tokens medios de Qwen3.5-9B en modo thinking.

La arquitectura subyacente es la de Qwen3.5 (familia qwen3_5_text en transformers), reutilizada como backbone de decisión. El modelo está orientado a inglés, con licencia modified-mit (etiquetada como "other" en Hugging Face) y etiquetas que indican soporte multimodal, calibración, enrutamiento y razonamiento tipo "system-one".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag qwen3_5_text), post-entrenada como modelo de decisión de pase único |
| Parámetros totales | 8.953.803.264 (el autor indica 9.24B en la model card) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (contexto usado en la evaluación declarada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | modified-mit (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base y se post-entrena como modelo de decisión tipada. En lugar de producir texto autoregresivamente, recibe un estado y un conjunto de opciones y emite probabilidades calibradas sobre las opciones en un único forward pass, con cero tokens generados. La model card menciona una calibración denominada "Thermostasis" y una modalidad dual con enrutamiento "Gap-Only" (escalado a razonamiento deliberativo si la diferencia de logits Δz es menor o igual a un umbral e), así como un mecanismo de "Ratchet rescues". El modelo se presenta como parte de una familia con modos "Dual" y "GO" (Gap-Only) y variantes de 2B, 4B y 9B.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card referencia el paper arXiv:2611.40633 ("Tractus: Fast Dual-Mode Decision Foundation Models with Temperature-Guided Deliberation"), que sería la fuente técnica de la innovación de deliberación guiada por temperatura. Las etiquetas incluyen "multimodal", "classification", "calibration", "routing" y "system-one", lo que sugiere entrenamiento específico para decisión multimodal y clasificación calibrada.

## Capacidades

- Decisión de pase único: devuelve probabilidades calibradas sobre opciones candidatas sin generar tokens.
- Clasificación y enrutamiento: selección entre opciones tipadas, útil para routing de sistemas y clasificación de intenciones.
- Entrada multimodal: la etiqueta "multimodal" y la evaluación en Mind2Web Multimodal y New Yorker Caption indican manejo de contexto con imágenes.
- Entrada estructurada: soporta JSON y tablas como estado de entrada.
- Calibración: métricas ECE declaradas (Top-1 ECE agrupado de 0,0245), relevante para umbrales de confianza en producción.
- Razonamiento causal: evaluado en JevBench 231 con 79,22% de accuracy en pase único.
- Modo dual con escalado: variantes "Dual" y "GO" que escalan a deliberación cuando la confianza es baja.
- Capacidades multilingües: limitadas; el modelo declara únicamente inglés, aunque se evalúa en Global-MMLU-Lite no inglés.
- Tool calling / function calling: no disponible de forma explícita; la tarea When2Call sugiere decisión sobre cuándo invocar herramientas.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo clasifica la intención del usuario entre un conjunto de opciones y devuelve probabilidades calibradas, lo que permite derivar a un agente humano cuando la confianza es baja, con latencias de decenas de milisegundos.
- Clasificación de productos y consultas de búsqueda: la evaluación en Amazon ESCI (Macro-F1) indica uso directo para etiquetar relevancia en motores de búsqueda y catálogos, sustituyendo a un LLM generativo en el paso de clasificación.
- Decisión de invocación de herramientas en agentes: la tarea When2Call (75% en pase único) encaja con decidir si un agente debe llamar a una API o responder directamente, reduciendo coste frente a un modelo generativo.
- Moderación y triaje de contenido: la calibración permite fijar umbrales operativos y auditar la confianza de cada decisión sin depender de la generación de texto.
- Automatización de formularios y extracción estructurada: al aceptar JSON y tablas como estado, puede decidir entre campos o categorías en pipelines de procesamiento documental.
- Evaluación de interfaces y agentes web: la evaluación en Mind2Web Multimodal (88% en pase único) sugiere uso para decidir la siguiente acción en automatización de navegador.
- Filtrado previo en pipelines RAG: decidir si una consulta requiere recuperación o puede responderse directamente, con coste de inferencia muy bajo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Métrica | Tractus-decision-9B |
|---|---|---|
| Decision Index 0.3 | Balanced Skill | 46,03 |
| Decision Index 0.3 | Balanced Raw Accuracy | 59,32 |
| JevBench 231 | Overall Accuracy (pase único) | 79,22 |

Comparativa declarada por el autor en la model card (suite de 831 tareas, contexto de 262.144 tokens, BF16):

| Benchmark | Tractus-decision-9B | Tractus-9B (GO) | Qwen3.5-9B (Think) | Gemini Decision 1 | GPT-6 Luna | Gemini 3.5 Flash-Lite |
|---|---|---|---|---|---|---|
| JevBench (231) | 80,52% | 92,21% | 93,07% | 92,2% | 90,9% | 86,6% |
| Amazon ESCI (Macro-F1, n=100) | 63,12% | 55,75% | 65,23% | 58,7% | 54,7% | 47,2% |
| New Yorker Caption (n=100) | 78,00% | 64,00% | 68,00% | 79,7% | 68,4% | 73,7% |
| Mind2Web Multimodal (n=100) | 88,00% | 85,00% | 79,00% | 86,2% | 81,8% | 78,0% |
| PubMedQA (n=100) | 76,00% | 65,00% | 74,00% | 79,8% | 74,4% | 77,6% |
| Global-MMLU-Lite (12 no EN, n=100) | 67,00% | 79,00% | 72,00% | 86,0% | 79,6% | 78,8% |
| When2Call (n=100) | 75,00% | 84,00% | 84,00% | 79,9% | 70,4% | 60,9% |
| Pooled Top-1 ECE (↓) | 0,0245 | 0,0280 | — | 0,0250 | 0,0721 | 0,2104 |
| Latencia mediana (batch=1, ↓) | 47,4 ms | 7,22 s | 26,00 s | — | — | — |

En la comparativa de prompt unificado con splits completos (N=7.235), el autor declara JevBench 79,22% para Tractus-decision-9B frente a 90,91% de Tractus-9B (Dual) y 92,2% de Gemini Decision 1, y ESCI Macro-F1 de 37,68% en el split de 2.000 ítems. Todos estos datos proceden del autor y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,95B parámetros en BF16 se requieren aproximadamente 18 GB de pesos, más overhead de activaciones y contexto; en FP16 el orden de magnitud es similar. No se declaran cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 con contexto largo; una RTX 4090 (24 GB) puede alojar los pesos en BF16 pero el contexto de 262.144 tokens exige gestión cuidadosa de memoria.
- Cabe en GPU de consumo: sí en cuanto a pesos (24 GB), con limitaciones severas de contexto largo; no se documentan versiones GGUF.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: el autor declara 47,4 ms de latencia mediana con batch=1 y una plantilla (0,14 s con tres plantillas) en GPU emparejada, con cero tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tractus-decision-9B | 8,95B | 262.144 | Decisión de pase único calibrada | modified-mit | Hugging Face |
| Qwen3.5-9B (Think) | ~9B | no disponible | LLM generativo con thinking | según Qwen | Hugging Face |
| Tractus-9B (Dual/GO) | ~9B | 262.144 | Decisión dual con escalado | modified-mit | Hugging Face (familia Tractus) |
| Gemini Decision 1 | no disponible | no disponible | API comercial de decisión | propietaria | API comercial |

La ventaja diferencial de Tractus-decision-9B frente a Qwen3.5-9B es la latencia (47,4 ms frente a 26 s) y la calibración (ECE 0,0245), a costa de menor precisión en tareas que requieren deliberación (JevBench 80,52% frente a 93,07%). Frente a APIs comerciales, su ECE es competitivo con Gemini Decision 1 (0,0250) y mejor que GPT-6 Luna (0,0721).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); deben tratarse con cautela.
- El modelo solo declara inglés; su rendimiento en Global-MMLU-Lite no inglés (67%) es inferior al de varios comparadores.
- En tareas que requieren razonamiento deliberativo, el pase único pierde precisión frente a modos con escalado y frente a LLMs generativos.
- Licencia modified-mit con condiciones adicionales no detalladas en la información disponible; revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinación estructural bajo en clasificación, pero la calibración puede degradarse fuera de la distribución de entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No hay información sobre cuantizaciones oficiales ni soporte en motores de inferencia distintos de transformers.
- El contexto de 262.144 tokens exige hardware de gama alta y no está claro si se mantiene con precisión completa en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Ethan33X/Tractus-decision-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Paper: https://arxiv.org/abs/2611.40633
- Repositorio GitHub: https://github.com/XieShaocong33Ethan/Tractus
- Dataset Decision Index 0.3: https://huggingface.co/datasets/Ethan33X/tractus-decision-index-0.3
- Referencia de scores comerciales citada por el autor: https://www.datacamp.com/blog/gemini-decision-1
