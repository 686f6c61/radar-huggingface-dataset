# andresparraarze/Arcanist-Qwen3-32B-GGUF

## Resumen
Arcanist-Qwen3-32B-GGUF es la distribucion cuantizada en formato GGUF de Arcanist, un ajuste fino mediante QLoRA de Qwen3-32B especializado en diseno de hardware electronico y el flujo de trabajo EDA, con foco en KiCad: captura de esquematicos, diseno de PCB, huellas y simbolos, ERC/DRC, listas de materiales (BOM), scripting en Python para KiCad y generacion de archivos de fabricacion. Lo desarrolla Andres Parra Arze y es el modelo que impulsa la herramienta Vibe Engineer.

El modelo parte de Qwen3-32B, un transformer denso de 32.762.123.264 parametros con atencion completa y una longitud de contexto nativa de 32.768 tokens. El ajuste se realizo sobre el dataset Ailiance-fr/mascarade-kicad-dataset y se distribuye unicamente en cuantizacion Q4_K_M (19,8 GB), pensada para ejecucion local en Ollama, llama.cpp y LM Studio. Su relevancia actual radica en cubrir un nicho tecnico muy especifico (ingenieria electronica asistida por IA) con un modelo abierto de 32B que cabe en una GPU de consumo de gama alta.

La ficha se centra en la build GGUF; los detalles de entrenamiento del adaptador LoRA se remiten a la model card del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B), sin mezcla de expertos |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens recomendados; hasta 32.768 nativos del modelo base |
| Tipos de cuantizacion | Q4_K_M (unica disponible en este release) |
| Idiomas soportados | ingles, frances |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
Arcanist se construye sobre Qwen3-32B, un transformer denso de 32,7 mil millones de parametros. El ajuste se realizo con QLoRA sobre el dataset Ailiance-fr/mascarade-kicad-dataset, orientado a conversaciones y tareas de ingenieria electronica con KiCad. El adaptador LoRA se fusiono en los pesos base y posteriormente se cuantizo a Q4_K_M mediante la exportacion GGUF de Unsloth basada en llama.cpp.

Un detalle tecnico relevante es que el ajuste se hizo sobre respuestas directas sin trazas de razonamiento, por lo que el modo "thinking" heredado de Qwen3 no fue entrenado y no se recomienda su uso. El autor recomienda operar en modo no-thinking (etiquetas think desactivadas mediante `/no_think`, `--reasoning-budget 0` en llama.cpp o `"think": false` en la API de Ollama). Los hiperparametros de muestreo sugeridos son temperature 0.3, top_p 0.9, top_k 40 y repeat_penalty 1.15. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional especializada en ingenieria electronica y diseno de PCB.
- Asistencia en captura de esquematicos, diseno de layout, huellas (footprints) y simbolos en KiCad.
- Razonamiento sobre normas ERC/DRC y generacion de archivos en formato S-expression valido para KiCad.
- Elaboracion y gestion de listas de materiales (BOM) y salidas de fabricacion.
- Generacion de scripts en Python para la API de KiCad.
- Seleccion de componentes y cumplimiento de estandares IPC.
- Soporte multilingue limitado a ingles y frances.
- Capacidad de razonamiento heredada de Qwen3 (modo thinking), aunque no fue ajustada y no se recomienda.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Asistencia en captura de esquematicos: el modelo puede guiar la creacion de esquemas en KiCad, sugerir conexiones y validar simbolos, aprovechando su especializacion en el formato S-expression y su contexto de 8.192 tokens para mantener coherencia entre componentes de un mismo bloque.
- Revision de reglas electricas (ERC) y de diseno (DRC): puede interpretar mensajes de error de KiCad y proponer correcciones concretas, al haber sido ajustado sobre el flujo EDA real.
- Generacion de huellas y simbolos personalizados: resulta adecuado para producir definiciones de footprints y symbols en sintaxis KiCad a partir de hojas de datos descritas por el usuario.
- Automatizacion con scripting Python: el modelo puede escribir scripts que manipulen proyectos de KiCad (por ejemplo, generacion automatica de BOM o renombrado masivo de componentes) gracias a su base Qwen3-32B, competente en codigo.
- Documentacion y salidas de fabricacion: ayuda a preparar archivos Gerber, BOM y notas de ensamblaje, un caso de uso donde la precision en terminologia IPC es critica.
- Seleccion de componentes: puede recomendar encapsulados y componentes (por ejemplo, resistencias 0603) segun requisitos electricos y de montaje, integrandose en un asistente conversacional local mediante Ollama.
- Despliegue en estaciones de trabajo de ingenieria sin conexion a la nube: al ejecutarse en GGUF con Ollama o llama.cpp, permite asistencia local sobre disenos confidenciales de PCB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una medicion de rendimiento de inferencia: aproximadamente 69 tokens/s con Q4_K_M en una unica RTX 5090 a contexto de 8k.

