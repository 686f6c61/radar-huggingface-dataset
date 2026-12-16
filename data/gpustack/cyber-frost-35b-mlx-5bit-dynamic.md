# gpustack/Cyber-Frost-35B-MLX-5bit-dynamic

## Resumen

Cyber-Frost-35B-MLX-5bit-dynamic es una cuantización dinámica de precisión mixta en 5 bits del modelo Blackfrost-AI/Cyber-Frost-35B, publicada por gpustack para su uso nativo en Apple Silicon mediante la librería MLX. El modelo base emplea la arquitectura `qwen4_moe` y es multimodal (image-text-to-text), con un torre de visión preservada íntegramente en BF16. El checkpoint incorpora además un drafter especulativo (Blackfrost-AI/Cyber-Frost-35B-DFlash2) empaquetado bajo el directorio `speculator/`, lo que permite decodificación especulativa automática con el motor Genie.

La relevancia de esta ficha radica en que es un ejemplo de cuantización de precisión mixta con overrides por módulo (5 bits en las proyecciones base, 8 bits en capas sensibles como `lm_head` o `in_proj_qkv`, y BF16 en routers MoE, normas y torre de visión), lo que busca preservar la calidad del modelo original reduciendo el peso a aproximadamente 37,84 GiB repartidos en 33 shards. Está orientado a desarrolladores que quieran ejecutar un modelo MoE multimodal de 35B en un Mac con Apple Silicon sin recurrir a GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`) con torre de visión |
| Parametros totales | 35B (según el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, `group_size=64`, método RTN; precisión mixta: 5-bit (`Q5G64`) base, 8-bit (`Q8G64`) en módulos sensibles, BF16 en routers, normas y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 64-byte header-aligned), 33 shards, ~37,84 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts (`qwen4_moe`) con capacidad multimodal image-text-to-text. La cuantización realizada por gpustack aplica empaquetado affine de MLX con `group_size=64` y método RTN (round-to-nearest), con overrides de precisión por módulo definidos en `config.json`: los módulos `embed_tokens`, `in_proj_a`, `in_proj_b`, `shared_expert_gate` e `index_qk_proj` se mantienen en BF16 (111 overrides); `lm_head`, `input_mix_weight_down`, `input_mix_weight_up`, `in_proj_qkv`, `in_proj_z`, `out_proj` y otros nueve tipos de módulo se cuantizan a 8 bits (415 overrides); el resto de proyecciones quedan en 5 bits.

La torre de visión (`vision_tower.*`), las normas, los routers MoE (`mlp.gate`), `A_log`, `dt_bias` y `conv1d` se preservan en BF16 para evitar degradación en componentes sensibles. Adicionalmente, el checkpoint incluye bajo `speculator/` el drafter Blackfrost-AI/Cyber-Frost-35B-DFlash2, que actúa como modelo especulativo para acelerar la generación. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y conversación multi-turno (etiqueta `conversational`).
- Decodificación especulativa integrada mediante el drafter `speculator/` (DFlash2).
- Ejecución nativa en Apple Silicon con MLX y el motor Genie (kernels Metal / Metal 4).
- Soporte de cuantización mixta dinámica con preservación de módulos sensibles.
- Capacidades de tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está diseñado para ejecutarse con Genie en macOS 14.0+ (recomendado 26.0+), aprovechando kernels Metal y el drafter especulativo para reducir latencia en un equipo de escritorio sin GPU dedicada.
- Asistentes multimodales de escritorio: al aceptar imagen y texto, puede integrarse en aplicaciones de análisis de capturas, documentos escaneados o imágenes médicas no críticas ejecutándose íntegramente en local.
- Prototipado de agentes conversacionales: la etiqueta `conversational` y el pipeline image-text-to-text permiten construir chatbots con entrada visual para pruebas internas antes de desplegar en producción.
- Evaluación de cuantizaciones de precisión mixta: investigadores pueden comparar este checkpoint 5-bit dynamic frente al modelo BF16 original para medir la degradación introducida por la cuantización en tareas de visión y lenguaje.
- Generación de código asistida en local: el modelo base es de propósito general y puede usarse para autocompletado o generación de funciones (el ejemplo de la model card es una función Fibonacci en Python), siempre que se valide la calidad tras la cuantización.
- Servicio HTTP local con Genie: los comandos `genie serve` y `genie start` exponen el modelo como endpoint, lo que permite integrarlo en pipelines de CI/CD o herramientas internas que consuman una API local compatible.
- Decodificación especulativa como caso de estudio: el empaquetado del drafter DFlash2 bajo `speculator/` sirve como referencia para implementar decodificación especulativa en otros modelos MoE sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: ~37,84 GiB de pesos en disco (33 shards); en memoria unificada de Apple Silicon se necesita espacio adicional para el contexto y el drafter, por lo que se recomienda un Mac con al menos 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con Metal; no está pensado para GPUs NVIDIA/AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; está orientado a Mac con memoria unificada, no a GPUs de consumo con VRAM dedicada.
- Opciones de despliegue: Genie (recomendado, `npm install -g --ignore-scripts @gpustack/genie`), librería MLX y `mlx-vlm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que Genie carga automáticamente el drafter `speculator/` para decodificación especulativa, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato/Plataforma |
|---|---|---|---|---|---|
| gpustack/Cyber-Frost-35B-MLX-5bit-dynamic | 35B (no verificado) | no disponible | Sí (image-text-to-text) | Apache 2.0 | MLX safetensors, Apple Silicon |
| Blackfrost-AI/Cyber-Frost-35B (original) | 35B | no disponible | Sí | Apache 2.0 | BF16, sin cuantizar |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | no disponible | no disponible | no disponible | Apache 2.0 | Drafter especulativo |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 5 bits puede introducir degradación en tareas sensibles; aunque se preservan routers, normas y torre de visión en BF16, no se han publicado evaluaciones comparativas frente al modelo original.
- El tamaño de parámetros (35B) figura en el nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- Requiere Apple Silicon y macOS 14.0+ (recomendado 26.0+) con Node.js 18+ para Genie; no es desplegable en GPUs NVIDIA/AMD con las herramientas indicadas.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base y el drafter mantengan la misma licencia (ambos figuran como Apache 2.0 en la model card).
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- No se han publicado benchmarks ni cifras de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cyber-Frost-35B-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter especulativo: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Genie: https://github.com/gpustack/genie
