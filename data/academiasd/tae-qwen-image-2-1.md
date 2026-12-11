# AcademiaSD/TAE-Qwen-Image-2.1

## Resumen

TAE-Qwen-Image-2.1 es un autoencoder minúsculo de tipo TAESD (Tiny AutoEncoder for Stable Diffusion) desarrollado por AcademiaSD para generar previsualizaciones rápidas y nítidas durante el muestreo de Qwen-Image 2.1 en ComfyUI. No es un modelo generativo de imagen: es un decodificador auxiliar de 1,63 millones de parámetros que traduce los latentes del sampler (`x0`, 64 canales) a RGB a 16 veces la resolución del latente, sustituyendo a Latent2RGB, la proyección lineal 64→3 que ComfyUI usa por defecto para este modelo y que produce previsualizaciones borrosas y pixeladas.

El problema que resuelve es de flujo de trabajo: sin un decodificador ligero, el usuario solo ve una aproximación de baja calidad mientras el sampler avanza, o debe pagar el coste de decodificar con el VAE completo en cada paso. Este TAE decodifica una previsualización de 1024×1024 en unos 15 ms en una RTX 5080 en fp16, con un PSNR de validación de 30,1 dB frente a los 20,9 dB de Latent2RGB.

Es relevante ahora porque Qwen-Image 2.1 no tiene entrada en el sistema TAESD integrado de ComfyUI (el core solo soporta decodificadores de factor 8 y no incluye un tiny decoder para este modelo), de modo que hasta la aparición de este fichero no había forma de obtener previsualizaciones fieles sin recurrir al VAE real. El modelo se publica con licencia Apache 2.0, pesa 3,3 MB en fp16 y se integra mediante el nodo Model Preview Override de ComfyUI-KJNodes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador TAESD plano (estilo Tiny AutoEncoder), ancho 64: Clamp → conv → 4 × (3 bloques + upsample 2× + conv) → bloque → conv |
| Parametros totales | 1,63 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp16 (único formato publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (modelo de visión/imagen, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`TAEQwenImage21_AcademiaSD.safetensors`, 3,3 MB) |
| Entrada | Latentes de Qwen-Image 2.1, 64 canales, tal como los ve el sampler (`x0`) |
| Salida | RGB a 16× la resolución del latente, rango [0, 1] |
| Espacio latente | Formato `QwenImage21` de ComfyUI (normalización mean/std), mismo espacio que el `x0` del sampler |
| Tiempo de decodificacion | ~15 ms para una previsualización de 1024×1024 (RTX 5080, fp16) |
| PSNR de validacion | 30,1 dB (frente a 20,9 dB de Latent2RGB) |
| Libreria | comfyui |
| Pipeline | text-to-image (auxiliar de previsualización) |

## Arquitectura y entrenamiento

El modelo es un decodificador TAESD plano con anchura 64 canales. La topología descrita en la model card es: `Clamp → conv → 4 × (3 bloques + 2× upsample + conv) → bloque → conv`, es decir, cuatro etapas de sobremuestreo que llevan el latente de 64 canales a RGB con un factor total de 16× respecto a la resolución del latente. No incluye codificador: es exclusivamente un decoder, por lo que no puede proyectar imágenes a latentes.

El entrenamiento es una destilación del VAE real de Qwen-Image 2.1 (`qwen_image_2.1_vae_bf16.safetensors`) actuando como profesor. Se usaron 4.072 imágenes variadas, recortadas a 512×512 y codificadas una sola vez con el VAE real. El ajuste se realizó durante 30.000 pasos con batch 8 sobre teselas de 256×256, optimizador AdamW con LR 5e-4 y decaimiento coseno, pérdida combinada L1 + FFT, EMA de 0,999 y aumento de ruido sobre el latente para estabilizar las previsualizaciones en los primeros pasos del sampler, cuando el `x0` todavía es ruidoso. Los latentes se normalizan con el formato `QwenImage21` de ComfyUI, de modo que no hace falta escalado adicional entre el sampler y el decodificador.

## Capacidades

- Decodificación de latentes de Qwen-Image 2.1 (64 canales) a imágenes RGB para previsualización en vivo durante el muestreo.
- Generación de previsualizaciones nítidas a 16× la resolución del latente, con PSNR de 30,1 dB frente a los 20,9 dB de Latent2RGB.
- Decodificación rápida: ~15 ms por previsualización de 1024×1024 en fp16 sobre RTX 5080.
- Tolerancia al ruido del latente en los primeros pasos del sampler gracias al aumento de ruido durante el entrenamiento.
- Integración con ComfyUI mediante el nodo Model Preview Override de ComfyUI-KJNodes, seleccionando el fichero en la entrada `tiny_vae`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni ninguna capacidad multimodal más allá de la decodificación de latentes.

## Casos de uso

- Previsualización en vivo en ComfyUI: colocar el nodo Model Preview Override entre el modelo Qwen-Image 2.1 y el sampler permite ver la imagen emergente en cada paso con calidad suficiente para decidir si continuar o cancelar el muestreo, sin esperar al VAE completo.
- Ajuste de prompts y CFG en iteración rápida: al disponer de una previsualización fiable en ~15 ms, el usuario puede comparar variaciones de prompt, semilla y escala de guiado sin coste perceptible de decodificación.
- Barrido de semillas y parámetros: en flujos de exploración donde se generan decenas de imágenes candidatas, el TAE permite descartar resultados deficientes antes de gastar tiempo en la decodificación final con el VAE real.
- Monitorización de trabajos largos en producción: en pipelines por lotes de Qwen-Image 2.1, el decodificador ligero sirve para registrar miniaturas de progreso y detectar fallos tempranos en la generación.
- Depuración de latentes y del sampler: al operar directamente sobre el `x0` normalizado, ayuda a inspeccionar visualmente si el problema está en el muestreo o en la decodificación final.
- Demostraciones y streaming en interfaces: para mostrar el progreso de la generación en una UI o en una retransmisión, el coste de 15 ms por fotograma es despreciable frente al del sampler.
- Sustitución de Latent2RGB en flujos existentes: cualquier workflow de ComfyUI que hoy use la previsualización por defecto de Qwen-Image 2.1 puede cambiarse a este TAE sin modificar el resto del grafo.

## Benchmarks y rendimiento

| Metrica | TAE-Qwen-Image-2.1 | Latent2RGB (por defecto en ComfyUI) |
|---|---|---|
| PSNR de validacion | 30,1 dB | 20,9 dB |
| Tiempo de decodificacion (1024×1024, RTX 5080, fp16) | ~15 ms | No disponible |
| Parametros | 1,63 M | No aplica (proyeccion lineal) |
| Tamano del fichero | 3,3 MB (fp16) | No aplica |

No se han publicado resultados de benchmarks adicionales (FID, LPIPS, SSIM) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en fp16 (1,63 M de parámetros); el consumo real lo domina el propio pipeline de Qwen-Image 2.1, no este decodificador.
- GPU recomendadas: cualquier GPU compatible con ComfyUI en fp16; el dato de latencia (~15 ms a 1024×1024) está medido en una RTX 5080.
- Cabe en cualquier GPU de consumo con soporte fp16, incluidas series RTX 20/30/40/50 y equivalentes; también en GPUs de datacenter (A100, H100) sin impacto apreciable.
- Opciones de despliegue: ComfyUI con la extensión ComfyUI-KJNodes (nodo Model Preview Override). El método TAESD integrado en el core de ComfyUI no detecta este fichero porque no existe entrada para Qwen-Image 2.1 y su cargador TAESD solo admite decodificadores de factor 8.
- Latencia y throughput: ~15 ms por previsualización de 1024×1024 en RTX 5080 con fp16; no se han publicado medidas en otros hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAE-Qwen-Image-2.1 (AcademiaSD) | Decodificador TAESD | 1,63 M | Previsualizacion de latentes de Qwen-Image 2.1 | Apache 2.0 | Hugging Face, requiere KJNodes |
| Latent2RGB (integrado en ComfyUI) | Proyeccion lineal 64→3 | No aplica | Previsualizacion por defecto de Qwen-Image 2.1 | Incluido en ComfyUI | Integrado en ComfyUI, sin instalacion |
| TAESD de madebyollin | Decodificador TAESD | No disponible en la informacion proporcionada | Previsualizacion de latentes de Stable Diffusion (factor 8) | No disponible en la informacion proporcionada | Repositorio GitHub de referencia de la arquitectura |
| VAE real de Qwen-Image 2.1 | VAE completo | No disponible en la informacion proporcionada | Decodificacion final de alta fidelidad | No disponible en la informacion proporcionada | Incluido con Qwen-Image 2.1 |

## Limitaciones y advertencias

- Solo sirve para previsualizar: la imagen final debe decodificarse con el VAE real de Qwen-Image 2.1.
- Es únicamente un decodificador; no existe codificador, por lo que no puede convertir imágenes a latentes.
- Salida solo RGB: el VAE de Qwen-Image 2.1 también decodifica un canal alfa que este decodificador omite.
- El método TAESD integrado en ComfyUI no reconoce este fichero; es obligatorio instalar ComfyUI-KJNodes y usar el nodo Model Preview Override.
- Dependencia del espacio latente `QwenImage21` de ComfyUI: no es directamente reutilizable con otros formatos de latente sin renormalización.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque el modelo no genera contenido semántico propio; hereda las características visuales del VAE profesor.
- No se han publicado evaluaciones con métricas perceptivas (FID, LPIPS) ni pruebas en hardware distinto de la RTX 5080, por lo que el rendimiento en otras GPU es una extrapolación.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de Qwen-Image 2.1, cuyo VAE actúa como profesor de la destilación.
- El repositorio figura con 0 descargas y 0,0 GB de tamaño declarado en los metadatos, aunque la model card indica 3,3 MB para el fichero de pesos; conviene comprobar la integridad del safetensors tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/AcademiaSD/TAE-Qwen-Image-2.1
- Repositorio de la arquitectura TAESD: https://github.com/madebyollin/taesd
- Nodo Model Preview Override (ComfyUI-KJNodes): https://github.com/kijai/ComfyUI-KJNodes
- YouTube de AcademiaSD: https://www.youtube.com/@Academia_SD
- X / Twitter de AcademiaSD: https://twitter.com/AcademiaS_D
- Discord de AcademiaSD: https://discord.gg/Syuaduy678
- Ko-fi de AcademiaSD: https://ko-fi.com/academiasd
