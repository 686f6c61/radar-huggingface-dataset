# Jugan1996/LTX-2.5-22B-WarpBit-T2.5

## Resumen

LTX-2.5-22B-WarpBit-T2.5 es una versión cuantizada del modelo de difusión LTX-2.5, un transformer DiT (Diffusion Transformer) conjunto de audio y vídeo de 22 000 millones de parámetros desarrollado originalmente por Lightricks. La cuantización la firma el usuario Jugan1996 (Lishu Technologies) mediante su runtime WarpBit v0.6, en su variante `v6_f2_x10`. El modelo resuelve un problema muy concreto: el checkpoint original en BF16 ocupa 39,13 GiB y no cabe en GPUs de consumo, mientras que esta versión lo reduce a 7,07 GiB (factor de compresión 5,53×) manteniendo la arquitectura completa de 48 bloques.

La innovación principal es que la cuantización es 100 % data-free (zero-calibration, zero-distillation): no requiere dataset de calibración ni modelo profesor. Se aplica a 1442 capas lineales (97,77 % de cobertura de parámetros) a una precisión efectiva de 2,25 bits, con anclas de trayectoria `F2-FastReg-v3` y `H4-Chirp` en las capas puente entre audio y vídeo.

Es relevante porque permite ejecutar un modelo de generación conjunta de audio y vídeo de 22B en una GPU de 8 GB (RTX 3060), con 6,48 GiB residentes y 7,16 GiB de pico, generando clips de 768×512 a 49 fotogramas a 4,32 s por pasada en modo Full-Turbo. La ficha se basa únicamente en la información de la model card del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) conjunto audio+vídeo, 48 bloques |
| Parámetros totales | 22 000 millones (22B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | WarpBit v0.6 `v6_f2_x10`, 2,25 bits efectivos, data-free; variante H4 a 4,125 bits en repo separado |
| Idiomas soportados | en, zh |
| Licencia | other (hereda la Lightricks LTX-2 Community License); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | safetensors / diffusers (carga mediante runtime WarpBit) |

## Arquitectura y entrenamiento

El modelo base es LTX-2.5 de Lightricks, un Diffusion Transformer que genera de forma conjunta audio y vídeo. La variante WarpBit conserva los 48 bloques conjuntos y aplica cuantización post-entrenamiento a 1442 capas lineales (1346 en el DiT y conectores), cubriendo el 97,77 % de los parámetros. No se ha reentrenado ni destilado nada: la cuantización es completamente data-free, con anclas de trayectoria `F2-FastReg-v3` y `H4-Chirp` aplicadas específicamente en las capas puente cross-modal entre audio y vídeo.

El runtime WarpBit incluye kernels CUDA propios y un modo Full-Turbo que combina acumulación en FP16 con SageAttention (`SageAttn`), logrando una aceleración de 1,10× frente al modo BF16-opt (4,32 s/pass frente a 4,78 s/pass). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución 768×512 y 49 fotogramas por clip.
- Generación conjunta de audio y vídeo en una sola pasada (pipeline audio-video).
- Soporte multilingüe limitado a inglés y chino.
- Ejecución en GPUs de consumo de 8 GB sin offload a CPU.
- Modo Full-Turbo con FP16-acc + SageAttention para mayor velocidad.
- Compatibilidad con la librería diffusers mediante `LTX2VideoTransformer3DModel`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni visión general (más allá de la generación de vídeo).

## Casos de uso

- Generación de clips cortos en estaciones de trabajo con GPU de 8 GB: el modelo cabe en 7,16 GiB de pico, por lo que un usuario con RTX 3060 puede generar vídeo con audio sin recurrir a la nube.
- Prototipado rápido de contenido audiovisual: a 4,32 s por pasada en Full-Turbo, permite iterar sobre prompts y semillas en cuestión de segundos para explorar variaciones creativas.
- Investigación en cuantización extrema: sirve como referencia reproducible de cuantización data-free a 2,25 bits sobre un DiT de 22B, útil para estudiar el impacto en calidad frente a la variante H4 de 4,125 bits.
- Demos y pruebas de concepto en hardware modesto: al no requerir offload, se puede desplegar en portátiles gaming o equipos de laboratorio con una sola GPU consumer.
- Evaluación comparativa de calidad audio-vídeo: permite medir la degradación introducida por la cuantización frente al checkpoint BF16 original (que requiere GPUs de 24 GB o superiores).
- Integración en pipelines de diffusers: al cargarse como `LTX2VideoTransformer3DModel`, se puede insertar en flujos existentes de generación de vídeo basados en esa librería.
- Educación y divulgación: ejemplo práctico de cómo técnicas de compresión post-entrenamiento habilitan modelos grandes en hardware asequible.

## Benchmarks y rendimiento

Datos de telemetría publicados en la model card para una RTX 3060 de 12 GB, resolución 768×512 y 49 fotogramas:

| Métrica | BF16 original (39,13 GiB) | WarpBit-H4 (4,125 b/w) | WarpBit-T2.5 (esta build) |
|---|---|---|---|
| Tamaño del checkpoint | 39,13 GiB | 10,742 GiB (3,64×) | 7,071 GiB (5,53×) |
| VRAM residente / pico (RTX 3060) | OOM | ~10,1 GiB | 6,48 GiB / 7,16 GiB |
| Pasada única BF16-opt | OOM | no disponible | 4,78 s/pass |
| Full-Turbo (FP16-acc + SageAttn) | OOM | no disponible | 4,32 s/pass (1,10×) |
| Capas cuantizadas / cobertura | — | 1442 (97,77 %) | 1442 (97,77 %) |
| Calibración / destilación | — | ninguna (data-free) | ninguna (data-free) |

No se han publicado en la información disponible resultados de benchmarks de calidad (FVD, CLIP score, métricas de audio) frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: 6,48 GiB residentes y 7,16 GiB de pico en RTX 3060 12 GB; cabe en GPUs de 8 GB sin offload.
- GPU recomendadas: RTX 3060 12 GB (verificada), cualquier GPU consumer con 8 GB o más; en GPUs de 24 GB o más se puede usar la variante H4 de mayor precisión.
- Cabe en GPU consumer: sí, en RTX 3060 y modelos con al menos 8 GB.
- Opciones de despliegue: runtime WarpBit (clonado desde GitHub, `pip install -e .`), integración con diffusers mediante `LTX2VideoTransformer3DModel`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT de difusión).
- Latencia y throughput: 4,32 s/pass en Full-Turbo y 4,78 s/pass en BF16-opt para 768×512×49f en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM pico (RTX 3060) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-22B-WarpBit-T2.5 (esta ficha) | 22B | no disponible | 7,16 GiB | other (LTX-2 Community) | Hugging Face, ModelScope |
| LTX-2.5-22B-WarpBit-H4 | 22B | no disponible | ~10,1 GiB | other (LTX-2 Community) | Hugging Face |
| LTX-2.5 (BF16 original, comfyicu) | 22B | no disponible | OOM en 12 GB | Lightricks LTX-2 Community | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos de generación audio-vídeo de la competencia (por ejemplo, Veo, Sora u otros DiT abiertos), por lo que no se incluyen datos que no estén verificados.

