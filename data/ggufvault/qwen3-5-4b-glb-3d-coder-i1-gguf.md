# ggufvault/Qwen3.5-4B-GLB-3D-Coder-i1-GGUF

## Resumen

Qwen3.5-4B-GLB-3D-Coder-i1-GGUF es una version cuantizada en formato GGUF del modelo ccore/Qwen3.5-4B-GLB-3D-Coder, un fine-tune especializado en generacion de codigo y activos 3D (Three.js, GLB, Godot) construido sobre la familia Qwen3.5-4B. La cuantizacion la publica el usuario ggufvault, que genera una edicion i1-GGUF con cuantizacion no lineal compacta IQ4_XS calibrada con un corpus hibrido de chat, tool calling, codigo y chain-of-thought.

El modelo cuenta con 4.54 mil millones de parametros (4.205.751.296 en los metadatos del Hub) y una arquitectura identificada como Qwen3_5ForConditionalGeneration. Su interes practico es que permite ejecutar localmente en hardware modesto (incluidas GPU de consumo) un asistente de codigo y 3D, con soporte de plantilla ChatML y de tool calling, mediante llama.cpp, Ollama, LM Studio u Open WebUI.

Se trata de una publicacion muy reciente (creada el 28 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta, orientada a un nicho muy concreto: desarrolladores que trabajan con Three.js, activos GLB y Godot. La licencia Apache 2.0 de los modelos Qwen3.5 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer de la familia Qwen3.5) |
| Parametros totales | 4,54 mil millones (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF con cuantizacion no lineal compacta y proteccion Q8_0 en tensores de salida y embeddings; corpus de calibracion bartowski_v6) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en version original en transformers/safetensors en el modelo base ccore/Qwen3.5-4B-GLB-3D-Coder) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia Qwen3.5 (clase Qwen3_5ForConditionalGeneration), heredada de Qwen/Qwen3.5-4B y fine-tuneada por ccore para la tarea de generacion de codigo y activos 3D. Los parametros totales son 4.54B, un tamano que encaja en GPU de consumo en cuantizacion IQ4_XS. La plantilla de chat es ChatML de Qwen, "Thinking-Ready", con 7.756 caracteres y compatible con `--jinja` en llama.cpp; los stop tokens son `<|im_start|>` y `<|im_end|>`. La plantilla incluye bloques para vision (imagen y video) por herencia del template base, aunque no hay evidencia de que el fine-tune coder conserve capacidades de vision.

El proceso de cuantizacion lo realiza ggufvault con llama.cpp mediante imatrix (calibracion estratificada). El corpus de calibracion bartowski_v6 es un hibrido que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, mezcla multi-turno de chat, tool calling, razonamiento matematico con chain-of-thought y fragmentos de codigo. El dataset de entrenamiento del fine-tune base es `ccore/ThreeJS-3D-GLB-Assets`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla ChatML.
- Generacion de codigo especializado en Three.js, activos 3D GLB y Godot.
- Soporte de tool calling y function calling con el formato `<tool_call>` de ChatML.
- Compatible con "thinking mode" (etiquetas think) por herencia de Qwen3.5, aunque no se detalla si el fine-tune lo conserva plenamente.
- Razonamiento matemático basado en chain-of-thought (el corpus de calibracion incluye gsm8k).
- Capacidade multilingue limitada: el unico idioma declarado es ingles.
- Capacidades de vision en la plantilla, no confirmadas en el fine-tune.
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Generacion de escenarios 3D en Three.js: el modelo puede producir codigo de escena, iluminacion y animacion para aplicaciones web 3D, refinado con su entrenamiento sobre el dataset ThreeJS-3D-GLB-Assets.
- Integracion de activos GLB en pipelines de aplicaciones web: generacion de codigo de carga, gestion de materiales y control de animaciones en un visor Three.js.
- Scripting para Godot: generacion de scripts GDScript para importar y manipular activos 3D, aprovechando el etiquetado Godot del modelo.
- Asistente de codigo local para desarrolladores: al estar en GGUF IQ4_XS, se puede ejecutar offline en una workstation con GPU de consumo via Ollama o LM Studio, sin enviar codigo a la nube.
- Agente de automatizacion con tool calling: el soporte de `<tool_call>` permite construir agentes que invocan funciones externas (por ejemplo, generadores de mallas, validadores de glTF) en cadenas multi-paso.
- Prototipado rapido de demos 3D: generacion de archivos HTML+JS completos con Three.js para validar una idea en minutos, ejecutables en el navegador.
- Ensenanza de desarrollo 3D: explicaciones y ejemplos de codigo de Three.js y GLB para estudiantes, con ejecucion local sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion referencia las cifras del modelo base Qwen/Qwen3.5-4B mediante una imagen externa, pero no se proporcionan numeros tabulados en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3 GB en IQ4_XS, dado el tamano del repo de 2,7 GB y 4,54B de parametros.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (por ejemplo, RTX 3050/4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en GPU con 4 GB o mas; en tarjetas de 8 GB o mas se puede ampliar el contexto con facilidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos citados por el autor de la cuantizacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-GLB-3D-Coder-i1-GGUF | 4,54B | no disponible | Apache 2.0 | GGUF IQ4_XS | Cuantizacion iMatrix del fine-tune 3D de ccore |
| ccore/Qwen3.5-4B-GLB-3D-Coder | no disponible | no disponible | Apache 2.0 | safetensors/transformers | Modelo base del fine-tune |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Apache 2.0 | safetensors/transformers | Modelo general de la familia Qwen3.5, sin especializacion 3D |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su uso en castellano no esta validado.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que dificulta dimensionar tareas de codigo con ficheros grandes.
- La cuantizacion IQ4_XS introduce perdida de precision frente al modelo base, especialmente relevante en tareas de generacion de codigo y tool calling.
- La generacion de codigo 3D y activos GLB puede requerir validacion humana, ya que los formatos glTF/GLB tienen reglas estrictas y el modelo puede alucinar propiedades o anidamientos incorrectos.
- Aunque la plantilla incluye bloques de vision, el fine-tune esta orientado a texto y codigo; no hay confirmacion de capacidades multimodales.
- Licencia Apache 2.0: permite uso comercial con atribucion; no obstante, conviene revisar los terminos del modelo base Qwen/Qwen3.5-4B si se pretende redistribuir.
- El repositorio tiene 0 descargas y 0 likes: no hay validacion comunitaria ni evidencia empirica de calidad en el momento de la consulta.
- La model card menciona una nota de advertencia que el autor recomienda leer y que no se ha incluido en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ggufvault/Qwen3.5-4B-GLB-3D-Coder-i1-GGUF
- Modelo base fine-tuneado: https://huggingface.co/ccore/Qwen3.5-4B-GLB-3D-Coder
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/Qwen3.5-4B-GLB-3D-Coder-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
