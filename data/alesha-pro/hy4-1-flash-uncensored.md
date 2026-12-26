# alesha-pro/Hy4.1-Flash-Uncensored

## Resumen

Hy4.1-Flash-Uncensored es un repositorio de cuantizaciones GGUF creado por el usuario alesha-pro sobre el modelo base tencent/Hy4.1-flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 224.000 millones de parámetros con ventana de contexto de 256.000 tokens, capacidades de visión, modo de razonamiento (etiquetas think) y tool calling. El paquete no modifica los pesos originales: los GGUFs se publican sin alteraciones y el mecanismo de desbloqueo se aplica en tiempo de ejecución mediante un vector de control de rechazo de rango 3 sobre 42 capas.

El objetivo del proyecto es doble: reducir la huella de memoria de un MoE de ese tamaño para que pueda ejecutarse en configuraciones de 1 a 4 GPUs de 24 GB (RTX 3090/4090), y eliminar los rechazos mediante una bandera de configuración sin degradar el modelo. Incluye además un borrador especulativo DFly2.1, un predictor ExpertNet para el offload de expertos y streaming de la tabla Engram desde NVMe.

Es relevante porque, según la model card, permite servir el modelo con contexto completo de 256K y una API compatible con OpenAI en hardware de consumo, con velocidades reportadas de hasta 160 tok/s en 4× RTX 3090, algo inusual para un MoE de esta escala.

