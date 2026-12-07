# gizai/Ornith-1.5-9B-Gizlang-Q4

## Resumen

Ornith-1.5-9B-Gizlang-Q4 es una conversión cuantizada del modelo multimodal Ornith-1.5-9B, desarrollado originalmente por ornith-ai y empaquetado por el usuario gizai en el formato propietario `gizlang.llm.2`. Se trata de un modelo de lenguaje y visión de aproximadamente 9B parámetros (5.425.826.960 parámetros reales en los safetensors publicados), pensado específicamente como agente de programación local. La conversión aplica linear layers rotadas con Hadamard en códigos de 4 bits, una LM head de 6 bits y decodificación especulativa nativa mediante MTP (multi-token prediction), lo que permite ejecutarlo en GPU de consumo de 8 GB.

El modelo resuelve el problema de desplegar un agente de código capaz de razonar sobre repositorios y ejecutar tareas multi-paso en hardware modesto. Según la model card, el modelo base alcanza un 70,6% en SWE-bench Verified y un 47,0% en Terminal-Bench 2.1 con solo 9B parámetros, cifras competitivas para su tamaño. La versión cuantizada mantiene la torre de visión nativa (912 MB bajo demanda) y una caché KV de 4 bits que permite alojar hasta 122.500 posiciones en una RTX 4060 Laptop de 8 GB.

La relevancia actual radica en su empaquetado: un único binario de 66 MB sin dependencias de Python, PyTorch ni CUDA toolkit, con APIs compatibles con OpenAI y Anthropic (Claude Code), soporte MCP y capacidades de suspensión/reanudación de VRAM vía CUDA VMM. Está publicado bajo licencia MIT, aunque el runtime de inferencia (`giz`) es un binario propietario, un detalle importante para evaluaciones de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), tags indican `qwen3_5`; incluye capas recurrentes tipo DeltaNet según la model card |
| Parámetros totales | 5.425.826.960 (dato real de safetensors); el nombre comercial indica 9B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens según configuración de servicio; 65.536 recomendado para 8 GB |
| Tipos de cuantización | Q4 con rotación Hadamard en linears, LM head de 6 bits, caché KV de 4 u 8 bits |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | `gizlang.llm.2` (paquete propietario); el repo incluye safetensors; no se indica GGUF |

## Arquitectura y entrenamiento

La información disponible sobre el entrenamiento es escasa. El modelo base Ornith-1.5-9B emplea una arquitectura transformer multimodal con torre de visión nativa y, según la model card, capas recurrentes DeltaNet que reducen el consumo de memoria de la caché KV. Los tags del repositorio apuntan a una base tipo `qwen3_5`, lo que sugiere una arquitectura derivada de la familia Qwen 3.5, aunque no se confirma en la documentación. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal de esta conversión es el uso de rotación Hadamard aplicada a las matrices lineales antes de cuantizar a 4 bits mediante codebooks, una técnica que reduce el error de cuantización en pesos con valores atípicos. Además, incorpora decodificación especulativa nativa mediante MTP con una tasa de aceptación del 56%, lo que multiplica por 3,8 el throughput respecto a la decodificación sin draft (193 tok/s frente a 51 tok/s en una RTX 4060 Laptop). La torre de visión se carga bajo demanda (912 MB) y la caché KV puede configurarse en 4 u 8 bits.

## Capacidades

- Generación de texto, razonamiento y código en múltiples lenguajes de programación.
- Capacidades de agente de programación: resolución de issues, edición multi-archivo y ejecución de comandos en terminal (SWE-bench Verified, Terminal-Bench 2.1).
- Visión-lenguaje: pipeline `image-text-to-text`, con torre de visión nativa para entrada de imágenes.
- Soporte de tool calling y function calling a través de APIs compatibles con OpenAI Chat Completions y Responses API.
- Compatibilidad con Anthropic API, lo que permite apuntar Claude Code directamente al servidor local.
- Soporte de MCP (Model Context Protocol) para integración con herramientas externas.
- Decodificación especulativa nativa (MTP) para acelerar la inferencia.
- Multilingüe: inglés, chino, coreano, japonés y otros idiomas.
- Gestión de VRAM con suspensión y reanudación (`/v1/sleep`, `/v1/wake`) manteniendo los CUDA graphs.
- No se menciona explícitamente un modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Agente de programación local en portátil: el modelo puede ejecutarse en una RTX 4060 Laptop de 8 GB y resolver tareas de edición de código multi-archivo con 65K de contexto, manteniendo 122.500 posiciones de caché KV en VRAM. Es adecuado para desarrolladores que trabajan sin conexión o con requisitos de privacidad.
- Integración con Claude Code: al exponer una API compatible con Anthropic en `http://127.0.0.1:8000`, se puede usar Claude Code apuntando al modelo local, sustituyendo el backend en la nube por inferencia en la propia GPU.
- Automatización de terminal y CI/CD: con un 47,0% en Terminal-Bench 2.1, el modelo puede ejecutar comandos, interpretar salidas de herramientas y encadenar pasos en pipelines de integración continua o scripts de mantenimiento.
- Asistente de revisión de código con contexto largo: la ventana de hasta 131.072 tokens permite cargar repositorios completos o diffs extensos y generar revisiones o parches coherentes.
- Procesamiento de capturas y diagramas: gracias a la torre de visión, puede interpretar screenshots de interfaces, diagramas de arquitectura o imágenes de errores y generar explicaciones o código asociado.
- Servidor multi-cliente con concurrencia moderada: con `--slots 4` y caché KV de 4 bits, puede atender 2 flujos concurrentes a 359 tok/s totales en 8 GB, útil para equipos pequeños que comparten una GPU.
- Despliegue en hardware AMD o Apple Silicon: la model card reporta 48 tok/s en Radeon 8060S (Strix Halo) con ROCm/HIP y soporte Metal en Apple Silicon, lo que amplía las opciones fuera de NVIDIA.
- Prototipado de agentes con MCP: la compatibilidad con Model Context Protocol permite conectar el modelo a servidores de herramientas y orquestar flujos multi-paso sin escribir adaptadores propietarios.

