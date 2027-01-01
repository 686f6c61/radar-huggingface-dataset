# gustine/Pruna-Qwen-Image-2.1-8steps-SDNQ-4bit-dynamic-hadamard256

## Resumen

Pruna-Qwen-Image-2.1-8steps-SDNQ-4bit-dynamic-hadamard256 es una version cuantizada del modelo de generacion de imagenes Qwen-Image-2.1 de Qwen, publicada por el usuario gustine. El modelo combina tres modificaciones sobre el original: la fusion con el LoRA de destilacion de 8 pasos Pruna-Qwen-Image-2.1 de PrunaAI, una cuantizacion UINT4 dinamica con rotacion de Hadamard (tamano de grupo 256) mediante la libreria SDNQ, y la inclusion del VAE texture-fix VAE de Ollin Boer Bohan para evitar artefactos de tablero de ajedrez en las salidas.

El resultado es un checkpoint de difusion para la tarea image-to-image que cabe en un repositorio de 11,5 GB y reduce el coste de inferencia: 8 pasos de denoising en lugar de los 20-50 tipicos de modelos de difusion sin destilar. Es relevante para equipos que quieran desplegar generacion y edicion de imagenes con requisitos de memoria y latencia menores, a costa de una licencia restrictiva (qwen-research) que limita el uso comercial.

El caso practico de referencia es el prompt de retrato de guitarrista incluido en la model card, generado en 8 pasos con semilla 42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion del linaje Qwen-Image-2.1 (pipeline `QwenImage21Pipeline` de diffusers); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (la HF API marca el recuento como sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de generacion de imagen; la especificacion textual de entrada y salida no consta) |
| Tipos de cuantizacion | UINT4 dinamica con rotacion de Hadamard, grupo 256; la etiqueta del repo menciona tambien 8-bit |
| Idiomas soportados | No disponible (entrada basada en texto; idiomas concretos no declarados) |
| Licencia | other / qwen-research (ver enlace a la licencia) |
| Formato de pesos | safetensors, compatible con diffusers |
| Tamano del repo | 11,5 GB |
| Pipeline | image-to-image |
| Pasos de inferencia | 8 (LoRA Pruna v0.1) |
| Modelo base | Qwen/Qwen-Image-2.1 |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion destilado y cuantizado. El punto de partida es Qwen/Qwen-Image-2.1, sobre el que se fusiona el LoRA de 8 pasos PrunaAI/Pruna-Qwen-Image-2.1 v0.1, que destila el proceso de denoising para que la generacion converja en 8 evaluaciones del UNet en lugar de las decenas habituales. No se ha publicado la arquitectura interna completa del backbone de difusion en la informacion disponible.

Sobre ese checkpoint se aplica SDNQ (libreria de cuantizacion compatible con diffusers): cuantizacion dinamica a UINT4 con rotacion de Hadamard y tamano de grupo 256, tecnica disenada para reducir el error de cuantizacion en pesos de difusion. Ademas se sustituye el VAE original por el texture-fix VAE de Ollin Boer Bohan, que corrige artefactos de tablero de ajedrez caracteristicos del VAE de Qwen-Image-2.1. No consta informacion sobre datos de entrenamiento del destilado ni sobre procesos de RLHF/DPO; el original Qwen-Image-2.1 no viene documentado en la informacion proporcionada.

## Capacidades

- Generacion de imagenes a partir de prompts de texto extensos y ricos en detalle (se muestra un retrato de guitarrista en un parque con iluminacion y composicion detalladas).
- Edicion image-to-image (pipeline declarado `image-to-image`), por ejemplo para modificar escenas o estilos a partir de una imagen de partida.
- Generacion en 8 pasos de inferencia, lo que reduce el coste computacional frente a los modelos de difusion sin destilar.
- Integracion con librerias estandar: diffusers (`QwenImage21Pipeline`), SDNQ 0.2.0+ y Triton.
- Control por semilla (la model card muestra semilla 42), lo que permite reproducibilidad de resultados.
- No consta soporte de tool calling, agentes, vision de entrada ni capacidades multilingues declaradas.

## Casos de uso

