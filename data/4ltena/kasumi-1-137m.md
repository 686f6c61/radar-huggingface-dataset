# 4ltena/kasumi-1-137M

## Resumen

`kasumi-1-137M` es el modelo de referencia de 137,4 millones de parametros de Noesis v1, una arquitectura de lenguaje desarrollada por Altena Works que prescinde por completo de atencion y de tokenizador. Procesa texto directamente como bytes UTF-8 (`vocab = 256`) y mantiene un estado recurrente de tamano constante, lo que elimina la cache KV tradicional y hace que el coste de memoria no crezca con la longitud de la secuencia.

El modelo emplea una topologia en reloj de arena de 13 capas (1 capa fina de codificacion, 9 capas de nucleo grueso con `C = 4` y 3 capas finas de decodificacion), con mezcladores de secuencia basados en delta-rule, transformada de Walsh-Hadamard ortogonal, Householder doble en SO(8) y SSM diagonal con compuertas. El nucleo grueso incorpora un MoE sin perdida auxiliar con 1 experto compartido y 14 enrutados con Top-2.

Es relevante porque demuestra que un modelo de 137M entrenado con solo 2.000 millones de bytes UTF-8 (aproximadamente 540 millones de tokens equivalentes en BPE) puede situarse en un promedio macro de 42,5% en 8 benchmarks, compitiendo con GPT-2-124M (40B tokens) y acercandose a Cerebras-256M (5,1B tokens), todo ello con estado persistente O(1) de 601,9 KiB en FP8. El checkpoint publicado es de preentrenamiento y el entrenamiento extendido continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-like sin atencion (attention-free), byte-level, topologia Hourglass de 13 capas; mezcladores Ho-Kalman Dual-Read Gated DeltaRule, WHT H64 ortogonal, Double-Householder SO(8) y Gated Diag-SSM |
| Parametros totales | 137,4M |
| Parametros activos | MoE en el nucleo grueso: 1 experto compartido + 14 enrutados con Top-2 (numero exacto de parametros activos no disponible) |
| Longitud de contexto | No disponible (estado persistente constante desde 1K hasta contexto infinito segun el autor) |
| Tipos de cuantizacion | No disponible (el motor C++/GGUF sugiere soporte GGUF, sin detalle de tipos) |
| Idiomas soportados | Ingles, japones y multilingue (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`kasumi-1-137m-1217.safetensors`), referencia PyTorch; motor nativo C++/GGUF |

Datos adicionales de arquitectura: `d = 768`, `H = 12` cabezas (`d_h = 64`, con `H_fast = 8` y `H_slow = 4`), puente Zero-Lag Causal Chord con FiLM condicional fino (`r = 128`) y memoria latente Tier-3 MLI con `B_s = 32` y puerta EMA causal de sorpresa segura para BOS.

## Arquitectura y entrenamiento

Noesis v1 sustituye la atencion por una combinacion de mecanismos de mezcla de secuencia de coste lineal y estado constante. El nucleo combina un Gated DeltaRule con lectura dual de Ho-Kalman, una transformada de Walsh-Hadamard ortogonal de orden 64, transformaciones de Householder dobles en el grupo SO(8) y un SSM diagonal con compuertas. El estado persistente ocupa 601,9 KiB en FP8 y 1,01 MiB en BF16, y es constante independientemente de la longitud de contexto, lo que elimina el crecimiento de la cache KV. La topologia Hourglass comprime la representacion en 9 capas de nucleo grueso (`C = 4`) entre una capa de codificacion fina y tres de decodificacion finas, con un puente FiLM que condiciona la decodificacion sobre la representacion gruesa.

El entrenamiento se realizo sobre 2.000 millones de bytes UTF-8, equivalentes a unos 540 millones de tokens en BPE, segun el protocolo del autor. No hay informacion disponible sobre composicion del dataset, uso de RLHF o DPO, ni sobre tecnicas de decodificacion especulativa. La innovacion principal es la combinacion de tokenizacion a nivel de byte (sin vocabulario BPE) con memoria latente de largo alcance integrada en los pesos (Tier-3 Latent MLI), lo que permite manejar texto arbitrario y contextos largos con memoria acotada.

## Capacidades

- Generacion de texto a nivel de byte UTF-8 sin tokenizador, lo que permite procesar cualquier idioma o simbolo sin vocabulario fijo.
- Modelado de lenguaje autoregresivo con estado recurrente O(1), adecuado para secuencias muy largas con memoria constante.
- Capacidades multilingues limitadas a ingles, japones y multilingue segun las etiquetas del autor.
- Razonamiento basico y conocimiento general medido en benchmarks como ARC, HellaSwag, PIQA, WinoGrande y BoolQ.
- Capacidad de seguir instrucciones o tool calling: no disponible (es un checkpoint de preentrenamiento, sin ajuste instructivo declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking), vision o audio: no disponible.

## Casos de uso

