# loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated.Q4_K_M.gguf` del autor mradermacher. El modelo subyacente es una variante "abliterated" (sin rechazos, con las direcciones de rechazo suprimidas mediante edición de pesos) de Qwen3-Coder-30B-A3B-Instruct, un modelo de mezcla de expertos orientado a generación de código. El paquete está generado con la herramienta `loom-port`, sin intervención de un LLM en el proceso, y está pensado para ejecutarse en GPUs AMD mediante el runtime `hrx-loom`.

El interés práctico del paquete reside en su objetivo de rendimiento: está optimizado para AMD Strix Halo (APU con memoria unificada) y el autor publica mediciones comparativas frente a llama.cpp ROCm. En decodificación de contexto corto alcanza 86,8 tokens/s (+10 % frente al mejor llama.cpp) y 76,4 tokens/s con 2k de contexto, aunque pierde terreno en contextos largos (26,4 tokens/s a 32k, un 28 % por debajo). El repositorio está en estado de borrador: requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

La licencia declarada es MIT, heredada del modelo base, y el repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos no están alojados directamente aquí sino resueltos mediante `loom-fetch` desde el repositorio GGUF de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Qwen3-Coder-30B-A3B-Instruct (detalle de capas y configuración de expertos no disponible) |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en este repositorio |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); el GGUF de origen se obtiene vía `loom-fetch` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-30B-A3B-Instruct, un transformer con mezcla de expertos de 30B parámetros totales y 3B activos por token, ajustado para tareas de código e instrucciones. Sobre él se aplicó una edición de pesos del tipo "abliterated", que suprime las direcciones de activación asociadas al rechazo para eliminar las negativas del modelo; esta técnica es la que emplea la familia Huihui de huihui-ai. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El paquete Loom en sí no modifica el checkpoint: el autor indica explícitamente que se genera a partir del GGUF "unmodified" mediante `loom-port`, una herramienta que compila los programas `.loom` (kernels y grafo de ejecución) para el runtime `hrx-system` de ROCm. La innovación técnica relevante es de despliegue, no de modelado: kernels generados específicamente para AMD, un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) para reducir latencia. No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto y código: el modelo base está especializado en programación (Qwen3-Coder), con soporte para instrucciones en lenguaje natural.
- Razonamiento y matemáticas: capacidades heredadas de la familia Qwen3, aunque el paquete no declara modo de razonamiento ni esfuerzo de razonamiento (marcados como "not applicable" en la tarjeta).
- Tool calling / function calling: estado "not determined" en la tarjeta del paquete; no hay evidencia medida en este repositorio.
- Agentes y razonamiento multi-paso: no evaluado en este paquete; el modelo base está orientado a tareas de código agénticas, pero no hay datos de verificación aquí.
- Capacidades multilingües: no disponible.
- Visión, audio y entrada de imagen: no aplicable según la tarjeta.
- Modo thinking: no aplicable en la configuración del paquete.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), una petición concurrente y 40.960 tokens de contexto por petición.
- Sin censura por diseño: la variante abliterated elimina los mecanismos de rechazo del modelo original, lo que cambia el comportamiento ante peticiones sensibles.

## Casos de uso

