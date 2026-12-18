# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp es una cuantización híbrida de 3 bits para Apple Silicon (formato MLX, motor oMLX/Splash) derivada de la familia Qwen4-35B-A3B, un modelo MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones activos. El autor, CreeJee, construye el modelo mediante un merge en un solo paso de cuatro componentes: la base `ukisai/Swift-Qwen4-35B-A3B`, la cuantización `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`, y dos LoRA de corrección (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`). El resultado es una build orientada a Macs con memoria unificada de 16–24 GB.

Su relevancia radica en la combinación de tres técnicas: cuantización selectiva (expertos MoE en 3 bits, tronco de atención y `lm_head` en 8 bits), decodificación especulativa con `DFlash2` y `MTP` (multi-token prediction), y offload del módulo PLE (N-gram) a SSD, que reduce la memoria residente a aproximadamente 17,1 GiB frente a los 29,1 GiB en disco. Además, incorpora soporte de visión y pipeline `image-text-to-text`, lo que la convierte en una opción poco habitual para inferencia multimodal local en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con módulo PLE (N-gram) y atención/GDN; base Qwen4 |
| Parametros totales | 35.000 millones (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3.000 millones (A3B, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e-mtp: expertos MoE en 3 bits, tronco y `lm_head` en 8 bits (`group_size=64`), PLE en 4 bits (`group_size=32`) |
| Idiomas soportados | no disponibles (etiquetas: `korean`, `multilingual-fix`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~29,1 GiB en disco) |
| Libreria / motor | MLX, oMLX / Splash |
| Memoria residente | ~17,1 GiB con `qwen4_ple_ssd_offload: true` |
| Decodificacion especulativa | DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) + MTP (1207) |
| Pipeline | image-text-to-text (visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token. Sobre esa base, el autor aplica dos LoRA de corrección —una para fuga de lenguaje (`langleak-fix`) y otra multilingüe (`Multilingual-Fix`)— y las fusiona en FP32 junto con el tronco en BF16 de `ukisai/Swift-Qwen4-35B-A3B`. El merge afecta a 573 claves repartidas en 191 módulos (190 pesos de atención/GDN del tronco más `lm_head`), con 2.114 claves no objetivo verificadas como idénticas byte a byte. La verificación estática reporta `trunk_q8_min_cos = 0.999943` y `mlx_trunk_min_cos = 0.999883`, lo que indica una fidelidad alta respecto al modelo original.

La innovación técnica principal es la cuantización híbrida `oQ3e-mtp`: los expertos enrutados se comprimen a 3 bits mientras el tronco de atención y la cabeza de salida permanecen en 8 bits, preservando calidad en las capas críticas. El módulo PLE (N-gram) se cuantiza a 4 bits con `group_size=32` y puede descargarse a SSD, reduciendo la memoria residente. El modelo admite además decodificación especulativa con DFlash2 y MTP, y una variante de modo pensamiento/agente con parámetros de muestreo diferenciados (`temperature=0.75`, `top_p=0.90`, `top_k=20` en thinking; `temperature=0.70`, `top_p=0.80`, `top_k=20` en non-thinking). No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y modo pensamiento (thinking mode) con parámetros de muestreo específicos.
- Capacidades de visión e imagen-texto (pipeline `image-text-to-text`).
- Soporte multilingüe con correcciones específicas (etiqueta `korean`, `multilingual-fix`).
- Modo agente y razonamiento multi-paso (etiqueta `agent` en la matriz de variantes).
- Decodificación especulativa con DFlash2 y MTP para acelerar la generación.
- Compatibilidad con `trust_remote_code` en oMLX/Splash.
- No se documenta explícitamente tool calling o function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 16–24 GB de memoria unificada con el offload del PLE, lo que permite ejecutar un MoE de 35B en un MacBook Pro sin GPU dedicada, gestionando conversaciones multi-turno con contexto razonable.
- Análisis de imágenes en local: al soportar `image-text-to-text`, puede describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Generación de código asistida en el editor: con 3B parámetros activos y decodificación especulativa, ofrece latencia baja para autocompletado y explicación de código en un flujo de desarrollo local.
- Traducción y corrección multilingüe: las LoRA `Multilingual-Fix` y `langleak-fix` están orientadas a reducir mezcla de idiomas y fugas de lenguaje, adecuadas para tareas de traducción o redacción en varios idiomas con control de idioma de salida.
- Agentes de razonamiento multi-paso: el modo agente con thinking mode permite descomponer tareas en pasos intermedios, útil para planificación y resolución de problemas en local.
- Prototipado de investigación en alineación: la familia incluye una pista "Heretic" no censurada para investigación creativa y de alineación, aunque esta build concreta es la versión estándar.
- Despliegue en Apple Silicon con Splash: `splash serve` con `--kv-format int8` permite servir el modelo como API local para integrarlo en pipelines de pruebas o demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de fidelidad reportada es la verificación estática del merge: `trunk_q8_min_cos = 0.999943`, `mlx_trunk_min_cos = 0.999883`, 573 claves parcheadas en 191 módulos y 2.114 claves no objetivo idénticas byte a byte.

## Requisitos de hardware

- VRAM/memoria residente estimada: ~17,1 GiB con `qwen4_ple_ssd_offload: true`; ~29,1 GiB en disco (7 shards).
- Hardware objetivo: Macs con 16–24 GB de memoria unificada (recomendado); la matriz del autor cubre desde 16 GB hasta 64 GB+ según variante.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no está pensado para CUDA en esta build (existen variantes Basalt para `sm_120` CUDA).
- Cabe en GPU consumer: sí, en Macs de 16–24 GB; en GPUs NVIDIA consumer requeriría las variantes GGUF o Basalt, no esta build MLX.
- Opciones de despliegue: oMLX / Splash (`splash serve ... --kv-format int8`), con `trust_remote_code: true` y decodificación especulativa `RadixArk/Qwen4-35B-A3B-Dflash2`.
- Latencia y throughput: no disponibles; se recomienda activar DFlash2 + MTP para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp (este) | 35B totales / 3B activos | no disponible | MLX 3-bit híbrido | Apache 2.0 | Hugging Face, 117 descargas |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B / 3B | no disponible | MLX 6-bit | Apache 2.0 | Hugging Face (misma familia) |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B / 3B | no disponible | GGUF IQ2_S..IQ3_S | Apache 2.0 | Hugging Face (misma familia) |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt | 35B / 3B | no disponible | NVFP4 / MXFP8 / IQ3 | Apache 2.0 | Hugging Face (misma familia) |

Las alternativas directas son las otras variantes de la misma familia (oQ4e, oQ6e, oQ8e, GGUF, Strata, Basalt), que difieren en cuantización y motor de inferencia. No se dispone de datos de benchmarks para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el tamaño real de pesos y la VRAM deben inferirse de la información de shards (~29,1 GiB en disco, ~17,1 GiB residente), no del nombre.
- La cuantización a 3 bits en expertos puede degradar calidad respecto a la versión BF16; la verificación de coseno solo cubre el tronco y `lm_head`, no los expertos.
- Requiere `trust_remote_code: true`, lo que implica ejecutar código del repositorio; revisar antes de usar en producción.
- Depende de Apple Silicon y del motor oMLX/Splash; no es portable a CUDA sin usar otra variante.
- El offload del PLE a SSD introduce latencia dependiente del almacenamiento; en Macs con 16 GB puede ser el cuello de botella.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Idiomas soportados no disponibles; las etiquetas sugieren coreano y multilingüe, pero no se detalla la cobertura.
- Licencia Apache 2.0 permite uso comercial, pero las LoRA base y el modelo original pueden tener condiciones adicionales que conviene verificar.
- La longitud de contexto no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización base MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante 4-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante 6-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante 8-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt (CUDA): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