## Requisitos de hardware
- VRAM estimada: unos 20 GB para Q4_K_M a contexto de 8k (19,8 GB de pesos mas overhead de contexto).
- GPU recomendadas: RTX 5090 (medicion oficial de ~69 tokens/s); cualquier GPU con 24 GB o mas de VRAM (RTX 4090, RTX 3090, A6000) deberia poder cargarlo a 8k de contexto; A100 y H100 para mayor margen y contextos de hasta 32.768 tokens.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas de VRAM; no cabe en GPUs de 16 GB o menos a Q4_K_M sin descarga parcial a CPU.
- Opciones de despliegue: Ollama (`ollama run andresparraarze/arcanist`), llama.cpp (`llama-server`), LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF; el repo incluye Modelfile, `system` y `params` para Ollama.
- Latencia y throughput: ~69 tokens/s en una RTX 5090 con Q4_K_M a 8k de contexto, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arcanist-Qwen3-32B-GGUF | 32,7B (denso) | 8k recomendado / 32k nativo | KiCad y EDA | CC-BY-SA-4.0 | GGUF en HF, Ollama |
| Qwen3-32B (base) | 32,7B (denso) | 32k nativo | Generalista | Apache-2.0 (segun el modelo base) | HF, multiples formatos |
| Modelos generalistas de 32B (por ejemplo, familias Qwen/Llama) | ~32B | 32k o mas | Generalista, sin foco EDA | variable | amplia |

La ventaja diferencial de Arcanist frente a su modelo base es la especializacion en KiCad y EDA, a costa de una licencia mas restrictiva (CC-BY-SA-4.0 frente a la del base) y de disponer solo de cuantizacion Q4_K_M. No se dispone de datos comparativos de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias
- El modo thinking de Qwen3 no fue ajustado; usarlo puede degradar la calidad de las respuestas. Se recomienda modo no-thinking.
- El modelo solo fue ajustado en ingles y frances; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en referencias de componentes, encapsulados o sintaxis KiCad; conviene validar las salidas con KiCad y las hojas de datos reales.
- La licencia CC-BY-SA-4.0 impone atribucion y compartir igual (share-alike), lo que puede condicionar el uso comercial y la redistribucion de obras derivadas; revisar antes de integrar en productos propietarios.
- Solo se ofrece Q4_K_M; no hay versiones de mayor precision (Q8, FP16) en este release, lo que limita la evaluacion de calidad maxima.
- El contexto recomendado es de 8.192 tokens; ampliarlo a 32.768 requiere mas memoria y no esta validado por el autor para esta especializacion.
- Es un ajuste de nicho sobre un dataset especifico; su comportamiento fuera del dominio EDA puede ser inferior al del modelo base.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines automatizados sin verificacion previa.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-GGUF
- Adaptador LoRA: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-LoRA
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Ollama: https://ollama.com/andresparraarze/arcanist
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Dataset de entrenamiento: https://huggingface.co/datasets/Ailiance-fr/mascarade-kicad-dataset
