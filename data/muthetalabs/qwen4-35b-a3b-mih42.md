# MuThetaLabs/Qwen4-35B-A3B-Mih42

## Resumen

Qwen4-35B-A3B-Mih42 es una distribucion cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por MuThetaLabs el 23 de diciembre de 2026 bajo licencia Apache-2.0. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, que conserva el codificador y proyector de vision en BF16 nativo sin cuantizar.

El modelo emplea el codec propietario Mih-4.2 junto con la tecnica de cuantizacion LDLQ, disenado especificamente para el motor de inferencia Haro Engine (v0.9 o superior). Se publica en dos niveles: Pro-24GB (11,72 GiB, 2,833 bits por peso en perfil kv6_ldlq) y Balanced-16GB (9,84 GiB, 2,625 bits por peso en perfil kv5_ldlq), ambos con una ventana de contexto maxima de 131.072 tokens.

Su relevancia radica en que comprime un modelo MoE multimodal de 35.000 millones de parametros a menos de 3 bits por peso efectivos manteniendo la precision de vision intacta, lo que permite ejecutarlo en GPUs de consumo de 16 GB y 24 GB con contextos de hasta 4 millones de tokens segun las mediciones publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, con columna vertebral de proyecciones attention y linear-recurrent; base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (segun el identificador del modelo base: 35B) |
| Parametros activos | 3.000 millones (segun el identificador del modelo base: A3B) |
| Longitud de contexto | 131.072 tokens (valor por defecto de max_tokens); el autor reporta ejecuciones de hasta 4M y 1M en escenarios de contexto largo con el motor Haro |
| Tipos de cuantizacion | Mih-4.2 + LDLQ: perfil kv6_ldlq con tasa efectiva de 2,833 bpw (tier Pro-24GB) y perfil kv5_ldlq con 2,625 bpw (tier Balanced-16GB); vision en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .mih (codec Mih-4.2, requere Haro Engine v0.9+); repo de 23,2 GB en Hugging Face; no se indica disponibilidad en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B sigue una arquitectura Mixture-of-Experts multimodal con 35.000 millones de parametros totales y 3.000 millones activos. La model card de esta distribucion describe una columna vertebral que combina proyecciones de atencion y proyecciones linear-recurrent, ademas de routers y expertos compartidos. El codificador visual (visual.*) y el proyector se conservan en BF16 nativo, sin cuantizacion por debajo de 3 bits, mientras que embeddings, proyecciones de atencion, routers, normas y expertos compartidos se mantienen en precision original.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La contribucion destacable de MuThetaLabs es el codec Mih-4.2 con cuantizacion LDLQ, que reduce el peso a 2,625 o 2,833 bits por peso en los perfiles kv5_ldlq y kv6_ldlq, respectivamente, y se acopla al motor Haro para decodificacion con memoria KV gestionada fuera de la VRAM (host_kv_coda) y mecanismo CoDA sobre PCIe.

## Capacidades

- Generacion de texto y razonamiento en modelos de lenguaje de 35B-A3B.
- Razonamiento matematico complejo: el autor reporta AIME 2024+2025 con 47/60 (78,33 %) en el tier Balanced-16GB.
- Generacion de codigo: evaluada con LiveCodeBench v6 (32,57 % en el pack MIH1 2-bit sobre Mac Mini M4).
- Comprension de conocimiento general y cientifico: MMLU-Pro 83,50 % (N=200) y GPQA Diamond 67,17 % (198/198) en el pack MIH1 2-bit.
- Vision multimodal: OCRBench 85,00 %-85,20 % (850-852 de 1.000) y MMMU 80,22 %-81,67 % (722-735 de 900) en los tiers Balanced-16GB y Pro-24GB.
- Capacidades de agente y contexto largo: el autor reporta sesiones multiples (24x256K, 12x2M) y decodificacion por lotes con barrera drain simultanea (hasta 373,04 tok/s con B=8 en 64K).
- Modo de razonamiento con presupuesto de tokens de pensamiento (think_budget=8192 en las evaluaciones AIME reportadas); la model card no menciona etiquetas think literalmente.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.
- Idiomas soportados no disponibles.

