# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de codigo HTML y CSS a partir de capturas de pantalla (slides, posters, dashboards, paginas de producto). Lo publica el usuario divinetribe en Hugging Face y esta empaquetado en formato MLX para ejecutarse de forma nativa en Apple Silicon mediante la libreria mlx-vlm.

El modelo combina una torre de lenguaje cuantizada a 8 bits con una torre de vision mantenida en bfloat16 (351 tensores `vision_tower.*`), de modo que la ruta de imagen conserva su calidad original mientras el peso total se reduce aproximadamente a la mitad (unos 34 GB en disco). La arquitectura subyacente es `Qwen3VLForConditionalGeneration`, un modelo multimodal de tipo transformer para entrada imagen-texto y salida de texto.

Su relevancia radica en que permite ejecutar localmente, sin API ni telemetria, un modelo de generacion de codigo visual de 32B de parametros en un Mac con Apple Silicon, lo que facilita flujos de trabajo privados y offline de reconstruccion de interfaces a partir de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 32B (segun la nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (torre de lenguaje); torre de vision en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct, un modelo multimodal de tipo transformer con torre de vision y torre de lenguaje. AesCode se entrena especificamente para la tarea de generacion de codigo estetico: recibe una imagen de referencia y produce HTML y CSS que la recrean. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el metodo de entrenamiento basado en recompensas multimodales desacopladas.

Esta variante concreta no anade entrenamiento nuevo: es una cuantizacion 8-bit de la torre de lenguaje realizada con MLX, manteniendo intactos los 351 tensores de la torre de vision en bfloat16, asi como los archivos `vision_config` y de procesador. El autor indica que cada tamano de la familia pasa una prueba de vision antes de publicarse (auditoria SEO, marketing y accesibilidad sobre una captura real de una pagina de producto), y que esta build de 8 bits supero dicha prueba.

## Capacidades

- Generacion de codigo HTML y CSS a partir de imagenes (capturas de pantalla de slides, posters, dashboards y paginas de producto).
- Comprension de imagen y texto (pipeline image-text-to-text).
- Auditoria visual: analisis SEO, marketing y accesibilidad de capturas de pagina web.
- Generacion de texto alternativo (alt-text) para imagenes.
- Conversacional (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles (`en`).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: el modelo recibe una screenshot y genera un unico archivo HTML con CSS inline que recrea el diseno, util para prototipado rapido de UI a partir de referencias visuales.
- Generacion de slides y posters: a partir de una imagen de referencia, produce el marcado HTML/CSS equivalente para su reutilizacion en web.
- Auditoria SEO y de accesibilidad de paginas: el modelo analiza una captura de pagina y devuelve observaciones sobre jerarquia de encabezados, llamadas a la accion, badges de confianza y texto alternativo de imagenes.
- Generacion de alt-text para imagenes de producto: describe el contenido visual de una captura para cumplir requisitos de accesibilidad.
- Desarrollo local y privado en Mac: ejecucion offline sin API ni telemetria mediante mlx-vlm, adecuada para equipos que no pueden enviar capturas a servicios en la nube.
- Integracion en Claude Code Local: el autor recomienda ejecutarlo dentro de Claude Code Local para flujos de asistencia de codigo en local sobre Apple Silicon.
- Prototipado de dashboards y paginas de producto: conversion de maquetas visuales en codigo HTML/CSS listo para iterar.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo base microsoft/AesCode-32B, evaluados sobre 300 muestras de estilo infografia con puntuacion de correccion de reglas y calidad visual. No son resultados propios de esta cuantizacion 8-bit.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks independientes para esta build MLX 8-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 34 GB en disco para los pesos en 8 bits; se requiere memoria unificada suficiente para cargar los pesos mas el overhead de inferencia (el autor no especifica una cifra exacta de memoria en ejecucion).
- GPU recomendadas: Apple Silicon (series M). No es compatible con GPUs NVIDIA/AMD en este formato MLX.
- Cabe en consumer GPU: si, en Macs con Apple Silicon y memoria unificada suficiente (el tamano de 34 GB en disco implica configuraciones de 48 GB o superiores para cargar comodamente el modelo).
- Opciones de despliegue: mlx-vlm en Apple Silicon. No aplica vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

Ejemplo de ejecucion indicado por el autor:

```bash
pip install mlx-vlm
python -m mlx_vlm.generate --model divinetribe/AesCode-32B-MLX-8bit \
  --image screenshot.png \
  --prompt "Recreate this screenshot as a single HTML file with inline CSS." \
  --max-tokens 1200
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit (esta build) | 32B (cuantizado 8-bit) | no disponible | no evaluado de forma independiente | apache-2.0 | Hugging Face (MLX) |
| microsoft/AesCode-32B | 32B | no disponible | 85.89 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 (con referencia) | no disponible | Hugging Face |
| AesCode-32B-MLX-bf16 (misma familia) | 32B (bf16) | no disponible | no disponible | apache-2.0 | Hugging Face (MLX) |
| AesCode-32B-MLX-4bit (misma familia) | 32B (4-bit) | no disponible | no disponible | apache-2.0 | Hugging Face (MLX) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el autor advierte explicitamente que la cuantizacion no anade conocimiento ni garantiza que la salida sea correcta; el usuario es responsable de lo que construya con el modelo.
- Limitaciones de contexto o idioma: solo soporta ingles (`en`); la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y cumplimiento de sus terminos.
- Caveats para produccion: la cuantizacion 8-bit introduce una ligera perdida de precision respecto a bf16; el modelo esta empaquetado exclusivamente para MLX, por lo que no se puede desplegar en infraestructura con GPUs NVIDIA sin reconvertir pesos; los benchmarks mostrados corresponden al modelo base y no a esta build cuantizada; el recuento de parametros no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 4bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Web del autor: https://nicedreamzwholesale.com/software/huggingface/
