# andresparraarze/Arcanist-Qwen3-32B-LoRA

## Resumen

Arcanist es un adaptador LoRA sobre Qwen3-32B especializado en ingeniería de hardware, concretamente en el flujo de trabajo de KiCad y EDA: captura de esquemáticos, diseno de PCB, huellas y simbolos, verificaciones ERC/DRC, listas de materiales (BOM), scripting Python de KiCad y salidas de fabricacion (Gerber, taladro, pick-and-place). Lo desarrolla Andres Parra Arze y es el modelo que hay detras de la herramienta "Vibe Engineer". Se publica como adaptador PEFT de rango 64 sobre todas las proyecciones de atencion y MLP, entrenado con QLoRA sobre la version bnb-4bit de Qwen3-32B.

El modelo base, Qwen3-32B, es un transformer decoder-only de 32.800 millones de parametros con soporte nativo de 32.768 tokens de contexto y modo de razonamiento explicito (etiquetas think). El adaptador se entreno sobre secuencias de 4.096 tokens con el dataset bilingue FR/EN Ailiance-fr/mascarade-kicad-dataset.

Su relevancia radica en la especializacion vertical: en lugar de competir en capacidades generales, ofrece conocimiento de dominio en un area (diseno electronico asistido) donde los LLM generalistas suelen producir salidas sintacticamente invalidas en formato S-expression de KiCad. Se distribuye en tres formatos (LoRA bf16, GGUF Q4_K_M y paquete Ollama) para facilitar tanto el despliegue local como el ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen3-32B) con adaptador LoRA |
| Parametros totales | 32.800 millones (base) + LoRA rango 64 en proyecciones de atencion y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrenamiento; 32.768 nativos del modelo base |
| Tipos de cuantizacion | bnb-4bit (base de entrenamiento), GGUF Q4_K_M (distribucion), bf16 (adaptador) |
| Idiomas soportados | Ingles y frances (dataset de entrenamiento bilingue FR/EN) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (PEFT LoRA), GGUF Q4_K_M |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-32B, un transformer decoder-only causal con atencion completa y modo de razonamiento opcional. El ajuste es un QLoRA: la base se carga cuantizada a 4 bits (unsloth/Qwen3-32B-bnb-4bit) y se entrenan adaptadores LoRA de rango 64 sobre todas las proyecciones de atencion y MLP. El entrenamiento uso secuencias de 4.096 tokens, por debajo de la ventana nativa de 32.768 del base, lo que implica que el adaptador no fue expuesto a contextos largos durante el ajuste.

El dataset de entrenamiento es Ailiance-fr/mascarade-kicad-dataset, bilingue frances/ingles, orientado a conversaciones sobre KiCad y flujo EDA. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona que el modelo genera archivos KiCad en formato S-expression valido, lo que sugiere un componente de datos orientado a la generacion estructurada.

## Capacidades

- Generacion de texto conversacional especializada en ingenieria de hardware y flujo EDA.
- Captura de esquematicos, diseno de PCB, definicion de huellas (footprints) y simbolos de componentes.
- Explicacion y aplicacion de verificaciones ERC (Electrical Rules Check) y DRC (Design Rules Check).
- Generacion de archivos KiCad en formato S-expression valido.
- Scripting Python para la API de KiCad.
- Generacion y gestion de BOM (listas de materiales).
- Produccion de salidas de fabricacion: Gerber, archivos de taladro y pick-and-place.
- Seleccion de componentes y cumplimiento de estandares IPC.
- Soporte de modo de razonamiento del modelo base (etiquetas think), desactivable en la plantilla de chat mediante `enable_thinking=False`.
- Capacidades multilingues limitadas a ingles y frances.
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Asistencia en captura de esquematicos: el modelo puede responder preguntas sobre conexionado, seleccion de pines y convenciones de simbolos, y generar fragmentos S-expression que se importan directamente en KiCad.
- Revision de reglas electricas y de diseno: dado un listado de errores ERC/DRC, el modelo explica la causa probable y propone correcciones concretas sobre el esquematico o el layout.
- Automatizacion de scripting KiCad: generacion de scripts Python que manipulan la API de KiCad para tareas repetitivas como renombrar nets, mover componentes o exportar capas.
- Generacion de BOM y documentacion de fabricacion: a partir de una descripcion del circuito, produce listas de materiales estructuradas y notas para el fabricante.
- Preparacion de salidas de fabricacion: ayuda a configurar y validar la exportacion de Gerber, taladro y pick-and-place, explicando parametros y errores comunes.
- Formacion y soporte a ingenieros noveles: conversaciones multi-turno sobre diferencias entre ERC y DRC, convenciones IPC o flujo de trabajo en KiCad 9, con contexto de 4.096 tokens suficiente para intercambios tecnicos acotados.
- Integracion en herramientas tipo "Vibe Engineer": el modelo sirve como motor conversacional de un asistente de diseno electronico, desplegable via Ollama o vLLM multi-LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento medido que aporta la model card es de throughput en inferencia: aproximadamente 69 tokens/s con GGUF Q4_K_M en una unica RTX 5090 a 8k de contexto.