## Casos de uso

- Analisis de documentos extensos con vision: el modelo conserva el codificador visual en BF16 nativo y una ventana de 131.072 tokens, lo que permite procesar informes escaneados, facturas o articulos cientificos largos combinando OCR y razonamiento en una sola pasada.
- Agentes conversacionales de multiples sesiones: la capacidades de KV enrollada (24 sesiones de 256K o 12 de 2M en RTX 3090 a 250 W) permiten mantener memorias de cliente persistentes sin reingesta.
- Asistencia en programacion integrada en pipelines de revision: el modelo base rinde en LiveCodeBench v6 y puede usarse como revisor de diffs o generador de tests en entornos con GPU de consumo, dado que cabe en 16 GB.
- Procesamiento de lote en servidor de 24 GB: con decodificacion simultanea de 8 a 16 ramas a 337-373 tok/s en la RTX 3090, es adecuado para atender varios usuarios concurrentes en una unica GPU.
- Investigacion matematica asistida: AIME 2024+2025 con 78,33 % en Balanced-16GB permite usarlo como solucionador de problemas con modo de razonamiento y presupuesto de tokens controlado.
- Extraccion estructurada de informacion visual: OCRBench por encima de 85 % lo hace viable para digitalizacion documental y verificacion de documentos en entornos con 16 GB de VRAM.
- Prototipado en portatil: el tier Balanced-16GB funciona en RTX 4090, 4080 y 5070 Ti de portatil a 80 W, lo que permite desarrollar y evaluar aplicaciones multimodales sin servidor dedicado.

## Benchmarks y rendimiento

Tabla basada en las mediciones publicadas por el autor (receipts en MuThetaLabs/open-eval-receipts). Los resultados del pack MIH1 2-bit corresponden a un formato distinto del Mih-4.2 y se muestran como referencia del modelo base cuantizado a 2 bits.

| Benchmark | Pack / Tier | Precision | Resultado |
|---|---|---|---|
| MATH-500 (500/500) | MIH1 2-bit (Metal, Mac Mini M4) | Exactitud | 391/500 = 78,20 % (382 estricto) |
| GPQA Diamond (198/198) | MIH1 2-bit (Metal, Mac Mini M4) | Exactitud | 133/198 = 67,17 % |
| LiveCodeBench v6 (175/175) | MIH1 2-bit (Metal, Mac Mini M4) | Exactitud | 57/175 = 32,57 % (E 39/43, M 17/52, H 1/80) |
| AIME 2024+2025 (60/60) | MIH1 2-bit (Metal, Mac Mini M4) | Exactitud | 20/60 = 33,33 % (24: 12/30; 25: 8/30) |
| AIME 2024+2025 (60/60) | Mih42-Balanced-16GB | Exactitud | 47/60 = 78,33 % (24: 24/30; 25: 23/30) |
| MMLU-Pro (N=200) | MIH1 2-bit (Metal, Mac Mini M4) | Exactitud | 167/200 = 83,50 % |
| OCRBench (1.000/1.000) | Mac Mini M4 16 GB | Exactitud | 838/1.000 = 83,80 % |
| OCRBench (1.000/1.000) | Balanced-16GB Laptop RTX 4090 80 W | Exactitud | 850/1.000 = 85,00 % (760 estricto en M4) |
| OCRBench (1.000/1.000) | Pro-24GB RTX 3090 250 W | Exactitud | 852/1.000 = 85,20 % |
| MMMU (900/900) | Mac Mini M4 16 GB | Exactitud | 685/900 = 76,11 % |
| MMMU (900/900) | Balanced-16GB Laptop RTX 4090 80 W | Exactitud | 722/900 = 80,22 % |
| MMMU (900/900) | Pro-24GB RTX 3090 250 W | Exactitud | 735/900 = 81,67 % |

