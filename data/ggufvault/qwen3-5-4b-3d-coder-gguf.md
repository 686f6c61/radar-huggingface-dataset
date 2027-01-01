# ggufvault/Qwen3.5-4B-3D-Coder-GGUF

## Resumen

Qwen3.5-4B-3D-Coder-GGUF es la version cuantizada en formato GGUF del modelo ccore/Qwen3.5-4B-3D-Coder, un ajuste fino derivado de Qwen/Qwen3.5-4B especializado en generacion de codigo Three.js y escenas 3D a partir de descripciones en lenguaje natural e imagenes de referencia. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, con el objetivo de habilitar la inferencia local en Ollama, llama.cpp, LM Studio y otros runners compatibles con GGUF.

El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text, con soporte de imagenes y video en la plantilla de chat) y esta disenado para tareas de generacion de codigo 3D con vista previa: dado un prompt o una imagen, produce codigo Three.js ejecutable en el navegador. El tamano de pesos completo es de 4.205.751.296 parametros (el autor indica 4,54B en la model card) y el repositorio ocupa 10,1 GB, un perfil muy manejable para hardware de consumo.

Su relevancia actual radica en la combinacion de tres factores: una arquitectura multimodal ligera de la familia Qwen 3.5, un ajuste especifico sobre el dataset ccore/ThreeJS-3D-Scenes, y la disponibilidad de cuantizaciones K-Quant (Q4_K_M, Q5_K_M, Q6_K) que permiten desplegar el modelo en una GPU de consumo o incluso solo con CPU. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (Qwen 3.5 multimodal, vision + texto) |
| Parametros totales | 4,54B (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas, K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repo complementario i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertidos con llama.cpp); plantilla de chat Jinja2 embebida en tokenizer.chat_template |
| Modelo base | ccore/Qwen3.5-4B-3D-Coder (linaje: Qwen/Qwen3.5-4B) |
| Tamano del repositorio | 10,1 GB |
| Pipeline | image-text-to-text |
| Plantilla de chat | ChatML (estilo Qwen, compatible con modo thinking) |
| Stop tokens | `<|im_end|>`, `<|im_start|>` |
| Sampling recomendado | temperature=0.6, top_p=0.95, top_k=20, repetition_penalty=1.0 |
| Corpus de calibracion | bartowski_v6 Hybrid (chat + tool calling + codigo + CoT) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, el modelo multimodal de la familia Qwen 3.5 que combina un backbone de lenguajes con componentes de vision. La plantilla de chat embebida incluye tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que confirma el soporte de entrada de imagenes y video. El modelo admite etiquetas think (modo de razonamiento explicito) dentro de su plantilla ChatML.

El ajuste fino del que deriva este GGUF (ccore/Qwen3.5-4B-3D-Coder) se entreno sobre el dataset ccore/ThreeJS-3D-Scenes para especializarse en codigo Three.js y escenas 3D. La cuantizacion se realizo con conversiones estaticas K-Quant de llama.cpp, calibradas con el corpus bartowski_v6 Hybrid (combinacion de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), un mix estratificado de chat multi-turno, function calling, matematicas con chain-of-thought y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo Three.js y escenas 3D interactivas a partir de prompts textuales.
- Comprension de imagenes (image-text-to-text) con soporte de multiples imagenes por conversacion y de video en la plantilla de chat.
- Capacidad de vista previa integrada del codigo 3D generado (tag `preview` en la model card).
- Tool calling / function calling mediante el formato `<tool_call>` con JSON anidado.
- Conversacion multi-turno con plantilla ChatML.
- Modo de razonamiento thinking (etiquetas think) segun indica la plantilla "Qwen / Thinking-Ready".
- Capacidades generales de codigo (el corpus de calibracion incluye instrucciones de codigo Python) y matematicas basicas (gsm8k en calibracion).
- Multilingue: informacion no disponible.

## Casos de uso