- Generacion de imagenes para prototipado de producto: con 8 pasos de inferencia y cuantizacion 4-bit, el modelo puede producir variaciones de bocetos y renders en bucles de iteracion rapida donde el coste por imagen importa.
- Edicion image-to-image en pipelines de diseno grafico: retoques controlados sobre imagenes existentes (iluminacion, fondo, estilo) mediante prompts detallados.
- Generacion de ilustraciones para contenidos editoriales o web: el prompt de ejemplo demuestra capacidad para escenas complejas con composicion, luz y encuadre.
- Experimentacion academica de cuantizacion: el checkpoint sirve como caso de estudio reproducible de destilacion (LoRA 8 pasos) combinada con cuantizacion UINT4 dinamica y rotacion de Hadamard.
- Benchmarks de eficiencia en inferencia: permite comparar latencia y calidad frente a Qwen-Image-2.1 en FP16 y frente a variantes cuantizadas de 8-bit en el mismo hardware.
- Prototipos de aplicaciones de imagen en entornos con VRAM limitada: al reducir el peso a 11,5 GB y los pasos a 8, puede ejecutarse en GPUs de consumo de gama alta (por confirmar con pruebas propias, el autor no publica mediciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 11,5 GB, lo que da una cota inferior aproximada de memoria para los pesos en disco, pero la HF API marca el recuento de parametros como sin verificar y el autor no publica mediciones de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dado el peso declarado, se situa en la categoria de GPUs con >=16 GB de VRAM (RTX 4090/5090, A100 40 GB, H100) segun cuantizacion y overhead de activaciones; este dato es una inferencia del tamano del repo y no una medicion del autor.
- ¿Cabe en consumer GPU? No confirmado por el autor; con 11,5 GB de pesos y 8 pasos de inferencia, solo las GPU de consumo con >=16 GB de memoria son candidatas razonables.
- Opciones de despliegue: diffusers con `QwenImage21Pipeline`, SDNQ 0.2.0+ y Triton (requisitos explicitos de la model card). No consta soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son runners de modelos de lenguaje; este es un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Cuantizacion | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gustine/Pruna-Qwen-Image-2.1-8steps-SDNQ-4bit-dynamic-hadamard256 | Qwen/Qwen-Image-2.1 | UINT4 dinamica + Hadamard (grupo 256) | 8 | qwen-research | HF (0 descargas, 0 likes) |
| Qwen/Qwen-Image-2.1 | original | no cuantizado | no disponible | qwen-research | HF |
| PrunaAI/Pruna-Qwen-Image-2.1 | Qwen/Qwen-Image-2.1 | no cuantizado (LoRA de 8 pasos) | 8 | no disponible | HF |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; revisar el texto de la licencia en el enlace antes de cualquier despliegue en produccion.
- Cuantizacion a 4 bits: la perdida de fidelidad numerica que introduce UINT4, aunque mitigada con rotacion de Hadamard, puede degradar detalles finos y texto en la imagen; evaluar calidad frente al modelo base antes de adoptarlo.
- Destilacion a 8 pasos: diversos prompts y estilos pueden sufrir perdida de calidad frente a los modelos de difusion con mas pasos; conviene probar con una bateria de prompts propia.
- Riesgo de alucinacion visual: como modelo de difusion generativa, puede inventar detalles incoherentes o ignorar partes del prompt; no es un modelo de verificacion.
- Sesgos conocidos: no constan en la informacion proporcionada; los modelos de difusion suelen heredar sesgos de los datos de entrenamiento, pero dichos datos no estan documentados.
- Artefactos de tablero de ajedrez: el autor incluye el texture-fix VAE precisamente para mitigarlos; el efecto sin este VAE no esta cuantificado en la model card.
- Repositorio con 0 descargas y 0 likes y creado el 2027-01-01: es un checkpoint reciente sin validacion de la comunidad, por lo que conviene reproducir los resultados de la model card antes de depender de el.
- Dependencias especificas: requiere diffusers desde Git (no una version estable publicada), SDNQ 0.2.0+ y Triton; versiones antiguas de estas librerias pueden no cargar el checkpoint.
- Recuento de parametros sin verificar por la HF API: no se deben asumir tamanos de weights ni requisitos de VRAM a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gustine/Pruna-Qwen-Image-2.1-8steps-SDNQ-4bit-dynamic-hadamard256
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- LoRA Pruna 8 pasos: https://huggingface.co/PrunaAI/Pruna-Qwen-Image-2.1
- SDNQ (libreria de cuantizacion): https://github.com/Disty0/sdnq
- Texture-fix VAE: https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1

Nota: las referencias de busqueda web devueltas para "gustine" corresponden a una artista musical, a una localidad de California y a una página de desambiguacion, sin relacion con este modelo; no se incluyen como enlaces relevantes.
