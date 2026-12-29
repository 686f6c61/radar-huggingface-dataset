# companyjupiter/Muse-Glimmer-1.5-30B-CUDA-SingleBin

## Resumen
Muse-Glimmer-1.5-30B-CUDA-SingleBin es un empaquetado comunitario no oficial del modelo denso Muse-Glimmer-1.5 30B de Meta Superintelligence Labs, publicado por el usuario Company Jupiter bajo licencia Apache-2.0. Su objetivo es ejecutar el modelo completo, junto con un drafter especulativo de 5 capas, dentro de 16 GB de VRAM (RTX 4080) sin Python, PyTorch ni CUDA Toolkit en tiempo de ejecución, mediante un binario único de menos de 1 MB que carga dinámicamente el driver de NVIDIA.

El paquete redistribuye los pesos en cuantización mixta con pérdida (atención, embeddings y LM head en 4 bits; MLP en clase 3 bits) con un total de 13,50 GiB en disco, e incluye un drafter de decodificación especulativa de 1,63 GiB. Es relevante porque demuestra una vía de despliegue extremadamente ligera para un modelo de 30B en GPU de consumo, con throughput medido de 36,6–38,1 tok/s en decodificación base y hasta 105,5 tok/s con decodificación especulativa en el mejor caso.

El proyecto se declara engineering preview: no se han publicado métricas de calidad (PPL en WikiText-2 ni divergencia KL frente al checkpoint BF16 original), y solo se ha verificado en Windows 11 con una RTX 4080 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5), más drafter especulativo de 5 capas |
| Parametros totales | 30B (modelo principal); drafter de 5 capas de tamaño no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta con pérdida: 4 bits en atención, embeddings y LM head; clase 3 bits en MLP |
| Idiomas soportados | No disponibles (los ejemplos de la model card incluyen coreano, inglés y código) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propietario (`bank/model_bank.bin`, `bank/draft_bank.bin`) con índices binarios; no es safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base es Muse-Glimmer-1.5 30B, un transformer denso de Meta Superintelligence Labs bajo licencia Apache-2.0. Este repositorio no es un entrenamiento nuevo, sino una reempaquetado de inferencia: los pesos originales se transforman a una cuantización mixta (4 bits para atención, embeddings y LM head; 3 bits para las capas MLP) y se acompañan de un drafter especulativo de 5 capas que propone tokens candidatos que el modelo principal verifica.

La innovación técnica principal es el formato de ejecución: un binario nativo de 0,96 MB en Windows (1.005.056 bytes, solo importa `ntdll.dll` y `KERNEL32.dll`) y 0,88 MB en Linux (922.320 bytes, 25 símbolos dinámicos, sin símbolos de red ni de ejecución de procesos), que carga el driver CUDA en tiempo de ejecución. Los CUBIN precompilados cubren exclusivamente `sm_86` y `sm_89`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades
- Generación de texto en coreano e inglés según los ejemplos de la model card (geografía, matemáticas, explicaciones técnicas).
- Generación de código en varios lenguajes: los ejemplos verificados incluyen Zig (Fibonacci iterativo) y Python (búsqueda binaria).
- Razonamiento matemático básico (el ejemplo de la model card resuelve la suma 1..10 = 55).
- Decodificación especulativa con drafter de 5 capas, con tasas de aceptación medidas entre 2,65 y 5,91 tokens por paso.
- Ejecución en modo greedy determinista: las diferencias entre decodificación base y especulativa fueron 0 en todos los casos medidos.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Inferencia local en GPU de consumo: el paquete permite ejecutar un modelo de 30B en una RTX 4080 16 GB sin instalar Python ni PyTorch, lo que simplifica el despliegue en estaciones de trabajo con requisitos mínimos de dependencias.
- Generación de código asistida en local: los benchmarks con prompts de código (Zig, Python) muestran 61–105 tok/s con decodificación especulativa, adecuado para autocompletado interactivo en entornos sin conexión.
- Prototipado de aplicaciones de chat multilingüe (coreano/inglés): los cinco prompts de chat verificados cubren geografía, matemáticas, código y explicaciones técnicas con salidas coherentes en modo greedy.
- Evaluación de decodificación especulativa: el repositorio incluye modos `--bench-spec` y `--stress` que permiten reproducir las mediciones de throughput y aceptación del drafter en hardware propio.
- Despliegue en entornos air-gapped o de auditoría: el binario de menos de 1 MB con solo 25 símbolos dinámicos y sin símbolos de red facilita el análisis de seguridad y la distribución en sistemas restringidos.
- Servicio de inferencia de baja latencia en Windows: con 47,46 tok/s sostenidos en estrés de 10 ejecuciones y 0 bytes de deriva de VRAM, es viable para tareas de generación en lote sobre una única GPU de 16 GB.

## Benchmarks y rendimiento

Mediciones en RTX 4080 16 GB, Windows 11, NVMe SSD, modo greedy, driver 610.88:

