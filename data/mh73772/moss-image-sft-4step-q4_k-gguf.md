# mh73772/MOSS-Image-SFT-4step-Q4_K-GGUF

## Resumen

MOSS-Image-SFT-4step-Q4_K-GGUF es una conversión a GGUF Q4_K del modelo de difusión de texto a imagen MOSS-Image SFT de OpenMOSS-Team, con el LoRA de destilación a 4 pasos de akhaliq ya fusionado en los pesos. El resultado es un único archivo de 3,3 GB que se ejecuta en stable-diffusion.cpp sin necesidad de aplicar LoRA en tiempo de inferencia, pensado para generación de imágenes rápida (4 pasos) en hardware modesto.

La ficha corresponde a un repositorio no oficial publicado por el usuario mh73772 el 29 de diciembre de 2026, con licencia Apache 2.0 y cero descargas registradas. Los pesos completos del modelo base suman aproximadamente 5.082 millones de parámetros. La cuantización Q4_K se aplica a las 168 matrices `layers.N.proj.*` del transformer de difusión, manteniendo en BF16 el resto de tensores (cabezas y modulaciones).

Su relevancia práctica es la combinación de destilación a 4 pasos (CFG 1) con cuantización de 4 bits: reduce drásticamente el coste de muestreo y el tamaño en disco, a costa de requerir el codificador de texto Qwen3.5-9B y el VAE de FLUX.2 como componentes externos, lo que condiciona el presupuesto de memoria total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (text-to-image), base MOSS-Image SFT con LoRA de destilacion a 4 pasos fusionado |
| Parametros totales | 5.082.308.624 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (text-to-image; ventana del codificador no especificada) |
| Tipos de cuantizacion | Q4_K en las 168 matrices `layers.N.proj.*`; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`moss4-q4k.gguf`, 3,3 GB de repo) |

Datos adicionales de la model card:

| Elemento | Valor |
|---|---|
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| LoRA de destilacion | akhaliq/MOSS-Image-SFT-4-steps (`v2.0`, multiplicador 1.0) |
| Codificador de texto | Qwen3.5-9B (en el ejemplo, cuantizado Q4_K_M) |
| VAE | FLUX.2 (`flux2-vae.safetensors`) |
| Herramienta de ejecucion | stable-diffusion.cpp (`sd-cli`) |
| SHA-256 de `moss4-q4k.gguf` | `9807ed934cc6114c0498e71b900dc58b605687a470a3194d798c8a2c67874ef2` |
| Resolucion de ejemplo | 768 x 768 |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para texto a imagen derivado de MOSS-Image SFT. Sobre el checkpoint base en BF16 se fusiona el LoRA de destilación a 4 pasos `moss_image_sft_4step_v2.0.safetensors` con multiplicador 1,0 y se convierte todo el conjunto en F32 antes de cuantizar. La cuantización se realizó con stable-diffusion.cpp en el commit `400a530` mediante `sd-cli -M convert --diffusion-model ... --type q4_K`, con reglas de tipo que conservan en BF16 `final_linear_video`, `shared_block_modulation` y `video_head_modulation`.

El proceso de conversión aplica 756 tensores de LoRA; la propia model card advierte de que debe usarse `--diffusion-model` (no `-m`), porque con `-m` la conversión se completa sin aplicar el LoRA y el log debe confirmar `(756 / 756) LoRA tensors have been applied`. No se documentan en el repositorio el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de indicaciones textuales (pipeline text-to-image), con muestreo en 4 pasos, CFG 1, método Euler y scheduler discreto.
- Destilación de pasos integrada en los pesos: no requiere cargar un LoRA en tiempo de ejecución.
- Inferencia en CPU y GPU mediante stable-diffusion.cpp, formato GGUF.
- Resolución de salida configurable (el ejemplo de la model card usa 768 x 768); no se documentan límites máximos.
- Codificación textual mediante Qwen3.5-9B y decodificación con el VAE de FLUX.2.
- No se documentan tool calling, modo razonamiento, agentes, visión de entrada ni soporte multilingüe explicito.

## Casos de uso

