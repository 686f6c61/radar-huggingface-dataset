# goodmai/Qwen3.8-27B-QTIP-2.5bpw-MLX

## Resumen

Qwen3.8-27B-QTIP-2.5bpw-MLX es una cuantización extrema de Qwen/Qwen3.5-27B publicada por el usuario goodmai para Apple Silicon, con cuantización QTIP de 2,5 bits por peso mediante trellis bitshift (L=16, V=2, HYB Q=9) y solo 10,00 GB de pesos. El objetivo es ejecutar un modelo de la familia Qwen de 27B en ordenadores Mac con memoria unificada limitada (validado en un Apple M4 Pro de 24 GB) a costa de una degradación mínima de calidad respecto a cuantizaciones de 3 bits.

La relevancia de esta ficha es práctica: el autor documenta que el checkpoint supera a cuantizaciones MLX affine de 3 bits y a PV-Tuning en perplejidad de WikiText-2 (16k) incluso con una huella inferior en 1,77 GB. La cuantización se aplicó a 400 proyecciones lineales combinando Kronecker RHT bilateral y feedback de Hessian BlockLDLQ.

No se dispone de datos de contexto, parámetros activos, composición de entrenamiento ni benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base en la información proporcionada; esta ficha distingue explícitamente lo verificado por el autor sobre la cuantización de lo no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; arquitectura detallada no disponible) |
| Parámetros totales | ~27B (inferido del nombre y del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP 2,5 bpw trellis bitshift (L=16, V=2, HYB Q=9) con Kronecker RHT bilateral y BlockLDLQ; etiqueta genérica "4-bit" en los tags |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo es un checkpoint cuantizado desde Qwen/Qwen3.5-27B. La técnica QTIP (Quantization with Trellis and Incoherence Processing) representa cada peso con 2,5 bits mediante un trellis bitshift con L=16, V=2 y una configuración HYB Q=9, aplicado a 400 proyecciones lineales del transformer. Se añaden Kronecker RHT bilateral (transformada de Hadamard aleatorizada) para reducir la incoherencia y un paso de feedback de Hessian BlockLDLQ para ajustar el error de cuantización bloque a bloque.

El único procedimiento de conversión documentado es `basalt models convert mlx-community/Qwen3.8-27B-GPTQ-4bit --experimental-qtip 2.5 --out ./out`, es decir, la cuantización QTIP se aplica sobre un checkpoint Qwen3.8-27B-GPTQ-4bit, no directamente sobre el Qwen3.5-27B citado como base (la model card mezcla ambas referencias). No hay información sobre datos de entrenamiento del modelo base, tokens de preentrenamiento, RLHF/DPO ni innovaciones de atención; estos datos se consideran no disponibles en la información suministrada.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tags `conversational`).
- Inferencia local en Apple Silicon con MLX y sirva vía Basalt.
- Integración con APIs locales de estilo OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Llamada a herramientas y agentes a través de la capa servida por Basalt (según la model card; no certificado sobre el checkpoint en sí).
- Razonamiento y código: capacidades heredadas del base Qwen3.5-27B, no documentadas en esta ficha.
- Multilingüe: no disponible.
- Capacidades de visión, audio o modo "thinking": no disponibles para este checkpoint.

## Casos de uso

- Inferencia local en Mac de 24 GB: un checkpoint de 10,00 GB deja más de 14 GB de memoria unificada para KV cache, lo que permite ejecutar un modelo de camada 27B con contexto razonable aunque la ventana exacta no esté documentada.
- Asistente personal offline en Apple M4 Pro: servir el modelo con `basalt serve --rest` y exponerlo como API local de estilo OpenAI para integrarlo en aplicaciones de escritorio sin depender de la nube.
- Pipelines con MCP: `basalt serve --mcp` permite conectar el modelo a clientes MCP y delegar tareas multi-paso en herramientas locales con un checkpoint de baja huella.
- Evaluación de cuantizaciones QTIP: el checkpoint reproduce resultados documentados (PPL WikiText-2 16k 4,621 y system-one 285/300) y sirve como referencia para comparar cuantizaciones de 2,5 bits frente a 3 bits affine y PV-Tuning en el mismo hardware.
- Desarrollo de aplicaciones conversacionales en macOS: usa `pipeline_tag: text-generation` y el modo conversacional sin requerir Python ni dependencias de CUDA.
- Pruebas de degradación de calidad bajo compresión agresiva: útil para investigadores que estudian el compromiso entre bpw, PPL y precisión en tareas concretas (p. ej. system-one accuracy de 95,0% medida por el autor).
- Prototipado de agentes en Apple Silicon antes de trasladar el despliegue a GPU CUDA con cuantizaciones más convencionales.

