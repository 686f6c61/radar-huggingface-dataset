# me-tantan/petiteGenAI

## Resumen

petiteGenAI es un paquete de generación de imágenes texto-a-imagen para Windows, distribuido por el usuario me-tantan y construido sobre el modelo base Anima de circlestone-labs, cuantizado en formato GGUF. A diferencia de la mayoría de repositorios de Hugging Face, no es únicamente un fichero de pesos, sino una distribución empaquetada que incluye binarios de stable-diffusion.cpp (Vulkan, CUDA y ROCm), modelos, VAE, LoRA de aceleración, upscalers y una interfaz gráfica propia que permite generar imágenes sin instalar Python ni Git.

La propuesta técnica reside en hacer viable Anima base v1.0 en GPUs con tan solo 4 GB de VRAM mediante cuantización GGUF, con el requisito adicional de una GPU compatible con Vulkan y 16 GB de RAM en el sistema. El repositorio tiene 2.091.068.928 parámetros según los metadatos del Hub y un tamaño de 42,0 GB, lo que refleja que el contenido descargable reúne varios modelos y dependencias, no solo un archivo de pesos.

Es relevante ahora por su enfoque de distribución offline y portable (arrancable desde una unidad USB) orientado a equipos de gama media o baja, y por la versión completa que añade traducción multilingüe al inglés mediante el LLM Hy-MT3-1.8B en Q8_0, así como la compatibilidad con modelos Anima, SDXL y MOSS-Image y sus LoRA correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen basado en circlestone-labs/Anima; arquitectura interna del backbone no disponible |
| Parametros totales | 2.091.068.928 (metadatos del Hub, pesos completos) |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | No disponible (pipeline texto-a-imagen) |
| Tipos de cuantizacion | GGUF (tambien admite safetensors fp16, bf16; fp8, mxfp8, int8 e int4 sujetos al soporte de la GPU) |
| Idiomas soportados | Japones (etiqueta del Hub); el prompt de generacion se introduce en ingles. La version full ofrece traduccion a ingles desde multiples idiomas |
| Licencia | MIT |
| Formato de pesos | GGUF y safetensors (el repo aloja la distribucion con GGUF) |

## Arquitectura y entrenamiento

La ficha corresponde a una distribución cuantizada de Anima (circlestone-labs/Anima), un modelo de difusión texto-a-imagen. La inferencia se ejecuta sobre stable-diffusion.cpp, una implementación en C++ con backends Vulkan, CUDA y ROCm. El ecosistema del paquete incorpora el codificador de texto Qwen3-0.6B para Anima, los VAE correspondientes a Anima, SDXL y MOSS-Image, y LoRA de aceleración (turbo) orientados a reducir el número de pasos de muestreo.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o de imágenes, ni sobre procedimientos de ajuste por refuerzo o preferencias. Tampoco se documentan innovaciones arquitectónicas específicas del backbone de Anima. La innovación principal del proyecto es, por tanto, la distribución y cuantización: permite ejecutar el modelo con 4 GB de VRAM en GPUs compatibles con Vulkan, con presets del paquete que reducen steps y resolución en sistemas lentos.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en inglés.
- Traducción automática al inglés y generación de prompts en inglés a partir de otros idiomas, incluido el japonés (solo en la versión full, con Hy-MT3-1.8B-Q8_0).
- Ejecución de modelos de la familia Anima, SDXL y MOSS-Image, con selección del tipo de generación en la interfaz gráfica.
- Aplicación de LoRA por tipo de imagen (Anima, SDXL, MOSS-Image), con hasta cinco ranuras en la interfaz y soporte adicional mediante sintaxis `<lora:nombre:peso>` en el prompt o en prefix tags.
- Upscaling de la salida mediante tres upscalers de la familia ESRGAN y Hires.fix para mejorar la calidad.
- Flujo por lotes: scripts `.bat` para iniciar el servidor de stable-diffusion.cpp y la interfaz web, y para convertir sabiamente safetensors a GGUF mediante arrastrar y soltar.
- Operación completamente offline, sin conexión a red, arrancable desde USB.
- No consta soporte de tool calling, agentes, visión de entrada, audio ni modo de razonamiento; el repositorio es exclusivamente de generación de imágenes.

## Casos de uso

- Generación de ilustraciones en equipos de gama media: con 4 GB de VRAM y una GPU compatible con Vulkan se pueden producir imágenes de Anima cuantizado en GGUF, útil para creadores con hardware modesto que no pueden ejecutar modelos SDXL en fp16.
- Prototipado de prompts en inglés desde textos en japonés u otros idiomas: la versión full traduce y reformula el prompt mediante Hy-MT3-1.8B, por lo que un usuario no anglófono puede escribir su idea en su idioma y obtener un prompt en inglés utilizable.
- Ajuste fino ligero con LoRA: el paquete admite LoRA de Anima, SDXL y MOSS-Image, lo que permite especializar el modelo para estilos o personajes concretos sin reentrenar el backbone.
- Flujos de trabajo sin instalación de dependencias: al incluir binarios, codificador de texto, VAE y GUI, resulta adecuado para talleres, aulas o entornos con políticas que impiden instalar Python o Git.
- Ampliación y mejora de imágenes existentes: Hires.fix y los upscalers ESRGAN permiten pasar de resoluciones bajas a salidas de mayor tamaño, útil en un pipeline de diseño de tarjetas, portadas o material para impresión.
- Automatización local mediante el servidor de stable-diffusion.cpp: el script de inicio del servidor y la interfaz web permiten lanzar generaciones por lotes desde la propia máquina, sin servicios en la nube y con coste nulo de inferencia.
- Distribución en entornos aislados: la posibilidad de ejecutar desde memoria USB convierte el paquete en una opción para demostraciones en entornos sin red o con restricciones de instalación de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima: 4 GB con una GPU compatible con Vulkan, según la documentación del paquete.
- VRAM recomendada: 6 GB o más en NVIDIA GeForce RTX 2000 o superiores, o AMD Radeon RX 7000 o superiores.
- RAM del sistema: 16 GB o más.
- Almacenamiento: 8 GB o más (10 GB o más si se incluye la función de traducción); puede residir en SSD, HDD o USB.
- Sistemas verificados: Ryzen 5 8400F + GeForce RTX 4070; Ryzen 5 5500GT + Radeon RX 9060 XT; Core i5-8400 + Radeon RX 6500 XT (lento); Core i3-12100F + Intel Arc A310 (lento).
- Sistemas con advertencias: Core i7-4770 + GeForce GTX 970 requiere backend Vulkan en lugar de CUDA, VAE tile size de 32x32 o 64x64 y no admite modelos int8 ni int4.
- Sistemas no verificados en la versión más reciente: Ryzen 5 5500GT con Radeon Graphics integrada, Ryzen 5 3400G con Vega 11, Core i5-8400 con UHD Graphics 630 (muy lento).
- Despliegue: stable-diffusion.cpp (Vulkan, CUDA y ROCm), paquete Windows con GUI propia y scripts de servidor web.
- Latencia y throughput: no disponibles de forma numérica; la documentación llama lentos a los equipos sin GPU dedicada y recomienda usar turbo LoRA y reducir tamaño de imagen y steps en esos casos.
- Requisito adicional: Microsoft Visual C++ Redistributable v14 o superior (vc_redist.x64.exe).
- No consta soporte verificado en CPU ARM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| petiteGenAI (Anima GGUF) | 2.091.068.928 (pesos completos, metadatos del Hub) | no disponible | MIT | Hugging Face, paquete Windows | Distribución offline con GUI, backends Vulkan/CUDA/ROCm y soporte de Anima, SDXL y MOSS-Image |
| circlestone-labs/Anima | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face | Modelo base sin cuantizar del que parte petiteGenAI |
| SDXL | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face | Soportado por el paquete como tipo de generacion alternativo; permite safetensors o GGUF |
| MOSS-Image | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face | Soportado por el paquete; requiere el codificador de texto Qwen3.5-9B que no se incluye |

## Limitaciones y advertencias

- Solo se ha documentado oficialmente en Windows 10 y Windows 11; no hay soporte anunciado para macOS ni Linux a nivel de paquete.
- La generación de imágenes está orientada a prompts en inglés; fuera de la versión full con Hy-MT3-1.8B no se ofrece traducción automática.
- El paquete no incluye el codificador de texto Qwen3.5-9B necesario para MOSS-Image, por lo que esa familia requiere una descarga adicional.
- No todos los derivados de Anima, SDXL y MOSS-Image funcionan correctamente según la documentación del autor.
- Los modelos en fp8, mxfp8, int8 e int4 depende de que la GPU los soporte; en equipos antiguos como la GTX 970 no son utilizables.
- Los equipos sin GPU dedicada o con gráficos integrados presentan un rendimiento muy bajo; en esos casos el uso de turbo LoRA, menor resolución y menos steps es una mitigación, no una solución.
- La distribución tiene un tamaño de repositorio de 42 GB, sustancialmente mayor que el de un único fichero de pesos, lo que afecta a descarga y almacenamiento.
- Al ser un modelo de difusión no se dispone de información sobre sesgos, alucinaciones o filtrado de contenido; no se documenta ningún sistema de moderación.
- Licencia MIT, lo que autoriza uso comercial con atribución; la distribución incluye binarios de terceros (stable-diffusion.cpp y dependencias del ecosistema) cuyas licencias pueden tener condiciones propias no detalladas en la ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/me-tantan/petiteGenAI
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Qwen3.5-9B GGUF (codificador de texto para MOSS-Image): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main
- Descarga de Visual C++ Redistributable (japonés): https://learn.microsoft.com/ja-jp/cpp/windows/latest-supported-vc-redist?view=msvc-170#latest-supported-redistributable-version
- Descarga de Visual C++ Redistributable (inglés): https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170#latest-supported-redistributable-version
