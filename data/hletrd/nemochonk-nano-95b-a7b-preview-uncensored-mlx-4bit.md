# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple MLX del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) de Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B activos desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. El repositorio lo publica el usuario hletrd y proporciona pesos listos para ejecutar en Apple Silicon mediante Metal.

El modelo resuelve el problema de desplegar un modelo de clase frontera con una huella de GPU reducida: con solo 6,7B parámetros activos por token, cabe en una única H100 o H200 en FP8 y ofrece una ventana de contexto de 1M tokens, entrada multimodal (texto e imagen) y razonamiento ajustable (low, high, max). La versión Uncensored aplica una ablación de rechazo en dos pasadas, y esta cuantización MLX-4bit combina MXFP4 nativo para los expertos enrutados con 8 bits afines calibrados para las proyecciones de texto no enrutadas y BF16 para los pesos de visión.

Es relevante ahora porque permite ejecutar un modelo MoE de 95B con contexto de 1M tokens en hardware Apple Silicon con una degradación de calidad medida (KL medio de 0,04443 frente al modelo nativo), algo que hasta hace poco requería infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia mistral_large5 |
| Parametros totales | 95,2B (según model card del modelo base) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, group_size=32), 8-bit affine calibrado (proyecciones de texto no enrutadas, group_size=64), BF16 (pesos de visión) |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors MLX (mxfp4 + 8-bit affine), tokenizer tekken.json |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Tamaño del repositorio | 56,7 GB (bpw medio 4,52) |
| Librería | mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia mistral_large5, con 95,2B parámetros totales de los que 6,7B se activan por token. Fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, según indica la model card del modelo base. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La variante Uncensored del autor hletrd aplica una ablación de rechazo en dos pasadas (2-pass refusal-abliterated) sobre el checkpoint `b53157c9e7`. Esta cuantización MLX-4bit mantiene los expertos enrutados en MXFP4 nativo bit-exacto (OCP MXFP4, group_size=32), usa 8 bits afines calibrados para las proyecciones de texto no enrutadas (group_size=64) y conserva los pesos de visión en BF16. El repositorio incluye un cargador Metal independiente para Apple Silicon (`mlx_mistral_large5.py`) porque el soporte upstream de `mlx-lm` para `mistral_large5` aún está pendiente. La cuantización reporta un tamaño de 56,62 GB y 4,52 bits por peso.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable por petición: low (respuestas rápidas), high (equilibrio, valor por defecto) y max (razonamiento más exhaustivo).
- Entrada multimodal: texto e imagen de entrada, texto de salida (pipeline image-text-to-text).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Soporte multilingüe en aproximadamente 50 idiomas.
- Capacidades de código y tareas de terminal (según los benchmarks Terminal-Bench y FrontierCode reportados para el modelo base).
- Flujos agénticos y de múltiples pasos, con descomposición explícita de tareas y definición de herramientas.
- La model card del modelo base menciona flujos de tool calling en el contexto de prompting agéntico, aunque no se detalla el formato exacto.
- Parámetros de muestreo recomendados: temperature=1.0, top_p=1.0, min_p=0.005.

## Casos de uso

- Atención al cliente y copilotos conversacionales: el modelo gestiona conversaciones multi-turno con contexto de 1M tokens, lo que permite mantener el historial completo de una sesión larga sin truncar, con esfuerzo de razonamiento low para reducir latencia en producción.
- Generación de código en pipelines de CI/CD: con 6,7B parámetros activos y esfuerzo ajustable, puede integrarse en revisiones automáticas de código y generación de parches, usando esfuerzo max solo en casos complejos para controlar el coste.
- Procesamiento de documentos largos: la ventana de 1M tokens permite resumir, extraer información y responder preguntas sobre contratos, informes o bases de código completas en una sola pasada.
- Flujos agénticos de automatización: los benchmarks de AutomationBench-AA (70,2) y Terminal-Bench 4.1 (32,8) del modelo base indican buen rendimiento en tareas de automatización y terminal, adecuado para agentes que ejecutan comandos y llaman a herramientas.
- Análisis de imágenes con texto: al aceptar imagen y texto como entrada, sirve para extracción de información de capturas, diagramas o documentos escaneados en aplicaciones de escritorio en Apple Silicon.
- Investigación y fine-tuning local: al ser un modelo de pesos abiertos con cuantización MLX, investigadores pueden ejecutarlo y ajustarlo en un Mac con Apple Silicon sin infraestructura de GPU.
- Traducción y resumen multilingüe: con aproximadamente 50 idiomas soportados, cubre traducción y resumen en entornos empresariales multilingües.

