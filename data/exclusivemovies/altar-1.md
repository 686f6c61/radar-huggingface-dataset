# ExclusiveMovies/altar-1

## Resumen
Altar-1 es una derivación podada y cuantizada de GLM-5.3, un modelo de mezcla de expertos (MoE) de 753B parámetros desarrollado originalmente por Z.AI / zai-org. El autor del repositorio (ExclusiveMovies) aplica REAP (Router-weighted Expert Activation Pruning) para eliminar el 34 % de los expertos enrutados, conservando 168 de 256 por capa, lo que reduce el modelo a 504B parámetros totales manteniendo los ~40B parámetros activos por token del original. Sobre ese recorte se aplica una cuantización INT4 W4A16 en formato compressed-tensors/AWQ, tomada de la base cyankiwi/GLM-5.3-AWQ-INT4.

El objetivo es servir el modelo en 4× NVIDIA H200 (arquitectura Hopper) con vLLM, con un peso total de 328 GB y espacio para una caché KV de 131 072 tokens. La propuesta es relevante porque demuestra que la poda de expertos sin reentrenamiento, combinada con cuantización de 4 bits, permite reducir el coste de inferencia de un MoE de gran escala sin tocar el enrutamiento ni los parámetros activos.

La model card declara una divergencia KL de 0,506 nats frente al GLM-5.3 completo en BF16 sobre un panel de 25 prompts, y advierte explícitamente de que la identidad byte a byte de los pesos no es verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GlmMoeDsaForCausalLM, model_type glm_moe_dsa) |
| Parametros totales | 504B (tras poda de expertos; el GLM-5.3 original tiene 753B) |
| Parametros activos | ~40B por token (8 de 168 expertos enrutados por capa) |
| Longitud de contexto | 131 072 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | INT4 W4A16 (compressed-tensors, AWQ) en expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible (no se declaran en la model card) |
| Licencia | other (GLM-5.3 License, Copyright (c) 2026 Z.AI) |
| Formato de pesos | safetensors (39 archivos de pesos; repo de 328 GB) |

## Arquitectura y entrenamiento
Altar-1 hereda la arquitectura de GLM-5.3: 78 capas ocultas, dimensión oculta de 6144 y un MoE con 256 expertos enrutados por capa en el original. La poda REAP puntúa cada experto según su contribución real ponderada por el router y elimina los menos útiles sin reentrenamiento, conservando 168 expertos por capa. El criterio de selección no es la frecuencia global, sino la mayor cuota de trabajo enrutado de un único dominio, de modo que cada dominio (código, idiomas raros, salida estructurada) mantiene sus especialistas. El enrutamiento no se modifica: cada token sigue usando 8 expertos, ahora entre los 168 supervivientes.

La cuantización W4A16 se aplica únicamente a los expertos enrutados; atención, experto compartido, capas densas y cabeza permanecen en BF16. vLLM selecciona automáticamente el kernel Marlin MoE. La calibración se realizó sobre trazas de ciberseguridad, código, tool calling, razonamiento, inglés y artículos multilingües de Wikipedia. El diff de configuración frente a zai-org/GLM-5.3 muestra 59 claves, 52 idénticas y 7 distintas: n_routed_experts (168 frente a 256), quantization_config (compressed-tensors W4A16 frente a fp8), head_dim (64 frente a 192), layer_types presente, bos_token_id 0, mlp_bias false y transformers_version 5.16.0.dev0 frente a 5.15.0.

## Capacidades
- Generación de texto conversacional (pipeline text-generation).
- Razonamiento y resolución de problemas multi-paso.
- Generación y análisis de código, incluyendo auditoría de seguridad según los productos del autor (Aikido Attack, AI Code Analysis, Deep Review).
- Tool calling y function calling, según la calibración declarada.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües parciales por calibración con Wikipedia multilingüe, aunque no se declara la lista de idiomas.
- Capacidades específicas de ciberseguridad por el dataset de calibración.
- No se declara soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Auditoría de código en CI/CD: el modelo puede integrarse en pipelines para revisar pull requests, detectar vulnerabilidades y sugerir parches, aprovechando su calibración en ciberseguridad y código y su ventana de 131 072 tokens para analizar ficheros completos.
- Análisis de seguridad de aplicaciones: con contexto largo puede revisar trazas, configuraciones y logs de un proyecto completo en una sola pasada, lo que encaja con los productos de Aikido que ya lo usan.
- Asistentes de programación con tool calling: al soportar function calling, puede invocar linters, ejecutores de tests o APIs internas dentro de un bucle agéntico.
- Generación de salida estructurada: la poda preserva especialistas por dominio, incluido el formato estructurado, lo que lo hace adecuado para extracción de JSON o esquemas en producción.
- Atención al cliente multi-turno: con 131 072 tokens de contexto puede mantener conversaciones largas con historial extenso y documentación de soporte inyectada.
- Razonamiento técnico y resolución de incidencias: su capacidad de razonamiento multi-paso permite diagnosticar fallos a partir de logs y documentación.
- Traducción y procesamiento multilingüe: la calibración con Wikipedia multilingüe lo hace utilizable en tareas de traducción y resumen, aunque sin garantía de cobertura de idiomas concretos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de rendimiento declarado es la divergencia KL frente al GLM-5.3 completo en BF16: 0,506 nats sobre un panel sellado de 25 prompts y el vocabulario completo de 154k. Como referencia, una build EXL3 del mismo recorte de 168 expertos mide 0,511 nats, lo que indica que el formato de cuantización apenas altera el resultado a este ancho de bits.

