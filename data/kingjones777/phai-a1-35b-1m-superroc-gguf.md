# kingjones777/Phai-A1-35B-1M-SuperRoc-GGUF

## Resumen

Phai-A1-35B-1M-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo multimodal PhaiModelLab/Phai-A1-35B-1M, publicada por el usuario kingjones777. El paquete esta optimizado para ejecutarse en Super Roc, un motor de inferencia local orientado a Strix Halo (AMD Ryzen AI Max+ 395, gfx1151), y se distribuye en dos ficheros: un GGUF Q4_0-ROCmFP4 de 18,8 GB y un proyector multimodal (mmproj) en BF16 de 903 MB.

El modelo cubre el pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, con soporte de razonamiento opcional mediante etiquetas think y de tool calling. El repositorio ocupa 19,7 GB y esta publicado bajo licencia Apache 2.0. La model card reporta metricas medidas en un Ryzen AI Max+ 395 con 128 GB de memoria: 1784,2 tok/s de prompt processing, 92,69 tok/s de generacion y una perplejidad de 7,78 sobre un documento tecnico en ingles de 11K tokens con contexto de 4096.

Su relevancia radica en que demuestra un flujo de cuantizacion de precision reducida (ROCm-FP4) para acelerar la inferencia en hardware AMD con memoria unificada, permitiendo cargar un contexto de 131.072 tokens y capacidades de vision en un equipo de escritorio sin GPU dedicada de gran VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | no disponible (el nombre del modelo indica 35B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion) |
| Tipos de cuantizacion | Q4_0-ROCmFP4 (imatrix) para el LLM; BF16 para el proyector multimodal |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: LLM + mmproj) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base PhaiModelLab/Phai-A1-35B-1M en la documentacion proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La aportacion de esta ficha es exclusivamente la cuantizacion: un GGUF Q4_0 en formato ROCm-FP4 generado con imatrix, acompanado de un proyector multimodal BF16. La model card atribuye los formatos ROCm-FP4 al equipo ROCmFPX y a los builds de llama.cpp realizados por Donato Capitella para Strix Halo, y senala que Super Roc se construye sobre llama.cpp/ggml. El modelo base expone un modo de razonamiento controlable por peticion mediante chat_template_kwargs.enable_thinking, lo que sugiere un entrenamiento con modo thinking.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable por peticion.
- Procesamiento de imagenes y texto (pipeline image-text-to-text); la prueba de vision figura como "pass" en las mediciones.
- Tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Generacion de codigo, con un rendimiento medido de 72,6 tok/s en prompts de codigo.
- Contexto largo de hasta 131.072 tokens cargados, con cache de prompt (6961 de 6986 tokens reutilizados en el segundo turno).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local de vision: el modelo puede describir, resumir o responder preguntas sobre imagenes cargadas junto a texto, gracias al proyector multimodal BF16 y al pipeline image-text-to-text.
- Analisis de documentos tecnicos extensos: con 131.072 tokens de contexto y una perplejidad de 7,78 en un documento de 11K tokens, es adecuado para resumir manuales, especificaciones o informes largos en una sola pasada.
- Generacion de codigo en local: los 72,6 tok/s medidos en prompts de codigo permiten usarlo como asistente de programacion en un equipo Strix Halo sin GPU dedicada.
- Agentes con tool calling: la tasa de 7/8 en llamadas a herramientas lo hace viable para flujos de agente con invocacion de funciones, aunque conviene validar el fallo ocasional.
- Razonamiento con modo thinking: activando enable_thinking por peticion se pueden resolver tareas que requieren cadenas de razonamiento, desactivandolo cuando se prioriza la latencia.
- Despliegue en memoria unificada: al ejecutarse sobre Ryzen AI Max+ 395 con 128 GB, permite servir un modelo multimodal de gran contexto en un equipo de escritorio, por ejemplo via Lemonade o el servidor de Super Roc.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1784,2 |
| Prompt tok/s (p8k) | 1879,7 |
| Generacion tok/s (p1k) | 92,69 |
| Generacion tok/s (p8k) | 167,37 |
| Generacion de codigo tok/s | 72,6 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |
| Perplejidad (documento ingles de 11K tokens, contexto 4096) | 7,78 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero GGUF del LLM ocupa 18,8 GB y el mmproj 903 MB, por lo que se necesita al menos ~20 GB de memoria disponible para los pesos, mas la memoria del contexto (131.072 tokens cargados en la medicion).
- GPU recomendadas: el paquete esta optimizado para Strix Halo (AMD Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no se indica soporte en GPUs consumer NVIDIA; el formato ROCm-FP4 apunta a hardware AMD.
- Opciones de despliegue: Super Roc (servidor local), Lemonade (configurando llamacpp.rocm_bin) y, por herencia, llama.cpp/ggml.
- Latencia y throughput: 1784,2 tok/s de prompt processing (p1k), 92,69 tok/s de generacion (p1k), 167,37 tok/s (p8k) y 72,6 tok/s en codigo, con una peticion concurrente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria ni tamano.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- Riesgo de alucinacion: no documentado; la perplejidad de 7,78 en un documento tecnico indica una calidad razonable en ese dominio, pero no garantiza fiabilidad factual.
- La cuantizacion Q4_0 puede degradar la precision respecto al modelo base en tareas sensibles (matematicas, codigo, vision).
- Tool calling con tasa 7/8: existe un fallo ocasional que debe gestionarse en produccion.
- Las metricas se midieron con una sola peticion concurrente y con drafter desactivado; el rendimiento en carga concurrente no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base PhaiModelLab/Phai-A1-35B-1M.
- El despliegue esta orientado a Super Roc y Strix Halo; fuera de ese hardware el soporte de ROCm-FP4 no esta garantizado.
- El aviso de la propia model card indica que el recuento de parametros no esta verificado; el tamano "35B" del nombre no debe usarse para estimar VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Phai-A1-35B-1M-SuperRoc-GGUF
- Modelo base: https://huggingface.co/PhaiModelLab/Phai-A1-35B-1M
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
