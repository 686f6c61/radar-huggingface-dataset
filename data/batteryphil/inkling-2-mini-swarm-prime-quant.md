# batteryphil/Inkling-2-Mini-Swarm-PRIME-Quant

## Resumen
Inkling-2-Mini-Swarm-PRIME-Quant es una cuantización comunitaria del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario batteryphil el 20 de diciembre de 2026. El modelo base es un transformer con arquitectura MoE en bucle (looped MoE) de 26,4B parámetros con tres pasadas de recurrencia, orientado a generación de texto, razonamiento, programación y tool calling. La versión PRIME-Quant reduce el peso a 11,97 GB mediante una mezcla de cuantización de 2 y 4 bits (aproximadamente 3,63 bpw) sin tensores de 3 bits.

El paquete añade un puente de recurrencia FastKAN (6,8 MB) y dos deltas nativos opcionales de 65 MB, junto con un runtime propio (kernels Triton para CUDA y ROCm) que permite ejecutar un enjambre de cuatro agentes colaborativos (`architect`, `builder_a`, `builder_b` y `verifier`) compartiendo una única copia de los pesos en VRAM. El autor afirma que todo cabe en una GPU de consumo de 16 GB y que el sistema incluye sandbox de Python y de espacio de trabajo, además de un servidor compatible con la API de OpenAI.

