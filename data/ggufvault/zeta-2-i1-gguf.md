# ggufvault/zeta-2-i1-GGUF

## Resumen

zeta-2 i1-GGUF (repositorio `ggufvault/zeta-2-i1-GGUF`) es la edicion cuantizada en formato GGUF de zeta-2, un modelo de lenguaje de 8.250 millones de parametros desarrollado originalmente por Zed Industries y cuyo linaje upstream se remonta a ByteDance-Seed/Seed-Coder-8B-Base. La cuantizacion (perfil i1, con matriz de importancia iMatrix y cuantizacion no lineal IQ4_XS) la firma ggufvault y esta disenada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El paquete se orienta a prediccion de ediciones y sugerencias de edicion siguiente (next-edit-suggestion), un caso de uso propio de asistentes de codigo integrados en editores, y conserva una ventana de contexto de 32.768 tokens sobre una arquitectura LlamaForCausalLM. Con un tamano de fichero de 5,17 GB para la variante IQ4_XS y un requisito minimo de memoria de aproximadamente 6,3 GB, cabe en GPU de consumo de gama alta y en Apple Silicon con memoria unificada.

Su relevancia inmediata es practica: la licencia apache-2.0 permite uso comercial sin restricciones adicionales conocidas, el repositorio expone comandos de despliegue listos para usar y la cuantizacion ha sido calibrada con un corpus mixto (chat multi-turno, tool calling, razonamiento matematico y codigo) orientado a preservar la precision en tareas reales de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.250.462.208 (8,25 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix, ~4,25 bpw); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado, ggufvault/zeta-2-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `zeta-2.i1-IQ4_XS.gguf`, 5,17 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8.250 millones de parametros con arquitectura LlamaForCausalLM y ventana de contexto maxima de 32.768 tokens. La ficha del repositorio no documenta la composicion detallada del dataset de preentrenamiento del modelo base zeta-2: solo se explicita su linaje, con ByteDance-Seed/Seed-Coder-8B-Base como origen upstream, lo que situa al modelo en la familia de modelos de codigo de alrededor de 8 B parametros. No se detalla si hubo fases de RLHF o DPO en el modelo base.

La innovacion apreciable en este repositorio es la metodologia de cuantizacion: perfil i1 con matriz de importancia iMatrix, cuantizacion compacta no lineal IQ4_XS y proteccion de tensores de salida y embedding con Q8_0. La calibracion utiliza el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con un perfil de proteccion de tensores `sota_protect` sobre la referencia `bartowski_v6`. El autor declara compatibilidad con servidores OpenAI (endpoints_compatible) y el token de parada ``, que se traslada a la configuracion de Ollama.

## Capacidades

- Generacion de texto y codigo en ingles con arquitectura LlamaForCausalLM y contexto de 32.768 tokens.
- Prediccion de ediciones y sugerencia de la siguiente edicion (edit-prediction, next-edit-suggestion), caso de uso declarado en los metadatos del modelo.
- Razonamiento matematico y chain-of-thought, reforzado por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Generacion de codigo asistida por el linaje Seed-Coder-8B-Base, con ejemplos de instrucciones de codigo Python en el corpus de calibracion.
- Soporte de tool calling y function calling segun la composicion declarada del corpus de calibracion (chat + tool), y servidor compatible con la API de OpenAI via `llama-server --jinja`.
- Integracion en asistentes de editor mediante los formatos GGUF y los runtime compatibles (llama.cpp, Ollama, LM Studio, Jan, Open WebUI, KoboldCpp).
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.
- Capacidades multimodales (vision, audio) y modo thinking: no disponibles o no documentadas.

## Casos de uso

- Sugerencia de la siguiente edicion en un editor de codigo: el modelo esta etiquetado para `next-edit-suggestion`, de modo que puede recibir el contenido actual del fichero y la ubicacion del cursor y proponer una edicion o insercion coherente con el contexto, funcionando con carga en GPU de consumo mediante IQ4_XS.
- Refactorizacion asistida con contexto de fichero completo: con 32.768 tokens de ventana se pueden pasar ficheros de codigo de varios miles de lineas y pedir transformaciones (renombrado, extraccion de funciones, conversion de estilos) sin truncar el contenido.
- Asistente de chat para desarrolladores en local: exportando el modelo a Ollama (`ollama run hf.co/ggufvault/zeta-2-i1-GGUF:IQ4_XS`) se obtiene un endpoint compatible con OpenAI para consultas de documentacion, explicacion de errores y snippets, con requisito de memoria de aproximadamente 6,3 GB.
- Automatizacion de tareas de codigo en CI: a traves de `llama-server` con `--jinja` y contexto de 32768 tokens se puede levantar un servicio compatible con la API de OpenAI y consumirlo desde scripts de revision de codigo, generacion de pruebas o resumen de diffs.
- Aplicaciones de cliente ligero en escritorio: LM Studio, Jan y Open WebUI lo detectan por identificador y permiten cargas completas con descarga total en GPU (`-ngl 99`) y Flash Attention activada, adecuado para entornos donde no se quiere depender de un proveedor externo.
- Procesamiento por lotes de generacion de codigo y texto en ingles: el modelo denso de 8,25 B con IQ4_XS se puede ejecutar en bucle sobre un corpus para tareas como generacion de docstrings, conversion de fragmentos o resumen, gracias a que la cuantizacion preserva tensores Q8_0 en entrada y salida.