| Carga | Prompt / Gen | Base (tok/s) | Especulativa (tok/s) | Aceptación media | Diferencia greedy |
|---|---|---|---:|---:|---:|
| Prompt corto de código | 29t / 64t | 36,66 (mediana) | 61,15 (mediana, 1,67×) | 3,53 | 0 |
| Prompt largo (mejor caso) | 144t / 64t | 38,04 (mediana) | 105,18 (mediana, 2,77×) | 5,91 | 0 |
| Geografía en coreano | 102t / 57t | 38,09 | 85,50 | 4,18 | 0 |
| Matemáticas en coreano | 107t / 96t | 38,03 | 91,41 | 5,11 | 0 |
| Fibonacci en Zig | 99t / 96t | 38,09 | 64,79 | 3,74 | 0 |
| Explicación de SWA KV cache | 102t / 96t | 38,06 | 62,28 | 3,50 | 0 |
| Búsqueda binaria en Python | 100t / 96t | 38,10 | 76,04 | 4,17 | 0 |

Estrés de 10 ejecuciones consecutivas (`--stress 10 --max-new 96`, prompt de código): 47,46 tok/s de media (rango 47,16–47,62), aceptación media 2,65, deriva de tokens 0, delta de VRAM 0 B, temperatura de GPU de 61 °C a 63 °C.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, PPL en WikiText-2 ni KL frente al BF16 original) en la información disponible.

## Requisitos de hardware
- VRAM: al menos 12.100 MiB libres para el modelo base y al menos 14.000 MiB con el drafter activado (verificado con salida limpia `exit 3` en una RTX 3080 Ti de 12 GB).
- GPU verificada: RTX 4080 16 GB (`sm_89`) en Windows 11, con 15.074 MiB libres antes de la carga y 788 MiB libres tras la carga completa.
- GPUs compatibles por arquitectura (no verificadas en ejecución): RTX 4090, RTX 4080 SUPER, RTX 4060 Ti 16 GB (`sm_89`); RTX 3090 y 3090 Ti 24 GB (`sm_86`, solo compilado).
- GPUs no soportadas en v1.0.0: RTX 5080/5090 (Blackwell, `sm_120`), H100/H200 (Hopper, `sm_90`), A100 (`sm_80`), RTX 20xx (`sm_75`) y GTX 1060 (`sm_61`); las arquitecturas no incluidas salen con código 2.
- Tamaño en disco: 13,50 GiB totales (11,87 GiB del modelo principal, 1,63 GiB del drafter, 26,8 MiB del tokenizer, 38 KiB de índices).
- Despliegue: binario único nativo (`glimmer_pub_win64.exe` o `glimmer_pub_linux64`); no usa vLLM, llama.cpp, Ollama ni TGI. Linux x86_64 (glibc ≥ 2.28) está compilado y auditado a nivel ELF, pero no ejecutado en vivo; WSL2 sin verificar.
- Throughput: 36,6–38,1 tok/s en base y 47,2–105,5 tok/s con decodificación especulativa según la carga; carga completa de 13,50 GiB desde NVMe Samsung 980 PRO (tiempo exacto no disponible en el extracto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CUDA-SingleBin | 30B densos + drafter 5 capas | No disponible | 36,6–105,5 tok/s en RTX 4080 16 GB (sin métricas de calidad) | Apache-2.0 | Binario Windows/Linux, `sm_86`/`sm_89` |
| Muse-Glimmer-1.5 30B (original) | 30B densos | No disponible | No disponible (formato BF16) | Apache-2.0 | Checkpoint en Hugging Face |
| Alternativas en cuantización GGUF (llama.cpp) | Variable | Variable | No disponible; la model card indica que la comparación 1:1 con llama.cpp está pendiente | Según modelo base | Amplia, multiplataforma |

No se dispone de datos suficientes para comparar con modelos concretos de la misma categoría; la propia model card señala que la comparación frente a llama.cpp y frente al checkpoint BF16 original está pendiente de medición.

## Limitaciones y advertencias
- La cuantización es con pérdida y no se ha medido su impacto en calidad: no hay PPL en WikiText-2 ni divergencia KL frente al BF16 original. Tratar como engineering preview hasta que se publiquen métricas.
- Soporte de hardware muy restringido: solo `sm_86` y `sm_89`; quedan fuera Blackwell, Hopper, A100 y todas las GPU de 12 GB o menos.
- Solo se ha verificado en Windows 11 con RTX 4080 16 GB; las builds de Linux y `sm_86` están compiladas pero no ejecutadas en vivo, y WSL2 no está verificado.
- El rendimiento especulativo depende mucho de la carga: el mejor caso (105,5 tok/s) no es representativo; el estrés sostenido da 47,46 tok/s con aceptación 2,65.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base en la documentación disponible.
- Build comunitario no oficial: no está afiliado, respaldado ni patrocinado por Meta Platforms, Meta Superintelligence Labs ni NVIDIA Corporation.
- Licencia Apache-2.0 en el paquete, heredada del modelo base; no se documentan restricciones adicionales de uso comercial.
- El formato de pesos es propietario (bancos binarios), por lo que no es interoperable con ecosistemas estándar como safetensors, GGUF o vLLM sin conversión.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/companyjupiter/Muse-Glimmer-1.5-30B-CUDA-SingleBin
- Modelo base: MetaSuperintelligenceLabs/Muse-Glimmer-1.5 (referenciado en la model card; URL exacta no disponible en la información proporcionada)