## Requisitos de hardware

- VRAM con Transformers, base 4-bit + adaptador: aproximadamente 22 GB mas la cache KV (requiere bitsandbytes).
- VRAM con Transformers, base bf16 + adaptador: aproximadamente 66 GB mas cache KV; requiere multiples GPU o una tarjeta de 80 GB.
- GGUF Q4_K_M via llama.cpp u Ollama: aproximadamente 20 GB a 8k de contexto.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M (unos 20 GB), en tarjetas de 24 GB o mas como RTX 4090 o RTX 5090.
- Opciones de despliegue: Transformers + PEFT, Unsloth, vLLM con `--enable-lora` para servicio multi-LoRA, llama.cpp, LM Studio y Ollama (`ollama run andresparraarze/arcanist`).
- Throughput medido: aproximadamente 69 tokens/s en RTX 5090 con Q4_K_M a 8k de contexto.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Distribucion |
|---|---|---|---|---|---|
| Arcanist-Qwen3-32B (este) | 32.8B + LoRA r64 | 4.096 entrenamiento / 32.768 base | KiCad y EDA | CC-BY-SA-4.0 | LoRA, GGUF, Ollama |
| Qwen3-32B (base) | 32.8B | 32.768 nativos | Generalista | Apache-2.0 (segun el modelo base) | safetensors, GGUF |
| Modelos generalistas de ~30B | ~30B | variable | Generalista | variable | variable |

La ventaja del adaptador es la especializacion en un dominio tecnico con formato estructurado; su coste es una licencia mas restrictiva (CC-BY-SA-4.0 frente a la del base) y un contexto de entrenamiento reducido. No se dispone de datos de benchmarks que permitan comparar su rendimiento en tareas EDA frente al modelo base u otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con un dataset bilingue FR/EN, el comportamiento fuera de esos idiomas puede degradarse.
- Riesgo de alucinacion: relevante en un dominio tecnico donde una huella o un net mal generado puede producir un PCB defectuoso; las salidas deben validarse siempre en KiCad antes de fabricar.
- Contexto de entrenamiento limitado a 4.096 tokens, inferior a la ventana nativa del base; los contextos largos no fueron vistos durante el ajuste.
- Idiomas: solo ingles y frances; el castellano no esta cubierto por el entrenamiento.
- Licencia CC-BY-SA-4.0: impone atribucion y compartir igual, lo que puede ser incompatible con uso comercial propietario; revisar los terminos antes de integrar en producto.
- Es un adaptador LoRA, no un modelo completo: requiere cargar Qwen3-32B, con el coste de VRAM asociado.
- No se documenta soporte de tool calling, function calling ni vision; no asumir estas capacidades.
- El modelo se publica como v1 (mayo de 2026) con muy pocas descargas y likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-LoRA
- GGUF: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-GGUF
- Ollama: https://ollama.com/andresparraarze/arcanist
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Base cuantizada de entrenamiento: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
- Dataset: https://huggingface.co/datasets/Ailiance-fr/mascarade-kicad-dataset
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Licencia: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-LoRA/blob/main/LICENSE
