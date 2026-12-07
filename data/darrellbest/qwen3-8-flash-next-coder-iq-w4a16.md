# darrellbest/Qwen3.8-Flash-Next-Coder-iQ-W4A16

## Resumen

Qwen3.8-Flash-Next-Magma-Coder-W4A16 es una cuantización no oficial de Qwen/Qwen3.8-Flash-Next, publicada por el usuario darrellbest bajo el paraguas de la familia "Magma-Coder". El modelo base lo desarrolla Qwen (Alibaba) y esta cuantización concreta no está afiliada ni respaldada por Qwen. El problema que resuelve es el de hacer servible en hardware razonable un modelo de 180.000 millones de parámetros con arquitectura de mezcla de expertos, manteniendo los 512 expertos enrutados de las 48 capas y la cabeza MTP, comprimiendo únicamente los expertos y las proyecciones de atención QSA a int4.

La build emplea el formato compressed-tensors W4A16 (pesos int4 simétricos, grupo de 128, búsqueda de escalas ponderada por imatrix) para vLLM con soporte `qwen4_exp`. El resto de componentes —expertos compartidos, routers, indexer, GDN, embeddings, lm_head, ramas de hiperconexión, cabeza MTP y torre de visión— se mantienen en bf16 byte a byte respecto al checkpoint oficial. La calibración se orientó específicamente a programación y uso agéntico, con un corpus de aproximadamente 1,5 millones de tokens compuesto por trazas de agentes de código, issues de SWE-bench Lite, tool calling y razonamiento matemático.

