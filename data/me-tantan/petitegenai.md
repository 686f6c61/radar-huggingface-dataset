# me-tantan/petiteGenAI

## Resumen

petiteGenAI es un paquete de generación de imágenes texto-a-imagen para Windows desarrollado por el usuario me-tantan, distribuido a través de Hugging Face. No es un modelo entrenado desde cero, sino una aplicación empaquetada que integra stable-diffusion.cpp como backend de inferencia y el modelo Anima (circlestone-labs/Anima) cuantizado en GGUF como motor de difusión, junto con el text encoder Qwen3-0.6B, VAE, LoRAs de aceleración y upscalers ESRGAN. El repositorio pesa 42,0 GB y acumula 3420 descargas.

El objetivo del proyecto es ofrecer una generación de imágenes local, gratuita y sin conexión a internet en equipos Windows modestos: el autor indica que el modelo Anima base v1.0 cuantizado en GGUF funciona en GPUs con 4 GB de VRAM, y recomienda 6 GB o más para RTX 2000 o superiores y Radeon RX 7000 o superiores. Se distribuye como archivos ZIP que se descomprimen y ejecutan sin instalar Git ni Python (solo requiere el runtime de Microsoft VC++ v14 o superior).

Su relevancia actual reside en el empaquetado «todo en uno»: incluye backend Vulkan, CUDA y ROCm, interfaz gráfica propia, Hires.fix, upscalers, soporte de LoRAs de Anima, SDXL y MOSS-Image, y una variante «full» con traducción mediante un LLM (Hy-MT3-1.8B-Q8_0.gguf) para generar prompts en inglés a partir de otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion texto-a-imagen; el paquete usa stable-diffusion.cpp como backend de inferencia) |
| Parametros totales | 2.091.068.928 (metadatos del Hub para los pesos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplicable a un pipeline texto-a-imagen; el text encoder incluido es Qwen3-0.6B) |
| Tipos de cuantizacion | GGUF (el paquete incluye el modelo Anima v1.0 cuantizado en GGUF; dispone de un script para convertir safetensors a GGUF; soporta fp16, bf16; fp8, mxfp8, int8 e int4 dependen de la GPU) |
| Idiomas soportados | Japones (etiqueta de idioma del repo); los prompts se introducen en ingles, y la version full permite traducir desde otros idiomas al ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien admite safetensors para Anima, SDXL y MOSS-Image) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo subyacente ni sobre su proceso de entrenamiento (datos, tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. El modelo base declarado es circlestone-labs/Anima, del cual petiteGenAI proporciona una version cuantizada en GGUF. El paquete en si emplea stable-diffusion.cpp (con backends Vulkan, CUDA y ROCm) como motor de inferencia y una interfaz grafica propia como frontend.

El paquete incluye componentes auxiliares: el text encoder de Anima (Qwen3-0.6B), VAEs para Anima, SDXL y MOSS-Image, LoRAs de aceleracion, un tokenizer de MOSS-Image (su text encoder Qwen3.5-9B no se incluye) y tres upscalers de la familia ESRGAN. Para la variante con traduccion se usa un LLM auxiliar Hy-MT3-1.8B-Q8_0.gguf. No hay informacion sobre innovaciones tecnicas del modelo de difusion, como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de imagenes texto-a-imagen con prompts en ingles.
- Traduccion automatica de prompts desde otros idiomas al ingles y generacion de prompts en ingles (solo en la version «full», mediante el LLM Hy-MT3-1.8B).
- Hires.fix para mejorar la calidad de las imagenes de salida.
- Escalado de imagenes mediante tres upscalers de la familia ESRGAN.
- Compatibilidad con modelos derivados de Anima, SDXL y MOSS-Image (no todos los derivados funcionan correctamente segun el autor).
- Uso de LoRAs de Anima, SDXL y MOSS-Image.
- Conversion de modelos safetensors a GGUF mediante un archivo por lotes incluido, para GPUs con 6 GB de VRAM o menos.
- Ejecucion local y sin conexion a internet tras descomprimir el ZIP.
- Arranque desde memoria USB.

## Casos de uso

- Ilustracion y concept art en estaciones de trabajo con RTX 4070 o similares: generacion directa de imagenes con prompts en ingles, con Hires.fix y upscalers para salida de mayor resolucion.
- Creacion de imagenes en equipos con GPUs de gama baja (6 GB de VRAM o menos): el script de conversion a GGUF permite adaptar modelos safetensors para reducir el consumo de VRAM.
- Flujos de trabajo sin conexion o en entornos aislados: al no requerir internet tras la instalacion, es adecuado para talleres, aulas o laboratorios con politicas de red restringidas.
- Personalizacion de estilos mediante LoRA: el usuario puede cargar LoRAs de Anima, SDXL o MOSS-Image en las carpetas dedicadas para ajustar el estilo de las imagenes generadas.
- Prototipado de prompts multilingues: la version full traduce prompts desde japones u otros idiomas al ingles y genera prompts en ingles, util para usuarios que no escriben en ingles.
- Generacion desde USB en equipos compartidos: el autor indica arranque rapido desde memoria USB, lo que permite usar la herramienta sin instalacion permanente.
- Comparacion entre familias de modelos (Anima, SDXL, MOSS-Image) dentro de la misma interfaz, cambiando el tipo de generacion y el modelo en la GUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: minimo 4 GB (GPU compatible con Vulkan); recomendado 6 GB o mas.
- GPU recomendadas: Nvidia GeForce RTX 2000 o superior, AMD Radeon RX 7000 o superior.
- Sistemas verificados (segun el autor): Ryzen 5 8400F + RTX 4070, Ryzen 5 5500GT + Radeon RX 9060 XT, Core i5-8400 + Radeon RX 6500XT (lento), Core i3-12100F + Intel Arc A310 (lento).
- Sistemas con limitaciones: Core i7-4770 + GTX 970 (usar backend Vulkan en lugar de CUDA, VAE tile size de 32x32 o 64x64; no admite formatos int8/int4). GPUs integradas como Radeon Graphics, RX Vega 11 o Intel UHD 630 funcionan pero son muy lentas.
- Almacenamiento: SSD de 8 GB o mas (HDD o USB tambien valen; 10 GB o mas con la funcion de traduccion).
- RAM: 16 GB o mas.
- Otros: Windows 10/11, runtime Microsoft VC++ v14 o superior.
- Despliegue: stable-diffusion.cpp en sus variantes Vulkan, CUDA y ROCm, incluido en el paquete; interfaz grafica propia y servidor incluidos como archivos por lotes (.bat).
- Latencia y throughput: no disponibles (el autor solo indica cualitativamente que algunos sistemas son «lentos» o «extremadamente lentos»).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| petiteGenAI (sobre Anima) | 2.091.068.928 (pesos) | No aplica | MIT | Hugging Face (GGUF empaquetado) |
| Anima (circlestone-labs/Anima) | No disponible | No aplica | No disponible | Hugging Face |
| SDXL | No disponible en la informacion | No aplica | No disponible | Compatible en petiteGenAI |
| MOSS-Image | No disponible en la informacion | No aplica | No disponible | Compatible en petiteGenAI (requiere Qwen3.5-9B aparte) |

No se dispone de datos de rendimiento comparativo ni de ficha tecnica detallada de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica directamente al modelo de difusion, pero los resultados pueden no ajustarse al prompt.
- La entrada principal es en ingles; fuera de la version «full» no hay traduccion ni generacion de prompts.
- Solo funciona en Windows 10/11; sistemas ARM no verificados; equipos antiguos pueden fallar pese a cumplir los requisitos minimos.
- No todos los modelos derivados de Anima, SDXL y MOSS-Image funcionan correctamente.
- Los formatos fp8, mxfp8, int8 e int4 dependen de soporte de la GPU; en sistemas antiguos como la GTX 970 no funcionan.
- MOSS-Image requiere un text encoder Qwen3.5-9B que no viene incluido y debe descargarse aparte.
- El proyecto depende de stable-diffusion.cpp y de Anima como modelos base; su mantenimiento y resultados dependen de esos componentes.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los modelos base, VAEs, LoRAs y upscalers incluidos.
- Las actualizaciones grandes cambian la estructura de carpetas: se recomienda usar una carpeta nueva en lugar de sobrescribir.

## Enlaces

- Hugging Face: https://huggingface.co/me-tantan/petiteGenAI
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Text encoder Qwen3.5-9B para MOSS-Image: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main
- Runtime Visual C++ (ja): https://learn.microsoft.com/ja-jp/cpp/windows/latest-supported-vc-redist?view=msvc-170#latest-supported-redistributable-version
- Runtime Visual C++ (en): https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170#latest-supported-redistributable-version
