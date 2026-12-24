# ljupco/klm-1.6-plan5

## Resumen

`klm-1.6-plan5` es un adaptador LoRA (versión v15.2, publicada el 18 de diciembre de 2026) sobre el modelo base `MinimaLabs/KLM-1.6`, un transformer de 99 millones de parámetros desarrollado en Zig. Lo publica el usuario `ljupco` (repositorio espejo en GitHub de ljubomirj) y la ficha del modelo lo describe como un modelo pequeño de lenguaje que ejecuta su propia máquina virtual (ISA v8 con 152 tokens quirúrgicos), razona dentro de un sandbox y declara explícitamente lo que no sabe.

El modelo destaca por combinar tres características poco habituales en un modelo de 99M: extensión de contexto nativo hasta 128K con atención dispersa D-LSA (router de 6 capas destilado, 293,6 KB), decodificación especulativa mediante bolt-ons MTP desacoplados, y salvaguardas epistémicas que reducen las respuestas matemáticas inventadas a un 1,7 %. El adaptador se distribuye en un formato propietario (`klm-vm`) junto a un binario Linux x86_64 de 19 MB con wasm3 embebido, por lo que no es un KLD estándar de llama.cpp o vLLM.

Es relevante ahora porque demuestra que un modelo de menos de 100M de parámetros puede alcanzar un 89,21 % de top-1 en edición agéntica de código con repositorios fuera de distribución y hasta 178,6 tok/s a 128K de contexto en una sola GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con polarizadas Gated DeltaNet y memoria "engram" (según etiquetas); inferencia mediada por máquina virtual ISA v8 |
| Parametros totales | 99M (modelo base); adaptador LoRA añadido no cuantificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K nativos; pruebas de escalado reportadas a 256K |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye como LoRA más binario; no se documentan formatos GGUF/AWQ) |
| Idiomas soportados | Inglés (código `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA en `lora/` del repositorio más binario `klm-vm-linux-x86_64`; modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base `MinimaLabs/KLM-1.6` es un transformer de 99M de parámetros. Sobre él, la versión v15.2 integra un router de atención dispersa D-LSA de 6 capas destilado (293,6 KB) que, según la model card, mantiene un NIAH del 100 % a 8K, 32K, 64K y 128K con presupuestos de 2048 y 4096 tokens, y multiplica por 21,93 el rendimiento a 256K. El contexto se extiende con RoPE ABF θ=1e7 combinado con log(t) (`--rope abf1e7`). La decodificación especulativa se apoya en dos bolt-ons: `SessionNgramHintBoltOn` (1,05 MB, paridad de fallos nula) y `KlmMtpBoltOn` (4,47 MB, 0,0000 de penalización en t+1).

El adaptador se entrenó sobre 71,26 millones de tokens con replay equilibrado 50/50 y un corpus de ingeniería de software (SWE), al que siguieron dos micro-ajustes dirigidos de un total de 13,6 minutos. No hay datos sobre RLHF o DPO; el ajuste se presenta como LoRA supervisado. El binario `klm-vm` ejecuta la máquina virtual (ISA v8, 152 tokens) que permite al modelo emitir operaciones simbólicas, llamadas a WASM y evaluación de expresiones trascendentales (EXP, LOG, POW, TRIG, POPCNT) fuera de la generación de texto.

## Capacidades

- Generación de texto en inglés y ejecución de razonamiento simbólico mediante etiquetas `VM_THINK` y `VM_WASM` del propio vocabulario.
- Edición agéntica de código en repositorios: 89,21 % de top-1 en dev con repos fuera de distribución; 90,12 % en el subconjunto `scale-swe`.
- Llamada nativa de funciones (tool calling) en el formato BFCL v4; 88,50 % de top-1 en la métrica de herramientas.
- Decodificación especulativa multi-token (MTP) con las métricas desacopladas, sin penalización en el paso t+1.
- Capacidades epistémicas: el modelo emite `VM_BIG` para diferir decisiones y `VM_SAY` para salida directa, con solo 1,7 % de matemáticas inventadas en el set adversarial de chat.
- Long-context con NIAH del 100 % hasta 128K usando D-LSA.
- Capacidad multilingüe limitada: la model card declara solo inglés.
- Múltiples evaluaciones de aritmética, álgebra y lógica: GSM8K-100 (19,0 %), `v5_algebra_100` (92,0 %), ZebraLogic-61 (73,8 %).

## Casos de uso

- Edición automática de código en pipelines de revisión: el modelo puede aplicar patch sobre repositorios completos con 89,21 % de top-1, integrándose vía `klm-vm serve` en un flujo de pre-revisión antes de que un humano valide el PR.
- Asistentes de desarrollo con tool calling offline: el soporte native de BFCL y la licencia Apache 2.0 permiten desplegarlo en estaciones de trabajo sin acceso a la nube para ejecutar refactorizaciones y pruebas.
- Análisis de documentos largos de hasta 128K tokens: la combinación de RoPE ABF y D-LSA mantiene 100 % en NIAH, útil para extraer información de logs extensos o expedientes.
- Agentes en ejecución de código Wasm en sandbox: `VM_WASM` permite evaluar expresiones y códigos de forma segura dentro del runtime `klm-vm` sin salir del proceso.
- Evaluación de incertidumbre y calibración: como caso de uso de investigación para desplegar sistemas que, en lugar de inventar, emitan diferimiento (`VM_BIG`) cuando la confianza es baja.
- Servidores de bajo coste y edge: 99M de parámetros y 1,93 GiB de VRAM a 256K lo hacen viable en hardware modesto, como una Jetson o una GPU de portátil para tareas de generación interactiva.
- Evaluador/maestro de datos sintéticos en pipelines de entrenamiento: su formato de tokens de control y el MTP lo hacen adecuado para generar trazas de razonamiento de manera rápida y determinista.

## Benchmarks y rendimiento

Resultados del autor sobre dev/reservados, GPU con Zig nativo, `--select-n 1` greedy salvo indicación.

| Suite | v14 | v15.1 | v15.2 |
|---|---:|---:|---:|
| `v14_think_wasm_eval` (60 ISA v8) ↑ | 73,3 % | 58,3 % | 71,7 % |
| `v13_wasm_eval` (120 ISA v7) ↑ | 96,7 % | 91,7 % | 86,7 % |
| GSM8K-100 (greedy) ↑ | 16,0 % | 19,0 % | 19,0 % |
| `v5_algebra_100` ↑ | 81,0 % | 92,0 % | 92,0 % |
| ZebraLogic-61 ↑ | 80,3 % | 77,0 % | 73,8 % |
| `v12_chat_eval` bogus math ↓ | 3,3 % | 5,0 % | 1,7 % |
| MATH-500 (single sample) ↑ | 4,0 % | 1,8 % | 4,8 % |
| IFBench-300 (strict) ↑ | 12,3 % | 14,7 % | 13,7 % |
| BFCL v4 multiple (200 AST) ↑ | 7,0 % | 0,0 % | 7,5 % |
| BFCL v4 irrelevance ↑ | 83,8 % | 100,0 % (degenerado) | 69,6 % |

Edición agéntica (dev, 120 elementos, repos fuera de distribución): BPB de edición 0,6189 → 0,3613 → 0,3196 (top-1 89,21 %); BPB de tool 0,7159 → 0,4035 → 0,3520 (top-1 88,50 %); BPB de assistant 0,8323 → 0,5373 → 0,4810 (top-1 82,39 %). MTP desacoplado: edición 53,87 % / 45,75 % a t+2/t+3; tool 55,08 % / 47,58 %.

Contexto largo, `klm-vm dlsa-bench` con `merged_lora=true`, 1,93 GiB de VRAM totales a 256K: 128K pasa de 18,3 a 178,6 tok/s (×9,77); 256K de 7,9 a 172,5 tok/s (×21,93); 4K se mantiene en 284,5 → 284,3 tok/s.

## Requisitos de hardware

- VRAM: aproximadamente 1,93 GiB en totales a 256K de contexto con D-LSA, según la medición del autor.
- GPU: la model card indica `--device gpu` con HIP cargado dinámicamente, por lo que el soporte GPU en el binario incluido es para AMD ROCm/HIP. No se documenta soporte explícito en A100, H100 o RTX 4090; de los resultados publicados con Zig nativo se infiere compatibilidad con hardware de gama actual sin concretar modelos.
- En GPU de consumo: por el tamaño del adaptador y del binario (19 MB) y los 1,93 GiB a 256K, cabría en cualquier GPU con más de 4 GB de VRAM; la model card no cita modelos concretos.
- Despliegue: el autor recomienda `bin/klm-vm-linux-x86_64 serve --device gpu --port 8089`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI. Requiere descargar `MinimaLabs/KLM-1.6` con `huggingface-cli` y el adaptador v15.2 de este repositorio. Dependencias: glibc y libm, wasm3 embebido.
- Rendimiento: 284,3 tok/s a 4K en GPU, 178,6 tok/s a 128K, 172,5 tok/s a 256K (medido por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento dest. | Licencia | Formato |
|---|---|---|---|---|---|
| `klm-1.6-plan5` v15.2 | 99M | 128K | 89,21 % top-1 en edición; 71,7 % en ISA v8 | Apache 2.0 | LoRA más binario klm-vm |
| `MinimaLabs/KLM-1.6` | 99M | no disponible | No disponible en esta ficha | No disponible | safetensors |
| Qwen2.5-0.5B (estimado) | 0,5B | 32K | No disponible en esta ficha | Por consultar en su repositorio | safetensors / GGUF |
| SmolLM2-135M | 135M | no disponible | No disponible en esta ficha | Apache 2.0 | safetensors / GGUF |

Nota: solo `MinimaLabs/KLM-1.6` como relación directa (modelo base) se confirma con datos de esta ficha; las cifras de los modelos alternativos no están incluidas en la información proporcionada y deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Licencia Apache 2.0 en el adaptador y el repositorio, pero el uso comercial de la máquina virtual `klm-vm` y del modelo base debe comprobarse en sus respectivas licencias; asegurar que no hay restricciones añadidas.
- Solo inglés según la model card; el rendimiento multilingüe no se ha evaluado.
- El adaptador apunta a una versión concreta del formato ISA (v8); cambios de peso o de tokenizer en el modelo base pueden invalidar el adaptador.
- Riesgo de alucinación en matemáticas generales: MATH-500 solo alcanza 4,8 %, pese a la mejora en las salvaguardas de chat.
- BFCL v4 irrelevance se degradó de 83,8 % a 69,6 % respecto a v14; offshore y multi-turn no está documentado.
- El binario está compilado para Linux x86_64 y usa HIP en GPU, lo que limita el despliegue en sistemas con CUDA o Apple Silicon.
- Algunos benchmarks (IFBench-300, BFCL) incluyen casos truncados o diferidos (`VM_BIG`), por lo que la puntuación "cruda" y "estricta" difieren.
- Repository size 0.6 GB, pero los artefactos reales (LoRA + binarios + policy) requieren revisar la rama y los tags para fijar la versión `v15.2`.
- La model card no detalla cuantización ni ejecuta en vLLM/llama.cpp; no asumir compatibilidad por el uso de LoRA estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5
- Espejo en GitHub: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
- Paper y demo oficiales: no disponibles en la información proporcionada