El listado de receipts publicados incluye 33 benchmarks oficiales; la model card solo muestra las filas 1 a 8 en la informacion proporcionada, por lo que el resto no esta disponible.

## Requisitos de hardware

- VRAM estimada: tier Pro-24GB requiere 24 GB (RTX 3090 o RTX 4090); tier Balanced-16GB requiere 16 GB (portatil RTX 4090, 4080, 5070 Ti).
- En la RTX 3090 a 250 W el autor reporta 18,72 GiB de VRAM en 0K y 20,13 GiB en 4M de contexto; en portatil RTX 4090 a 80 W reporta 15,524 GiB para 512K y 15,511 GiB para 1M.
- Tambien se ha probado en Apple Mac Mini M4 de 16 GB con 0 swaps y 3,4 GiB de RSS en los benchmarks MIH1.
- Despliegue: unicamente Haro Engine v0.9 o superior, por el formato .mih. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento en RTX 3090 (Pro-24GB, 250 W): 313,57 tok/s en 0K y 170,46 tok/s en 4M; 169,08 tok/s en 64K y 166,52 tok/s en 200K.
- Rendimiento en portatil RTX 4090 (Balanced-16GB, 80 W): 97,23 tok/s en 64K, 97,48 tok/s en 128K, 93,09 tok/s en 256K, 85,93 tok/s en 512K y 70,58 tok/s en 1M.
- Decodificacion por lotes en RTX 3090: 373,04 tok/s con B=8 en 64K, 345,47 tok/s con B=16 y 353,54 tok/s con B=24; 337,41 tok/s con B=16 en 256K.
- Latencia: TTFT en frio de 932,41 s para 4M en RTX 3090 y 2.635,8 s para 1M en portatil RTX 4090; T2 en caliente de 22,23 s para 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Mih42 (Pro-24GB) | 35B MoE, 3B activos | 131.072 | BF16 nativo | Apache-2.0 | .mih |
| Qwen4-35B-A3B-Mih42 (Balanced-16GB) | 35B MoE, 3B activos | 131.072 | BF16 nativo | Apache-2.0 | .mih |
| Qwen/Qwen4-35B-A3B | 35B MoE, 3B activos | no disponible | si | Apache-2.0 | safetensors (base) |
| MIH1 2-bit del mismo autor | 35B MoE, 3B activos | no disponible | BF16 nativo | Apache-2.0 | .mih (pack MIH1) |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: solo funciona con Haro Engine v0.9 o superior; no hay soporte reportado en vLLM, llama.cpp, Ollama, TGI ni en el stack estandar de transformers.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni composicion del dataset del modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las metricas de benchmarks abiertos (GPQA 67,17 %, LiveCodeBench 32,57 % en el pack MIH1) muestran margen de mejora en tareas dificiles.
- Los idiomas soportados no estan disponibles, por lo que no se puede garantizar calidad multilingue.
- Dependencia de la capa de host para contextos extremos: las mediciones a 4M o 1M consumen entre 16 y 28 GiB de RAM host adicional; los TTFT en frio son de varios cientos o miles de segundos.
- Los resultados de MIH1 2-bit y Mih-4.2 no son directamente comparables entre si; comparar entre packs requiere revisar las receipts.
- Licencia Apache-2.0 permite uso comercial, pero el codec y el motor Haro son componentes del mismo autor y su licencia especifica no se detalla en la model card; se recomienda revisar LICENSE y NOTICE del repositorio.
- Los parametros activos y totales se infieren del identificador del modelo base; la model card de esta distribucion no los explicita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MuThetaLabs/Qwen4-35B-A3B-Mih42
- Dataset de receipts de evaluacion: https://huggingface.co/datasets/MuThetaLabs/open-eval-receipts
- Calculadora de capacidad (Space): https://huggingface.co/spaces/MuThetaLabs/haro-capacity-calculator
- Codec Mih y especificaciones: https://github.com/MuThetaLabs/mih
- Motor Haro Engine: https://github.com/MuThetaLabs/haro
- Preprints del autor: https://github.com/MuThetaLabs/papers
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
