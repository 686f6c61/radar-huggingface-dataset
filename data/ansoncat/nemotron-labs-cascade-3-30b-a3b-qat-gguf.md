# ansoncat/Nemotron-Labs-Cascade-3-30B-A3B-QAT-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-QAT-GGUF es una conversión no oficial a formato GGUF del checkpoint QAT de cyankiwi, derivado a su vez del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B. Se trata de un modelo de mezcla de expertos (MoE) con 31.577.940.288 parámetros totales, de los que 3.000 millones están activos por token (indicador A3B del nombre), empaquetado en un único archivo de 22,17 GB con expertos en Q4_1 y Q5_1.

La relevancia de esta conversión reside en que preserva bit a bit los códigos de cuantización del entrenamiento con conciencia de cuantización (QAT) del checkpoint original, sin recalibrar ni re-cuantizar. Según las mediciones del autor, frente a una referencia Q8_0 de bartowski mantiene una divergencia KL media de 0,022, una concordancia top-1 del 95,8 % y reduce la memoria residente de expertos de 29,8 GiB a 18,9 GiB, con una decodificación entre 1,12 y 1,30 veces más rápida.

El modelo está orientado a generación de texto y conversación, con arquitectura Nemotron H MoE (combina capas de estado recurrente SSM y capas de atención, según los tensores SSM y los deslizamientos q/k presentes en la conversión). La licencia es la cyankiwi Community Model License 1.0, con restricción de uso comercial para entidades con ingresos anuales superiores a 10 millones de dólares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron H MoE (transformer híbrido con tensores SSM; identificador llama.cpp `nemotron_h_moe`) |
| Parámetros totales | 31.577.940.288 |
| Parámetros activos | 3.000 millones (MoE A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q4_1 (capas int4 de expertos), Q5_1 (capas int5 de expertos), Q8_0 (proyecciones y `lm_head`), F32 (normas, gates y tensores SSM) |
| Idiomas soportados | No disponible |
| Licencia | cyankiwi-community-model-license-1.0 (modelo original NVIDIA bajo OpenMDW 1.1) |
| Formato de pesos | GGUF (un único archivo) |

## Arquitectura y entrenamiento

La conversión respeta la estructura del checkpoint QAT de cyankiwi, que procede del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B. La parte enrutada de expertos conserva las capas de 4 bits en Q4_1 (capas 1, 3, 6, 8, 10, 15, 17, 20, 22, 24, 27, 29, 49 y 51) y las de 5 bits en Q5_1 (capas 13, 31, 34, 36, 38, 40, 43, 45 y 47). Cada grupo asimétrico de ancho 64 se reempaqueta en dos bloques de ancho 32 con `d = scale` y `m = -scale·zero`, de modo que el único error introducido es el redondeo a fp16 de `d` y `m`, con error relativo máximo de 1e-4 para Q4_1 y 4e-4 para Q5_1.

El resto de pesos también se toma del checkpoint QAT, ya que el propio QAT ajustó los pesos no expertos (alrededor de un 0,3 % de diferencia relativa respecto al modelo original). Las proyecciones pasan a Q8_0 con redondeo al más cercano y `lm_head` queda idéntico al de una conversión Q8_0 estándar; normas, gates y tensores SSM se almacenan en F32. Los nombres, orden, formas y metadatos siguen la conversión stock `nemotron_h_moe` del repositorio llama.cpp (referencia bartowski Q8_0). No se realizó entrenamiento, calibración ni imatrix durante la conversión; el modelo original tiene un ajuste fino posterior con QAT sobre el base de NVIDIA, cuyo desplazamiento está incluido en las métricas de fidelidad.

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Razonamiento configurable: el autor indica que las mediciones de velocidad se hicieron con "thinking off", y menciona un borrador especulativo "DFlash2", por lo que el modelo soporta decodificación especulativa en el motor evaluado.
- Mezcla de expertos con activación dispersa (3.000 millones activos sobre 31.578 millones totales), lo que reduce el coste por token en inferencia.
- Capacidades de agentes y tool calling: no hay evidencia en la información proporcionada de que se hayan evaluado (el autor indica que no probó benchmarks de tareas como HumanEval o BFCL), por lo que no se puede confirmar.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.
- El motor de llama.cpp soporta `nemotron_h_moe`, Q4_1 y Q5_1, por lo que el modelo debería cargar en el fork Splash Metal y en versión mainline, aunque esto último no estaba verificado en la fecha de publicación.

## Casos de uso

- Asistente conversacional en local: una MoE con 3.000 millones de parámetros activos permite ejecutar diálogos multi-turno en equipos con 24-32 GB de memoria unificada o VRAM, manteniendo la calidad de un modelo 30B con el coste computacional de uno de 3B activos.
- Generación de código en entornos con restricción de memoria: el autor midió una decodificación un 30 % más rápida con prompts de 2.000 tokens de código, lo que lo hace adecuado para tareas de autocompletado o generación de funciones donde la latencia importa.
- Procesamiento de contexto largo en máquinas de gama alta: el autor midió 33.000 tokens de prompt con TTFT de 11,9 s y decodificación 1,15 veces más rápida que Q8_0, escenario típico de resumen de documentos o análisis de repositorios largos.
- Integración en llama.cpp o forks compatibles: como GGUF con metadatos estándar, se puede cargar en herramientas del ecosistema (llama-server, bindings de Python) sin recompilar pesos.
- Evaluación de fidelidad de QAT: el script `verify_gguf.py` del repositorio permite re-cuantizar los expertos y comparar con el checkpoint, útil para investigadores que validen conversiones GGUF.
- Despliegue en entornos con requisitos de licencia definida: al incluir la licencia y el aviso de modificación (§5(b)) del autor, permite a desarrolladores con ingresos por debajo de 10 millones de dólares usar el modelo en productos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K o BFCL) en la información disponible. El autor mide únicamente fidelidad de cuantización y velocidad:

