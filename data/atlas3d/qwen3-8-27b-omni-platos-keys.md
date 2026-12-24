# Atlas3D/Qwen3.8-27B-Omni-Platos-Keys

## Resumen

Qwen3.8-27B-Omni-Platos-Keys es un paquete de pesos publicado por Atlas 3D bajo licencia Apache-2.0 que contiene siete proyecciones lineales en formato `.safetensors` diseñadas para conectarse a un tronco LLM `Qwen3.8-27B` congelado y condicionar así decodificadores multimodales externos: MiniMax-H3 (vídeo y audio), M-A-P YuE2-3B (música simbólica), Qwen3-TTS (voz) y Qwen-Image-2.1 (imagen). No es un modelo autónomo: es un conjunto de claves de proyección que se cargan junto a un checkpoint del modelo base y al decodificador destino correspondiente mediante el runtime `atlas-ingine`.

La motivación es reutilizar un único tronco de 27B parámetros para alimentar varios decodificadores generativos sin cargar los codificadores de texto pesados de cada modelo destino, usando proyecciones lineales compactas de entre 50 MiB y 200 MiB por fichero. El repositorio completo ocupa 0,90 GB e incluye dos controles negativos cuarentenados en `research_controls_do_not_use/`.

Es relevante como ejemplo de "injerto" multimodal sin entrenamiento por gradiente (ajuste cerrado en FP64 sobre un donante NVFP4), pero su utilidad práctica está limitada: no incluye pesos del modelo base ni de los decodificadores, la fidelidad al transferir desde el donante NVFP4 a otros checkpoints no está verificada y algunas de las claves presentan fallos declarados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyecciones lineales sobre tronco transformer Qwen3.8-27B (no es un modelo completo) |
| Parametros totales | No disponible (pesos: 0,90 GB en 7 ficheros safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | Matrices de proyeccion en F16; bias y embeddings auxiliares en F32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (solo para los pesos de proyeccion; los decodificadores destino tienen licencias propias) |
| Formato de pesos | safetensors (7 ficheros) + MANIFEST.sha256.json |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: consiste en proyecciones lineales ajustadas de forma cerrada en FP64 que mapean las activaciones de un tronco `Qwen3.8-27B-NVFP4` congelado hacia capas concretas de codificadores de destino fijados por revisión. Las matrices tienen formas como `[20480, 5120]`, `[5120, 5120]`, `[20480, 4096]` y `[20480, 2048]` (claves `W_yue2`, `W_inst`, `W_text`), con sesgos y embeddings auxiliares en F32 para YuE2 y Qwen3-TTS. El entrenamiento por gradiente es nulo ("zero-gradient"): todo el ajuste es un problema de mínimos cuadrados resuelto en precisión doble.

Los destinos están anclados a revisiones específicas: `qwen3vl_32b_minimax_h3_int8_convrot_layer50` para MiniMax-H3, `Qwen/Qwen-Image-2.1` en el commit `d26bb612...` (capa 36) y `YuE2-3B`. El protocolo completo se documenta en `PAPER.md` del repositorio `Atlas3DSS/atlas-ingine`. Dos ficheros `B0` de control negativo barajado se incluyen en `research_controls_do_not_use/` y no deben cargarse en producción.

## Capacidades

- Condicionamiento de un decodificador de imagen (Qwen-Image-2.1) a partir de representaciones de un tronco Qwen3.8-27B.
- Condicionamiento de un decodificador de vídeo y audio (MiniMax-H3) en la capa 50 fijada.
- Condicionamiento de generación de música simbólica (YuE2-3B) con claves separadas para texto, instrumentación y estilo.
- Condicionamiento de síntesis de voz (Qwen3-TTS), con la salvedad de que la inyección léxica continua falla y requiere tokens de texto discretos por separado.
- Reutilización de un único checkpoint del tronco para cuatro modalidades, sin cargar los codificadores de texto originales de cada destino.
- Verificación de integridad mediante `MANIFEST.sha256.json` con hashes y tamaños por fichero.
- No incluye generación de texto propia, tool calling, agentes, visión ni capacidades conversacionales: esas funciones dependen del checkpoint `Qwen3.8-27B` que se cargue aparte.

## Casos de uso

- Prototipado de pipelines multimodal con un solo tronco: cargar un Brain `atlas-ingine` y las claves de una modalidad para experimentar con imagen, vídeo, música o voz sin descargar cuatro codificadores de texto distintos.
- Investigación en transferencia entre modalidades: comparar la calidad de las proyecciones cerradas frente a adaptadores entrenados con gradiente, usando los controles `B0` como línea base negativa.
- Generación de vídeo con audio en entornos con VRAM limitada: el Brain de 14 GB o 11 GB permite usar MiniMax-H3 en GPUs de 16 GB o 12 GB respectivamente, algo inviable cargando el codificador original.
- Composición musical simbólica: emplear las claves `W_text`, `W_inst` y `W_yue2` para guiar a YuE2-3B con descripciones textuales e indicaciones de instrumentación.
- Síntesis de voz con control de estilo: usar las claves de Qwen3-TTS junto a tokens de texto discretos suministrados externamente, dado que la inyección léxica continua no supera la validación.
- Auditoría de reproducibilidad: distribuir los ficheros con manifest SHA-256 para que terceros verifiquen los pesos de proyección sin ambigüedad de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita puntuaciones de validación obtenidas en ejecuciones externas (Confirm-160 con 98,60 %, 98,90 %, coseno 0,9372 y R² 0,7626; `val_dev` con 25/32 y 2/2) que no pueden reproducirse desde este repositorio de solo pesos. Para `yue2_music` no consta ninguna métrica cuantitativa ni control B0, y para `qwen_image_2.1` solo se reporta alineamiento de representaciones por tramos de palabra frente a la capa 36, no calidad de imagen renderizada. El autor declara explícitamente `certifies_zero_unknowns: false`.

## Requisitos de hardware

- VRAM de las proyecciones: despreciable frente al tronco; los ficheros individuales ocupan entre 50,02 MiB y 200,05 MiB en F16, con 0,90 GB para el repositorio completo.
- Componentes obligatorios: un checkpoint Brain `Qwen3.8-27B-atlas-17g-ingine` (GPUs de 24 GB o más), `14g` (16 GB) o `11g` (12 GB), más el decodificador destino descargado aparte.
- GPU recomendadas: A100, H100 o RTX 4090 para el Brain de 17 GB; RTX 4080 o 4070 Ti para el de 14 GB; GPUs de 12 GB para el de 11 GB.
- Cabe en GPU de consumo: sí, en configuraciones de 12 GB o 16 GB siempre que se use el Brain reducido correspondiente, además del decodificador destino, que suma su propio consumo.
- Entorno: Linux con CUDA y PyTorch, usando los cargadores de `Atlas3DSS/atlas-ingine` (módulo `zero_gradient_omni_modal_grafting`).
- No hay datos de latencia ni throughput publicados; dependen íntegramente del Brain y del decodificador elegidos.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el flujo documentado es exclusivamente el runtime `atlas-ingine`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.8-27B-Omni-Platos-Keys | Proyecciones modales (no autónomo) | 0,90 GB de pesos | No disponible | Apache-2.0 | Publicado, 0 descargas |
| Qwen3.8-27B (base) | LLM transformer | 27B | No disponible | Apache-2.0 | Público en Hugging Face |
| MiniMax-H3 | Decodificador vídeo/audio, codificador de texto de 32B | No disponible | No disponible | Licencia propia | Requerido como destino |
| YuE2-3B | Modelo de música simbólica | 3B | No disponible | CC-BY-NC-4.0 | Requerido como destino |
| Qwen-Image-2.1 | Generador de imagen | No disponible | No disponible | Licencia propia | Requerido como destino |

No se dispone de modelos directamente comparables en la misma categoría de injerto de proyecciones multimodales; las alternativas habituales (adaptadores entrenados como LoRA o codificadores de texto completos por modalidad) no aparecen documentadas en la información disponible.

## Limitaciones y advertencias

- No es un modelo independiente: sin el Brain `Qwen3.8-27B` y el decodificador destino no genera nada.
- La fidelidad al transferir desde el donante `Qwen3.8-27B-NVFP4` a los checkpoints `17g`, `14g`, `11g` o BF16 no está verificada.
- Las revisiones de destino están fijadas; usar `Qwen/Qwen-Image` en lugar de `Qwen/Qwen-Image-2.1` en el commit indicado no está probado.
- `qwen3_tts_speech` falla la validación `overall val_dev` en inyección léxica continua, por lo que exige tokens de texto discretos por separado; además referencia CustomVoice y VoiceDesign sin evidencia de paridad.
- `qwen_image_2.1` solo mide alineamiento de representaciones, no calidad visual; `yue2_music` carece de benchmark y de control B0.
- Las puntuaciones reportadas provienen de ejecuciones externas y no son reproducibles desde este repositorio.
- Los controles negativos `B0` están en `research_controls_do_not_use/` y no deben cargarse accidentalmente.
- Licencias: Apache-2.0 cubre solo las proyecciones; YuE2-3B es CC-BY-NC-4.0, lo que impide uso comercial de esa modalidad sin autorización adicional. El resto de decodificadores se rigen por sus propias licencias.
- Las matrices lineales no incluyen filtrado de seguridad sobre las salidas.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; cualquier sesgo heredará del tronco Qwen3.8-27B y del decodificador correspondiente.
- El repositorio no contiene scripts de carga ni evaluación, solo pesos y manifest.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Protocolo de ajuste (PAPER.md): https://github.com/Atlas3DSS/atlas-ingine/blob/main/modules/zero_gradient_omni_modal_grafting/PAPER.md
- Brain 17g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Brain 14g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Decodificador de imagen: https://huggingface.co/Qwen/Qwen-Image-2.1
- Decodificador de música: https://huggingface.co/m-a-p/YuE2-3B
- Decodificador de voz: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Decodificador de vídeo y audio: https://huggingface.co/Comfy-Org/MiniMax-H3