## Benchmarks y rendimiento

Métricas publicadas por el autor (Apple M4 Pro 24 GB):

| Métrica | Valor | Referencia |
|---|---|---|
| PPL WikiText-2 16k (`4×4096`) | 4,621 | MLX affine 3-bit: 4,702; PV-Tune 3-bit: 4,652 |
| System One Accuracy (`N=300`) | 285/300 (95,0%) | no disponible |
| Huella de pesos | 10,00 GB | Ahorro de 1,77 GB frente al 3-bit affine |

No se han publicado resultados estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Huella de pesos: 10,00 GB, medido por el autor; verificado en Apple M4 Pro con 24 GB de memoria unificada.
- VRAM/memoria mínima estimada: no disponible; con 10 GB de pesos, se necesita margen adicional para KV cache y activaciones. No inferir a partir del recuento de parámetros, que está sin verificar.
- GPU recomendadas: Apple Silicon (validado en M4 Pro 24 GB). Otras GPU consolidadas (A100, H100, RTX 4090) no se contemplan porque el formato es MLX/safetensors específico de Apple Silicon.
- Cabe en GPU de consumo: en Mac con memoria unificada; tarjetas CUDA de consumo no son compatibles directamente con el formato MLX.
- Opciones de despliegue: Basalt (macOS 27+, Swift 6.4, Apple Silicon), MLX. vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | PPL WikiText-2 (48k) o equivalente | Notas |
|---|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-QTIP-2.5bpw-MLX | ~27B | no disponible | apache-2.0 | MLX safetensors | 4,621 PPL WikiText-2 16k | 10,00 GB de pesos; Apple Silicon |
| MLX affine 3-bit (referencia del autor) | ~27B | no disponible | no disponible | MLX | 4,702 PPL WikiText-2 16k | Mayor huella (11,77 GB frente a 10,00 GB) |
| PV-Tune 3-bit (referencia del autor) | ~27B | no disponible | no disponible | MLX | 4,652 PPL WikiText-2 16k | Mejor que affine, peor que QTIP 2,5 |
| mlx-community/Qwen3.8-27B-GPTQ-4bit | no disponible | no disponible | no disponible | MLX | no disponible | Checkpoint de partida del proceso de conversión |

## Limitaciones y advertencias

- Cuantización de 2,5 bits: la compresión es muy agresiva; aunque la PPL supera a alternativas de 3 bits según el autor, el modelo puede sufrir degradaciones no medidas en tareas específicas o de contexto largo.
- Metodología no auditada: los resultados (PPL, system-one accuracy 285/300) proceden de la model card del autor, no de una evaluación independiente.
- Inconsistencia de nomenclatura: el nombre indica "Qwen3.8-27B" mientras que el `base_model` declarado es Qwen/Qwen3.5-27B y el comando de reproducción parte de Qwen3.8-27B-GPTQ-4bit; conviene verificar la ascendencia real antes de usarlo en producción.
- Formato no portable: los pesos están en formato MLX/safetensors y requieren Apple Silicon y la herramienta Basalt; no son directamente utilizables en pilas CUDA (vLLM, TGI).
- Licencia Apache 2.0 sobre el repositorio de cuantización; la model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos, por lo que deben verificarse los términos del modelo base.
- Idiomas, sesgos y riesgo de alucinación: no documentados en la información disponible.
- Instalación/conversión experimental: el comando de reproducción usa la bandera `--experimental-qtip`, por lo que la conversión no está estabilizada.
- Descargas bajas (59) y 0 likes: ecosistema mínimo, sin soporte comunitario documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-QTIP-2.5bpw-MLX
- Lanzador Basalt (1 clic): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-QTIP-2.5bpw-MLX&role=chat
- Sitio de Basalt: https://bas-alt.vercel.app
- Índice de agentes (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- Basalt en GitHub (v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt v0.11.0 (versión citada en la model card): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
