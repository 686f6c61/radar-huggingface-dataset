# FreeVideoAI/FreeVideo-MAGI-2

## Resumen

FreeVideo-MAGI-2 es un empaquetado no oficial del modelo generativo de vídeo MAGI-2 de Sand.ai, preparado por el usuario FreeVideoAI para ser consumido por el proyecto FreeVideo (FlashML-org/FreeVideo). Reúne en un único repositorio de Hugging Face los pesos de MAGI-2 cuantizados a 2 bits (formato QTIP-2, 137 GB en diez particiones), el codificador de texto Qwen3.5-27B en 4 bits, los decodificadores de vídeo y audio (Wan 2.2, EAR_VAE, lightx2v), un LoRA opcional para reducir pasos de muestreo y el programa de inferencia que orquesta todo el pipeline.

El modelo cubre las tareas de text-to-video, image-to-video y generación de audio asociada al vídeo, con soporte de prompts en inglés y chino. Su relevancia radica en que permite ejecutar un modelo de vídeo de gran escala en entornos con recursos limitados gracias a la cuantización agresiva a 2 bits, algo inusual en modelos de difusión de vídeo de este tamaño.

Hay que subrayar que no es una release oficial de Sand.ai: los pesos derivan del modelo base sand-ai/MAGI-2 y están sujetos a la MAGI Model Community License, que restringe el uso a fines no comerciales y prohíbe entrenar modelos derivados sin licencia escrita de Sand.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo (base MAGI-2), no disponible en detalle |
| Parametros totales | No disponible (pesos cuantizados a 2 bits: 137 270 249 776 bytes) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QTIP-2 (2 bits) para los pesos de MAGI-2; 4 bits para el codificador de texto Qwen3.5-27B |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MAGI Model Community License (pesos MAGI-2 derivados); Apache 2.0 para codificador de texto y decodificadores |
| Formato de pesos | Safetensors (particionado en diez ficheros `.safetensors.part-*`) |

## Arquitectura y entrenamiento

La informacion disponible indica que el repo empaqueta los pesos del modelo MAGI-2 de Sand.ai en su variante comprimida por Alissonerdx (MAGI-2-ComfyUI), sin detallar la arquitectura interna de la red. Se trata de un modelo de difusion para generacion de video que opera junto a un codificador de texto basado en Qwen3.5-27B cuantizado a 4 bits para interpretar el prompt, y a una bateria de decodificadores (Wan 2.2 para video, EAR_VAE para audio, lightx2v para previsualizaciones) que reconstruyen las salidas finales.

El bloque principal de pesos ocupa 137 GB en cuantizacion QTIP-2 (2 bits) dividido en diez partes que deben concatenarse en orden para uso fuera del proyecto FreeVideo. El repositorio incluye un LoRA opcional, descrito como version inacabada, orientado a reducir el numero de pasos de muestreo. No se han proporcionado datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas de la arquitectura MAGI-2 en la informacion suministrada.

## Capacidades

- Generacion de video a partir de texto (text-to-video), con prompts en ingles y chino.
- Generacion de video a partir de imagen (image-to-video), segun los tags del repositorio.
- Generacion de audio asociada al video mediante el decodificador EAR_VAE incluido.
- Interpretacion de prompts complejos mediante el codificador de texto Qwen3.5-27B (4 bits).
- Reduccion de pasos de inferencia mediante un LoRA opcional incluido en el repo.
- Previsualizacion rapida mediante el decodificador ligero lightx2v.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte de agentes ni capacidades de audio entrante (solo generacion).

## Casos de uso

