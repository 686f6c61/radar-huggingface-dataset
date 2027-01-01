# ggufvault/TwIL-LM3-GGUF

## Resumen
TwIL-LM3-GGUF es la distribucion cuantizada en formato GGUF del modelo TwIL-LM3, desarrollado por webAI-Official y empaquetado por ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio y herramientas compatibles. El modelo contien 3,08 mil millones de parametros, una ventana de contexto maxima de 65.536 tokens y una arquitectura SmolLM3ForCausalLM heredada de HuggingFaceTB/SmolLM3-3B.

El objetivo del modelo es el razonamiento formal y el razonamiento general en un tamano compacto: la model card menciona afinado mediante LoRA, fusion de modelos (model merging), Wise-FT y aprendizaje por refuerzo con GRPO, lo que sugiere una especializacion en tareas logicas y de cadena de pensamiento. Se distribuye en cuantizaciones estaticas K-Quants (Q6_K, Q5_K_M, Q4_K_M), pensadas para reducir la huella de memoria en equipos de consumo sin salir del ecosistema llama.cpp.

Es relevante ahora porque permite desplegar un modelo de razonamiento de ~3B con plantilla ChatML compatible con modos de pensamiento y llamada a herramientas en hardware muy modesto, aunque su licencia "other" exige revisar las condiciones del autor antes de usarlo en produccion comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3,08 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio hermano ggufvault/TwIL-LM3-i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF; safetensors en el modelo base webAI-Official/TwIL-LM3 |
| Libreria / runtime | transformers, llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 5.498 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento
TwIL-LM3 parte de SmolLM3-3B y se presenta como un modelo decoder-only de 3,08 B parametros con ventana de 65.536 tokens. La model card del modelo cuantizado no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset original; si enumera tecnicas aplicadas en el upstream: adaptadores LoRA, fusion de modelos, Wise-FT y optimizacion por refuerzo con GRPO. Tambien indica etiquetas de razonamiento mediante un modo de pensamiento activado o desactivado con las cadenas `/think` y `/no_think` en la plantilla Jinja.

Para la cuantizacion, ggufvault emplea una conversion K-Quant estatica con llama.cpp usando el corpus de calibracion "bartowski_v6" en su variante GGUFVault v6 Hybrid (chat, herramientas, codigo y cadena de pensamiento). El dataset de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, lo que explica la mezcla multitematica usada para preservar precision en conversacion, llamadas a herramientas, matematicas y codigo.

## Capacidades
- Generacion de texto y razonamiento en cadena de pensamiento con modo de pensamiento conmutable mediante `/think` y `/no_think` en la plantilla ChatML.
- Razonamiento formal y logico, segun las etiquetas `formal-logic` y `reasoning` del repositorio y los benchmarks de logica informados.
- Resolucion de problemas matematicos y aritmeticos, con evaluaciones publicadas en gsm8k, svamp, gsm_symbolic y math500.
- Generacion de codigo y seguimiento de instrucciones, segun el dataset de calibracion y las tareas generales evaluadas.
- Soporte de llamada a herramientas y funciones mediante el bloque `<tool_call>` documentado en la plantilla y `tools` en el prompt del sistema.
- Conversacion multirronda con plantilla ChatML compatible con `--jinja` y tokenizacion estandar de llama.cpp.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso
- Razonamiento logico y formal en local: ideal para validar cadenas de deduccion o resolver problemas simbolicos en un portatil sin GPU dedicada, gracias a su tamano de 3 B y a sus cuantizaciones Q4_K_M a partir de las cuales cabe en CPU.
- Asistente de matematicas para estudiantes: el modelo puede emitir soluciones con cadena de pensamiento activada (`/think`), util en aplicaciones educativas donde se requiere el proceso intermedio y no solo la respuesta.
- Integracion en pipelines de automatizacion con llamada a herramientas: la plantilla con `<tool_call>` permite conectar el modelo a APIs (busqueda, calculadora, bases de datos) en flujos multi-paso.
- Prototipado de agentes conversacionales: combinando el modo de pensamiento con bloques de herramientas se pueden construir agentes de investigacion local en entornos con Ollama o LM Studio.
- Despliegue en entornos sin nube: al estar en GGUF, se ejecuta integramente en local con llama.cpp, algo relevante en administraciones o entornos con requisitos de privacidad estrictos.
- Evaluacion de cuantizaciones y comparativas internas: el repositorio ofrece tres niveles de K-Quants y un repositorio hermano con iQuants, lo que facilita elegir el compromiso memoria/precision en pruebas de I+D.
- Fine-tuning ligero sobre el modelo base: los pesos GGUF no son adecuados para reentrenamiento, pero sirven para evaluar la calidad de las respuestas del upstream antes de invertir en adapters LoRA sobre safetensors.

