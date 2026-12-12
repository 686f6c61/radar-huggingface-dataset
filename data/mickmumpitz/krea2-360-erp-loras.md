# mickmumpitz/Krea2-360-ERP-LoRAs

## Resumen

Krea2-360-ERP-LoRAs es una colección de dos adaptadores LoRA para el modelo de difusión Krea 2, publicada por el desarrollador mickmumpitz. Su función es convertir Krea 2 en un generador de panoramas equirectangulares de 360 grados en proyección 2:1, es decir, imágenes que envuelven horizontalmente sin costura y que pueden visualizarse en cualquier visor esférico o utilizarse como base para reconstrucción 3D. El primero de los LoRA opera en modo texto a panorama (con la palabra de activación `img-txt-2-360`); el segundo opera en modo foto a panorama mediante outpainting equirectangular sobre una imagen de referencia.

La relevancia de esta publicación radica en que resuelve un problema técnico concreto: los modelos de difusión generalistas no mantienen de forma fiable el horizonte nivelado ni la continuidad del borde izquierdo-derecho, dos requisitos imprescindibles para que un panorama sea válido. Estos LoRA están entrenados específicamente para forzar ambas propiedades y se integran en un flujo de trabajo de ComfyUI que alimenta SplatKit World, una herramienta que convierte una imagen o una frase en un mundo 3D navegable mediante Gaussian splatting.

El repositorio ocupa 0,5 GB y cada uno de los dos archivos pesa 228 MB. Los adaptadores se aplican sobre Krea 2 Turbo con fuerza 1.0 y trabajan a una resolución latente de 2048 × 1024. No se dispone de información sobre el número de parámetros del modelo base ni sobre sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión Krea 2 Turbo |
| Parametros totales | no disponible (cada archivo LoRA pesa 228 MB) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (modelo de imagen; resolución latente de 2048 × 1024) |
| Tipos de cuantizacion | no disponible para los LoRA; el modelo base se distribuye en fp8 scaled (`krea2_turbo_fp8_scaled.safetensors`) |
| Idiomas soportados | no disponible (las indicaciones se proporcionan en inglés en los ejemplos) |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los dos adaptadores son LoRA de bajo rango entrenados con la herramienta ostris/ai-toolkit sobre Krea 2 Turbo. El primero, `krea2_t2i_360_erp_lora_v1.safetensors`, se entrenó durante 2.500 pasos para la tarea de texto a panorama equirectangular y utiliza la palabra de activación `img-txt-2-360`. El segundo, `krea2_oedit_360_erp_outpaint_lora_v1.safetensors`, se entrenó durante 10.500 pasos para la tarea de outpainting equirectangular a partir de una fotografía y requiere el parche Ostris Edit sobre Krea 2 Turbo con la caché KV activada.

El flujo de inferencia documentado emplea 10 pasos de muestreo, CFG 1 y los muestreadores `er_sde` / `simple`. En el modo foto a panorama, la imagen de entrada se proyecta sobre un lienzo equirectangular 2:1 según su campo de visión horizontal y las zonas vacías se rellenan con verde sólido, que es lo que el LoRA aprende a pintar. En ambos modos el entrenamiento persigue explícitamente dos propiedades geométricas: horizonte nivelado y coincidencia de los bordes izquierdo y derecho para que la imagen cierre sin costura. No se han publicado detalles sobre el conjunto de datos de entrenamiento, su composición ni el número de imágenes utilizadas.

## Capacidades

- Generación de panoramas equirectangulares completos de 360 grados en proporción 2:1 a partir de una descripción textual.
- Conversión de una fotografía convencional en un panorama 360 mediante outpainting equirectangular, rellenando las áreas ausentes alrededor del campo de visión original.
- Mantenimiento del horizonte nivelado y coincidencia de los bordes izquierdo y derecho para garantizar una envoltura sin costura.
- Integración con el flujo de trabajo de ComfyUI para generar imágenes que alimentan reconstrucción 3D por Gaussian splatting.
- Compatibilidad con el parche Ostris Edit de ComfyUI para el modo de edición y outpainting.
- Soporte de reparación de costura mediante un pase de inpaint con el panorama rotado 180 grados.
- Soporte de upscale por mosaicos hasta 8K dentro del flujo de SplatKit World.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general, audio ni modo de pensamiento, por tratarse de un adaptador de generación de imágenes.

## Casos de uso

