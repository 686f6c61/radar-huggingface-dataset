# AdwolfCzar/ohmyloven-style-rush-h3-fizgig

## Resumen

`AdwolfCzar/ohmyloven-style-rush-h3-fizgig` es un adaptador LoRA de estilo entrenado sobre el modelo base `MiniMaxAI/MiniMax-H3-Image`, orientado a generación y transformación de imágenes (text-to-image e image-to-image) con una estética anime/ilustración denominada "ohmyloven style". Lo publica el usuario AdwolfCzar en Hugging Face y su propósito es transferir ese estilo visual concreto a imágenes nuevas o a imágenes de entrada, incluyendo conversiones fuera de dominio (fotografía real, 3D CGI, voxel/Minecraft, pintura clásica).

El entrenamiento se realizó con la herramienta Fizgig (adaptador de entrenamiento con optimizador CAME e `int8_convrot`) sobre GPUs Modal H100, en dos fases: una `v1` de 5 épocas (3.205 pasos, CAME 5e-5, EMA 0.98) y una `v2_photo_boost` que retoma desde la época 5 y añade 3 épocas más (7.240 pasos totales, CAME 8e-5, EMA 0.95) con 50 pares fotorrealistas/CGI/pintura clásica adicionales, hasta 164 pares en total. El checkpoint recomendado es la época 8.

