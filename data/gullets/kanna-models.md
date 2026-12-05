# gullets/kanna-models

## Resumen

Project Kanna es un repositorio que agrupa los pesos de un conjunto de modelos preentrenados para traduccion y lectura de manga en local, pensado para su ejecucion en dispositivos iOS y macOS. No se trata de un unico modelo, sino de un hub de seis artefactos que cubren el pipeline completo: deteccion de globos y texto (DBNet), OCR de manga japones (Manga OCR), borrado e inpainting de globos (LaMa), traduccion neuronal (NLLB-200 distilled 600M) y localizacion dialogica con un LLM (Qwen2.5-3B-Instruct en GGUF q4_k_m). Lo desarrolla el usuario gullets y se distribuye con licencia mixta.

La relevancia actual radica en su enfoque on-device: permite traducir manga sin conexion ni envio de imagenes a servicios externos, algo critico por privacidad y por latencia en dispositivos moviles. El repositorio incluye formatos CoreML y GGUF, lo que facilita el despliegue en Apple Silicon y en runtimes de inferencia locales. El parametro total reportado en safetensors (3.397.103.616) corresponde al agregado de los pesos, no a un unico transformer.

Es un proyecto de integracion y redistribucion mas que de entrenamiento propio: los pesos proceden de mayocream (Koharu y LaMa Manga), kha-white (Manga OCR), Meta AI (NLLB-200) y Alibaba Cloud Qwen (Qwen2.5-3B-Instruct). Por tanto, las capacidades y limitaciones heredan las de cada componente original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: DBNet (deteccion de layout), Manga OCR (ViT/encoder-decodificador), LaMa (inpainting generativo), NLLB-200 (transformer encoder-decoder), Qwen2.5 (transformer decoder-only) |
| Parametros totales | 3.397.103.616 (agregado safetensors) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible para el conjunto; Qwen2.5-3B-Instruct soporta contexto largo segun su model card original (no confirmado en este repo) |
| Tipos de cuantizacion | GGUF q4_k_m para el LLM; safetensors en precision original para el resto; CoreML para despliegue Apple |
| Idiomas soportados | no disponible de forma explicita; NLLB-200 cubre multitud de idiomas, Manga OCR esta especializado en japones |
| Licencia | mixta (mixed-open-source): Apache 2.0, MIT, CC BY-NC 4.0 y Qwen Research License |
| Formato de pesos | safetensors, GGUF, .bin, CoreML, sentencepiece |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo, sino que compone un pipeline de inferencia. DBNet detecta globos y regiones de texto; Manga OCR extrae el texto japones en orientacion vertical y horizontal; LaMa elimina el texto original mediante inpainting; NLLB-200-distilled-600M traduce; y Qwen2.5-3B-Instruct, cuantizado a q4_k_m, realiza la localizacion dialogica y el ajuste de registro. Cada componente conserva la arquitectura y el entrenamiento de su origen: DBNet es una red de segmentacion basada en diferenciacion binaria; Manga OCR es un modelo vision-lenguaje especializado; LaMa es un modelo generativo de inpainting; NLLB-200 es un transformer encoder-decoder multilingue destilado; Qwen2.5 es un decoder-only con alineamiento por instrucciones.

No se documentan en este repositorio el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para los componentes; esos datos pertenecen a las model cards originales. La innovacion practica es la integracion: empaquetado en CoreML y GGUF para ejecucion offline en iOS/macOS, con un tokenizer sentencepiece compartido para NLLB.

## Capacidades

- Deteccion de layout de globos y regiones de texto en paginas de manga.
- OCR de japones en texto vertical y horizontal.
- Borrado neuronal de texto e inpainting de globos para reinsercion de traduccion.
- Traduccion neuronal multilingue offline mediante NLLB-200.
- Localizacion dialogica y ajuste de tono con un LLM de 3B parametros.
- Ejecucion completamente offline en dispositivos Apple.
- Soporte de pipeline de traduccion de extremo a extremo.
- No se documenta soporte de tool calling, agentes ni vision general fuera del dominio manga.

## Casos de uso

- Lectura de manga en japones en iPhone o iPad sin conexion: el pipeline detecta, extrae, traduce e inpinta los globos en local, preservando la privacidad del usuario.
- Aplicaciones de traduccion de comics para investigadores: permite procesar corpus de manga de forma reproducible y offline, sin enviar imagenes a APIs externas.
- Herramientas de accesibilidad: superpone traducciones en tiempo real sobre paginas escaneadas para lectores que no dominan el japones.
- Archivado y catalogacion: el OCR y la deteccion de layout permiten indexar texto de colecciones de manga para busqueda posterior.
- Prototipado de suites de lectura: sirve como base para integrar traduccion en apps de lectura existentes en macOS mediante CoreML.
- Investigacion en OCR de manga: los pesos de Manga OCR y DBNet pueden evaluarse de forma aislada en tareas de deteccion y reconocimiento.
- Localizacion de dialogos: el LLM Qwen2.5-3B ajusta el registro de la traduccion para que suene natural en castellano u otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el LLM en q4_k_m ronda los 2 GB; el conjunto completo en safetensors ocupa 5.8 GB en disco.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) para CoreML; GPU NVIDIA para variantes GGUF del LLM.
- Cabe en GPU de consumo: si, el LLM cuantizado cabe en GPUs con 4-6 GB de VRAM; el pipeline completo requiere mas memoria si se cargan todos los componentes a la vez.
- Opciones de despliegue: CoreML en iOS/macOS, llama.cpp u Ollama para el GGUF, y runtimes propios para los safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gullets/kanna-models | 3.397.103.616 (agregado) | no disponible | Pipeline manga on-device | Mixta | Hugging Face |
| mayocream/koharu-layout-highres | no disponible | no disponible | Deteccion de layout manga | Apache 2.0 | Hugging Face |
| kha-white/manga-ocr-base | no disponible | no disponible | OCR de manga japones | Apache 2.0 | Hugging Face |
| facebook/nllb-200-distilled-600M | 600M | no disponible | Traduccion multilingue | CC BY-NC 4.0 | Hugging Face |

## Limitaciones y advertencias

- La licencia es mixta y varios componentes (NLLB-200 y Qwen2.5) tienen restricciones no comerciales o de investigacion; el uso comercial requiere revision legal componente a componente.
- NLLB-200-distilled-600M esta bajo CC BY-NC 4.0, lo que impide uso comercial directo.
- Qwen2.5-3B-Instruct se rige por la Qwen Research License, con condiciones especificas.
- El OCR esta especializado en japones; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en la traduccion y en la localizacion dialogica del LLM.
- El inpainting puede dejar artefactos visibles en globos complejos.
- No se documentan sesgos especificos; hereda los de los modelos originales.
- La informacion de contexto y de idiomas del conjunto no esta disponible en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gullets/kanna-models
- Koharu Layout Detector: https://huggingface.co/mayocream/koharu-layout-highres
- Manga OCR: https://huggingface.co/kha-white/manga-ocr-base
- Manga OCR AR experimental: https://huggingface.co/muscgab/manga-ocr-ar-experimental
- LaMa Manga: https://huggingface.co/mayocream/lama-manga
- NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/raw/main/LICENSE
- Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- MIT: https://opensource.org/licenses/MIT
- CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
