# arnavprabhu/Qwen4-35B-A3B-GoMLX-W8S-Q4

## Resumen

Qwen4-35B-A3B-GoMLX-W8S-Q4 es una cuantización híbrida del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el desarrollador independiente arnavprabhu para su motor de inferencia GoMLX sobre Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) de 35B parámetros totales con aproximadamente 3B activos por token, orientado a código, razonamiento y visión, con una ventana de contexto de 128.000 tokens. Esta variante emplea un esquema de cuantización simétrica por bloques con transformada de Hadamard (FWHT) que combina pesos en int8 (W8S) para las capas sensibles y q4 para el resto, con el objetivo de reducir el uso de memoria sin degradar la precisión en contexto largo.

La relevancia de esta ficha reside en que es una de las primeras distribuciones públicas de un modelo Qwen4 en formato nativo para Apple Silicon mediante MLX y GoMLX, apuntando explícitamente a Macs de 64 GB o más. Según la model card, el modelo ocupa 35,1 GB en disco y pico de 47,2 GB de RAM en pruebas de 128K tokens, con velocidades de prefill de 3.600 tok/s y decodificación de 106-149 tok/s usando el drafter especulativo DFlash2. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación muy reciente y sin validación comunitaria todavía.

Se trata, por tanto, de una pieza de infraestructura más que de un modelo nuevo: el valor está en el formato de cuantización y en el motor de ejecución, no en cambios en los pesos semánticos respecto al modelo base. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capacidades multimodales image-text-to-text |
| Parametros totales | 54.912.067.475 (según safetensors); la model card indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Híbrida W8S (int8 simétrico por bloques con Hadamard/FWHT) + q4; block-integer simétrico |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con código custom (`custom_code`, `gomlx_sym_block_int`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, diseñado para equilibrar capacidad y coste de inferencia. Incorpora torre visual para entrada image-text-to-text y una ventana de contexto de 128K tokens. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí.

La innovación de esta distribución es el esquema de cuantización GoMLX W8S-Q4: cuantización simétrica por bloques con transformada de Hadamard rápida (FWHT) aplicada antes de la cuantización, lo que reduce outliers y permite usar int8 como alternativa a FP8 en capas sensibles mientras el resto se comprime a 4 bits. El paquete incluye soporte para decodificación especulativa mediante el drafter DFlash2 (0,77 GB, cuantizado a 4 bits, block_size=6, draft_window_size=256) y un modo A8 Prefill. El motor GoMLX activa kernels Metal 4 NAX en Apple M5 y M6.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento y resolución de problemas de varios pasos.
- Generación y comprensión de código, incluyendo lectura de repositorios completos en el prompt.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text).
- Capacidades multilingües, con foco declarado en inglés y chino.
- Soporte de tool calling y function calling (heredado del modelo base Qwen4).
- Modo de razonamiento extendido con etiquetas think (según convención de la familia Qwen).
- Decodificación especulativa opcional con DFlash2 para acelerar la generación.

## Casos de uso

- Asistente de código sobre repositorios completos: con 128K de contexto y prefill de 3.600 tok/s, permite pegar un codebase de 32K tokens y obtener respuesta en 8,9 segundos, reutilizando caché en turnos posteriores a 0,34 segundos.
- Revisión de documentación técnica larga: la prueba needle a 128K con 3/3 de recall exacto lo hace adecuado para extraer datos enterrados en manuales o PDFs extensos.
- Análisis de capturas y diagramas: la torre visual permite consultas image-text-to-text en un flujo local sin enviar datos a la nube.
- Desarrollo asistido en local para equipos con Macs de 64 GB: al ejecutarse íntegramente en Apple Silicon, cumple requisitos de confidencialidad de código propietario.
- Prototipado de agentes con tool calling: el soporte de function calling y razonamiento multi-paso permite orquestar herramientas en flujos de automatización.
- Generación de código en pipelines de CI/CD: la velocidad de decodificación de 106-149 tok/s con DFlash2 hace viable la generación de parches y tests en integración continua.
- Atención al cliente multilingüe: la ventana de 128K permite mantener historiales largos y documentación de producto en el mismo contexto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K). Solo incluye métricas de velocidad y memoria medidas en un Apple M5 Pro de 64 GB:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Prefill 32K tokens | 8,9 s (3.600 tok/s) | M5 Pro 64 GB |
| Turno con caché 32K | 0,34 s | M5 Pro 64 GB |
| Decodificación con DFlash2 | 106-149 tok/s (164 tok/s en 4 chats) | M5 Pro 64 GB |
| Recall a 128K (needle test) | 3/3 exacto | 41,6 s de lectura |
| Arranque en frío | 10,2 s (7,1 s carga de modelo) | M5 Pro 64 GB |
| Memoria pico | 40,8-47,2 GB RAM | Test 128K |
| Tamaño en disco | 35,1 GB | — |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- RAM: 64 GB o más de memoria unificada en Apple Silicon; pico medido de 47,2 GB en contexto 128K.
- Disco: 35,1 GB para los pesos, más 0,77 GB opcionales del drafter DFlash2.
- GPU: Apple Silicon M1 a M6; los kernels Metal 4 NAX se activan automáticamente en M5 y M6.
- No está pensado para GPUs NVIDIA ni para hardware x86; requiere el motor GoMLX y MLX.
- Despliegue: servidor `omlx serve` de GoMLX; no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia: arranque en frío de 10,2 s; prefill de 3.600 tok/s; decodificación de 106-149 tok/s con DFlash2.
- No cabe en Macs de 16 GB ni 24 GB; el autor remite a la familia LFM3-1.7B para esos equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GoMLX-W8S-Q4 | ~35B totales / ~3B activos | 128K | safetensors MLX / GoMLX | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | 128K | safetensors | Apache 2.0 | Hugging Face (Qwen) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | ~35B totales / ~3B activos | 128K | MLX oQ4e + MTP | Apache 2.0 | Hugging Face |
| LFM3-1.7B-GoMLX-W8S | 1,7B | no disponible | safetensors MLX / GoMLX | no disponible | Hugging Face (mismo autor) |

La comparativa de rendimiento de calidad frente al modelo base o a otras cuantizaciones no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sin validación comunitaria: 0 descargas y 0 likes; no hay informes independientes de calidad.
- La cuantización híbrida W8S-Q4 puede introducir degradación sutil frente al modelo base; la model card solo valida recall a 128K, no tareas de razonamiento o código.
- Dependencia total del motor GoMLX y de MLX: no es portable a otros runtimes sin reconversión.
- Requiere Mac de 64 GB o más; inutilizable en GPUs NVIDIA o hardware de servidor convencional.
- Idiomas declarados limitados a inglés, chino y multilingüe sin detalle de cobertura; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta distribución.
- Sesgos del modelo base no documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el código custom de GoMLX debe revisarse por separado.
- Las cifras de rendimiento provienen únicamente del autor y de un solo equipo (M5 Pro 64 GB); no son reproducibles en otros hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-W8S-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor GoMLX: https://github.com/arnavprabhu/GoMLX
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización de origen MoE: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Fork upstream oMLX: https://github.com/jundot/omlx
- Familia LFM3-1.7B GoMLX: https://huggingface.co/arnavprabhu
