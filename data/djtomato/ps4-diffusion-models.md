# DJTomato/ps4-diffusion-models

## Resumen

GarlicDiffusion es una aplicación homebrew para PlayStation 4 y PS4 Pro que ejecuta modelos de difusión de imágenes —Stable Diffusion 1.5 y SDXL 1.0— directamente sobre la GPU AMD GCN de la consola, sin PC ni conexión a la nube durante la inferencia. El repositorio `DJTomato/ps4-diffusion-models` actúa como catálogo de modelos preconvertidos al formato propietario `PSD1` (pesos cuantizados a Q8_0 con escalas FP16), listos para descargarse desde la propia consola. El autor es DJTomato, y el proyecto se inspira en Garlic LLM de Leonardo Alegría.

El repositorio, de 49,2 GB, agrupa checkpoints SDXL e Illustrious (como WAI Illustrious v17 DMD2, Prefect Illustrious XL v2 DMD2 y Nova Anime XL v18 DMD2) junto con complementos de corrección facial (FaceFix VAE) y un upscaler Real-ESRGAN AnimeVideo v3. Su relevancia radica en demostrar inferencia de modelos de difusión de gran tamaño en hardware de 2013 mediante cuantización agresiva y kernels GCN escritos a bajo nivel, con soporte de LoRA sin consumo de VRAM y una interfaz web accesible desde la red local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (U-Net + VAE + codificadores CLIP); checkpoints SD 1.5 y SDXL 1.0 derivados |
| Parametros totales | No disponible (varia por checkpoint; los SDXL ocupan ~3.716 MiB en formato PSD1 Q8_0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; ventana de tokens CLIP limitada a 77 tokens por prompt) |
| Tipos de cuantizacion | PSD1 propietario: pesos Q8_0 + escalas FP16 |
| Idiomas soportados | Ingles y espanol (segun etiquetas de la model card) |
| Licencia | GPL-3.0 |
| Formato de pesos | PSD1 (`unet.psd1`, `clip_l.psd1`, `clip_g.psd1`, `vae.psd1`, `preset.cfg`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los modelos del repositorio no han sido entrenados por el autor: son checkpoints de la comunidad (Stable Diffusion 1.5, SDXL 1.0 e Illustrious XL, algunos fusionados con aceleradores DMD2/LCM) reconvertidos al formato `PSD1` para ejecución bare-metal sobre la GPU GCN de PS4. Cada carpeta es autocontenida e incluye U-Net, codificadores de texto CLIP (solo `clip_l` en SD 1.5; `clip_l` y `clip_g` en SDXL), VAE y un `preset.cfg` con parámetros recomendados de muestreo (pasos, CFG, sampler).

La innovación técnica principal es la cuantización Q8_0 con escalas FP16 y la integración con el asignador de memoria directa ("Garlic") y los kernels PM4 de Garlic LLM. El proyecto añade fusión de LoRA Kohya sin consumo de VRAM, corrección automática de caras y ojos (ADetailer) mediante VAE adicionales (`vae_enc`) y un upscaler Real-ESRGAN AnimeVideo v3 que produce salidas 1080p y 4K. No se dispone de información sobre datasets de entrenamiento originales, número de tokens ni procesos de RLHF/DPO, ya que corresponden a los modelos base de terceros.

## Capacidades

- Generación de imágenes text-to-image con SD 1.5 y SDXL 1.0 (resoluciones nativas de 768×1024 en PS4 base y 1024×1344 en PS4 Pro).
- Inferencia 100 % offline en la GPU de la consola, sin PC ni servicios en la nube.
- Fusión de LoRA Kohya en tiempo de ejecución sin consumo de VRAM.
- Corrección automática de caras y ojos (ADetailer) mediante VAE FaceFix.
- Upscaling con Real-ESRGAN AnimeVideo v3 a 1080p Full HD y 4K UHD.
- Muestreo acelerado con DMD2/LCM (4-6 pasos, CFG 1.0-1.4) en los checkpoints Illustrious.
- Interfaz en la TV con DualShock 4 (modos Easy Mode y Advanced Studio a 60 FPS) y Web Studio accesible en `http://<PS4-IP>:8081`.
- API de bot de Discord y actualizador OTA vía GitHub.
- Prompts en inglés y español (según etiquetas del repositorio).

## Casos de uso

- Generación de ilustraciones anime en la propia consola: los checkpoints Illustrious con DMD2 permiten obtener imágenes 1024×1344 en torno a 120 segundos en PS4 Pro con solo 4-6 pasos, útil para aficionados que quieran crear arte sin depender de un PC con GPU.
- Prototipado de prompts desde el móvil: el Web Studio expuesto en la red local permite lanzar generaciones desde cualquier navegador, lo que facilita iterar prompts sin ocupar la televisión.
- Retoque facial automatizado: el complemento FaceFix (ADetailer) corrige caras y ojos en retratos generados, reduciendo artefactos típicos de SDXL en planos cercanos.
- Upscaling de imágenes a 1080p/4K: Real-ESRGAN AnimeVideo v3 integrado permite reescalar renders para impresión o fondos de pantalla sin salir de la consola.
- Integración en comunidades de homebrew: la API de bot de Discord permite a un servidor solicitar imágenes al PS4 de forma remota, útil para demos y eventos.
- Experimentación educativa con cuantización: el formato PSD1 y los kernels GCN sirven como caso de estudio para investigar inferencia de difusión en hardware limitado.
- Personalización estilística con LoRA: la fusión Zero-VRAM permite aplicar estilos concretos (personajes, paletas) sin necesidad de reconvertir checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son tiempos de inferencia medidos en PS4 Pro:

| Modelo | Resolución | Tiempo (PS4 Pro, Quiet 20CU) |
|---|---|---|
| WAI Illustrious v17 DMD2 | 16:9 1080p | 68-69 s |
| WAI Illustrious v17 DMD2 | 1024×1344 | 120 s |
| WAI Illustrious v17 DMD2 | 1024×1344 + FaceFix | 170 s |
| Prefect Illustrious XL v2 DMD2 | 1024×1344 + FaceFix | 170,0 s |
| Nova Anime XL v18 DMD2 | 1024×1344 + FaceFix | 169,9 s |

## Requisitos de hardware

- Hardware objetivo: PlayStation 4, PS4 Slim o PS4 Pro con GoldHEN (probado en firmware 9.00 y 11.00).
- VRAM: no aplica en el sentido habitual; la inferencia usa la GPU AMD GCN de la consola y memoria unificada. Cada checkpoint SDXL ocupa ~3.716 MiB en disco en formato PSD1.
- Resoluciones soportadas: 768×1024 en PS4 base y 1024×1344 en PS4 Pro.
- Despliegue: paquete `Garlic-Diffusion.pkg` (7,19 MiB) instalado vía GoldHEN Package Installer; modelos descargados por HTTPS desde el propio repositorio de Hugging Face a `/data/garlic-diffusion/models/`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el runtime es específico de PS4 (kernels GCN + asignador Garlic).
- Latencia estimada: 68-170 segundos por imagen según modelo, resolución y uso de FaceFix en PS4 Pro.
- No cabe en GPU consumer convencional en este formato; para PC habría que usar los checkpoints originales en safetensors con difusores estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GarlicDiffusion (este repo) | No disponible (SD 1.5 / SDXL reconvertidos) | 77 tokens CLIP | 68-170 s/imagen en PS4 Pro | GPL-3.0 | Hugging Face + GitHub Releases |
| Stable Diffusion XL 1.0 (Stability AI) | ~3.500 M (U-Net + text encoders) | 77 tokens CLIP | Depende de GPU; segundos en RTX 4090 | CreativeML OpenRAIL++-M | Hugging Face |
| WAI Illustrious v17 (base original) | ~3.500 M | 77 tokens CLIP | Segundos en GPU consumer | Licencia de la comunidad Illustrious | Hugging Face / Civitai |
| Garlic LLM (Leonardo Alegría) | No disponible | No disponible | LLM en PS4, no difusión | No disponible | garlicllm.dev |

## Limitaciones y advertencias

- Requiere una PS4 con GoldHEN y firmware compatible; no funciona en hardware sin jailbreak.
- Los modelos son reconversiones de checkpoints de terceros: los sesgos y limitaciones de SD 1.5/SDXL (sesgos de representación, estereotipos en prompts) se heredan íntegramente.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta, texto ilegible o detalles incoherentes, especialmente en prompts complejos.
- Ventana de prompt limitada a 77 tokens CLIP; prompts largos requieren truncado o ponderación.
- Licencia GPL-3.0 para el código y el paquete; el uso comercial de los checkpoints subyacentes depende de las licencias originales de cada modelo base (SDXL, Illustrious), que deben verificarse por separado.
- El formato PSD1 es propietario y no es portable a otros runtimes; para uso en PC hay que recurrir a los pesos originales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: proyecto muy reciente y con poca validación comunitaria.
- Los tiempos de inferencia son lentos en comparación con GPU modernas (minutos frente a segundos).
- No se especifican requisitos de almacenamiento total para los 13 modelos, pero el repo completo ocupa 49,2 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DJTomato/ps4-diffusion-models
- GitHub del proyecto: https://github.com/DJTOMATO/GarlicDiffusion
- Releases (PKG): https://github.com/DJTOMATO/GarlicDiffusion/releases/latest
- Web oficial: https://djtomato.github.io/GarlicDiffusion/
- Página de características: https://djtomato.github.io/GarlicDiffusion/features.html
- Catálogo de modelos: https://djtomato.github.io/GarlicDiffusion/models.html
- Discord de soporte: https://discord.gg/Gbyq3kpGjc
- Ko-fi del autor: https://ko-fi.com/djtomato
- Proyecto inspirador (Garlic LLM): https://garlicllm.dev
- Repositorio Garlic LLM: https://github.com/leonardo-alegria/garlic-llm
