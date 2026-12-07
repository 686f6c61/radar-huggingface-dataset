# Lumorux/lumorux-1.0

## Resumen

Lumorux 1.0 es un ajuste fino del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario Lumorux, orientado a generacion de codigo y a tareas creativas de modelado 3D. El modelo parte de una base ya especializada en codigo de 7.600 millones de parametros y se afina con QLoRA para cubrir dominios especificos que la base no trata con la misma profundidad: scripting de Blender mediante su API `bpy`, escenas y shaders de Three.js/WebGL, y desarrollo web y de aplicaciones moderno (React, Next.js, Tailwind, APIs REST/GraphQL).

La propuesta de valor es acotar el comportamiento del modelo hacia un perfil de asistente tecnico para desarrolladores y artistas 3D, manteniendo el tamano compacto de la familia Qwen2.5 de 7B, lo que permite desplegarlo en una unica GPU de consumo. La licencia Apache 2.0 y el formato safetensors en BF16 facilitan su integracion en pipelines existentes de `transformers` y text-generation-inference.

El modelo es muy reciente y con muy poca traccion (55 descargas y 0 likes en el momento de la consulta), no publica resultados de benchmarks y su model card no detalla la composicion exacta del dataset de ajuste. Conviene tratarlo como un experimento de ajuste fino comunitario mas que como un modelo de referencia para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 For Causal LM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento); contexto nativo de la base no confirmado en la informacion disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados); NF4 4-bit usado solo durante el entrenamiento QLoRA; no se listan GGUF ni otras cuantizaciones publicadas |
| Idiomas soportados | en (ingles declarado en la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de ~15,2 GB) |

## Arquitectura y entrenamiento

Lumorux 1.0 es un transformer decoder-only de la familia Qwen2.5, heredado directamente de Qwen2.5-Coder-7B-Instruct. El ajuste se realizo con QLoRA en precision 4-bit NF4, con rango 64, alpha 128 y dropout 0,05, sobre una unica NVIDIA RTX 5090 de 32 GB GDDR7 en Windows 11, usando LLaMA-Factory, PEFT y bitsandbytes. El entrenamiento consistio en una sola epoca con batch efectivo de 16 (batch 4 x acumulacion de gradiente 4) y una longitud de secuencia de 4.096 tokens, con un tiempo total de aproximadamente 6 horas. Los adaptadores LoRA (unos 1,2 B de parametros entrenables) se fusionaron en el modelo base, dando como resultado un checkpoint en BF16 de 7,6 B de parametros.

El dataset de ajuste es multimodominio y curado por el autor: codigo general (Python, JavaScript/TypeScript, C/C++, Rust, Go, SQL), desarrollo web (HTML/CSS, React, Next.js, Tailwind, APIs REST/GraphQL), desarrollo de aplicaciones (React Native, Electron/Tauri, herramientas CLI), scripting de Blender con `bpy` (rigging, modificadores, compositing por nodos, pipelines de exportacion) y Three.js/WebGL (grafos de escena, shaders GLSL, animacion, post-procesado). No se indica el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO adicionales (la base Qwen2.5-Coder-Instruct ya incorpora alineamiento, pero el ajuste fino descrito es exclusivamente supervisado via QLoRA).

## Capacidades