## Benchmarks y rendimiento

Los numeros disponibles provienen del linaje upstream **ByteDance-Seed/Seed-Coder-8B-Base** y se presentan como referencia previa a la cuantizacion (copiados en la model card del repositorio). No se han publicado resultados propios de zeta-2 ni del GGUF cuantizado en la informacion disponible.

| Benchmark | DeepSeek-Coder-6.7B-Base | OpenCoder-8B-Base | Qwen2.5-Coder-7B | Seed-Coder-8B-Base |
|---|---:|---:|---:|---:|
| HumanEval | 47,6 | 66,5 | 72,0 | 77,4 |
| MBPP | 70,2 | 79,9 | 79,4 | 82,0 |
| MultiPL-E | 44,7 | 61,0 | 58,8 | 67,6 |
| cruxeval-O | 41,0 | 43,9 | 56,0 | 54,8 |

## Requisitos de hardware

- VRAM / RAM estimada: aproximadamente 6,3 GB minimos para IQ4_XS (fichero de 5,17 GB, ~4,25 bpw); no se proporcionan estimaciones para variantes de mayor precision en este repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede cargar IQ4_XS con descarga completa (`-ngl 99`); tarjetas de 12-24 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) permiten ademas contexto amplio y Flash Attention. No se documentan cifras concretas para A100, H100 ni otras GPUs de datacenter.
- GPU de consumo: si cabe, con IQ4_XS, en tarjetas de 8 GB o superiores (incluidas RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB, RTX 4070 y series superiores); en Apple Silicon con memoria unificada a partir de 8-16 GB.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/...:IQ4_XS`), LM Studio, Jan, KoboldCpp, Open WebUI y `llama-swap` (con ejemplo de configuracion YAML en la model card). vLLM y TGI no se mencionan como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles; la model card no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

Los modelos comparables documentados en la ficha son los de la misma familia Seed-Coder-8B-Base y los coders base evaluados en sus benchmarks (API base, no GGUF):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento de referencia |
|---|---:|---:|---|---|---|
| zeta-2 i1-GGUF (este) | 8,25 B | 32.768 | apache-2.0 | GGUF en Hugging Face | no disponible (los datos listados corresponden al linaje) |
| Seed-Coder-8B-Base | ~8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | HumanEval 77,4; MBPP 82,0; MultiPL-E 67,6; cruxeval-O 54,8 |
| DeepSeek-Coder-6.7B-Base | 6,7 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | HumanEval 47,6; MBPP 70,2; MultiPL-E 44,7; cruxeval-O 41,0 |
| OpenCoder-8B-Base | 8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | HumanEval 66,5; MBPP 79,9; MultiPL-E 61,0; cruxeval-O 43,9 |
| Qwen2.5-Coder-7B | 7 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | HumanEval 72,0; MBPP 79,4; MultiPL-E 58,8; cruxeval-O 56,0 |

## Limitaciones y advertencias

- Solo soporta ingles: la generacion en castellano u otros idiomas no esta declarada ni evaluada.
- Sesgos: no se documentan analisis de sesgo ni de toxicidad en la informacion disponible.
- Riesgo de alulcinacion: no hay evaluaciones de fidelidad publicadas para zeta-2 ni para el quantizado; en tareas de codigo conviene validar con pruebas antes de aplicar ediciones en produccion.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion y aviso de cambios, pero no se ha verificado la licencia del linaje ByteDance-Seed/Seed-Coder-8B-Base dentro de esta ficha; conviene revisarla antes de uso comercial.
- Caveats de cuantizacion: IQ4_XS introduce perdida de precision frente al modelo original; los benchmarks publicados corresponden al modelo base antes de cuantizar, no al GGUF.
- Compatibilidad: declarado `endpoints_compatible`; el token de parada registrado en la model card es `` y debe configurarse en Ollama/Modelfile.
- `library_name` aparece como `transformers` aunque el artefacto es GGUF; el uso previsto es con llama.cpp y derivados, no con el pipeline estandar de transformers.
- Repositorio con pocas descargas (270) y ningun like a la fecha de consulta; validar el fichero y las sumas previas a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/zeta-2-i1-GGUF
- Fichero IQ4_XS: https://huggingface.co/ggufvault/zeta-2-i1-GGUF/blob/main/zeta-2.i1-IQ4_XS.gguf
- Descarga directa IQ4_XS: https://huggingface.co/ggufvault/zeta-2-i1-GGUF/resolve/main/zeta-2.i1-IQ4_XS.gguf
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Cuantizaciones K-quant estaticas: https://huggingface.co/ggufvault/zeta-2-GGUF
- Modelo base: https://huggingface.co/zed-industries/zeta-2
- Linaje upstream: https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base
- Imagen de rendimiento de Seed-Coder: https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base/resolve/main/imgs/seed-coder_intro_performance.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
