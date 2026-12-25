# ggufvault/cellgemma-e4b-i1-GGUF

## Resumen

cellgemma-e4b-i1-GGUF es la version cuantizada en formato GGUF del modelo google/cellgemma-e4b, una variante especializada de la familia Gemma 4 orientada a biologia computacional y analisis de celulas individuales (single-cell). El paquete lo publica ggufvault, un tercero especializado en cuantizaciones iMatrix para llama.cpp, y deriva del modelo instructivo google/gemma-4-E4B-it. Con 7.730.531.626 parametros totales, arquitectura Gemma4ForCausalLM (gemma4_text) y una ventana de contexto de 131.072 tokens, esta pensado para ejecucion local en Ollama, LM Studio, llama.cpp y Jan.

La relevancia de este lanzamiento radica en que traslada un modelo de dominio cientifico especifico (transcriptomica, prediccion de perturbaciones de expresion genica) a un formato cuantizado compacto y ejecutable en hardware de consumo mediante cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M con proteccion de tensores de embedding y salida en Q8_0. El repositorio ocupa 18,3 GB y registra 5.506 descargas desde su creacion el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text), transformer decoder-only |
| Parametros totales | 7.730.531.626 (7,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (variante iMatrix / i1-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Modelo base | google/cellgemma-e4b |
| Linaje upstream | google/gemma-4-E4B-it |
| Metodo de cuantizacion | IQ* no lineal con proteccion de tensores de salida/embedding en Q8_0 |
| Perfil de cuantizacion | Tensor-protected (sota_protect), corpus de referencia bartowski_v6 |
| Corpus de calibracion | GGUFVault v6 Hybrid (Chat + Tool + Code + CoT) |
| Composicion de calibracion | Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca |
| Parametros de calibracion | --chunks 40, --chunk 512 (~20.480 tokens) |
| Plantilla de chat | Gemma 4 Turn Format (Jinja, 18.566 caracteres), compatible con --jinja |
| Tokens de parada | `<turn\|>`, `<eos>` |
| Defaults de generacion | temperature=1.0, top_p=0.95, top_k=64 |
| Tamano del repositorio | 18,3 GB |
| Cuantizaciones estaticas K-quants | Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en ggufvault/cellgemma-e4b-GGUF |

## Arquitectura y entrenamiento

cellgemma-e4b-i1-GGUF no es un modelo entrenado de nuevo, sino una cuantizacion post-entrenamiento del modelo google/cellgemma-e4b, que a su vez deriva de google/gemma-4-E4B-it. La arquitectura es Gemma4ForCausalLM en su variante gemma4_text, un transformer decoder-only con 7,73 B de parametros y ventana de 131.072 tokens. No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset original, ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de este repositorio reside en el proceso de cuantizacion: se emplean cuantizaciones no lineales IQ* (IQ4_NL, IQ4_XS, IQ3_M) con matrices de importancia iMatrix derivadas del corpus de calibracion bartowski_v6, que mezcla chat multiturno, llamadas a herramientas, razonamiento matematico con cadena de pensamiento (gsm8k) y codigo Python. Ademas, se protegen los tensores de embedding y de salida en Q8_0 para mitigar la degradacion de calidad en capas sensibles. La calibracion se realizo con 40 fragmentos de 512 tokens (unos 20.480 tokens en total).

## Capacidades

- Generacion de texto con ventana extendida de hasta 131.072 tokens, adecuada para contextos biologicos largos (matrices de expresion, anotaciones genicas).
- Razonamiento matematico y de dominio cientifico orientado a biologia computacional: transcriptomica, single-cell, prediccion de perturbaciones y expresion genica.
- Soporte de tool calling / function calling, con plantilla Jinja preparada para bucles de llamadas a herramientas.
- Soporte de razonamiento multi-paso con cadena de pensamiento (la plantilla canonica de Gemma 4 menciona contenido de pensamiento ordenado; en la practica se usan etiquetas think).
- Capacidades de programacion y generacion de codigo incluidas en el corpus de calibracion (instrucciones Python-Alpaca).
- Capacidades multilingues: no se detallan; los idiomas soportados figuran como no disponibles.
- Modo instructivo heredado de gemma-4-E4B-it, con formato de turnos Gemma 4.

## Casos de uso

- Analisis de datos de single-cell: el modelo puede procesar descripciones de clusters celulares, marcadores y matrices de recuento en contextos largos gracias a sus 131K tokens, generando interpretaciones de expresion genica diferencial.
- Prediccion de perturbaciones geneticas: uso como asistente de razonamiento sobre experimentos CRISPR o compuestos, sugiriendo genes candidatos afectados a partir de contexto experimental.
- Anotacion de tipos celulares en pipelines de scRNA-seq: el modelo puede clasificar y describir poblaciones celulares a partir de marcadores suministrados en el prompt.
- Asistente de documentacion bioinformatica: generacion y explicacion de scripts de analisis (Scanpy, Seurat, Bioconductor) gracias a su capacidad de codigo.
- Integracion en flujos agenticos de laboratorio: mediante tool calling puede orquestar llamadas a APIs de bases de datos genomicas o funciones de analisis, con la plantilla Jinja de Gemma 4.
- Despliegue local en entornos con datos clinicos sensibles: al ejecutarse con llama.cpp, Ollama o LM Studio en hardware propio, permite trabajar con datos de expresion que no pueden salir a la nube.
- Prototipado rapido en investigacion: con cuantizaciones IQ4/IQ3 el modelo cabe en GPU de consumo, facilitando iteracion sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion y sus parametros (--chunks 40, --chunk 512, ~20.480 tokens), sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones especificas de biologia computacional.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del fichero elegido. Con 7,73 B de parametros, las cuantizaciones IQ4 rondan los 4,5-5 GB de pesos y las IQ3 alrededor de 3,5-4 GB; con overhead de KV cache y runtime, se recomienda al menos 6-8 GB de VRAM para IQ4 y 5-6 GB para IQ3.
- La ventana de 131.072 tokens incrementa de forma notable el consumo de KV cache; para contextos completos se necesita VRAM adicional o tecnicas de cuantizacion de KV cache.
- GPU recomendadas: RTX 4090 o RTX 3090 para IQ4 con contexto amplio; GPUs de 8-12 GB (RTX 4060 Ti, RTX 4070, RTX 3060 12 GB) para contextos moderados; A100/H100 solo si se requiere servicio concurrente o contexto completo de 128K.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con IQ3/IQ4 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el formato GGUF es compatible con estas herramientas.
- Latencia y throughput estimados: no disponible.
- Los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se ofrecen en el repositorio hermano ggufvault/cellgemma-e4b-GGUF para quienes prioricen calidad sobre tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/cellgemma-e4b-i1-GGUF | 7,73 B | 131.072 | IQ4_NL, IQ4_XS, IQ3_M | apache-2.0 | Cuantizacion iMatrix de dominio biologico |
| ggufvault/cellgemma-e4b-GGUF | 7,73 B | 131.072 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | K-quants estaticos del mismo base |
| google/cellgemma-e4b | no disponible | 131.072 (heredado) | pesos completos | apache-2.0 | Modelo base sin cuantizar |
| google/gemma-4-E4B-it | no disponible | no disponible | pesos completos | no disponible | Linaje generalista upstream |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Gemma 4 y estar especializado en biologia, puede heredar sesgos del modelo base y del corpus cientifico, pero no se documentan.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en dominios cientificos como biologia, las afirmaciones sobre genes o perturbaciones deben validarse experimentalmente.
- Limitaciones de contexto: aunque soporta 131.072 tokens, el KV cache a esa longitud exige mucha VRAM y puede degradar el throughput.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero deben verificarse las condiciones del modelo base google/cellgemma-e4b y de gemma-4-E4B-it, cuyos terminos no figuran en detalle en esta ficha.
- La cuantizacion IQ3_M introduce perdida de calidad mayor que IQ4; para tareas sensibles conviene IQ4 o los K-quants Q5_K_M/Q6_K.
- Idiomas no documentados: no se garantiza buen rendimiento en castellano ni en otros idiomas distintos del ingles de entrenamiento.
- El modelo base es de dominio biologico; no esta optimizado para tareas generales de chat o codigo fuera de ese ambito.
- El repositorio lo mantiene un tercero (ggufvault), no Google; la trazabilidad y soporte dependen del autor.

## Enlaces

- [ggufvault/cellgemma-e4b-i1-GGUF](https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF)
- [google/cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)
- [google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [ggufvault/cellgemma-e4b-GGUF (K-quants)](https://huggingface.co/ggufvault/cellgemma-e4b-GGUF)
- [Perfil de ggufvault](https://huggingface.co/ggufvault)
- [Repositorio llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Corpus de calibracion teknium/OpenHermes-2.5](https://huggingface.co/datasets/teknium/OpenHermes-2.5)
- [Corpus openai/gsm8k](https://huggingface.co/datasets/openai/gsm8k)
- [Corpus iamtarun/python_code_instructions_18k_alpaca](https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca)