- Generacion de escenas 3D para web: el modelo convierte una descripcion textual en codigo Three.js ejecutable que renderiza en el navegador; su especializacion en el dataset ThreeJS-3D-Scenes lo hace adecuado para prototipado rapido de visualizaciones 3D.
- Reconstruccion de escenas a partir de imagenes: gracias al pipeline image-text-to-text y a los tokens de vision, se puede subir una imagen de referencia y obtener codigo Three.js que reproduzca la composicion.
- Integracion en editores tipo LM Studio u Open WebUI: el GGUF esta listo para consumo como asistente conversacional de codigo 3D dentro de estas interfaces, con cuantizaciones Q4_K_M/Q5_K_M/Q6_K segun el presupuesto de VRAM.
- Pipelines de generacion automatica de demos: combinado con Ollama, puede servir a un backend que reciba peticiones con descripcion de escena y devuelva HTML/JS listo para servir en un iframe de vista previa.
- Asistente de codigo Three.js en IDE o chat tecnico: para resolver dudas sobre APIs de Three.js, shaders y geometria, gracias a su plantilla ChatML con soporte de tool calling.
- Servicio de generacion con function calling: el formato `<tool_call>` permite orquestar herramientas externas (por ejemplo, validar el codigo generado antes de devolverlo al usuario).
- Prototipado de entornos 3D para docentes o creadores de contenido sin conocimientos de programacion, ejecutando el modelo en local con una RTX de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia una grafica en el repositorio del modelo base denominada "The Bookbinding Bench" (imagen `gallery/bookbinding-bench.svg` en ccore/Qwen3.5-4B-3D-Coder), pero no incluye valores concretos comparativos en el texto de la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, ponderando el repo de 10,1 GB total):
  - Q4_K_M: en torno a 3 GB de pesos; con overhead de contexto y vision, ~4-5 GB de VRAM.
  - Q5_K_M: ~3,5 GB de pesos; ~5-6 GB con contexto.
  - Q6_K: ~4 GB de pesos; ~6-7 GB con contexto.
  - El componente de vision (mmproj) anade memoria adicional no cuantificada al nivel del backbone.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 sobradas para Q6_K; A100/H100 no justificadas por tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (Q4_K_M con contexto moderado) y con holgura en 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos citados en la model card); los pesos estan en GGUF estandar con plantilla Jinja2 embebida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder-GGUF (este) | 4,54B | no disponible | Si (imagen, video) | Apache 2.0 | GGUF en Hugging Face (Q4_K_M, Q5_K_M, Q6_K) |
| ccore/Qwen3.5-4B-3D-Coder | no disponible (mismo backbone) | no disponible | Si | Apache 2.0 (heredada) | Pesos originales en Hugging Face |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Si (modelo base multimodal) | Apache 2.0 | Hugging Face |
| ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF | 4,54B | no disponible | Si | Apache 2.0 | Cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

Las alternativas listadas comparten backbone (familia Qwen 3.5-4B) o linaje; no hay en la informacion disponibles modelos de terceros con los que comparar cifras de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; al ser un ajuste especifico sobre escenas Three.js, puede generar codigo de baja calidad fuera del dominio 3D.
- Riesgo de alucinacion: la model card no aporta evaluaciones; en modelos de codigo pequenos es frecuente que APIs inexistentes o propiedades inventadas de Three.js aparezcan en el codigo generado, por lo que se recomienda validacion o ejecucion de los snippets.
- Alucinacion de API y versionado: el codigo generado puede presuponer versiones concretas de Three.js; conviene verificar la compatibilidad antes de integrarlo en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base hereda condiciones de Qwen/Qwen3.5-4B que no se detallan aqui.
- Calidad tras cuantizacion: las cuantizaciones Q4_K_M pueden degradar la exactitud del codigo generado frente a los pesos originales; para tareas exigentes se recomienda Q6_K o los pesos originales del modelo base.
- El repositorio pesa 10,1 GB aunque los pesos mas pequenos sean menores, por lo que el espacio de descarga es considerable.
- No se dispone de datos de latencia, throughput ni de evaluaciones de calidad para las cuantizaciones publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-3D-Coder-GGUF
- Modelo base (ajuste fino 3D): https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Linaje upstream (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio alternativo i1-GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de entrenamiento: ccore/ThreeJS-3D-Scenes (referenciado en la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp
