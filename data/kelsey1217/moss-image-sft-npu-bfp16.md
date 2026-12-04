# Kelsey1217/MOSS-Image-SFT-NPU-BFP16

## Resumen

MOSS-Image-SFT-NPU-BFP16 es una conversión de pesos del modelo de generación de imágenes texto-a-imagen MOSS-Image-SFT (desarrollado por OpenMOSS Team) para su ejecución en las NPU XDNA 2 integradas en los procesadores AMD Ryzen AI 300. La conversión la firma el usuario Kelsey1217 y se distribuye a través del repositorio de Hugging Face con licencia Apache 2.0. No se trata de un modelo nuevo: es un empaquetado de pesos ya entrenados, recompuestos en formato BFP16 para que las matrices del transformer de denoising, del codificador de texto y del decodificador VAE puedan ejecutarse en la NPU en lugar de la GPU.

El paquete contiene tres componentes: el transformer de difusión de MOSS-Image-SFT, un codificador de texto Qwen3.5-9B (solo las partes de texto) y un decodificador VAE FLUX.2-small-decoder. En total suma 16.004.396.067 parámetros y unos 14,9 GiB repartidos en tres shards safetensors. La relevancia de esta conversión es que demuestra la viabilidad de ejecutar un pipeline de difusión de 16.000 millones de parámetros en hardware de consumo con NPU integrada, sin GPU dedicada, con tiempos de inferencia de aproximadamente 13 segundos por imagen de 1024 × 1024.

La advertencia principal es que estos pesos **no son utilizables todavía**: requieren una versión de VigenFlow con soporte de MOSS que aún no está publicada, no contienen programas de aplicación ni kernels NPU y no pueden cargarse como checkpoint de Diffusers o PyTorch. Es, por tanto, un artefacto preparatorio para un runtime futuro, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión texto-a-imagen: transformer de denoising MOSS-Image-SFT + codificador de texto Qwen3.5-9B + decodificador VAE FLUX.2-small-decoder |
| Parametros totales | 16.004.396.067 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP16 (block floating point de 16 bits) para matrices NPU; tensores CPU en precisión nativa no especificada |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en formato propietario `vgf-npu-weights-1` (3 shards, ~14,9 GiB, 954 ficheros empaquetados) |

## Arquitectura y entrenamiento

El modelo subyacente, MOSS-Image-SFT, es un modelo de difusión texto-a-imagen de la familia MOSS desarrollada por OpenMOSS Team. La arquitectura completa del pipeline combina un transformer de denoising (el componente generativo principal), un codificador de texto Qwen3.5-9B de Alibaba Cloud que transforma el prompt en embeddings, y un decodificador VAE basado en FLUX.2-small-decoder de Black Forest Labs que convierte el latente denoizado en píxeles. Esta conversión no entrena el modelo: solo transforma los pesos del checkpoint original (revisión `f972bd4b4b9e3852133cc5da954d87bc32cd8fb9` de OpenMOSS-Team/MOSS-Image-SFT) a un formato BFP16 apto para la NPU XDNA 2.

La innovación técnica del paquete es el empaquetado `vgf-npu-weights-1`: cada entrada de shard es un fichero completo almacenado como vector plano de bytes U8, nombrado por su ruta dentro de la carpeta del modelo. Esto permite al runtime VigenFlow desempaquetar y cargar directamente las matrices BFP16 en la NPU, manteniendo en CPU los tensores que no se benefician de la aceleración. El paquete incluye además los ficheros de licencia y un `Notice` con la atribución y los cambios realizados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución de 1024 × 1024 píxeles.
- Soporte de prompts en inglés y chino.
- Ejecución acelerada en NPU XDNA 2 (AMD Ryzen AI 300) con matrices en BFP16.
- Compatibilidad con LoRAs de destilación para reducir pasos de denoising: `turbo4` (4 pasos, CFG 1) y `dmd8` (8 pasos, CFG 1).
- Pipeline completo: codificación de texto, denoising y decodificación VAE.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imágenes.
- No dispone de modo thinking, visión, audio ni capacidades conversacionales.

## Casos de uso

- Generación de imágenes en portátiles con Ryzen AI 300 sin GPU dedicada: el pipeline completo cabe en el ecosistema CPU + NPU del procesador, con ~13 s por imagen de 1024 × 1024 usando el LoRA de 4 pasos, lo que permite prototipado local sin depender de la nube.
- Creación de ilustraciones y assets para aplicaciones en inglés o chino: el codificador Qwen3.5-9B comprende prompts en ambos idiomas, adecuado para equipos que trabajan con contenido bilingüe.
- Pruebas de concepto de inferencia en NPU para investigadores: sirve como referencia de conversión BFP16 y de empaquetado `vgf-npu-weights-1` para quienes quieran adaptar otros modelos de difusión a XDNA 2.
- Generación por lotes de imágenes de resolución media en entornos con restricciones de consumo energético: al ejecutarse en NPU integrada, el consumo es menor que el de una GPU dedicada, útil para granjas de generación de bajo presupuesto.
- Evaluación comparativa de calidad de imagen entre el checkpoint original y la conversión BFP16: permite medir la degradación introducida por la cuantización en block floating point.
- Integración futura en aplicaciones de escritorio o herramientas creativas para Windows/Linux sobre Ryzen AI, una vez exista la release de VigenFlow con soporte de MOSS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. Los únicos datos de rendimiento son los tiempos de inferencia medidos con una build de desarrollo en un AMD Ryzen AI 9 HX 370 (CPU + NPU XDNA 2) para una imagen de 1024 × 1024:

| LoRA | Pasos de denoising | CFG | Tiempo de inferencia aproximado |
|---|---:|---:|---:|
| MOSS-Image-SFT-4-steps (por defecto) | 4 | 1 | ~13 s |
| MOSS-Image-SFT-8-steps-dmd (opcional) | 8 | 1 | ~24 s |

Los tiempos cubren codificador de texto, denoising y decodificador VAE; excluyen carga, fusión de LoRA y setup, y varían con el tamaño de imagen y la configuración del sistema.

## Requisitos de hardware

- Hardware objetivo: procesadores AMD Ryzen AI 300-series con NPU XDNA 2 (probado en Ryzen AI 9 HX 370).
- Almacenamiento: ~14,9 GiB para los tres shards safetensors, más ~1,2 GB adicionales si VigenFlow descarga el LoRA en el primer uso.
- Memoria: no se especifica el consumo de RAM del sistema; el pipeline completo se reparte entre CPU y NPU.
- GPU dedicada: no necesaria; el diseño está pensado para ejecución en NPU integrada.
- Despliegue: exclusivamente mediante VigenFlow (runtime propietario del mismo autor), con descarga vía `prepare_base.exe --only moss_image_sft`.
- No compatible con vLLM, llama.cpp, Ollama, TGI ni Diffusers.
- Latencia: ~13 s (4 pasos) y ~24 s (8 pasos) por imagen de 1024 × 1024 en Ryzen AI 9 HX 370.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MOSS-Image-SFT-NPU-BFP16 (este) | 16,0 B | no disponible | Apache 2.0 | Pesos publicados, runtime pendiente | Solo NPU XDNA 2 vía VigenFlow |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible en la información | no disponible | Apache 2.0 | Checkpoint original | Modelo base, ejecutable en GPU convencional |
| FLUX.2-small-decoder | no disponible | no disponible | Apache 2.0 | Público | Solo el VAE, no es un modelo completo comparable |

No se dispone de datos de benchmarks que permitan comparar la calidad de MOSS-Image-SFT frente a alternativas de la misma categoría (por ejemplo, FLUX.1, SDXL o modelos de difusión similares), por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- **No utilizable todavía**: requiere una release de VigenFlow con soporte de MOSS que aún no existe; no puede cargarse como checkpoint de Diffusers o PyTorch.
- **No contiene código de aplicación ni programas NPU**: es solo un paquete de pesos; sin el runtime adecuado no genera imágenes.
- **Hardware restringido**: diseñado exclusivamente para NPU XDNA 2 de AMD Ryzen AI 300; no funciona en GPU NVIDIA, AMD Radeon ni CPU genérica.
- **Idiomas limitados**: solo inglés y chino; no hay soporte documentado de castellano.
- **Riesgo de sesgos**: al ser una conversión del modelo original, hereda los sesgos de los datos de entrenamiento de MOSS-Image-SFT, no documentados en esta ficha.
- **Alucinación visual**: como todo modelo generativo, puede producir imágenes incoherentes o no fieles al prompt, especialmente con prompts complejos.
- **Cuantización BFP16**: la conversión a block floating point puede introducir degradación de calidad respecto al checkpoint original; no se han publicado métricas que la cuantifiquen.
- **LoRAs no incluidas**: el paquete no contiene los LoRAs de destilación; VigenFlow los descarga de repositorios de terceros en el primer uso.
- **Licencia Apache 2.0**: permite uso comercial, pero deben conservarse los ficheros `LICENSE`, `LICENSE-Qwen3.5-9B` y `Notice` en cualquier copia, y respetarse las políticas de uso del decodificador FLUX.2-small-decoder.
- **Conversión independiente**: no es un producto oficial de OpenMOSS Team, Alibaba Cloud ni Black Forest Labs, y no está avalada por ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kelsey1217/MOSS-Image-SFT-NPU-BFP16
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Runtime VigenFlow: https://github.com/jia1217/vigenflow
- Codificador de texto Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Decodificador VAE FLUX.2-small-decoder: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- LoRA de 4 pasos (akhaliq): https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- LoRA de 8 pasos DMD (lodestones): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