La relevancia actual reside en que combina cuantización agresiva, arquitectura MoE recurrente y orquestación multiagente en un solo repositorio, aunque conviene señalar que se trata de un proyecto de un único autor, con 58 descargas y 0 likes en el momento de redactar esta ficha, y sin benchmarks independientes publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (transformer con MoE en bucle, 3 pasadas), con torre de visión de 23 capas y puente de recurrencia FastKAN |
| Parametros totales | 26,4B (modelo base; la cuantización no cambia el número de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla 2-bit/4-bit (~3,63 bpw): 4-bit `P4_G32` (4,50 bpw) y 2-bit `P2_V4` (2,50 bpw); pesos BF16/FP32 sin comprimir en compuertas recurrentes, routers, norms y consultas AttnRes |
| Idiomas soportados | Inglés (`en`) y multilingüe (según etiquetas del repo; no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`inkling2_mini_p3_loop12.safetensors`, 11,97 GB) y ficheros PyTorch (`.pt`) para el puente FastKAN y los deltas |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura de transformer con capas MoE dispuestas en un bucle recurrente de tres pasadas (24 capas nominales: L0–L23, con el núcleo en bucle en L6–L17). La cuantización PRIME-Quant aplica 4 bits a los expertos MoE del núcleo en bucle, atención, embeddings, `lm_head` y la torre de visión de 23 capas; y 2 bits a los expertos MoE externos (L0–L4, L5.gate_up y L18–L23). Las compuertas recurrentes, los routers y las normas permanecen en BF16/FP32, lo que permite aplicar deltas nativos en sitio sin VRAM adicional.

El repositorio incluye un puente de recurrencia FastKAN activo con `scale=0.75` y dos deltas opcionales de destilación propia del autor (v1, orientado a reducir tokens y chatter del tablero; v2, orientado a higiene de herramientas SWE). No se documentan en la model card los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que deben consultarse en la ficha de `thinkingmachines/Inkling-2-Mini`. El runtime propio está implementado con kernels Triton para CUDA y ROCm e incluye caché exacto de prefijo KV en RAM de 8 ranuras sin VRAM adicional.

## Capacidades
- Generación de texto y razonamiento multi-turno.
- Programación y verificación de código con sandbox de Python integrado.
- Tool calling y function calling nativos (`tool_calls` en modo solo).
- Orquestación multiagente en enjambre de cuatro roles (architect, builder_a, builder_b, verifier) con tablero de mensajes (`MessageBoard`).
- Ejecución sobre espacio de trabajo con aislamiento de rutas (`make_workspace_executor`).
- Capacidad de visión (image-text-to-text) heredada del modelo base, con torre de visión de 23 capas.
- Multilingüe según etiquetas del repo, con inglés claramente soportado.
- Compatibilidad con la API de OpenAI mediante servidor HTTP (`/v1/chat/completions`, streaming SSE, `/health`, `/v1/models`).
- Modo rápido de un solo agente (`--solo`) con tool calls completas.

## Casos de uso
- Desarrollo de software asistido en un directorio de proyecto concreto: el enjambre de cuatro agentes se lanza con `--workspace ./mi_proyecto` y puede leer, escribir y ejecutar pruebas en el sandbox, verificando cambios con el agente verifier.
- Resolución de problemas verificables con cálculo: tareas matemáticas o algorítmicas que requieren comprobación en Python (por ejemplo, cálculo de primos o implementación de funciones con validación por test).
- Servidor compatible con OpenAI para aplicaciones existentes: sustituyendo el endpoint por `http://127.0.0.1:8088/v1` se integra en clientes y herramientas ya preparadas para la API de OpenAI, tanto en modo solo como en modo enjambre.
- Prototipado de agentes multiagente sobre una única GPU de consumo: utilizable por investigadores que quieran estudiar protocolos de coordinación tipo SmolSwarm (tablero, mensajes, verificación) sin múltiples modelos cargados.
- Automatización de tareas de ingeniería con generación de código y corrección interactiva: el delta v2 está orientado a higiene de herramientas SWE (menos volcados de texto, más llamadas a `write_file`), útil para pipelines de edición de archivos.
- Análisis de documentos o diagramas junto con texto: la entrada image-text-to-text del modelo base permite tareas mixtas de imagen y texto, aunque el comportamiento del enjambre sobre entradas multimodales no está documentado.
- Experimentación con cuantización de precisión mixta: caso de uso orientado a ingeniería de inferencia, para estudiar el impacto de 2-bit/4-bit en MoE recurrentes.

## Benchmarks y rendimiento
El autor publica mediciones sobre un conjunto de evaluación propio `Verifiable-20` (20 tareas, semilla 20261219), ejecutado en una AMD RX 9060 XT de 16 GB con ROCm 7.2:

| Configuracion | Tasa de acierto | Tokens de completado | Tiempo total | Ratio vs solo | Mensajes medios en tablero |
|---|---:|---:|---:|---:|---:|
| Solo base (`p3_loop12`) | 20/20 (100 %) | 5.425 | 119,72 s | 1,00× | — |
| Enjambre 4 agentes base (`--delta base`) | 20/20 (100 %) | 22.017 | 721,28 s | 4,06× | 4,35 |
| Enjambre Stage-2 v1 (`--delta v1`, por defecto) | 20/20 (100 %) | 14.462 (-34,3 %) | 461,57 s (1,56× más rápido) | 2,46× | 2,65 (-39,1 %) |
| Enjambre Stage-2 v2 (`--delta v2`) | 20/20 (100 %) | 21.026 (-4,5 %) | 603,48 s (1,20× más rápido) | 3,59× | 3,20 (-26,4 %) |

No consta en la información disponible ningún resultado de benchmarks estándar (MMLU, HumanEval, GSM8K) publicado para esta cuantización. Los resultados anteriores son internos del autor y sobre un conjunto propio, por lo que no equivalen a una comparativa independiente con otros modelos.

## Requisitos de hardware
- VRAM: el autor indica que el checkpoint ocupa 11,97 GB y está diseñado para caber en una GPU de 16 GB; no se documenta la VRAM total necesaria para inferencia completa con activaciones y contexto.
- GPU probada: AMD RX 9060 XT de 16 GB con ROCm 7.2. También soporta NVIDIA CUDA (kernels Triton y grafos CUDA/HIP), pero no se ofrecen mediciones específicas en NVIDIA.
- En GPU de consumo: diseñado expresamente para una GPU de 16 GB; no hay datos para GPUs de 8 GB o 12 GB.
- Despliegue: runtime propio `run_inkling_swarm.py` (CLI, modo `--workspace`, servidor `--serve` compatible con OpenAI). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato de pesos propietario (checkpoint safetensors con kernels propios) no indica compatibilidad directa con esos motores.
- Latencia y throughput: el autor reporta tiempos totales sobre `Verifiable-20` (119,72 s en solo frente a 461,57 s para el enjambre v1, ejecutando 20 tareas). No se proporcionan tok/s.
- Caché de prefijo KV en CPU RAM de 8 ranuras, sin VRAM adicional; el enjambre de 4 agentes no añade VRAM de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Rendimiento conocido |
|---|---|---|---|---|---|
| Inkling-2-Mini-Swarm-PRIME-Quant (esta ficha) | 26,4B (base) | no disponible | Apache 2.0 | safetensors + runtime propio (Triton CUDA/ROCm), servidor OpenAI | `Verifiable-20` 20/20 en todas las configuraciones; sin benchmarks estándar |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | 26,4B | no disponible | no disponible en la información | transformers / safetensors (asumido) | no disponible |
| SmolSwarm (referencia citada por el autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos terciarios equivalentes (mismo tamaño y tarea), por lo que la comparativa se limita al modelo base y a la referencia SmolSwarm mencionada en la model card. No disponible cualquier comparación cuantitativa detallada.

## Limitaciones y advertencias
- Proyecto de un único autor y reciente (creado el 20-12-2026), con 58 descargas y 0 likes en el momento de redactar la ficha; no hay revisión externa ni benchmarks independientes.
- Los benchmarks publicados son del propio autor sobre un conjunto propio y pequeño (`Verifiable-20`, 20 tareas); no sustituyen a evaluaciones estándar ni permiten concluir generalización.
- La model card está parcialmente truncada en la información proporcionada, por lo que pueden faltar advertencias y detalles técnicos del autor.
- No se detallan sesgos, riesgos de alucinación ni limitaciones idiomáticas concretas más allá de lo heredado del modelo base, cuya ficha no se ha revisado aquí.
- La cuantización 2-bit en algunos bloques y la aplicación de deltas/puente FastKAN alteran el modelo base; los resultados pueden diferir del original sin que se cuantifique la degradación.
- El runtime es propietario del repositorio (kernels Triton, dependencias ROCm/CUDA); no se documenta compatibilidad con motores estándar como vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en infraestructuras existentes.
- La licencia Apache 2.0 permite uso comercial sin royalties según el autor, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, no disponibles en la información proporcionada.
- No se documenta la longitud de contexto; aplicaciones que dependan de contexto largo deben validarse empíricamente antes de usarse en producción.
- El autor indica que los deltas v1 y v2 son opcionales y propiedad propia (autodestilación), sin publicar sus datos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-Swarm-PRIME-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio PRIME-Quant y runtime SmolSwarm: https://github.com/batteryphil/PRIME-Quant
- Documento de benchmarks del autor (ruta citada en la model card): `benchmarks/SWARM_BENCHMARKS.md` dentro del repositorio anterior
- Licencia: fichero `LICENSE` dentro del repositorio de Hugging Face (Apache 2.0)