| Métrica (vs Q8_0 bartowski) | Q4_1/Q5_1 QAT (este archivo) | Q4_K_M bartowski | i1-Q4_K_M mradermacher | IQ4_NL + Q8_0 (zephel01) |
|---|---|---|---|---|
| KL divergencia media | 0,022 | 0,045 | 0,037 | 0,030 |
| KL mediana | 8,7e-5 | no disponible | no disponible | no disponible |
| KL p99 | 0,38 | 0,72 | 0,51 | 0,32 |
| Concordancia top-1 | 95,8 % | 94,8 % | 96,9 % | 95,8 % |
| NLL delta | +0,010 | no disponible | no disponible | no disponible |

Nota del autor: la KL incluye el desplazamiento del ajuste fino QAT, no solo el error de cuantización; sustituyendo solo los pesos no expertos del QAT se obtiene KL 0,006 con 100 % de concordancia top-1. Las anchuras de Cascade-3 (2.688 / 1.856) no son múltiplos de 256, por lo que los archivos Q4_K_M de llama.cpp convierten de facto a expertos Q5_0/Q8_0 (~6,2 bpw).

| Rendimiento (M5 Pro 64 GB, Splash Metal) | Valor |
|---|---|
| Decodificación vs Q8_0 | 1,12–1,30× más rápida (prompts cortos 1,12–1,19×, código 2K 1,30×, 33K 1,15×) |
| Prefill/TTFT a 33K tokens | 11,9 s vs 11,8 s (sin cambios) |
| Memoria residente de expertos | 18,9 GiB vs 29,8 GiB |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 22,17 GB; para carga completa se recomienda al menos 24-32 GB de memoria. Los expertos residentes ocupan 18,9 GiB según la medición del autor con KV cache int8.
- GPU recomendadas: una NVIDIA RTX 4090 (24 GB) puede cargar el archivo completo con margen limitado; una A100 40 GB o H100 80 GB deja espacio para contexto largo y batching. En Apple, el autor lo probó en un M5 Pro con 64 GB mediante un fork de Splash Metal.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y Apple Silicon con 32 GB o más; en GPU de 16 GB no se puede cargar completo sin offload de expertos a RAM.
- Opciones de despliegue: llama.cpp (soporte `nemotron_h_moe`, Q4_1 y Q5_1 en versión stock, no verificado por el autor), forks de Metal para Apple Silicon, y servidores compatibles con GGUF; no consta soporte específico en vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput: decodificación 1,12–1,30× más rápida que Q8_0 en M5 Pro, con TTFT de 11,9 s para 33K tokens y caché de prefijo desactivada; no hay números absolutos de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (QAT GGUF) | 31,58B totales / 3B activos | no disponible | Q4_1/Q5_1 expertos, Q8_0 resto | cyankiwi Community Model License 1.0 | Hugging Face |
| cyankiwi/Nemotron-Labs-Cascade-3-30B-A3B-QAT | 31,58B / 3B activos | no disponible | compressed-tensors int4/int5 | cyankiwi 1.0 | Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58B / 3B activos | no disponible | BF16 (implícito) | OpenMDW 1.1 | Hugging Face |
| bartowski Q8_0 (conversión estándar) | 31,58B / 3B activos | no disponible | Q8_0 | según modelo base | Hugging Face |

## Limitaciones y advertencias

- Es una conversión no oficial: ni ansoncat, cyankiwi ni NVIDIA la respaldan; para producción conviene validar contra el checkpoint QAT.
- No se han probado benchmarks de tareas (HumanEval, BFCL ni similares), por lo que el rendimiento funcional está sin verificar.
- La carga en llama.cpp mainline no fue comprobada; solo en un fork de Splash Metal.
- El autor advierte que la KL reportada incluye el efecto del ajuste fino QAT, de modo que la comparación directa con otras cuantizaciones del modelo original puede ser engañosa.
- La licencia cyankiwi 1.0 restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dólares; por encima se requiere licencia comercial de cyankiwi. El modelo original NVIDIA está bajo OpenMDW 1.1.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni longitud de contexto efectiva, al no estar disponibles en la ficha del autor.
- El tamaño del archivo (22,17 GB) exige descarga y almacenamiento considerables y al menos 24 GB de memoria para carga completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ansoncat/Nemotron-Labs-Cascade-3-30B-A3B-QAT-GGUF
- Modelo base QAT: https://huggingface.co/cyankiwi/Nemotron-Labs-Cascade-3-30B-A3B-QAT
- Modelo original NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Scripts de conversión y verificación: carpeta `scripts/` del repositorio (`convert_qat_gguf.py`, `verify_gguf.py`)
- Licencia: archivo `LICENSE` del repositorio (cyankiwi Community Model License 1.0)