- Creación de entornos 3D navegables: a partir de una frase o una foto se genera un panorama equirectangular que SplatKit World convierte en un mundo de Gaussian splats por el que el usuario puede desplazarse; el LoRA garantiza que la geometría cierre sin costuras visibles.
- Previsualización de escenarios para videojuegos y experiencias de realidad virtual: el modo texto a panorama permite iterar rápidamente sobre interiores, exteriores y atmósferas antes de modelar en 3D, con horizonte nivelado para que la cámara virtual no se incline.
- Reconstrucción de espacios a partir de fotografía existente: el modo foto a panorama amplía una única imagen de un callejón, una habitación o un paisaje hasta cubrir los 360 grados, útil para documentación arquitectónica o turismo virtual.
- Fondos esféricos para renderizado y composición: los panoramas generados sirven como mapas de entorno en motores 3D o programas de posproducción, donde la continuidad del borde izquierdo-derecho es obligatoria.
- Prototipado de experiencias inmersivas en ComfyUI: el flujo incluido con SplatKit World permite encadenar generación de panorama, reparación de costura y upscale por mosaicos en una sola sesión, lo que agiliza la producción de demos.
- Generación de material para visores 360 y plataformas de recorridos virtuales: la proporción 2:1 y la envoltura limpia permiten cargar el resultado directamente en visores esféricos sin correcciones manuales.
- Exploración conceptual de interiores y arquitectura: el modo texto a panorama con indicaciones como invernaderos, bibliotecas o loft permite generar variantes de un mismo espacio manteniendo coherencia geométrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el flujo requiere cargar el modelo de difusión Krea 2 Turbo en fp8, el codificador de texto `qwen3vl_4b_fp8_scaled` y el VAE `wan_2.1_vae`, además de los LoRA de 228 MB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; la resolución de trabajo de 2048 × 1024 y la carga conjunta del modelo base en fp8 sugieren requisitos propios de GPU de gama alta, pero no se aportan cifras.
- Opciones de despliegue: ComfyUI, con los nodos de carga de LoRA estándar y el parche ComfyUI-Krea2-Ostris-Edit para el modo foto a panorama. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. El flujo documentado emplea 10 pasos de muestreo con CFG 1 y los muestreadores `er_sde` / `simple`.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables de panorama equirectangular para modelos de difusión en la documentación proporcionada. Los elementos de referencia que sí aparecen son el propio modelo base Krea 2 Turbo y los componentes auxiliares del ecosistema Comfy-Org.

| Modelo | Tipo | Función | Resolución de trabajo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea2-360-ERP-LoRAs | LoRA sobre Krea 2 | Texto a 360 y foto a 360 | 2048 × 1024 | Krea 2 Community License | Hugging Face |
| Krea 2 Turbo (base) | Modelo de difusión | Generación y edición de imágenes | No especificada en la información | Krea 2 Community License | Comfy-Org/Krea-2 |
| Alternativas de panorama 360 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: solo se permite si la empresa y sus afiliados facturan menos de 1.000.000 USD anuales; por encima de ese umbral se requiere una licencia enterprise de Krea.
- Obligación de filtrado de contenido si se despliega para terceros, y cumplimiento de la política de uso aceptable de Krea.
- Al redistribuir los LoRA se debe incluir la licencia y el aviso NOTICE, y mantener "Krea" al inicio del nombre del modelo.
- Los adaptadores no son productos oficiales de Krea y no están respaldados por la compañía.
- Riesgo de alucinación visual y de incoherencias geométricas en escenas complejas; la model card recomienda un pase de reparación de costura con el panorama rotado 180 grados porque el borde puede no quedar perfecto.
- El modo foto a panorama exige respetar estrictamente el procedimiento: proyección sobre lienzo 2:1, relleno en verde sólido de las zonas a completar y uso del parche Ostris Edit; desviarse de él degrada el resultado.
- En el upscale por mosaicos, las palabras de escena en la indicación se pintan en cada mosaico, por lo que se recomienda una indicación neutra y un denoising aproximado de 0,12.
- La resolución de trabajo está fijada en 2048 × 1024; el aumento de resolución debe hacerse en una etapa posterior.
- No se documentan sesgos, cobertura idiomática ni evaluación cuantitativa del rendimiento.
- El repositorio registra 0 descargas y 33 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- [Hugging Face: mickmumpitz/Krea2-360-ERP-LoRAs](https://huggingface.co/mickmumpitz/Krea2-360-ERP-LoRAs)
- [Licencia Krea 2 Community License (PDF)](https://huggingface.co/mickmumpitz/Krea2-360-ERP-LoRAs/blob/main/LICENSE.pdf)
- [Repositorio ComfyUI-SplatKit-World](https://github.com/mickmumpitz/ComfyUI-SplatKit-World)
- [Repositorio ComfyUI-SplatKit](https://github.com/mickmumpitz/ComfyUI-SplatKit)
- [ComfyUI-Krea2-Ostris-Edit](https://github.com/ostris/ComfyUI-Krea2-Ostris-Edit)
- [Modelo base en Comfy-Org/Krea-2](https://huggingface.co/Comfy-Org/Krea-2)
- [Modelo base krea/Krea-2-Turbo](https://huggingface.co/krea/Krea-2-Turbo)
- [Política de uso aceptable de Krea](https://krea.ai/krea-2-use-policy)
- [Información de licencias de Krea 2](https://krea.ai/krea-2-licensing)