- Generacion, explicacion y depuracion de codigo en multiples lenguajes: Python, JavaScript/TypeScript, C/C++, Rust, Go y SQL.
- Generacion de codigo para desarrollo web: HTML/CSS, componentes React, paginas Next.js, estilos Tailwind y definiciones de APIs REST y GraphQL.
- Scaffolding de aplicaciones: moviles con React Native, de escritorio con Electron/Tauri y herramientas de linea de comandos.
- Scripting de Blender mediante la API `bpy`: modelado procedural, rigging, modificadores, compositing por nodos y pipelines de exportacion por lotes.
- Creacion de escenas Three.js/WebGL, escritura de shaders GLSL, animacion, post-procesado y optimizacion de rendimiento.
- Conversacion multi-turno con plantilla de chat (`apply_chat_template`) y rol de sistema configurable.
- Capacidad de Q&A educativo sobre ingenieria de software y pipelines de graficos 3D.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible (la base Qwen2.5-Coder-Instruct lo soporta, pero el ajuste fino no documenta si se preserva).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo se declara ingles; no se documenta soporte de castellano ni de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Scripting de Blender para artistas 3D: el modelo puede generar scripts `bpy` completos para modelado procedural, aplicacion de modificadores, configuracion de rigs y exportacion por lotes de assets, aprovechando el ajuste especifico sobre la API de Blender.
- Prototipado de escenas Three.js/WebGL: resulta adecuado para generar grafos de escena, escribir shaders GLSL y anadir efectos de post-procesado, un nicho poco cubierto por modelos de codigo generalistas.
- Scaffolding de aplicaciones web full-stack: puede producir la estructura inicial de un proyecto Next.js con componentes React, estilos Tailwind y definiciones de endpoints REST o GraphQL, reduciendo el trabajo de arranque.
- Asistente de codigo en el IDE para lenguajes de sistemas: con 7,6 B de parametros y pesos safetensors en BF16, se puede servir localmente para autocompletado y explicacion de codigo en Python, Rust, Go o C/C++ con latencia baja en una GPU de consumo.
- Generacion de herramientas CLI y apps de escritorio: util para crear esqueletos de aplicaciones Electron/Tauri y utilidades de linea de comandos con argumentos, validacion y empaquetado.
- Formacion tecnica en graficos 3D: puede usarse como tutor para explicar pipelines de render, jerarquias de huesos, materiales y tecnicas de optimizacion en Blender y Three.js, dado su enfoque educativo declarado.
- Desarrollo de shaders y efectos visuales: apropiado para iterar rapidamente sobre shaders GLSL y efectos de post-procesado en proyectos web interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 15-16 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda un minimo de 20-24 GB para contexto completo de 4K tokens.
- VRAM estimada en cuantizacion 8-bit: aproximadamente 8-9 GB de pesos; en 4-bit, en torno a 4-5 GB de pesos (requiere cuantizar el checkpoint, ya que no se publican versiones GGUF ni AWQ/GPTQ).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en BF16; RTX 4090 (24 GB) o RTX 5090 (32 GB) para inferencia local en BF16.
- Cabe en GPU de consumo: si, en RTX 4090/5090 en BF16, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo, tal como documenta la model card), text-generation-inference (etiqueta `text-generation-inference` presente en el repo), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se publican GGUF oficiales).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumorux 1.0 | 7,6 B | 4.096 tokens (entrenamiento) | Codigo + Blender + Three.js | Apache 2.0 | Hugging Face, 55 descargas |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 tokens nativos (ampliable) | Codigo general | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-Coder-V2-Lite-Instruct | 16 B (2,4 B activos, MoE) | 128 K tokens | Codigo general | DeepSeek License | Hugging Face |
| CodeLlama-7B-Instruct | 6,7 B | 16 K tokens | Codigo general | Llama 2 Community License | Hugging Face |

Frente a su modelo base, Lumorux 1.0 gana especializacion en Blender y Three.js pero reduce la longitud de contexto declarada a 4.096 tokens y no publica benchmarks que demuestren mejoras medibles en codigo general. Frente a alternativas como DeepSeek-Coder-V2-Lite o CodeLlama-7B-Instruct, ofrece un nicho mas concreto (3D creativo) pero menor contexto documentado y menor validacion externa.

## Limitaciones y advertencias

- No es un chatbot de proposito general: el autor lo restringe explicitamente a tareas tecnicas y creativas de codigo.
- Riesgo de alucinacion de firmas de API para versiones de librerias posteriores al corte de entrenamiento, especialmente en Blender y Three.js, que cambian con frecuencia.
- Contexto de entrenamiento de solo 4.096 tokens: no es adecuado para comprension de codebases completos ni para tareas que requieran ventanas largas, a pesar de que la base Qwen2.5 soporta contextos mayores.
- Solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al de la base.
- Dataset de ajuste no detallado: se desconoce el numero de tokens, la procedencia de los datos y si se filtraron por calidad o licencia, lo que dificulta evaluar sesgos y riesgo de memorizacion.
- Entrenamiento en una sola GPU y una sola epoca: ajuste ligero, con posible sobreajuste limitado pero tambien con menor profundidad de especializacion de la esperada.
- Sin benchmarks publicados ni evaluaciones de terceros: no hay evidencia cuantitativa de mejora frente al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-7B-Instruct (tambien Apache 2.0) y de los datos de entrenamiento no documentados.
- Traccion minima (55 descargas, 0 likes): no hay comunidad que haya validado el modelo en produccion.
- No se publican versiones cuantizadas GGUF ni AWQ/GPTQ, por lo que el despliegue en GPUs pequenas requiere cuantizar manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lumorux/lumorux-1.0
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Documentacion de Blender Python API: https://docs.blender.org/api/current/
- Documentacion de Three.js: https://threejs.org/docs/