## Benchmarks y rendimiento

Resultados del modelo base citados en la model card (no medidos sobre esta conversión):

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 70,6% |
| Terminal-Bench 2.1 (Claude Code) | 47,0% |

Rendimiento de inferencia medido en la conversión Gizlang Q4:

| Hardware | Configuración | Decode | Prefill | Capacidad KV |
|---|---|---:|---:|---:|
| RTX 4060 Laptop 8 GB | 1 stream, `--kv 4`, MTP | 193 tok/s | 1.532 tok/s (1K) | 122,5K posiciones |
| RTX 4060 Laptop 8 GB | 2 streams, `--slots 4` | 359 tok/s total | 1.530 tok/s | 118,1K posiciones |
| RTX 4060 Laptop 8 GB | Agente 6 turnos, 65K ctx | 409 tok/s (1 agente) / 314 tok/s (2 agentes) | 3,3–3,6 s TTFT tardío | Sin OOM |
| Radeon 8060S (Strix Halo) | ROCm/HIP, greedy | 48,0 tok/s | 886–895 tok/s (1K) | Contexto UMA completo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,51 GB de pesos + 912 MB de torre de visión bajo demanda; con caché KV de 4 bits cabe en 8 GB con 1,47 GB libres.
- GPU recomendadas: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop (8 GB) para el modo básico; 12–24 GB para mayor concurrencia y caché KV de 8 bits.
- Cabe en GPU de consumo: sí, en 8 GB con configuración `--context 65536 --kv 4 --slots 4`.
- Opciones de despliegue: runtime propietario `giz` (instalación vía `npm install -g @gizai/cli` o binario directo), con APIs OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 193 tok/s en decodificación de un solo flujo en RTX 4060 Laptop; 1.532 tok/s de prefill a 1K; TTFT de 3,3–3,6 s en turnos tardíos de agente con 3,7K tokens nuevos.
- Plataformas: Linux x86-64, macOS (Apple Silicon e Intel), Windows x64, AMD ROCm/HIP y Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Gizlang-Q4 | ~9B (5,43B reales) | hasta 131K | 70,6% (base) | MIT (runtime propietario) | Hugging Face, binario `giz` |
| Qwen2.5-Coder-7B | 7B | 128K | no disponible en la información | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| DeepSeek-Coder-V2-Lite | 16B MoE (2,4B activos) | 128K | no disponible en la información | DeepSeek License | Hugging Face |
| Codestral-22B | 22B | 32K | no disponible en la información | MNPL (no comercial) | Mistral API, Hugging Face |

La comparación con alternativas es limitada porque no se dispone de resultados de SWE-bench Verified de los modelos competidores en la información proporcionada. La ventaja principal de Ornith-1.5-9B-Gizlang-Q4 es su empaquetado para 8 GB de VRAM con decodificación especulativa nativa; su desventaja es la dependencia de un runtime propietario cerrado.

## Limitaciones y advertencias

- El runtime de inferencia `giz` es un binario propietario, no open source; aunque la model card afirma cero telemetría y verificación SHA-256, no es auditable a nivel de código.
- La licencia MIT cubre los pesos, pero el uso en producción depende de un binario cerrado cuya licencia de uso no se detalla en la información disponible.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas de código con APIs poco comunes o repositorios muy grandes.
- El contexto máximo práctico en 8 GB se limita a unos 118K–122K posiciones con caché KV de 4 bits; configuraciones mayores requieren más VRAM.
- Los idiomas soportados oficialmente son en, zh, ko, ja y multilingual; el rendimiento en castellano no está documentado.
- La tasa de aceptación de MTP del 56% implica que parte del speedup depende del contenido; en dominios muy distintos al de entrenamiento puede reducirse.
- No se han publicado datos sobre sesgos, composición del dataset ni procesos de alineación (RLHF/DPO) del modelo base.
- El formato `gizlang.llm.2` no es estándar; migrar a otros runtimes requeriría reconvertir desde el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Ornith-1.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Instalador y binarios: https://gizstack.com/ai/install
- Releases y digests SHA-256: https://gizstack.com/ai/releases
- Paquete npm del CLI: `@gizai/cli` (https://www.npmjs.com/package/@gizai/cli)
