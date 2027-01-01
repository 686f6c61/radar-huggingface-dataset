# leilei123336/zhida-qwen-image-21-ggml

## Resumen

Zhida Qwen-Image-2.1 GGML es un paquete de despliegue para Android arm64 que empaqueta una versión cuantizada en GGUF (Q4_K) del modelo de generación de imágenes Qwen-Image-2.1-Turbo 7B (arquitectura DiT, Diffusion Transformer) con un LoRA "uncensored/turbo" ya fusionado en los pesos. Lo publica el usuario `leilei123336` en Hugging Face y su objetivo es ejecutar generación texto-a-imagen de 8 pasos directamente en un teléfono Android de gama alta, sin servidor ni GPU dedicada, mediante el motor `sd.cpp` (fork de stable-diffusion.cpp) compilado para arm64.

El repo incluye todo lo necesario para un pipeline completo: el DiT cuantizado (3,8 GB), el codificador de texto Qwen3-VL-8B-Instruct en Q4_K_M (4,7 GB), el VAE en bf16 (645 MB), el tokenizador, binarios `sd-cli` y `sd-server` para arm64 y un APK autónomo de 19,6 MB con el motor incluido. El conjunto de metadatos del Hub declara 8.190.735.360 parámetros totales entre los componentes publicados.

Es relevante ahora porque demuestra un caso práctico de inferencia de difusión en dispositivo (on-device) con cuantización de 4 bits y un número muy reducido de pasos (8, con cfg-scale 1), lo que reduce drásticamente el coste computacional frente a los 20-50 pasos habituales. El autor reporta una verificación en sandbox x86 CPU de 512×512 en 8 pasos con un tiempo de unos 100 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 7B, derivada de Qwen-Image-2.1-Turbo, con codificador de texto Qwen3-VL-8B-Instruct y VAE bf16 |
| Parametros totales | 8.190.735.360 (metadatos del Hub, suma de componentes publicados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica longitud de prompt en tokens) |
| Tipos de cuantizacion | Q4_K (DiT) y Q4_K_M (codificador de texto); VAE en bf16 |
| Idiomas soportados | no disponible (codificador Qwen3-VL multiidioma, sin lista explicita) |
| Licencia | qwen-research-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (DiT y codificador de texto), safetensors (VAE), JSON (tokenizador) |

## Arquitectura y entrenamiento

El componente principal es un Diffusion Transformer (DiT) de aproximadamente 7B parámetros basado en Qwen-Image-2.1-Turbo. Sobre el modelo base se ha fusionado un LoRA combinado "uncensored/turbo" que, según la model card, aplica 224 grupos de incremento con la convención `gate_up = [gate_layer; proj]`. El resultado se cuantiza a Q4_K en GGUF.

El condicionamiento textual no lo hace un encoder CLIP/T5 clásico, sino Qwen3-VL-8B-Instruct cuantizado a Q4_K_M, que actúa como codificador de prompts. El decodificador latente es un VAE en bf16. La inferencia está pensada para 8 pasos ("turbo") con cfg-scale 1, lo que implica destilación o entrenamiento específico para pocos pasos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO; en un modelo de difusión esto se traduciría en datos de pares imagen-texto, pero no consta.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones arbitrarias entre 512 y 2048 píxeles (recomendado 1024×1024, dominio de entrenamiento turbo de 1-2 MP).
- Inferencia en 8 pasos con cfg-scale 1 y mmap, orientada a dispositivos con memoria limitada.
- Ejecución en dispositivo Android arm64 (Android 9+, API 28+) con 12 GB o más de RAM.
- Modo servidor mediante `sd-server`, que expone una API local para integrarse desde otras aplicaciones.
- Modo línea de comandos mediante `sd-cli` para scripts y pruebas automatizadas.
- Eliminación de contenido (variante "uncensored" mediante LoRA fusionado): el modelo no aplica las restricciones de seguridad del modelo base, según indica el autor.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de difusión, no un LLM conversacional, aunque el Hub lo etiquete como "conversational".
- No dispone de capacidades de visión, audio ni generación de vídeo.

## Casos de uso

- Generación de ilustraciones en móvil sin conexión: una app Android integra el APK y los cuatro ficheros de modelo en `/sdcard/Download/`, permitiendo crear imágenes 1024×1024 en local sin enviar prompts a la nube y sin coste por API.
- Prototipado de prompts en movilidad: un diseñador prueba variaciones de prompt y tamaño (512² a 2048²) en el propio dispositivo con feedback rápido de 8 pasos, sin depender de una GPU externa.
- Servidor local de imágenes en red doméstica: usando `sd-server` en un teléfono o placa arm64 dedicada, se expone un endpoint HTTP al que pueden llamar scripts de automatización o una web interna.
- Integración en pipelines de CI para pruebas de regresión visual: `sd-cli` permite generar imágenes con semilla fija en arm64 y comparar resultados entre versiones del modelo o del motor, detectando cambios de calidad.
- Investigación sobre destilación y cuantización de modelos de difusión: el paquete permite medir el impacto de Q4_K frente a bf16 en un DiT de 7B y validar la fusión de LoRA en producción.
- Generación de contenido sin filtros para proyectos creativos o de investigación que requieran prompts que el modelo base rechaza, siempre dentro del marco legal aplicable y de la licencia.
- Demostración educativa de inferencia on-device: útil para explicar en talleres cómo se compone un pipeline de difusión (encoder de texto, DiT, VAE) y cómo se cuantiza a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado por el autor es una verificación en sandbox x86 CPU: 512×512 en 8 pasos, aproximadamente 100 segundos por imagen. No hay cifras de FID, CLIP score, throughput en GPU ni comparativas con el modelo base.