## Benchmarks y rendimiento

Calidad de la cuantización frente al modelo nativo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (medida en WikiText-2, Mistral v15 chat y texto reservado, 160×512 tokens, incluyendo el desplazamiento por ablación):

| Variante | Tamaño | bpw | KL medio | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 4,52 | 0,04443 | 0,04176 | 0,03956 | 0,05198 | 91,50% | 7/7 |

Benchmarks del modelo base Mistral 5 Nano Preview (Artificial Analysis Intelligence Index v5.0.2, configuración Max):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,7 (parcial) | no disponible |

## Requisitos de hardware

- Esta cuantización MLX-4bit está pensada para Apple Silicon (Metal) y pesa 56,62 GB en disco; requiere un Mac con memoria unificada suficiente para cargar los pesos más el contexto (orientativamente 64 GB o más de memoria unificada para contexto corto; no se proporciona una cifra oficial de VRAM).
- El modelo base en FP8 está diseñado para ejecutarse en una única GPU H100 o H200, según la model card.
- No se indica compatibilidad con GPU consumer NVIDIA para esta cuantización MLX (la librería mlx es específica de Apple Silicon).
- Opciones de despliegue: MLX con el cargador incluido `mlx_mistral_large5.py` (obligatorio, ya que el soporte upstream de mlx-lm para mistral_large5 está pendiente); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX, Apple Silicon) |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | referenciado en benchmarks del modelo base |
| Qwen4 35B A3B | 35B / 3B | no disponible | no disponible | referenciado en benchmarks del modelo base |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | no disponible | referenciado en benchmarks del modelo base |

En el Intelligence Index del modelo base, Mistral 5 Nano Preview (35,7) supera a Inkling 2 Small (30,7), Qwen4 35B A3B (24,7) y Qwen3.8-Flash-Next (28,2), con ventajas especialmente marcadas en AutomationBench-AA (70,2 frente a 45,6 del siguiente) y Terminal-Bench 4.1 (32,8). La única métrica donde Inkling 2 Small supera a Mistral 5 Nano es GDP.pdf (25,2 frente a 23,6).

## Limitaciones y advertencias

- La variante Uncensored aplica ablación de rechazo: elimina los mecanismos de rechazo del modelo, lo que aumenta el riesgo de generar contenido inapropiado o dañino y puede degradar la calidad respecto al modelo original (la cuantización reporta un KL medio de 0,04443 que incluye el desplazamiento por ablación).
- La model card del modelo base advierte explícitamente que no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se reportan tasas específicas.
- La cuantización en 4 bits introduce pérdida de calidad medible (Top-1 del 91,50% frente al modelo nativo).
- El soporte de `mlx-lm` para `mistral_large5` está pendiente: es necesario usar el cargador incluido en el repositorio, lo que limita la integración con herramientas estándar.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones que deben revisarse antes de uso comercial; no se detallan los términos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026: es una publicación reciente sin validación comunitaria.
- Los idiomas exactos soportados no están listados en el repositorio (solo "aproximadamente 50" en la model card del modelo base).
- El conteo de parámetros del repositorio está marcado como no verificado por Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks detallados de la cuantización: BENCHMARKS.md (referenciado en el repositorio)
- Licencia: LICENSE.md (referenciado en el repositorio)
