# ggufvault/code-any-shape-4b-i1-GGUF

## Resumen

`ggufvault/code-any-shape-4b-i1-GGUF` es una cuantizacion GGUF en formato `IQ4_XS` del modelo `Dyfcalid/code-any-shape-4b`, un modelo de 4.205.751.296 parametros (etiquetado como 4.54B en la model card) orientado a generacion de codigo para modelado procedural y sintesis de formas 3D. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, lo que lo situa en la familia Qwen3.5, con plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamadas a herramientas.

El modelo resuelve un nicho concreto: traducir instrucciones en lenguaje natural a codigo ejecutable que genere geometria, mallas o scripts de modelado procedural (Blender, CAD, geofunciones). Se entreno sobre el dataset `Dyfcalid/CAS-600K` y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Esta ficha cubre la variante cuantizada de ggufvault, pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La cuantizacion emplea calibracion iMatrix sobre un corpus hibrido de chat, tool calling, codigo y chain-of-thought, con proteccion de tensores de salida y embeddings en `Q8_0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, vision-language) |
| Parametros totales | 4.205.751.296 (4,54B segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` (variante i1-GGUF con iMatrix); variantes K-quant estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) en repositorio separado |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos completos en 4.205.751.296 parametros, repo de 2,7 GB |

## Arquitectura y entrenamiento

El modelo base `Dyfcalid/code-any-shape-4b` deriva de `Qwen/Qwen3.5-4B` y emplea la clase `Qwen3_5ForConditionalGeneration`, una arquitectura de transformer condicional que acepta entradas de texto e imagen (el template Jinja incluye marcadores `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`, ademas de contadores de imagenes y videos). El modelo esta especializado en generacion de codigo para formas 3D, CAD, modelado procedural en Blender y geofunciones.

El entrenamiento se realizo sobre `Dyfcalid/CAS-600K`. No se dispone de informacion sobre el numero de tokens, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1-GGUF de ggufvault se calibro con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con perfil de proteccion de tensores `kaggle_27b_q8`.

## Capacidades

- Generacion de codigo para modelado procedural y sintesis de formas 3D (tags: `image-to-3d`, `3d`, `cad`, `blender`, `procedural-modeling`, `geofunc`).
- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque `<tools>` y respuesta `<tool_call>`.
- Modo de razonamiento (thinking) segun la plantilla ChatML "Thinking-Ready"; las etiquetas think estan soportadas por el template.
- Capacidades vision-language: el template admite contenido de imagen y video en los mensajes.
- Capacidades multilingues limitadas al ingles (`language: en`).
- Compatibilidad con endpoints y despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Generacion de scripts de Blender a partir de descripciones en lenguaje natural: el modelo traduce instrucciones como "crea una silla con respaldo curvado" a codigo Python ejecutable en Blender, aprovechando su entrenamiento en modelado procedural.
- Sintesis de geometria CAD en pipelines de diseno asistido: dado un prompt tecnico, el modelo produce codigo que genera la pieza o el perfil 2D/3D correspondiente, integrable en flujos de fabricacion.
- Asistente de codigo para programacion de formas 3D en entornos de desarrollo: el modelo completa y corrige funciones de generacion geometrica gracias a su especializacion en `program-synthesis`.
- Generacion de geofunciones para motores de render o simulacion: el modelo escribe funciones matematicas que describen superficies y volumenes, utiles en pipelines de visualizacion cientifica.
- Integracion en agentes con tool calling: la plantilla ChatML con `<tools>` y `<tool_call>` permite que el modelo invoque funciones externas (por ejemplo, un renderizador o un validador de mallas) dentro de un bucle de razonamiento multi-paso.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantizacion `IQ4_XS` reduce el peso a unos pocos GB, permitiendo inferencia en Ollama o LM Studio sin infraestructura de servidor.
- Prototipado rapido de escenas 3D en entornos educativos o de investigacion: el modelo genera codigo de escena a partir de descripciones textuales, acelerando la iteracion sobre disenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una figura de benchmarks copiada de `Qwen/Qwen3.5-4B` (pre-cuantizacion), pero no se proporcionan valores numericos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,7 GB, lo que sugiere un peso en disco de ese orden para `IQ4_XS` y un consumo de VRAM similar mas overhead de contexto y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 4,54B en cuantizacion de 4 bits, aunque no se especifica que modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); tambien compatible con `transformers` segun la libreria declarada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la informacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entreno solo en ingles, lo que limita su uso en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos de codigo; el codigo generado debe validarse antes de ejecutarse en produccion.
- Limitaciones de contexto o idioma: el idioma soportado es unicamente ingles; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: la cuantizacion `IQ4_XS` introduce perdida de precision respecto al modelo base; para tareas criticas conviene evaluar las variantes K-quant superiores (`Q5_K_M`, `Q6_K`, `Q8_0`) disponibles en el repositorio `ggufvault/code-any-shape-4b-GGUF`. La model card no documenta el contexto maximo ni el rendimiento tras cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Variantes K-quant: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de ggufvault: https://huggingface.co/ggufvault