## Requisitos de hardware
- VRAM estimada: 328 GB de pesos, más la caché KV para 131 072 tokens a tamaños de lote de producción.
- GPU recomendadas: 4× NVIDIA H200 (o H100) con tensor parallelism 4; la model card exige arquitectura Hopper.
- No cabe en GPU de consumo: 328 GB superan con holgura cualquier RTX 4090 (24 GB) o similar.
- Despliegue: vLLM con `--tensor-parallel-size 4 --trust-remote-code --max-model-len 131072`; el kernel Marlin MoE se selecciona automáticamente.
- El proceso de poda y construcción se realizó en 8× NVIDIA RTX PRO 6000 Blackwell, no en el hardware de servicio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Altar-1 (este) | 504B totales, ~40B activos | 131 072 | INT4 W4A16 | GLM-5.3 License | Hugging Face, 53 descargas |
| zai-org/GLM-5.3 | 753B totales, ~40B activos | no disponible | fp8 | GLM-5.3 License | Hugging Face (oficial) |
| cyankiwi/GLM-5.3-AWQ-INT4 | 753B totales, ~40B activos | no disponible | INT4 W4A16 | GLM-5.3 License | Hugging Face |
| 0xSero/GLM-5.3-569B-W4A16 | 569B totales | no disponible | W4A16 | GLM-5.3 License | Hugging Face |
| 0xSero/GLM-5.3-500B-EXL3-3.0bpw | 500B totales | no disponible | EXL3 3.0 bpw | GLM-5.3 License | Hugging Face |

## Limitaciones y advertencias
- La identidad byte a byte de los pesos no es verificable: ninguno de los 39 archivos comparte nombre ni sha256 con GLM-5.3 ni con cyankiwi/GLM-5.3-AWQ-INT4. La procedencia se basa en la receta y la configuración, no en los bytes.
- Divergencia KL de 0,506 nats frente al modelo completo, medida sobre solo 25 prompts; puede no representar el comportamiento en dominios fuera de la calibración.
- La poda sin reentrenamiento puede degradar dominios poco representados en la calibración (ciberseguridad, código, tool calling, razonamiento, inglés y Wikipedia multilingüe).
- No se declara la lista de idiomas soportados; el rendimiento multilingüe es incierto fuera de los idiomas de Wikipedia usados en calibración.
- Licencia "other" (GLM-5.3 License): permite uso, copia, modificación, publicación, sublicencia y venta, pero exige incluir el aviso de copyright y permiso en todas las copias; revisar el texto completo en `altar-1-LICENSE-ZAI.txt` antes de uso comercial.
- Requiere hardware Hopper (H100/H200) y 4 GPU para el despliegue previsto; no es viable en infraestructura de consumo.
- Riesgo de alucinación no cuantificado en la información disponible.
- El repositorio tiene solo 53 descargas y 1 like, por lo que el soporte comunitario y la validación independiente son limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/altar-1
- Modelo base cuantizado: https://huggingface.co/cyankiwi/GLM-5.3-AWQ-INT4
- Modelo original: https://huggingface.co/zai-org/GLM-5.3
- Organización Z.AI: https://huggingface.co/zai-org
- Perfil de cyankiwi: https://huggingface.co/cyankiwi
- Perfil de 0xSero: https://huggingface.co/0xSero
- Build 569B W4A16: https://huggingface.co/0xSero/GLM-5.3-569B-W4A16
- Build EXL3: https://huggingface.co/0xSero/GLM-5.3-500B-EXL3-3.0bpw
- Estudio de fidelidad: https://huggingface.co/datasets/0xSero/glm-5.3-reap-fidelity-study
- Observaciones del proceso REAP: https://huggingface.co/datasets/0xSero/glm-5.3-reap-observations-v1
- Paper REAP: https://arxiv.org/abs/2510.13999
- Repositorio REAP de Cerebras Research: https://github.com/CerebrasResearch/reap
- Aikido Attack: https://www.aikido.dev/platform/attack
- AI Code Analysis: https://www.aikido.dev/code/code-audit
- Deep Review: https://help.aikido.dev/deep-review/how-deep-review-works