## Especificaciones tecnológicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) según empaquetado; modelo base tencent/Hy4.1-flash |
| Parámetros totales | 224B (según la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | GGUF: Maya-XS-8GB, Maya-XS, Maya-S, Maya-M, Maya-L, AngelSlim/Q3_K, AngelSlim/Q4_K_M, AngelSlim/IQ2_AH; weights bf16 para el proyector de visión (`mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (campo `license: other`) |
| Formato de pesos | GGUF, con componentes auxiliares en `.bin` y `.gguf` (vector de control, drafter, predictor) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 224B de parámetros de Tencent de la familia Hy4.1-Flash, con contexto de 256K, capacidades de visión y modo de razonamiento mediante etiquetas think. La model card no publica detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

El repositorio añade varias piezas de inferencia no presentes en el modelo original: un vector de control de rechazo de rango 3 de 1,6 MB aplicado a lo largo de las capas 1 a 41 y escalable con `--cvec-scale`, un borrador especulativo DFly2.1 cuantizado Q8_0 (908 MB) para decodificación especulativa, un predictor ExpertNet entrenado para decidir qué expertos mantener en VRAM, y un mecanismo de streaming directo desde NVMe (`O_DIRECT`) de la tabla n-gram Engram de 63 GB, que ahorra unos 59 GB de RAM del sistema. La ejecución se realiza con el motor Strata del autor y un fork de `llama.cpp`/runtime propio; requiere compilación con CUDA (`sm_86`, `sm_89` o `sm_120`).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj-Hy4.1-flash-bf16.gguf`.
- Tool calling y function calling.
- Ejecución de agentes y razonamiento multipaso a través de la API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 256K tokens, compatible con flujos de conversación y documentos extensos.
- Desbloqueo de rechazos mediante vector de control activable o desactivable, sin modificación permanente de los pesos.
- Capacidades multilingües: no disponibles en la documentación proporcionada.

## Casos de uso

- Servicio local de chat con contexto corporativo completo: el modelo admite 256K tokens, por lo que puede ingerir documentación extensa o historiales en una sola petición y exponerse en Open WebUI o SillyTavern a través del servidor local compatible con OpenAI.
- Asistentes de código en IDE: integrado en Cursor o Claude Code usando tool calling y la API compatible con OpenAI, permitiendo consultas sobre repositorios grandes sin truncar archivos clave gracias al contexto de 256K.
- Pipelines de agentes multipaso: con soporte de function calling y razonamiento por pasos, puede orquestar herramientas locales (búsqueda, ejecución de código, consultas a bases de datos) en un entorno controlado y con pesos 100 % locales.
- Atención al cliente con multimodalidad: el soporte `image-text-to-text` permite procesar capturas, tickets o documentación escaneada junto con conversaciones multipliegue, manteniendo la ventana de contexto 256K.
- Investigación en moderación y red teaming: al disponer de un vector de control activable o desactivable, es posible comparar el comportamiento con y sin refusals para estudiar seguridad de modelos sin reentrenar.
- Laboratorios de IA con hardware limitado: usuarios con 1–2 GPUs de 24 GB y SSD NVMe pueden ejecutar un MoE de 224B con cuantizaciones Maya-XS-8GB/Maya-S y streaming desde disco, sirviendo una API compatible con OpenAI sin depender de la nube.
- Benchmarks de generación especulativa: la inclusión del drafter DFly2.1 permite medir ganancias de velocidad (reportadas de 2× a 3×) manteniendo calidad exacta en outputs, útil en experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí reporta cifras de rendimiento de motor:

| Configuración | Generación | Prefill | Comentario |
|---|---:|---:|---|
| 1× 24 GB (Maya-XS-8GB / Maya-S) | 27–35 tok/s | 1.100+ tok/s | Contexto 256K con streaming NVMe de Engram |
| 2× 24 GB (Maya-XS-8GB) | 139 tok/s | no disponible | A 256K, cabe 100 % en VRAM |
| 2× 24 GB (Maya-S) | 95 tok/s | no disponible | Mayor precisión que Maya-XS-8GB |
| 4× 24 GB (Maya-S) | 147 tok/s | no disponible | Cabe 100 % en VRAM |
| 4× 24 GB (AngelSlim/Q3_K) | 117 tok/s | no disponible | A 256K, mayor IQ |
| 1× 24 GB (según cabecera) | hasta 160 tok/s | hasta 1.992 tok/s | Cifra agregada de la cabecera, no desglosada por configuración |

## Requisitos de hardware

- VRAM y RAM según tamaños de tronco (trunk) listados: 43,6 GB (Maya-XS-8GB), 44,8 GB (Maya-XS), 53,0 GB (Maya-S), 68,4 GB (Maya-M), 89,5 GB (Maya-L), 71,6 GB (AngelSlim/IQ2_AH), 92,0 GB (AngelSlim/Q3_K), 105,0 GB (AngelSlim/Q4_K_M); sumar 63 GB de tabla Engram (streaming NVMe con `O_DIRECT` alivia ~59 GB de RAM), 908 MB del drafter DFly2.1 y 1,6 MB del vector de control.
- Configuraciones objetivo declaradas: 1× 24 GB (+ 64 GB RAM y SSD NVMe), 2× 24 GB (48 GB VRAM) y 4× 24 GB (96 GB VRAM); también 128 GB+ en memoria unificada/estación de trabajo para Maya-L o Q4_K_M.
- GPUs mencionadas: RTX 3090 (CUDA `sm_86`), RTX 4090 (`sm_89`), RTX 5090 (`sm_120`); requisito de Linux, NVIDIA CUDA, CMake, Ninja y Python 3.11+.
- Conviene tener en cuenta que el repositorio completo pesa 697,8 GB según los metadatos, aunque la descarga puede seleccionarse mediante filtros `--include` por carpeta.
- Opciones de despliegue: motor Strata del autor con scripts `configs/hy41-1gpu-256k-nvme.sh`, `configs/hy41-2gpu-256k.sh` y `configs/hy41-4gpu-256k.sh`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`); no se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia/throughput: ver tabla de benchmarks de motor; el prefill va de 1.100+ tok/s en 1 GPU hasta 1.992 tok/s en el máximo reportado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Hy4.1-Flash-Uncensored (este repo) | 224B MoE | 256K | tencent-hy-license | GGUF, runtime Strata | Vector de control de refusals, drafter DFly2.1, streaming Engram NVMe |
| tencent/Hy4.1-flash (base) | 224B MoE | 256K | tencent-hy-license | pesos originales | Sin desbloqueo ni optimizaciones de offload/streaming de este repo |
| Otras cuantizaciones GGUF de MoE de escala similar | no disponible en la información | no disponible | no disponible | GGUF | No se dispone de datos verificados para comparar en esta ficha |

## Limitaciones y advertencias

- La licencia `tencent-hy-license` impone condiciones propias; el uso comercial requiere revisar el texto completo del archivo `LICENSE` antes de desplegar.
- El modelo está explícitamente desbloqueado de rechazos: elimina barreras de seguridad del modelo original y puede generar contenido dañino o inapropiado para entornos de producción sin moderación adicional.
- No hay datos verificados de benchmarks de calidad; las afirmaciones de "zero weight degradation" y "100 % untouched" son del autor y no cuentan con evaluación independiente en la información disponible.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Riesgo de alucinación: al ser un MoE de gran escala con modo de razonamiento think, es esperable cierto grado de fabricación de datos; conviene aplicar citas y validación cuando se use para respuestas factuales.
- La cuantización a 2-3 bits (IQ2_AH/Q3_K) y el offload de expertos a RAM pueden degradar la precisión respecto a bf16/fp16; algunos tamaños son "near-lossless" solo en 4 bits.
- El despliegue exige Linux, CUDA y compilación manual con el motor Strata; no hay scripts para vLLM, TGI u Ollama en la información disponible.
- El repositorio completo ocupa 697,8 GB; es necesario seleccionar carpetas por `--include`, y las versiones de 1–2 GPUs dependen intensamente del rendimiento de la SSD NVMe.
- El recuento de parámetros no está verificado por el repositorio (la propia ficha avisa de ello).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alesha-pro/Hy4.1-Flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Motor Strata (fork atmosférico para Hy4.1-Flash y CUDA `sm_86`): https://github.com/alesha-pro/Strata (rama `hy41-flash-sm86`)