## Benchmarks y rendimiento
Los resultados publicados corresponden al modelo base webAI-Official/TwIL-LM3 (sin cuantizar) y se copian como referencia. No hay resultados especificos para las versiones GGUF.

| Dataset | TwIL-LM3 | SmolLM3-3B base | Llama-3.2-3B | LFM2-2.6B | LFM2.5-8B-A1B | Qwen3-8B | gpt-oss-120b |
|---|---:|---:|---:|---:|---:|---:|---:|
| gsm8k | 0,8733 | 0,8833 | 0,8300 | 0,8767 | 0,9133 | 0,9567 | 0,9767 |
| svamp | 0,8500 | 0,8567 | 0,8200 | 0,9000 | 0,9133 | 0,9400 | 0,9400 |
| gsm_symbolic | 0,7567 | 0,7633 | 0,8067 | 0,9767 | 0,9267 | 0,8133 | 0,8467 |
| arc_cot | 0,8467 | 0,8400 | 0,7967 | 0,8667 | 0,9033 | 0,9633 | 0,9667 |
| logicbench | 0,7167 | 0,6467 | 0,5733 | 0,6267 | 0,7200 | 0,8567 | 0,8533 |
| strategyqa | 0,6500 | 0,6333 | 0,6533 | 0,6433 | 0,6667 | 0,7400 | 0,7867 |
| drop | 0,7467 | 0,7000 | 0,6733 | 0,6900 | 0,6633 | 0,8833 | 0,8500 |
| csqa | 0,7367 | 0,7067 | 0,7500 | 0,7433 | 0,7700 | 0,8633 | 0,8367 |
| musr | 0,4957 | 0,4997 | 0,4932 | 0,4867 | 0,5703 | 0,6301 | 0,6852 |
| mmlu_redux | 0,6667 | 0,6633 | 0,6000 | 0,7133 | 0,8367 | 0,8500 | 0,9467 |
| ifeval | 0,6433 | 0,6767 | 0,7167 | 0,7300 | 0,8900 | 0,8400 | 0,7900 |
| rudas_ood | 0,0365 | 0,0209 | 0,0733 | 0,0017 | 0,0061 | 0,0468 | 0,0000 |
| bbh_logic | 0,6633 | 0,6667 | 0,5333 | 0,5713 | 0,7700 | 0,6367 | 0,9980 |
| math500 | 0,6900 | 0,7000 | 0,4233 | 0,7133 | 0,7800 | 0,6100 | 0,8433 |
| macro (10 CoT) | 0,7339 | 0,7193 | 0,6997 | 0,7523 | 0,7884 | 0,8493 | 0,8689 |
| macro (14) | 0,6694 | 0,6612 | 0,6245 | 0,6814 | 0,7378 | 0,7591 | 0,8086 |
| tok/s | 15.880 | 15.564 | 16.160 | 25.230 | 22.480 | 9.420 | 3.374 |
| ans/s | 32,9 | 24,9 | 31,7 | ~31,7 | ~16,9 | 4,9 | 4,2 |

Observaciones: frente a SmolLM3-3B base, TwIL-LM3 mejora en logicbench (+0,07), drop (+0,0467) y arc_cot, mientras reduce la huella de tokens generados (482 de media frente a 626), lo que aumenta las respuestas por segundo. Se queda por debajo de Qwen3-8B y gpt-oss-120b en casi todas las tareas, lo que es coherente con la diferencia de tamano.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion (3,08 B parametros mas overhead de contexto): aproximadamente 2,6 GB para Q4_K_M, 3,1 GB para Q5_K_M y 3,6 GB para Q6_K. El contexto largo a 65.536 tokens encarece la memoria por la cache KV; con contexto de 8K la huella es sensiblemente menor.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, GTX 1660 Super) ejecuta Q4_K_M y Q5_K_M con holgura. Para Q6_K con contexto largo conviene 8-12 GB (RTX 4070, RTX 3080). Tarjetas de servidor como A10, L4 o A100 no son necesarias, pero permiten mayor batch y throughput.
- Compatibilidad en GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4060 8 GB y similares; tambien corre sobre iGPU y CPU (con menor tok/s).
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (importando el GGUF con Modelfile), LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; la plantilla ChatML embebida requiere `--jinja` en llama.cpp.
- Latencia y throughput: la model card reporta para el modelo upstream (sin cuantizar) 15.880 tok/s y 32,9 ans/s en un entorno de evaluacion desconocido; las cifras concretas para las cuantizaciones GGUF en GPU de consumo no se han publicado en la informacion disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Razonamiento (macro 14) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| TwIL-LM3-GGUF | 3,08 B | 65.536 | 0,6694 (base sin cuantizar) | other | GGUF y safetensors, HF |
| SmolLM3-3B | ~3 B | hasta 65.536 | 0,6612 | Apache 2.0 | HF, transformers, GGUF |
| Llama-3.2-3B | ~3 B | hasta 128.000 | 0,6245 | Llama 3.2 Community License | HF, GGUF, Ollama |
| Qwen3-8B | ~8 B | hasta 32.000 | 0,7591 | Apache 2.0 | HF, GGUF, Ollama |
| LFM2-2.6B | ~2,6 B | no disponible | 0,6814 | no disponible | HF |

Frente a SmolLM3-3B base, TwIL-LM3 gana en tareas de razonamiento y logica a costa de una licencia menos permisiva ("other"). Frente a Llama-3.2-3B, ofrece mejor macro y mayor contexto, aunque este ultimo tiene una licencia mas clara. Qwen3-8B rinde mejor pero triplica aproximadamente el tamano, algo relevante en entornos con poca VRAM.

## Limitaciones y advertencias
- Licencia "other": no equivale a Apache 2.0 ni MIT; es obligatorio revisar las condiciones originales del upstream webAI-Official/TwIL-LM3 antes de un uso comercial o redistribucion.
- Idioma: solo ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior al ingles en tareas de razonamiento.
- Sensibilidad al modo de pensamiento: la plantilla activa el modo "think" por defecto; en tareas de baja latencia conviene usar `/no_think` explicitamente, a costa de calidad.
- Alucinacion: en tareas de sentido comun como musr (0,4957) y en tareas fuera de distribucion como rudas_ood (0,0365) el rendimiento es bajo; no debe usarse como fuente de verdad sin verificacion externa.
- Cifras de rendimiento y throughput publicadas corresponden al modelo sin cuantizar; las versiones GGUF introducen una perdida de precision adicional, mas notable en Q4_K_M.
- El aviso oficial del repositorio advierte de que el recuento de parametros no esta verificado; el tamano exacto de los pesos debe comprobarse en cada archivo.
- Compatibilidad estricta con llama.cpp `--jinja` para la plantilla ChatML; en runtimes sin soporte Jinja hay que aplicar manualmente la plantilla y los tokens de parada.
- No adecuado para fine-tuning directo en formato GGUF: para reentrenamiento hay que partir del repositorio safetensors del modelo base.

## Enlaces
- Repositorio Hugging Face del GGUF: https://huggingface.co/ggufvault/TwIL-LM3-GGUF
- Modelo base en Hugging Face: https://huggingface.co/webAI-Official/TwIL-LM3
- Repositorio hermano con iQuants: https://huggingface.co/ggufvault/TwIL-LM3-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo upstream original: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Asset de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Imagen de benchmarks del modelo base: https://huggingface.co/webAI-Official/TwIL-LM3/resolve/main/benchmarks.jpg
