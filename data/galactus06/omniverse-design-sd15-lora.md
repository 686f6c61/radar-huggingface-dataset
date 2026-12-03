# GALACTUS06/omniverse-design-sd15-lora

## Resumen

OMNIVERSE Design Studio es una colección de tres adaptadores LoRA para Stable Diffusion 1.5, entrenados por GALACTUS06 (OMNIVERSE Labs) y publicados en Hugging Face. El modelo resuelve un problema muy concreto: generar imagenes de concepto de arquitectura (fachadas plegadas, pabellones, dibujos arquitectonicos) y de joyeria escultorica (anillos y brazaletes de metal plegado) con un estilo visual coherente, algo que el modelo base SD 1.5 no reproduce de forma fiable sin un adaptador especializado.

Tecnicamente no es un modelo completo sino un conjunto de pesos LoRA de rango 16 que se cargan sobre `stable-diffusion-v1-5/stable-diffusion-v1-5`. Cada adaptador tiene su propia palabra de activacion (`omniarch`, `omniring`, `omnilab`) y esta pensado para generacion texto-a-imagen a 512x512. El repo es de diciembre de 2026, tiene 93 descargas y ningun like, y se distribuye bajo licencia CreativeML Open RAIL-M con una nota explicita del autor de que se trata de una release no comercial orientada a investigacion y docencia.

Su relevancia es acotada: es un ejemplo de ajuste fino estilistico de bajo coste sobre un modelo ya antiguo (SD 1.5), util para quien necesite un estilo de diseno industrial concreto sin entrenar desde cero. No aporta capacidades nuevas de razonamiento ni de lenguaje; es puramente un adaptador de estilo visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base SD 1.5 tiene ~983 M en UNet) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; SD 1.5 usa CLIP con limite de 77 tokens) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; el base admite fp16/fp32) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos; el text encoder CLIP de SD 1.5 esta entrenado principalmente en ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (compatible con Kohya y Diffusers) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 16 entrenado con Diffusers 0.35.2 sobre el checkpoint `stable-diffusion-v1-5/stable-diffusion-v1-5`. Se publican tres ficheros independientes: `omniverse-architecture-sd15.safetensors` (trigger `omniarch`), `omniverse-jewelry-sd15.safetensors` (trigger `omniring`) y `omniverse-shared-style-sd15.safetensors` (trigger `omnilab`, estilo transversal de laboratorio). Los pesos son compatibles con el ecosistema Kohya y Diffusers.

Los datos de entrenamiento provienen de un archivo interno de diseno del laboratorio; las imagenes fuente, los pies de foto y las fotografias originales no se redistribuyen. El autor no publica el numero de imagenes, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un LoRA de difusion, pero tampoco se detalla el pipeline de curacion). La configuracion recomendada es 512x512, 24 pasos, CFG 6.5, sampler DPM++ 2M Karras y fuerza LoRA 0.85, con prompt negativo `text, lettering, watermark, logo, low resolution`.

## Capacidades

- Generacion texto-a-imagen de fachadas, pabellones y dibujos arquitectonicos con el trigger `omniarch`.
- Generacion de joyeria escultorica (anillos y brazaletes de metal plegado) con el trigger `omniring`.
- Estilo visual compartido de laboratorio mediante el trigger `omnilab`.
- Salidas a 512x512 con control de fuerza del adaptador (0 desactiva el LoRA y muestra el modelo base).
- Compatibilidad con el pipeline `StableDiffusionPipeline` de Diffusers y con `load_lora_weights`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de difusion puramente generativo de imagen.
- Capacidades multilingues: no documentadas; los ejemplos y el text encoder sugieren uso predominante en ingles.

## Casos de uso

- Ideacion arquitectonica temprana: generar variaciones de fachadas plegadas y estudios de elevacion con `omniarch` para explorar morfologias antes de modelar en CAD.
- Moodboards de estudio de diseno: producir series coherentes de dibujos a mano alzada sobre papel envejecido con `omnilab` para presentaciones de concepto.
- Diseno de producto de joyeria: generar conceptos de anillos y brazaletes de cinta plegada con `omniring` como punto de partida para modelado 3D o prototipado.
- Docencia y talleres: el propio autor la presenta como release de investigacion y ensenanza; sirve para demostrar ajuste fino LoRA sobre SD 1.5 en un curso practico.
- Ilustracion editorial tecnica: generar dibujos arquitectonicos con grafito y lapices de color para articulos o memorias de proyecto.
- Prototipado rapido en un notebook gratuito: el repo incluye un cuaderno de Colab para T4 con interfaz Gradio, util para validar ideas sin infraestructura propia.
- Exploracion de estilo cruzado: usar `omnilab` para mantener coherencia visual entre las series de arquitectura y joyeria en un mismo catalogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: SD 1.5 en fp16 requiere aproximadamente 4-6 GB de VRAM para 512x512; los LoRA anaden un coste marginal (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); en profesional, A100 o H100 no aportan ventaja significativa a esta resolucion.
- Cabe en GPU consumer: si, incluida una T4 gratuita de Colab segun el propio cuaderno del repo.
- Opciones de despliegue: Diffusers (`StableDiffusionPipeline` + `load_lora_weights`), Automatic1111/Forge, ComfyUI, Kohya para gestion de LoRA; llama.cpp y vLLM no aplican (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; a 24 pasos y 512x512 el coste es el tipico de SD 1.5, del orden de segundos por imagen en GPU consumer.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio SD 1.5 LoRA | LoRA de estilo (3 adaptadores) | SD 1.5 | 512x512 | CreativeML Open RAIL-M | Hugging Face, 93 descargas |
| OMNIVERSE Design Studio SD 2.1 LoRA | LoRA de estilo | SD 2.1 | 512x512 (nativo 768) | no disponible en la informacion | Hugging Face (repo hermano) |
| OMNIVERSE Design Studio SD3 LoRA | LoRA de estilo | SD3 | no disponible | no disponible en la informacion | Hugging Face (repo hermano) |
| SD 1.5 base | Modelo completo texto-a-imagen | - | 512x512 | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de rendimiento cuantitativo para comparar calidad frente a otros LoRA de arquitectura o joyeria; la comparativa se limita a tipo, base y licencia.

## Limitaciones y advertencias

- Licencia CreativeML Open RAIL-M: permite uso comercial con restricciones de uso (Attachment A); el autor ademas la etiqueta como release no comercial de investigacion y docencia, lo que genera ambiguedad sobre el uso comercial real.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar geometrias fisicamente imposibles o detalles incoherentes, especialmente en joyeria con estructuras plegadas.
- Resolucion limitada a 512x512 nativa; por encima puede degradarse sin upscaling posterior.
- El text encoder de SD 1.5 esta orientado al ingles; el rendimiento en castellano no esta documentado.
- Los datos de entrenamiento no son publicos: no se puede auditar la composicion del dataset ni descartar sesgos estilisticos o de representacion.
- No es un modelo de lenguaje: no soporta razonamiento, codigo, tool calling ni agentes; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- El Space de demostracion es estatico y las Spaces de Gradio en CPU gratuita requieren HF PRO segun el autor, lo que limita la prueba sin infraestructura propia.
- Repo con 0 likes y 93 descargas: ecosistema de validacion muy reducido, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Guia para principiantes: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Space de demostracion: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- LoRA para SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- LoRA para SD3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Licencia: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/licenses/Stable-Diffusion-OpenRAIL-M.txt