Su relevancia es acotada: se trata de un LoRA de nicho, sin descargas ni likes en el momento de la consulta, cuya utilidad depende por completo del modelo base MiniMax-H3-Image y de su integración en ComfyUI o Fizgig Studio. La model card documenta con detalle el flujo de inferencia recomendado (sampler LCM o Euler, 6 pasos, CFG 1.0, resoluciones 2K/4K) y advierte de una pérdida de fuerza del LoRA de aproximadamente el 15 % en ComfyUI si no se ajusta la configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MiniMax-H3-Image; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (tamaño del repositorio: 2,4 GB, repartido entre checkpoints de varias épocas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los prompts de la model card están en inglés y portugués) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoints por época, p. ej. `ohmyloven_h3_fizgig-000008.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base `MiniMaxAI/MiniMax-H3-Image` para modificar su comportamiento sin reentrenar los pesos completos. La model card no describe la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, VAE asociado), aunque menciona el uso de `ostris_h3_image_vae` para resoluciones 2K (4 MP) y 4K (16 MP), lo que indica que el pipeline es un modelo de difusión con VAE.

El entrenamiento se ejecutó en dos fases con Fizgig (adaptador de entrenamiento con optimizador CAME e `int8_convrot`) sobre Modal H100. La fase `v1` cubrió las épocas 1 a 5 con 3.205 pasos, tasa de aprendizaje CAME de 5e-5 y EMA de 0,98. La fase `v2_photo_boost` retomó desde la época 5 y añadió 3 épocas (7.240 pasos totales) con CAME 8e-5 y EMA 0,95, incorporando 50 pares fotorrealistas, live-action, 3D CGI y pintura clásica; el conjunto final suma 164 pares, con un 54 % de ejemplos de conversión. La model card incluye comparativas visuales de la evolución por épocas y un comparativo a tres bandas entre DiffSynth, AI Toolkit y Fizgig sobre la época 5 de `v1`.

## Capacidades

- Generación de imágenes text-to-image con el estilo "ohmyloven" mediante la palabra de activación `ohmyloven style`.
- Conversión image-to-image de estilo, incluyendo dominios fuera de distribución: fotografía real, live-action, 3D CGI, voxel/Minecraft y pintura clásica.
- Soporte del formato nativo de prompt en tres partes de MiniMax-H3-Image (identificar `<Picture 1>` como `<Subject 1>`, declarar qué preservar y sustituir explícitamente el estilo original), que según la model card produce el mayor salto de calidad en conversiones.
- Generación a resoluciones 2K (4 MP) y 4K (16 MP) con el VAE `ostris_h3_image_vae`.
- Control de fuerza de referencia mediante `Reference Strength` en Fizgig Studio (valor sugerido 0,75) o `Lora strength` en ComfyUI (valor sugerido 1,2).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo más allá de los prompts de ejemplo.

## Casos de uso

- Ilustración anime con estilo consistente: usar el LoRA con la palabra de activación `ohmyloven style` para generar ilustraciones 2K o 4K con una estética coherente en una serie de piezas, algo útil para portadas, banners o ilustraciones de blog.
- Conversión de fotografías a estilo ilustrado: aplicar image-to-image con el formato nativo de tres partes para transformar fotos reales en imágenes con el estilo ohmyloven, preservando sujeto y composición.
- Restyling de renders 3D y CGI: convertir renders de motores 3D o escenas voxel/Minecraft al estilo del LoRA, un caso que la model card documenta explícitamente como dominio fuera de distribución con prompts de conversión.
- Prototipado de dirección de arte: generar variantes rápidas a 6 pasos con sampler LCM y CFG 1.0 para explorar opciones visuales antes de producir la versión final a 4K.
- Integración en pipelines de ComfyUI: cargar el checkpoint de la época 8 con `LoraLoaderBypassModelOnly` (o `--disable-dynamic-vram`) para evitar la pérdida de fuerza del LoRA y encadenar nodos de upscale y VAE.
- Generación de fondos con chroma key: la model card incluye pruebas de T2I con fondo magenta para recorte, lo que permite producir fondos o elementos aislables para composición posterior.
- Experimentación en investigación sobre adaptadores de estilo: el repositorio conserva checkpoints de las épocas 1 a 8 y comparativas visuales, útil para estudiar la evolución del ajuste fino con CAME y EMA en LoRA de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, MMLU u otros) en la información disponible. La evaluación documentada en la model card es exclusivamente visual: hojas comparativas de la evolución por épocas (`eval/compare_epochs.jpg`), comparativa a tres bandas entre DiffSynth, AI Toolkit y Fizgig (`eval/sheet_4_3way_diffsynth_vs_aitk_vs_fizgig.jpg`), y para `v2_photo_boost` las hojas `eval_v2_photo_boost/compare_boost_epochs.jpg`, `sheet_ab_prompt_and_ref_strength.jpg` y `sheet_boost_t2i_and_chroma.jpg`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax-H3-Image y de la resolución (2K/4K), no solo del LoRA.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en H100 de Modal, pero no se indican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; la generación a 4K (16 MP) con un VAE dedicado sugiere requisitos elevados, pero no hay cifras confirmadas.
- Opciones de despliegue: ComfyUI (con `--disable-dynamic-vram` o el nodo `LoraLoaderBypassModelOnly`), Fizgig Studio (con `Reference Strength`), y entrenamiento con Fizgig, DiffSynth o AI Toolkit según el comparativo de la model card.
- Latencia y throughput: no disponibles; la model card recomienda 6 pasos con sampler LCM o Euler y CFG 1.0, lo que reduce el coste frente a configuraciones de más pasos, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ohmyloven-style-rush-h3-fizgig | LoRA sobre MiniMax-H3-Image | No disponible (repo 2,4 GB) | No disponible | Solo evaluación visual | No disponible | Hugging Face, 0 descargas, 0 likes |
| MiniMax-H3-Image (modelo base) | Modelo de difusión text-to-image | No disponible | No disponible | No disponible | No disponible | Hugging Face (MiniMaxAI) |
| LoRA de estilo alternativos sobre el mismo base | LoRA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos cuantitativos de otros LoRA comparables en la información proporcionada; la única comparación documentada es metodológica (DiffSynth frente a AI Toolkit frente a Fizgig) y visual, no de métricas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del LoRA ni la del modelo base, por lo que el uso comercial no puede asumirse sin verificar los términos de MiniMaxAI/MiniMax-H3-Image.
- Pérdida de fuerza del LoRA de aproximadamente el 15 % en ComfyUI si no se aplica `--disable-dynamic-vram`, se usa `LoraLoaderBypassModelOnly` o se eleva la fuerza a 1,15-1,25 (referencia al issue Comfy-Org/ComfyUI#17690).
- Dependencia total del modelo base: el LoRA no es autónomo y su comportamiento cambia con la versión o configuración de MiniMax-H3-Image.
- Evaluación únicamente visual: no hay métricas objetivas de fidelidad de estilo, calidad o sesgo.
- Riesgo de deriva en dominios fuera de distribución: la propia model card recomienda el formato nativo de tres partes para conversiones de foto real, CGI o voxel, lo que indica que los prompts cortos pueden degradar el resultado.
- Sesgos conocidos: no documentados; al tratarse de un estilo anime entrenado con un conjunto pequeño (164 pares), es probable la sobrerrepresentación de ciertos motivos, pero no hay datos confirmados.
- Idiomas: la model card está en portugués e inglés y no se documenta soporte multilingüe de prompts.
- Repositorio de nicho: 0 descargas y 0 likes en el momento de la consulta, sin garantía de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/AdwolfCzar/ohmyloven-style-rush-h3-fizgig
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Issue de ComfyUI sobre pérdida de fuerza del LoRA: https://github.com/Comfy-Org/ComfyUI/issues/17690
- Recursos visuales citados en la model card (rutas dentro del repositorio): `eval/compare_epochs.jpg`, `eval/sheet_4_3way_diffsynth_vs_aitk_vs_fizgig.jpg`, `eval_v2_photo_boost/compare_boost_epochs.jpg`, `eval_v2_photo_boost/sheet_ab_prompt_and_ref_strength.jpg`, `eval_v2_photo_boost/sheet_boost_t2i_and_chroma.jpg`
