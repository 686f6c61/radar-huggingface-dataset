# kascade/z-image-base-gguf

## Resumen

Z-Image Base GGUF es una conversión no oficial al formato GGUF del modelo de generación de imágenes Z-Image Base, desarrollado por Tongyi-MAI (laboratorio Tongyi de Alibaba). El modelo original es un DiT (Diffusion Transformer) de flujo único con 6.154.908.736 parámetros en su versión completa, y esta conversión lo adapta para su uso en motores basados en ggml como stable-diffusion.cpp.

La relevancia de esta ficha reside en que permite ejecutar un modelo de difusión de 6,15 B de parámetros en hardware de consumo, incluidas GPU integradas Intel Arc o CPU, mediante cuantización Q8_0 y Q4_K. El modelo es la variante no destilada (Base) del Z-Image, lo que implica que soporta CFG y prompts negativos, a diferencia de las variantes destiladas que sacrifican estos controles por velocidad.

La conversión no entrena parámetros nuevos: solo transforma pesos y aplica cuantización. La licencia Apache-2.0 del modelo original se mantiene, pero el autor advierte de que se trata de un trabajo comunitario sin respaldo oficial y que podría retirarse a petición de Tongyi-MAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de flujo único, no destilado |
| Parametros totales | 6.154.908.736 (diffusion transformer) + text encoder Qwen3-4B + VAE |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K (diffusion y text encoder por separado) |
| Idiomas soportados | No disponible (prompts en inglés en ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (diffusion y text encoder) + safetensors (VAE, `ae.safetensors`) |

Tamaños de archivo por componente:

| Archivo | Componente | Cuantizacion | Tamano |
|---|---|---|---|
| `z-image-base-Q8_0.gguf` | Diffusion transformer | Q8_0 | 6,54 GB |
| `z-image-base-Q4_K.gguf` | Diffusion transformer | Q4_K | 3,47 GB |
| `z-image-base-text-encoder-Q8_0.gguf` | Text encoder (Qwen3-4B) | Q8_0 | 4,27 GB |
| `z-image-base-text-encoder-Q4_K.gguf` | Text encoder (Qwen3-4B) | Q4_K | 2,26 GB |
| `ae.safetensors` | VAE (FLUX VAE) | safetensors | 0,34 GB |

## Arquitectura y entrenamiento

El modelo base es un DiT de flujo único con 6,15 B de parámetros, en su variante no destilada, lo que exige entre 28 y 50 pasos de muestreo con CFG en torno a 4,0. El pipeline incluye un text encoder Qwen3-4B y un VAE FLUX (`ae.safetensors`) que se mantiene en safetensors porque no se cuantiza. La conversión a GGUF se realizó con la herramienta `sd-cli -M convert` de stable-diffusion.cpp (release master-1352, commit `400a530`), a partir de los pesos `z_image_bf16.safetensors` de Comfy-Org y del text encoder oficial de `Tongyi-MAI/Z-Image`.

No se ha entrenado ni ajustado el modelo en esta conversión: únicamente se ha aplicado cuantización, lo que introduce una cierta pérdida de precisión. La model card detalla el procedimiento de reproducción completo, incluyendo la conversión separada de diffusion model y text encoder con los tipos `q8_0` y `q4_K`.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones de 512 a 2048 píxeles.
- Soporte de CFG (escala de guiado sin clasificador) con valores recomendados de 3,0 a 5,0, idealmente 4,0.
- Soporte de prompts negativos mediante el parámetro `-n`.
- Control de pasos de muestreo entre 28 y 50 para el modo Base (8 pasos solo sirven para verificación de flujo).
- Compatibilidad con el backend Vulkan, CUDA, Metal y CPU de stable-diffusion.cpp.
- Posibilidad de usar la WebUI `sd-server` con receta `z-image` cargando los tres componentes (diffusion model, text encoder y VAE).
- No se documentan capacidades de tool calling, agentes, visión o multilingüismo explícito.

## Casos de uso

- Generación de ilustraciones en GPU integrada: con Q4_K y un text encoder Q4_K se puede generar una imagen 512×512 en unos 39 segundos en una Intel Arc B370 con Vulkan, lo que permite ejecutar un modelo de difusión sin GPU dedicada.
- Prototipado de pipelines de imagen en CPU: el backend CPU, aunque lento (96 s para 256×256 en 2 pasos), permite pruebas funcionales sin acelerador.
- Escenarios con restricciones de memoria: la disponibilidad de cuantizaciones Q8_0 y Q4_K, junto a opciones como `--offload-to-cpu` y `--vae-tiling`, permite ajustar el consumo de VRAM o RAM según el entorno.
- Control fino de la generación mediante CFG y prompts negativos: al ser el modelo Base no destilado, sí soporta CFG y prompts negativos, útil cuando se necesita más control creativo que velocidad.
- Despliegue en entornos ggml existentes: la conversión GGUF encaja en proyectos que ya usan stable-diffusion.cpp (aplicaciones de escritorio, servidores ligeros o scripts personales) sin introducir dependencias de PyTorch.
- Investigación y benchmarking de cuantización: la diferencia entre Q8_0 y Q4_K permite estudiar el impacto de la cuantización en la calidad de imagen, con el aviso de que Q4_K necesita exactamente los parámetros de escalado 1/512 indicados.
- Generación a resoluciones medias-altas: con un text encoder Q8_0 y un diffusion Q8_0, la VRAM necesaria se ajusta a unos 11 GB, accesible para muchas GPU de consumo de gama alta con cuantízaciones menores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos medidos que publica la model card son tiempos de ejecución:

| Escenario | Hardware | Configuracion | Tiempo |
|---|---|---|---|
| 512×512, 28 pasos, CFG 4.0 | Intel Arc B370 iGPU, Vulkan, 32 GB RAM | Q8_0 diffusion + TE-Q8_0 | 107,2 s de muestreo (≈3,8 s/paso), 1 s de VAE, ≈113 s total con carga y codificación |
| 512×512, 8 pasos | Intel Arc B370 iGPU, Vulkan, 32 GB RAM | Q4_K diffusion + TE-Q4_K | 38,7 s |
| 256×256, 2 pasos | CPU | Q4_K/Q8_0 no especificado | 96 s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB para Q8_0 diffusion + VAE, y alrededor de 11 GB si se añade el text encoder Q8_0; la variante Q4_K reduce la huella a unos 4-6 GB en total (diffusion Q4_K 3,47 GB + TE-Q4_K 2,26 GB + VAE 0,34 GB).
- GPU recomendadas: tarjetas con >10 GB de VRAM para el conjunto Q8_0 completo, o >6 GB para la combinación Q4_K; cualquier GPU compatible con Vulkan, CUDA o Metal en stable-diffusion.cpp.
- Cabe en GPU de consumo: sí. En Intel Arc B370 (iGPU) con Vulkan funciona tanto Q8_0 (con tiempos de ~113 s por imagen 512×512) como Q4_K (~39 s). En GPU discretas de consumo (RTX 3060 12 GB o superior) es viable con Q8_0; en cards con 6-8 GB conviene optar por Q4_K.
- Opciones de despliegue: stable-diffusion.cpp (CLI `sd-cli` y WebUI `sd-server` con receta `z-image`). No se documentan integraciones con vLLM, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: alrededor de 3,8 s/paso en Intel Arc B370 iGPU con Q8_0 a 512×512; en CPU es muy lento (96 s para 256×256 en 2 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Z-Image Base (Tongyi-MAI/Z-Image) | 6,15 B | DiT flujo único, no destilado | Apache-2.0 | Hugging Face oficial | Pesos safetensors en diffusers |
| Z-Image Base GGUF (este repo) | 6,15 B + TE Qwen3-4B | DiT flujo único cuantizado GGUF | Apache-2.0 | Hugging Face comunidad | Conversión no oficial para stable-diffusion.cpp |
| Comfy-Org/z_image | 6,15 B | DiT (empaquetado) | No disponible en la informacion | Comfy-Org | Bundle base usado para la conversión |
| Otras variantes de Z-Image (destiladas) | No disponible | No disponible | No disponible | No disponible | No documentadas en la información proporcionada |

No se dispone de datos comparativos de rendimiento con otros modelos de difusión (FLUX, SD3.5, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial, sin respaldo de Tongyi-MAI; el autor ha indicado que el repositorio se retirará si la comunidad original presenta objeción.
- La cuantización introduce cierta pérdida de precisión, tanto en Q8_0 como, de forma más notable, en Q4_K.
- Obligatorio usar `--diffusion-fa --linear-scale 0.001953125 --attn-scale 0.001953125` en dispositivos solo fp16 (como GPU integradas Intel Arc con Vulkan), o se obtendrán imágenes completamente blancas por desbordamiento numérico.
- El modelo Base es no destilado: necesita entre 28 y 50 pasos y CFG en torno a 4,0. Ocho pasos solo sirven para comprobar que el flujo funciona.
- Q4_K también requiere los parámetros 1/512 en Vulkan (1/128 no es suficiente).
- El backend CPU funciona pero es muy lento (96 s para 256×256 en 2 pasos) y se recomienda solo como recurso de emergencia.
- La obtención de la licencia Apache-2.0 no exime de responsabilidad sobre el uso de las imágenes generadas.
- No se documentan sesgos, idiomas soportados de prompt ni métricas de calidad objetivas.
- El VAE se mantiene en safetensors (`ae.safetensors`) y no puede cuantizarse en este paquete.
- La ingesta de prompts multilingües no está documentada; los ejemplos son en inglés con el text encoder Qwen3-4B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kascade/z-image-base-gguf
- Modelo original: https://huggingface.co/Tongyi-MAI/Z-Image
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Releases de stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp/releases
- Issue de desbordamiento numérico #1488: https://github.com/leejet/stable-diffusion.cpp/issues/1488
- Issue de desbordamiento numérico #1253: https://github.com/leejet/stable-diffusion.cpp/issues/1253
- Fuente de los pesos: Comfy-Org/z_image (`split_files/diffusion_models/z_image_bf16.safetensors` y `split_files/vae/ae.safetensors`)
