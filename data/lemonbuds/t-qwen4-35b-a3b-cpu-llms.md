# Lemonbuds/T-Qwen4-35B-A3B-CPU-LLMs

## Resumen

T-Qwen4-35B-A3B es una variante ternaria del modelo Qwen4-35B-A3B de Qwen, publicada por TernaryNet y orientada a inferencia en CPU sin tarjeta gráfica. El repositorio analizado, Lemonbuds/T-Qwen4-35B-A3B-CPU-LLMs, no contiene pesos: es la documentación de un motor de inferencia propio (CPU-LLMs) que descarga y convierte los pesos ternarios oficiales de TernaryNet para ejecutarlos en procesadores convencionales x86 y Apple Silicon.

El modelo emplea una arquitectura MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos por token (la nomenclatura A3B indica 3B activos), con pesos de tres valores (ternarios) y soporte de contexto largo de al menos 131.672 tokens. Su relevancia radica en que demuestra que un modelo MoE de 35B puede ejecutarse a velocidades prácticas (38-70 tokens/s en generación y 215-247 tokens/s en lectura en un Xeon con AMX) sobre hardware de servidor sin GPU, algo que llama.cpp no consigue con el fichero ternario (solo puede leer el 1-bit original, a 7 tokens/s).

El motor se distribuye bajo licencia Apache 2.0 y soporta decodificación especulativa, gestión de expertos fuera de memoria (streaming desde disco) y compresión sin pérdida de los expertos (`pack`). El repositorio no incluye pesos y no está aprobado por TernaryNet ni por Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer con pesos ternarios; motor CPU-LLMs en C++ |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 131.672 tokens (contexto largo medido); límite máximo no disponible |
| Tipos de cuantizacion | Ternario (3 valores: -1, 0, +1); el motor también admite el fichero 1-bit original como referencia comparativa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No incluidos en este repo; el motor descarga y convierte el GGUF ternario de TernaryNet (T-Qwen4-35B-A3B-GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE de 35B parámetros totales con 3B activos. TernaryNet cuantiza sus pesos a valores ternarios (-1, 0, +1), reduciendo el espacio de almacenamiento a ~22,6 GB en disco (22,9 GB con AVX2 y en Apple Silicon), frente a los cientos de GB de un modelo de 35B en FP16. El motor CPU-LLMs, escrito en C++17, reordena los expertos y los carga de forma perezosa: de los 8 expertos que se activan por capa, solo se mantienen en RAM los necesarios y el resto permanece en disco, con el mismo resultado bit a bit.

El repositorio no documenta detalladamente el entrenamiento del modelo base (tokens de entrenamiento, composición del dataset, RLHF/DPO), por lo que estos datos se consideran no disponibles en la información proporcionada. Sí documenta innovaciones del motor: decodificación especulativa, lectura de hasta 8.192 tokens por capa para reducir accesos a disco en contexto largo, prefetch de expertos a partir de 27 de diciembre, y compresión sin pérdida `pack` que reduce el tamaño de los expertos un 13,5%.

## Capacidades

- Generación de texto en inglés: relatos y prosa (38-44 tokens/s en Xeon con AMX).
- Generación de código (55-70 tokens/s en el mismo servidor).
- Lectura y procesamiento de contexto largo: 131.671 tokens, con velocidades de 215-247 tokens/s en lectura y 46-47 tokens/s generando tras 131.671 tokens de contexto.
- Modo de razonamiento ("thinking") activable con `--effort low` o `--effort high` (etiquetas think).
- Soporte de expertos externos en disco: funciona con tan solo 4,4-4,6 GB de RAM total.
- Decodificación especulativa integrada en el motor.
- Persistencia y recarga rápida del contexto (en segundos).
- Multilingüe: no disponible (solo inglés).

## Casos de uso

- Servidores sin GPU: ejecutar un MoE de 35B en un Xeon con AVX2 o AMX y 12 GB de RAM, útil en entornos donde no hay tarjetas gráficas disponibles y se necesita generación de texto a ~30-70 tokens/s.
- Análisis de documentos largos: procesar textos de más de 131.000 tokens (documentación técnica, expedientes, transcripciones) con lectura a 215-247 tokens/s; el caso medido de un documento de 131.671 tokens se leyó en 6 minutos y 4 segundos con 4,4 GB de RAM.
- Asistencia de programación en equipos modestos: generación de código a 55-70 tokens/s en un servidor con AMX o a 75-83 tokens/s en un M1 Max, apropiada para autocompletado o revisión de código sin GPU.
- Portátiles y equipos Apple Silicon: el motor funciona en Apple M1 Max a 55-83 tokens/s, permitiendo ejecutar el modelo localmente en un portátil de 16 GB de ram.
- Despliegue con memoria limitada: con 5,5 GB de RAM y expertos en disco, se obtienen 16-38 tokens/s en un disco de 0,7 GB/s; útil para contenedores o VMs con RAM restringida.
- Evaluación de modelos ternarios y decodificación especulativa: el motor incluye scripts de benchmarks (`checks/speed.py`) y resultados CSV de 414 ejecuciones, válidos para investigar trade-offs entre memoria, velocidad de disco y throughput.
- Sistemas de bajo coste por token: combinar el contenido del modelo en disco (22,6 GB) con varios usuarios concurrentes en un servidor compartido sin GPU.

## Benchmarks y rendimiento

Rendimiento medido en el repo (tokens/s, un usuario, 4 núcleos virtuales de un Xeon con AMX, 16 GB):

| Escenario | Este motor | llama.cpp (1-bit original) |
|---|---:|---:|
| Escritura de relato | 38-44 | 6,9 |
| Escritura de código | 55-70 | 7,2 |
| Lectura de texto | 215-247 | 41 |
| Generación tras 131.671 tokens de contexto | 46-47 (prosa 29-47, código 49-67) | no medido |

Rendimiento por tipo de procesador:

| Procesador | Relato | Código | Lectura |
|---|---:|---:|---:|
| AVX-512 sin AMX (EMX desactivado) | 44,3 | 69,9 | 133 |
| AVX2 (x86 desde 2013) | 30,5 | 43,2 | 75-82 |
| Xeon 2,8 GHz sin VBMI/AMX, 4 vCPU | 16,1 | 20,3 | 49 |
| Apple M1 Max, 8 hilos | 55 | 75-83 | 183-185 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica (ejecución en CPU). Memoria RAM: 11,8 GB con todos los expertos en memoria; funcionamiento mínimo medido con 3,6 GB usando expertos en disco.
- Almacenamiento: 22,6 GB en disco (22,9 GB con AVX2 y en Mac), recomendable SSD; 32 GB descargados durante la conversión.
- GPU recomendadas: no aplica; arquitectura CPU-LLMs sobre x86 (AVX2/AVX-512/AMX) y ARM (Apple Silicon).
- Cabe en equipos de consumo: Apple M1 Max (55-83 tokens/s); procesadores x86 con AVX2 (30-43 tokens/s). No se midió ningún procesador de escritorio.
- Opciones de despliegue: motor CPU-LLMs propio (C++, g++ 13 o clang 18, Python 3.9+), con scripts `setup.py`, `chat.py` y `checks/speed.py`; no compatible con vLLM, Ollama o llama.cpp (llama.cpp no lee el fichero ternario).
- Latencia/throughput: lectura de 131.671 tokens en 6 min 4 s con 4,4 GB de RAM y disco de 0,7 GB/s; con 11,8 GB en memoria, 9 peticiones de 128 tokens en 29 s (~42 tokens/s).
- Requisitos de software: Linux o Mac Apple Silicon, compilador C++, Python 3.9+.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tokens/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Qwen4-35B-A3B (TernaryNet, motor CPU-LLMs) | 35B totales / 3B activos | 131.672+ | 38-70 en Xeon AMX; 55-83 en M1 Max | Apache 2.0 | Pesos en TernaryNet; motor en GitHub Lemonbuds |
| Qwen4-35B-A3B (original, 1-bit GGUF de unsloth) | 35B / 3B activos | no disponible en este repo | 6,9-7,2 en llama.cpp en el mismo servidor | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Qwen4-35B-A3B (original, pesos completos) | 35B / 3B activos | no disponible en este repo | no disponible en este repo | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo el motor y la documentación; requiere descargar los archivos de TernaryNet y convertir ~32 GB.
- No está aprobado por TernaryNet ni por Qwen; la autora del motor no tiene afiliación con ellos.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Los resultados con AVX2 y ARM (Mac) provienen de mediciones anteriores al 27 de diciembre; posteriores cambios de formateo de expertos pueden alterar las cifras.
- No se midió ningún procesador de escritorio; los datos de M1 Max se tomaron con otros programas en ejecución.
- Con memoria reducida (menos de ~7 GB) y disco lento (<1 GB/s), el throughput cae a 7-16 tokens/s; la ganancia de `pack` es marginal en discos rápidos.
- La cuantización ternaria puede degradar la calidad del modelo frente a pesos de mayor precisión; el repo no publica evaluaciones de calidad (MMLU, HumanEval, etc.).
- En contexto largo, parte de las claves y valores se almacenan en disco, lo que introduce latencia dependiente del almacenamiento.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de TernaryNet ni de Qwen.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/T-Qwen4-35B-A3B-CPU-LLMs
- Pesos ternarios (TernaryNet): https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF 1-bit de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor CPU-LLMs en GitHub: https://github.com/Lemonbuds/CPU-llms
- Resultados de 414 ejecuciones (CSV): https://github.com/Lemonbuds/CPU-llms/blob/main/results/runs/qwen4-slow-disk.csv