## Limitaciones y advertencias

- La cuantización a 2,25 bits introduce degradación de calidad frente al BF16 original; la model card no publica métricas objetivas de calidad, solo el RMSE de la variante H4 (10,108 %).
- Idiomas limitados a inglés y chino; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación visual y auditiva inherente a los modelos generativos: el contenido generado puede no corresponder fielmente al prompt.
- Licencia "other": los pesos heredan la Lightricks LTX-2 Community License, con posibles restricciones para uso comercial que deben revisarse antes de producción.
- El runtime WarpBit está dual-licenciado bajo AGPL-3.0 o licencia comercial de pago (contacto: founder@lishudijun.com); el uso comercial del runtime requiere licencia específica.
- Dependencia de kernels CUDA propios y de un fork del runtime: no es un checkpoint estándar cargable directamente con diffusers sin WarpBit.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificados.
- No se documentan límites de contexto, número máximo de fotogramas ni resolución máxima más allá del caso verificado (768×512×49f).

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/LTX-2.5-22B-WarpBit-T2.5
- Modelo base: https://huggingface.co/comfyicu/LTX-2.5
- Variante H4: https://huggingface.co/Jugan1996/LTX-2.5-22B-WarpBit-H4
- GitHub del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentación de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/LTX-2.5-22B-WarpBit-T2.5
