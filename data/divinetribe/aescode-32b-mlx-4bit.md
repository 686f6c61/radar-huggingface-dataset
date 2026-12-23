# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generación de código HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe y está pensado para ejecutarse en Apple Silicon mediante mlx-vlm, sin inferencia en la nube ni claves de API.

El modelo resuelve un problema concreto: dada una imagen de una interfaz (una diapositiva, un póster, un dashboard o una página de producto), genera el HTML y el CSS que la recrean. La innovación de esta build es que solo el language tower se cuantiza a 4 bits, mientras que los 351 tensores de `vision_tower.*` se mantienen en bfloat16, de modo que la ruta de visión conserva su calidad. El repositorio ocupa 19,6 GB y la build declara unos 18 GB en disco.

Su relevancia actual radica en que permite ejecutar localmente un modelo multimodal de 32B en un Mac con Apple Silicon, con una huella de aproximadamente una cuarta parte del tamaño de la versión bf16, manteniendo intacta la configuración de visión y del procesador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de visión y language tower) |
| Parámetros totales | 32B (según la denominación del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit en el language tower; bf16 en la torre de visión (351 tensores `vision_tower.*`) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un `Qwen3VLForConditionalGeneration`, es decir, un transformer multimodal que combina una torre de visión con un language tower, derivado de Qwen/Qwen3-VL-32B-Instruct y afinado por Microsoft como microsoft/AesCode-32B. La build aquí descrita es una cuantización MLX de 4 bits del language tower, con la torre de visión conservada en bfloat16 junto con `vision_config` y las configuraciones del procesador.

El finetune de AesCode se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que propone recompensas multimodales desacopladas para la generación de código con calidad estética. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen de referencia (capturas de diapositivas, pósters, dashboards y páginas de producto).
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Auditoría de páginas web: el autor documenta que la build supera una prueba de auditoría SEO, marketing y accesibilidad sobre una captura real, además de generar texto alternativo para imágenes.
- Generación de texto conversacional en inglés.
- Capacidad multimodal de visión preservada tras la cuantización, gracias a mantener la torre de visión en bf16.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento en la información disponible.

## Casos de uso

- Recreación de interfaces a partir de capturas: el modelo recibe una imagen de una diapositiva o página y devuelve un único archivo HTML con CSS en línea, útil para prototipado rápido de front-end.
- Auditoría de accesibilidad y SEO sobre capturas de páginas reales: el autor describe el uso del modelo para generar texto alternativo de imágenes y revisar elementos de la página, como se documenta en la prueba de la card.
- Prototipado de dashboards y páginas de producto: a partir de una referencia visual se obtiene el marcado y los estilos, acelerando la iteración de diseño sin salir del Mac.
- Generación de pósters y diapositivas en HTML: el modelo está afinado específicamente en muestras de estilo infográfico, lo que lo hace adecuado para maquetar contenido visual reproducible en navegador.
- Asistencia de código local y privada: al ejecutarse con mlx-vlm en Apple Silicon sin nube ni telemetría, encaja en flujos donde no se pueden enviar capturas a servicios externos.
- Integración en Claude Code Local: la card indica que puede ejecutarse dentro de Claude Code Local en un Mac, de forma gratuita, privada y offline, para tareas de generación de código asistida por imagen.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark de los autores de AesCode sobre 300 muestras de estilo infográfico, puntuadas en corrección de reglas y calidad visual. Son cifras del modelo original, no de esta cuantización de 4 bits.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No hay leaderboard público independiente que liste AesCode. Para evaluaciones de visión general del backbone, la card remite a las evaluaciones oficiales de Qwen3-VL-32B-Instruct.

## Requisitos de hardware

- Inferencia en Apple Silicon con mlx-vlm; la card indica que se ejecuta en un Mac de la serie M.
- Tamaño en disco de aproximadamente 18 GB (repositorio de 19,6 GB), lo que condiciona la memoria unificada disponible.
- No se proporcionan cifras de VRAM ni de memoria unificada mínima recomendada; no disponible.
- No se documentan GPU NVIDIA (A100, H100, RTX 4090) ni otros backends de despliegue como vLLM, llama.cpp, Ollama o TGI; el formato es MLX y la librería declarada es mlx.
- Latencia y throughput estimados: no disponible.
- El autor publica además builds bf16 y 8-bit de la misma familia para máquinas con más memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Overall en el benchmark de AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit (esta build) | 32B | no disponible | 85,89 (cifra del modelo original) | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 32B | no disponible | 85,89 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61,10 (con referencia) | no disponible en la información | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76,78 (sin referencia) | propietaria | API |
| GPT-5.5 | no disponible | no disponible | 76,31 (sin referencia) | propietaria | API |

## Limitaciones y advertencias

- La cuantización a 4 bits intercambia precisión por tamaño; la propia card advierte de que no añade conocimiento ni garantiza que la salida sea correcta.
- El modelo está orientado al inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación en la generación de HTML/CSS y en las auditorías: la card responsabiliza al usuario de lo que construya con el modelo.
- La evaluación disponible es la de los autores del modelo base, no una evaluación independiente de esta cuantización de 4 bits.
- La prueba de visión documentada se limita a una captura concreta de una página de producto; no hay evidencia publicada de robustez en otros dominios visuales.
- Aunque la licencia declarada es apache-2.0, conviene verificar las condiciones de la licencia del modelo base Qwen3-VL-32B-Instruct antes de uso comercial.
- No se documentan sesgos conocidos ni longitud de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Build bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Build 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/huggingface/