## Requisitos de hardware

- Almacenamiento: aproximadamente 9,2 GB para los cuatro ficheros de modelo, más 19,6 MB del APK y los binarios (unos 51-53 MB cada uno). El repo completo ocupa 9,9 GB.
- RAM: el autor recomienda 12 GB o más en el dispositivo Android, coherente con cargar DiT Q4_K (3,8 GB), encoder Qwen3-VL-8B Q4_K_M (4,7 GB) y VAE bf16 (645 MB) con mmap.
- GPU recomendadas: no aplica en el objetivo principal (arm64 móvil con aceleración GPU/NPU según el backend de `sd.cpp`). En x86 se ha validado únicamente en CPU. Para uso en escritorio con el mismo GGUF se podría emplear cualquier GPU compatible con llama.cpp/sd.cpp, pero no hay datos publicados.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas con RTX 4090, 3090 u similares para este paquete concreto. En teoría, un DiT de 7B en Q4_K (3,8 GB) más el encoder (4,7 GB) cabría en una GPU de 12-16 GB de VRAM, pero no está verificado en la información disponible.
- Opciones de despliegue: APK Android arm64 con motor embebido, `sd-cli` y `sd-server` para arm64 Android, y en teoría el GGUF es compatible con herramientas basadas en ggml/stable-diffusion.cpp. No consta soporte verificado de vLLM, Ollama ni TGI (no son adecuados para un modelo de difusión).
- Latencia y throughput: ~100 segundos por imagen 512×512 en x86 CPU, 8 pasos. Sin datos para arm64 GPU ni para 1024×1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zhida Qwen-Image-2.1 GGML (este) | ~8,19B totales (DiT ~7B + encoder 8B Q4_K_M + VAE) | 512-2048², 8 pasos turbo | qwen-research-license | Android arm64 (APK, CLI, server), GGUF |
| Qwen-Image-2.1-Turbo (base) | ~7B DiT | no disponible | qwen-research-license | Hugging Face, pesos en bf16 |
| Modelos SDXL cuantizados GGUF | ~2,6B UNet + encoders | 512-1024² | CreativeML / otras | GGUF, ampliamente soportados por sd.cpp |
| FLUX.1-schnell GGUF | ~12B DiT | 512-2048² | Apache 2.0 (no comercial en algunas variantes) | GGUF, soportado por sd.cpp, llama.cpp periférico |

La comparativa detallada de rendimiento no está disponible: no hay benchmarks ni FID publicados para ninguno de estos modelos en la información proporcionada. La diferencia principal de este paquete es el foco exclusivo en Android arm64 con APK y binarios precompilados, algo que los GGUF de SDXL o FLUX no suelen incluir.

## Limitaciones y advertencias

- Licencia `qwen-research-license`: es una licencia de investigación, no una licencia permisiva; el uso comercial puede estar restringido o requerir condiciones adicionales. Hay que revisar el enlace de licencia incluido en el repo antes de desplegar en producción.
- Variante "uncensored": el LoRA fusionado elimina los filtros de seguridad del modelo base, por lo que puede generar contenido inapropiado, sensible o ilegal según el prompt. La responsabilidad de uso recae en quien despliega.
- Calidad esperada inferior al modelo base: la cuantización Q4_K y el destilado a 8 pasos introducen pérdida frente a bf16 con 20-50 pasos; no hay métricas publicadas que cuantifiquen la degradación.
- Sin benchmarks ni evaluación de sesgos: no hay datos de FID, CLIP, alucinación o sesgos demográficos en la información disponible.
- El Hub etiqueta el modelo como "conversational" y con pipeline no disponible, lo que puede inducir a error: es un modelo de difusión, no de lenguaje.
- Idioma de prompts: aunque el encoder Qwen3-VL es multiidioma, no se documenta el soporte real por idioma ni la calidad con prompts en castellano.
- Rendimiento en 1024×1024 y 2048² en móvil: solo se ha verificado 512×512 en x86 CPU; la cifra de 100 s puede no extrapolarse a resoluciones mayores en arm64.
- Proyecto de autor único con 0 descargas y 0 likes en el momento de la ficha: sin mantenimiento garantizado ni historial de actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leilei123336/zhida-qwen-image-21-ggml
- Licencia (Qwen-Image-2.1): https://huggingface.co/Qwen/Qwen-Image-2.1/raw/main/LICENSE
- APK Android arm64: https://huggingface.co/leilei123336/zhida-qwen-image-21-ggml/resolve/main/zhida-qwen21-ggml.apk
- DiT principal (Q4_K, LoRA fusionado): https://huggingface.co/leilei123336/zhida-qwen-image-21-ggml/resolve/main/models/zhida-uncensored-21t-q4_K.gguf
- Codificador Qwen3-VL-8B-Instruct (Q4_K_M): https://huggingface.co/leilei123336/zhida-qwen-image-21-ggml/resolve/main/models/Qwen3VL-8B-Instruct-Q4_K_M.gguf
- VAE (bf16): https://huggingface.co/leilei123336/zhida-qwen-image-21-ggml/resolve/main/models/qwen_image_2.1_vae_bf16.safetensors
- Tokenizador: https://huggingface.co/leilei123336/zhida-qwen-image-21-ggml/resolve/main/models/qwen_tokenizer.json
- sd-cli (arm64): https://huggingface.co/leilei123336/zhida-qwen-image-21-ggml/resolve/main/bin/sd-cli
- sd-server (arm64): https://huggingface.co/leilei123336/zhida-qwen-image-21-ggml/resolve/main/bin/sd-server