- Autocompletado y generación de código en local sobre hardware AMD: el paquete está optimizado para Strix Halo y ofrece 86,8 tokens/s en contexto corto, suficiente para asistentes de código interactivos en una APU sin GPU dedicada.
- Asistente de programación con ventana de 40k tokens: permite cargar varios ficheros de un proyecto en el prompt y mantener conversaciones multi-turno sobre un repositorio mediano, con la salvedad de que el rendimiento de decodificación cae a 26,4 tokens/s a 32k de contexto.
- Procesamiento de documentos largos en prefill: 1.638,8 tokens/s en documentos de 1k y 648,9 tokens/s en documentos de 32k, adecuado para resumir o analizar ficheros extensos en una sola pasada.
- Entorno de investigación sobre modelos sin censura: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, útil para investigación en seguridad y alineamiento, con las precauciones legales y éticas correspondientes.
- Despliegue en servidores AMD con ROCm: el paquete se integra con `loom-serve` y expone una API compatible con OpenAI, lo que facilita sustituir backends en pipelines existentes sin reescribir clientes.
- Prototipado de agentes de código en una sola máquina: con 3B parámetros activos y cuantización Q4_K_M, el modelo cabe en memoria unificada de una APU y permite iterar sobre pipelines de generación de código sin coste de nube.
- Evaluación comparativa de runtimes: el repositorio incluye metodología y mediciones frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para comparar motores de inferencia en AMD.

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento de inferencia (no de calidad del modelo), medidos en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 86,8 | +10 % |
| Decode tok/s, contexto 2k | 76,4 | +6 % |
| Decode tok/s, contexto 32k | 26,4 | -28 % |
| Prefill tok/s, documento 1k | 1.638,8 | +0 % |
| Prefill tok/s, documento 2k | 1.672,6 | +3 % |
| Prefill tok/s, documento 8k | 1.451,8 | +1 % |
| Prefill tok/s, documento 16k | 1.019,2 | -9 % |
| Prefill tok/s, documento 32k | 648,9 | -19 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplicable | No aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La tarjeta tampoco incluye evidencia de las puertas de corrección (`kernel_tests` y `golden` figuran como "no evidence" y la tabla queda truncada en `compare`).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 30B parámetros en Q4_K_M, lo que supone aproximadamente 17-19 GB de pesos; con el pool de memoria fijo del preset y el contexto de 40.960 tokens, se recomienda al menos 24 GB de memoria disponible. No se proporciona una cifra oficial en la tarjeta.
- GPU recomendadas: el paquete está dirigido a AMD Strix Halo (APU con memoria unificada) y requiere ROCm; las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W. No hay datos para A100, H100 ni RTX 4090 en este repositorio.
- GPU de consumo: no hay evidencia de funcionamiento en GPUs de consumo NVIDIA; el runtime `hrx-loom` es específico de ROCm/AMD, por lo que no cabe esperar ejecución directa en RTX 4090 sin conversión a otro formato.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque para este paquete hay que compilarlo desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade vía `lemonade pull`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: 86,8 tokens/s de decodificación en contexto corto, 76,4 a 2k y 26,4 a 32k; prefill entre 1.672,6 tokens/s (2k) y 648,9 tokens/s (32k). Concurrencia limitada a 1 petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3-Coder-30B-A3B-abliterated, Loom Q4_K_M) | 30B totales / 3B activos | 40.960 tokens | 86,8 tok/s decode corto en Strix Halo; sin benchmarks de calidad publicados | MIT | Solo AMD/ROCm vía Loom, en estado de borrador |
| Qwen3-Coder-30B-A3B-Instruct (original) | 30B totales / 3B activos | No disponible en esta ficha | No disponible | No disponible | GGUF y safetensors en Hugging Face; amplio soporte en llama.cpp, vLLM y Ollama |
| mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF | 30B totales / 3B activos | No disponible | No disponible | MIT (según este repositorio) | GGUF estándar, ejecutable con llama.cpp en múltiples backends |
| llama.cpp ROCm con el mismo GGUF | 30B totales / 3B activos | Configurado a 65.536 en la comparativa | 78,9 tok/s decode corto (inferido del margen del +10 %) | MIT | Multiplataforma, ROCm y Vulkan |

El paquete Loom solo supera a llama.cpp en decodificación de contexto corto y medio y en prefill hasta 8k; pierde entre un 19 % y un 28 % en contextos de 32k. Frente al GGUF original de mradermacher, la diferencia es de formato de despliegue, no de modelo.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` en el commit `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests` y `golden` figuran como "no evidence" y la tabla de correctitud está truncada, por lo que no hay garantía publicada de que las salidas coincidan con la referencia de llama.cpp.
- Variante abliterated: la supresión de las direcciones de rechazo elimina las negativas del modelo, lo que incrementa el riesgo de generar contenido dañino o inapropiado; no es adecuada para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no hay evaluación de calidad publicada; como cualquier modelo de 30B en Q4_K_M, puede inventar APIs, funciones y hechos, especialmente en código.
- Contexto efectivo: aunque el preset admite 40.960 tokens, el rendimiento cae un 28 % a 32k y la calidad en contextos largos no está verificada.
- Concurrencia limitada a una petición, lo que restringe su uso en servicios multiusuario sin escalado horizontal.
- Tool calling no determinado: no hay evidencia de que el paquete exponga correctamente function calling, pese a que el modelo base lo soporta.
- Dependencia de hardware: requiere AMD con ROCm; no hay soporte documentado para NVIDIA ni para GPUs de consumo.
- Licencia MIT heredada del modelo base: conviene verificar las condiciones del modelo Qwen3-Coder original antes de uso comercial, ya que la información disponible no detalla la licencia del upstream.
- Idiomas no especificados: no se declara qué idiomas soporta el paquete.
- La búsqueda web asociada no devolvió información relevante sobre el modelo (solo una receta de café); todos los datos provienen de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-loom
- GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50597441059