Es relevante ahora porque demuestra una ruta práctica para servir un MoE de gran tamaño con expertos en 4 bits sobre vLLM, incluyendo una tabla n-gram (PLE) de 128 entradas y unos 102 GB que se puede mantener en RAM de host mediante `VLLM_PLE_CPU_OFFLOAD=1`, dejando apenas unos 66 GB de pesos en las GPU. La licencia Qwen Community 1.0 impone condiciones específicas para Model-as-a-Service y asistentes de productividad que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con atención QSA, componentes GDN, ramas de hiperconexión, cabeza MTP y torre de visión; 48 capas y 512 expertos enrutados |
| Parametros totales | 179.999.981.459 (180 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (int4 simétrico, grupo 128, empaquetado pack-quantized) para expertos enrutados y proyecciones QSA; bf16 para el resto; tabla PLE n-gram en bf16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (compressed-tensors), con shards `model-000NN.safetensors`, índice `model.safetensors.index.json` y shards separados `model-ple-000NN.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 180.000 millones de parámetros organizado en 48 capas con 512 expertos enrutados por capa, todos ellos preservados en esta cuantización. La arquitectura incorpora atención QSA, componentes GDN, ramas de hiperconexión, una cabeza MTP (multi-token prediction) y una torre de visión, además de una tabla n-gram PLE de 128 entradas que ocupa unos 102 GB en bf16 y se distribuye en shards independientes para permitir su offload a RAM de host en vLLM. Los expertos compartidos, routers, indexer, embeddings, lm_head y demás módulos no cuantizados permanecen en bf16 idénticos al checkpoint oficial.

Esta build no es un fine-tune ni una poda: todos los pesos provienen del modelo original. La cuantización se realizó con búsqueda de escalas ponderada por una importance matrix (imatrix) recogida sobre texto de programación, tool calling, razonamiento y agentes, en lugar de texto web genérico. El corpus de calibración ronda 1,5 millones de tokens, todos renderizados a través de la plantilla de chat de Qwen3.8 (llamadas a herramientas en XML, `<tool_response>`, bloques de pensamiento). La composición es: 40 % agente (60 % transcripciones privadas de sesiones de agente de código filtradas y 40 % trayectorias del benchmark KannaCode), 25 % código (issues de SWE-bench Lite con sus parches gold y fuentes de Magma y KannaCode), 15 % tool calling (hermes-function-calling-v1 de NousResearch), 15 % razonamiento (MATH-500 y GSM8K) y 5 % general (ultrachat_200k). Un 10 % retenido por categoría se reservó solo para evaluación. El texto de calibración y la imatrix no se distribuyen. No se documenta en la información disponible si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia incluida en el repositorio.
- Programación: el modelo está calibrado específicamente sobre código, issues de SWE-bench Lite y fuentes de proyectos.
- Razonamiento y matemáticas: la calibración incluye MATH-500 y GSM8K, y la model card menciona bloques de pensamiento (etiquetas think) en el formato de chat.
- Tool calling / function calling: soportado mediante llamadas XML y `<tool_response>`, con calibración específica sobre hermes-function-calling-v1.
- Uso agéntico y razonamiento multi-paso: calibrado sobre trayectorias de agentes de código y del benchmark KannaCode.
- Visión: el modelo base incluye torre de visión, mantenida en bf16 en esta cuantización.
- Predicción multi-token: cabeza MTP preservada, útil para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en IDE: el modelo puede integrarse en extensiones de editor para autocompletado, refactorización y explicación de código, aprovechando que la imatrix se calibró sobre fuentes reales de proyectos y parches de SWE-bench Lite, lo que preserva mejor la precisión en los pesos relevantes para código.
- Resolución automática de issues: dado un issue y el repositorio, el modelo puede generar parches candidatos y ejecutar pruebas en un pipeline de CI/CD, apoyándose en el soporte de tool calling para invocar el sistema de build y los tests.
- Agente autónomo de ingeniería: con soporte de razonamiento multi-paso y llamadas a herramientas en XML, puede encadenar lecturas de ficheros, ediciones y ejecuciones de comandos dentro de un bucle de agente, escenario para el que fue calibrado explícitamente.
- Automatización de atención al cliente técnica: conversaciones multi-turno con contexto de documentación y llamadas a APIs internas mediante function calling, usando vLLM para servir varias sesiones concurrentes con expert-parallel.
- Generación de tests y documentación: a partir de código existente, producir suites de pruebas y documentación técnica, tarea alineada con la calibración en código y razonamiento.
- Análisis de repositorios con imagen: al conservar la torre de visión en bf16, puede procesar capturas de pantalla de interfaces, diagramas de arquitectura o errores visuales junto al código, en flujos de revisión asistida.
- Servicio interno de asistente de oficina y productividad: uso puramente interno sin exposición a terceros, exento de la cláusula 2 de la licencia según la propia model card, con despliegue en clúster con GPUs y offload de la tabla PLE a RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una comprobación puntual del error de cuantización: un 10,3 % de error relativo en los pesos int4 de un experto frente a su origen, cifra típica de 4 bits. Se indica expresamente que es un error a nivel de pesos y que no se ha medido KL de extremo a extremo para esta build.

## Requisitos de hardware

- VRAM estimada: unos 66 GB de pesos en GPU si se activa `VLLM_PLE_CPU_OFFLOAD=1`, ya que la tabla PLE de 102 GB se mantiene en RAM de host.
- RAM de host: aproximadamente 110 GB libres para alojar la tabla n-gram PLE.
- GPU recomendadas: la configuración de referencia usa tensor-parallel-size 4 con expert-parallel habilitado, lo que encaja en 4 GPU de 24 GB o más (por ejemplo, A100 40/80 GB, H100, L40S) según el reparto; no se especifican modelos concretos en la información disponible.
- GPU de consumo: no cabe en una sola GPU de consumo; el despliegue requiere varias GPU y offload de la tabla PLE.
- Opciones de despliegue: vLLM con soporte `qwen4_exp` (build principal de este repositorio); la familia Magma-Coder ofrece además builds GGUF para llama.cpp, LM Studio y Ollama, y MLX para mlx-lm y mlx-serve.
- Flags de despliegue: `--enable-expert-parallel` es necesario porque con cuantización de grupo 128 el tensor-parallel puro fragmenta las proyecciones down de 640 anchos por debajo de un grupo por rank; se recomienda `--compilation-config '{"mode": 0, "cudagraph_mode": "FULL_DECODE_ONLY"}'`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-Magma-Coder-W4A16 | 180 B (MoE) | no disponible | W4A16 int4 g128 + bf16 | qwen-community-1.0 | Hugging Face, vLLM |
| VnimanieAI/Qwen3.8-Flash-Next-W4A16 | 180 B (MoE) | no disponible | W4A16 int4 g128 (mismo esquema e ignore list) | qwen-community-1.0 | Hugging Face, vLLM |
| darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF | 180 B (MoE) | no disponible | Q4-uniform GGUF | qwen-community-1.0 | Hugging Face, llama.cpp, LM Studio, Ollama |
| darrellbest/Qwen3.8-Flash-Next-Base-GGUF | 180 B (MoE) | no disponible | Q8_0 (8 bits) | qwen-community-1.0 | Hugging Face, llama.cpp |

La diferencia principal frente a VnimanieAI es la calibración: esta build usa una imatrix orientada a código, agentes y tool calling, mientras que la referencia no detalla su corpus. Frente a las builds GGUF y MLX de la misma familia, la W4A16 es la única pensada para vLLM con expert-parallel y offload de la tabla PLE.

## Limitaciones y advertencias

- Es una cuantización no oficial de la comunidad, no afiliada ni respaldada por Qwen ni Alibaba; no debe presentarse como modelo oficial.
- El error de cuantización medido es del 10,3 % relativo en pesos de un experto; no hay medición de degradación end-to-end (KL) publicada para esta build.
- No se han publicado resultados de benchmarks, longitud de contexto ni lista de idiomas soportados en la información disponible.
- Riesgo de alucinación inherente a un modelo de lenguaje de este tamaño; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Qwen Community 1.0 exige mantener el aviso de copyright y licencia en todas las copias; los productos o servicios con más de 100 millones de usuarios activos mensuales o 20 millones de dólares de ingresos mensuales deben mostrar de forma destacada el nombre del modelo.
- La cláusula 2 exige una licencia separada de Qwen para cualquier uso comercial si el licenciatario (o una afiliada) opera un negocio de Model-as-a-Service o de AI Work Assistant (asistente de código o de productividad de oficina); el uso puramente interno sin exposición a terceros está exento. El resumen de la model card no constituye asesoramiento legal; prevalece el texto de LICENSE.
- El despliegue requiere varias GPU, expert-parallel y unos 110 GB de RAM de host para la tabla PLE; no es viable en una estación de trabajo de consumo.
- El texto de calibración y la imatrix no se distribuyen, lo que limita la reproducibilidad exacta de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Coder-iQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build GGUF recomendada: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF
- Build MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX
- Build GGUF PerExpert: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF-PerExpert
- Build MLX PerExpert: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX-PerExpert
- Original 8 bits (Q8_0 de Unsloth): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Base-GGUF
- Checkpoint W4A16 de referencia: https://huggingface.co/VnimanieAI/Qwen3.8-Flash-Next-W4A16
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- mlx-serve: https://github.com/ddalcu/mlx-serve