- Prototipado de generación de imágenes en equipos con una sola GPU de consumo: al ocupar 3,3 GB el archivo GGUF y muestrear en 4 pasos, permite iterar indicaciones en segundos sin infraestructura dedicada.
- Integración en aplicaciones de escritorio o scripts en local con stable-diffusion.cpp: el binario `sd-cli` se invoca desde línea de comandos y no exige stack de Python ni CUDA obligatorio.
- Generación de recursos gráficos por lotes en pipelines internos: la combinación de 4 pasos y CFG 1 reduce el coste por imagen frente a modelos que requieren 20-50 pasos y guidance dual.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia para medir la degradación de calidad de Q4_K frente al BF16 original de Comfy-Org/MOSS-Image.
- Escenarios con memoria GPU limitada o solo CPU: GGUF con Q4_K sobre transformer de difusión permite ejecutar el sampler en entornos donde cargar un checkpoint BF16 (del orden de 10 GB) no es viable.
- Base para investigaciones sobre destilación de pasos: al estar documentado el comando exacto de fusión de LoRA y cuantización, se puede reproducir y extender el proceso a otros factores de cuantización o LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inversion: alrededor de 3,3 GB para el transformer cuantizado en disco, más el codificador Qwen3.5-9B (en Q4_K_M, aproximadamente 5-6 GB de pesos, según orden de magnitud habitual; el repositorio no da la cifra exacta) y el VAE de FLUX.2. El presupuesto total de memoria depende en gran medida del codificador de texto.
- Prefijo de ejemplo para 768 x 768: `--diffusion-model moss4-q4k.gguf --llm Qwen3.5-9B-Q4_K_M.gguf --vae flux2-vae.safetensors --tokenizer tokenizer.json --steps 4 --cfg-scale 1 --sampling-method euler --scheduler discrete`.
- El repositorio no publica listas de GPU validadas (A100, H100, RTX 4090, etc.).
- Puede ejecutarse en consumer GPU siempre que quepa el codificador de texto cuantizado; con Qwen3.5-9B en Q4_K_M es necesario cuantificarlo para encajar en tarjetas de 8-12 GB.
- Opciones de despliegue documentadas: stable-diffusion.cpp (`sd-cli`, commit de referencia `400a530`). No se mencionan vLLM, Ollama ni TGI, que no aplican a un transformer de difusión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mh73772/MOSS-Image-SFT-4step-Q4_K-GGUF | 5.082 M (completos) | no disponible | GGUF Q4_K | Apache 2.0 | Conversión no oficial, 4 pasos, LoRA fusionado |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible en esta busqueda | no disponible | safetensors | no disponible en esta busqueda | Modelo base oficial sin destilación a 4 pasos |
| akhaliq/MOSS-Image-SFT-4-steps | no disponible en esta busqueda | no disponible | safetensors | no disponible en esta busqueda | LoRA de destilación a 4 pasos; requiere aplicarlo en tiempo de ejecución |
| Comfy-Org/MOSS-Image | no disponible en esta busqueda | no disponible | safetensors (BF16) | no disponible en esta busqueda | Paquete para ComfyUI del modelo base |

No se han encontrado en la información proporcionada modelos comparables de otros desarrolladores; la comparativa se limita a las variantes del mismo MOSS-Image.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor lo declara explícitamente ("unofficial modified version"), por lo que no hay garantía de soporte del equipo OpenMOSS.
- La cuantización Q4_K sobre las 168 matrices del transformer puede degradar la fidelidad frente al BF16 original; no se publican comparativas perceptuales ni métricas.
- El proceso de conversión es sensible a los argumentos: usar `-m` en lugar de `--diffusion-model` provoca que el LoRA no se aplique aunque la conversión termine correctamente; el log debe mostrar `(756 / 756) LoRA tensors have been applied`.
- Requiere tres componentes externos (Qwen3.5-9B, su `tokenizer.json` y el VAE de FLUX.2) que no vienen incluidos en el repositorio, con su propia licencia y requisitos de memoria.
- No se documentan sesgos, limitaciones de idioma ni evaluaciones de seguridad del modelo.
- La licencia Apache 2.0 se declara para este repositorio, pero la de los modelos base (MOSS-Image SFT, Qwen3.5-9B, VAE de FLUX.2) no se detalla en la información disponible y debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- Sin resultados de benchmarks, no es posible cuantificar la calidad de generación frente a alternativas.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/mh73772/MOSS-Image-SFT-4step-Q4_K-GGUF)
- [Modelo base: OpenMOSS-Team/MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT)
- [LoRA de destilación: akhaliq/MOSS-Image-SFT-4-steps](https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps)
- [Comfy-Org/MOSS-Image](https://huggingface.co/Comfy-Org/MOSS-Image)
- [stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp)