- Generacion de clips de video para prototipado creativo: el modelo permite generar videos a partir de prompts de texto en ingles o chino, utilizando el codificador Qwen3.5-27B para prompts complejos y el LoRA opcional para reducir tiempos de muestreo.
- Creacion de videos a partir de imagenes de producto: el modo image-to-video sirve para animar fotografias estaticas en flujos de marketing o demostraciones, siempre en contexto no comercial por la licencia.
- Generacion de audio sincronizado con video: los decodificadores de audio (EAR_VAE) permiten obtener pistas sonoras junto al video en escenarios de produccion audiovisual experimental.
- Investigacion en modelos generativos de video en regimen de bajos recursos: la cuantizacion a 2 bits de 137 GB permite experimentar con modelos de gran escala en estaciones con VRAM limitada, algo inviable con pesos en precision completa.
- Flujos de trabajo dentro de ComfyUI: el empaquetado parte de la version ComfyUI de Alissonerdx, de modo que los pesos y el LoRA pueden integrarse como nodos de un pipeline grafico de generacion de video.
- Evaluacion academica de cuantizacion extrema: para investigar el impacto de QTIP-2 (2 bits) frente a precisiones mayores en modelos de difusion de video, comparando calidad percibida versus ahorro de memoria.
- Desarrollo del proyecto FreeVideo: el repositorio esta disenado para alimentar la aplicacion FreeVideo (FlashML-org), que orquesta los pesos en su carpeta `program/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de MAGI-2 en QTIP-2 suman 137 GB en disco; el pico de memoria depende de los decodificadores y del codificador de texto (Qwen3.5-27B en 4 bits). No se han publicado cifras exactas de VRAM en la informacion disponible, pero el empaquetado a 2 bits sugiere que la carga completa no cabe en GPUs consumer de una sola pieza.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, el despliegue completo apunta a plataformas de servidor con >100 GB de memoria agregada; no se detallan modelos concretos como A100, H100 o RTX 4090.
- ¿Cabe en GPU consumer?: probablemente no en configuracion completa; el decodificador de previsualizacion (lightx2v) y el LoRA de reduccion de pasos pueden aliviar la carga, pero no hay datos verificados.
- Opciones de despliegue: el repo incluye la carpeta `program/` con el programa de inferencia propio de FreeVideo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de este tipo).
- Latencia y throughput: no disponibles.
- Espacio en disco: se requieren 137 GB adicionales para concatenar las particiones de los pesos si se desea usar el fichero unificado en `qtip-2/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva de | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeVideo-MAGI-2 | No disponible (pesos 2 bits: 137 GB) | No disponible | sand-ai/MAGI-2 | MAGI Model Community License (no comercial) | Hugging Face, 0 descargas, no oficial |
| sand-ai/MAGI-2 | No disponible | No disponible | Modelo base original | MAGI Model Community License | Hugging Face, oficial de Sand.ai |
| Alissonerdx/MAGI-2-ComfyUI | No disponible | No disponible | sand-ai/MAGI-2 | No detallada en la informacion | Hugging Face, empaquetado para ComfyUI |

No se dispone de datos de benchmarks ni de parametros totales que permitan comparar rendimiento con modelos como Wan 2.2 o similares; los decodificadores de Wan 2.2 se usan como componentes internos del pipeline, no como alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos MAGI-2 y derivados se rigen por la MAGI Model Community License, con uso educativo y no comercial unicamente; el uso comercial exige licencia escrita de Sand.ai.
- Prohibicion de aprender: los archivos no pueden usarse para entrenar o mejorar otros modelos de IA, ni las salidas generadas.
- Restriccion heredada: las condiciones aplican tanto al usuario como a terceros a quienes se transfieran los archivos.
- No es una release oficial de Sand.ai; el soporte y la garantia de estabilidad no estan respaldados por el autor original.
- El LoRA incluido para reducir pasos de muestreo esta marcado como version inacabada.
- La licencia no aclara explicitamente si las salidas generadas pueden usarse en produccion no comercial a gran escala sin revision; conviene consultar el texto completo del LICENSE.
- Riesgo de alucinacion visual: no se han publicado evaluaciones de calidad o fidelidad al prompt; como modelo de difusion, puede generar artefactos o interpretaciones impredecibles.
- Idiomas limitados: los prompts solo estan soportados en ingles y chino; otros idiomas no estan garantizados.
- Requiere manipulacion manual de particiones (cat secuencial) y dispone de 137 GB adicionales de disco, lo que complica el despliegue.
- Cero descargas y cero likes en el momento de la ficha: no hay comunidad que haya validado el empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/FreeVideoAI/FreeVideo-MAGI-2
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Compresion de referencia: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- Proyecto FreeVideo: https://github.com/FlashML-org/FreeVideo
- Codificador de texto base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia y modificaciones: ficheros `LICENSE`, `NOTICE`, `MODIFICATIONS.md` y `MODELS.json` dentro del repositorio.