- Procesamiento de texto en streaming con memoria acotada: al mantener un estado constante de 601,9 KiB en FP8, el modelo puede procesar flujos de texto muy largos (logs, transcripciones, documentos) sin que la memoria crezca, lo que lo hace adecuado para entornos con presupuesto de VRAM fijo.
- Investigacion en arquitecturas sin atencion: sirve como referencia reproducible para estudiar delta-rule, SSM y MoE sin perdida auxiliar en un modelo pequeno y con codigo PyTorch publico.
- Procesamiento de texto japones o multilingue sin tokenizador: al operar sobre bytes UTF-8, evita problemas de cobertura de vocabulario en idiomas con escrituras complejas.
- Prototipado de modelos de lenguaje en hardware modesto: con 137,4M de parametros y estado pequeno, cabe en GPU de consumo y permite experimentar con el motor GGUF nativo.
- Evaluacion comparativa de paradigmas: util como linea base para comparar atencion, SSM y delta-rule en tareas de conocimiento y sentido comun (ARC, HellaSwag, PIQA).
- Filtrado o clasificacion de texto en pipelines de datos: el modelo puede puntuar secuencias con NLL normalizado por longitud, como en el protocolo de evaluacion del autor, para filtrar o priorizar documentos.
- Generacion de texto en entornos embebidos o de bajo consumo: el estado constante y el motor C++/GGUF facilitan despliegues fuera de servidores GPU.

## Benchmarks y rendimiento

Evaluacion zero-shot con NLL normalizado por longitud (`N = 200` por suite, 8 benchmarks) sobre el checkpoint `kasumi-1-137m-1217`:

| Modelo | Escala de entrenamiento | ARC-E | ARC-C | HellaSwag | PIQA | WinoGrande | BoolQ | MMLU-STEM | Terminal-CLI | Macro Avg (8) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| kasumi-1-137M (1217) | 0,54B tok-eq (2,0B bytes) | 36,5% | 17,5% | 35,0% | 50,5% | 55,0% | 64,0% | 23,5% | 58,0% | 42,5% |
| Cerebras-256M | 5,1B tok | 29,0% | 22,5% | 33,0% | 65,5% | 49,5% | 63,0% | 22,0% | 60,0% | 43,1% |
| GPT-2-124M | 40B tok | 29,0% | 22,0% | 30,5% | 62,5% | 49,5% | 63,5% | 29,0% | 51,0% | 42,1% |
| Mamba-130M | 300B tok | 34,0% | 21,0% | 35,5% | 65,0% | 47,0% | 63,5% | 30,0% | 66,0% | 45,2% |
| SmolLM2-135M | 2T tok | 42,0% | 27,0% | 39,5% | 70,0% | 51,5% | 48,5% | 29,0% | 67,0% | 46,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa aproximadamente 275 MB (137,4M parametros x 2 bytes); en FP8 unos 137 MB. El estado persistente anade 601,9 KiB en FP8 o 1,01 MiB en BF16, constante con la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para el modelo en BF16; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria; tambien en CPU.
- Opciones de despliegue: referencia PyTorch (repositorio `Altena-Works/Noesis`) y motor nativo C++/GGUF (`Altena-Works/llama.cpp-noesis`). No hay informacion sobre soporte en vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro Avg (8) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| kasumi-1-137M | 137,4M | No disponible (estado O(1)) | 42,5% | Apache 2.0 | Hugging Face, codigo PyTorch y motor GGUF |
| Cerebras-256M | 256M | No disponible | 43,1% | No disponible | No disponible |
| GPT-2-124M | 124M | 1.024 tokens | 42,1% | MIT (segun el autor original) | Ampliamente disponible |
| Mamba-130M | 130M | No disponible | 45,2% | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 2.048 tokens | 46,8% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento: no esta ajustado para instrucciones, chat ni tool calling, por lo que su uso directo en produccion conversacional requeriria fine-tuning.
- Rendimiento por debajo de SmolLM2-135M y Mamba-130M en el promedio macro, y especialmente bajo en ARC-C (17,5%) y MMLU-STEM (23,5%), lo que indica conocimiento factual y razonamiento limitados.
- Entrenado con solo 540 millones de tokens equivalentes, muy por debajo de los 2T tokens de SmolLM2-135M; el autor indica que el entrenamiento extendido continua.
- Riesgo de alucinacion alto por el bajo volumen de entrenamiento y la ausencia de ajuste por preferencias.
- La tokenizacion byte-level implica secuencias mas largas en tokens que un tokenizador BPE, lo que puede afectar la eficiencia computacional por caracter.
- Idiomas soportados limitados a ingles, japones y multilingue segun etiquetas; no hay evaluacion publicada por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni evaluaciones de seguridad.
- El motor GGUF nativo es un proyecto separado (`llama.cpp-noesis`) sin datos publicados de rendimiento ni estabilidad.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/kasumi-1-137M
- Checkpoint: https://huggingface.co/4ltena/kasumi-1-137M/blob/main/kasumi-1-137m-1217.safetensors
- Informe tecnico (PDF): https://huggingface.co/4ltena/kasumi-1-137M/blob/main/Noesis_v1_Technical_Report.pdf
- Informe tecnico (Markdown): https://huggingface.co/4ltena/kasumi-1-137M/blob/main/Noesis_v1_Technical_Report.md
- Diagrama de arquitectura: https://huggingface.co/4ltena/kasumi-1-137M/blob/main/assets/fig_noesis_v1_architecture.svg
- Grafico de benchmarks: https://huggingface.co/4ltena/kasumi-1-137M/blob/main/assets/fig_kasumi1_1217_benchmark_comparison.svg
- Motor C++/GGUF: https://github.com/Altena-Works/llama.cpp-noesis
- Codigo PyTorch y entrenamiento: https://github.com/Altena-Works/Noesis
