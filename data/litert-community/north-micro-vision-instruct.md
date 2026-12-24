# litert-community/North-Micro-Vision-Instruct

## Resumen

North-Micro-Vision-Instruct es un modelo de visión-lenguaje (VLM) de 2,48B parámetros desarrollado por Cohere Labs, distribuido en formato LiteRT-LM (`.litertlm`) por la comunidad litert-community para inferencia completamente en dispositivo (on-device) sobre GPUs y CPUs de móviles, ordenadores y Macs mediante el runtime LiteRT-LM de Google. Es la primera conversión de un modelo de la familia Cohere a este formato.

El modelo combina un codificador visual tipo SigLIP2-SO400M (ViT de 27 bloques con fusiones DeepStack) con un decodificador Cohere de 2B parámetros en 28 capas, permitiendo adjuntar una imagen y formular preguntas con respuestas fundamentadas sin conexión a la nube. El repo incluye varias cuantizaciones optimizadas para distintos hardware objetivo: int8 dinámico (`wi8`), int4 blockwise-32, y una variante específica para GPU de Apple Silicon.

Su relevancia radica en hacer viable la inferencia multimodal en el borde (edge): el archivo int4 (2,19 GB) alcanza 23,3 tokens/s de decodificación y 241 tokens/s de prefill en la GPU de un Galaxy S26, y el `wi8` (3,07 GB) rinde 10,4 tok/s en el mismo dispositivo. Todo con licencia Apache 2.0 y pesos incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador ViT (27 bloques, hidden 1152, 16 cabezas, patch 16) + decodificador tipo transformer Cohere (28 capas, hidden 2048, GQA kv8, bloques paralelos atención+MLP, ventana deslizante/completa 3:1, embeddings atados 262k vocabulario) |
| Parametros totales | 2,48B (400M torre de visión + 2B decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (cache KV) |
| Tipos de cuantizacion | int8 dinámico (wi8), int4 blockwise-32, int8 en visión y adaptador, activaciones mixtas fp32_fp16 |
| Idiomas soportados | 11 (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`): `_wi8` (3,07 GB), `_int4` (2,19 GB), `_wi8_mac_gpu_v0200` (3,04 GB) |

## Arquitectura y entrenamiento

La arquitectura divide el modelo en tres componentes explícitos en el fichero LiteRT-LM. La torre visual es un ViT de 27 bloques con dimensión oculta 1152, 16 cabezas de atención y patch de 16 píxeles, con la entrada redimensionada a 512×512 estática. Esto produce 1024 parches que, tras una fusión 2×2, resultan en 256 tokens de imagen. Cuenta con mecanismo DeepStack (3 embeddings visuales adicionales) que en esta conversión están plegados en el embedding único de imagen.

El adaptador suma el mergador de parches con los tres mergadores DeepStack y proyecta la salida a la dimensión oculta de texto (2048). El decodificador es un transformer Cohere de 2B con 28 capas, GQA con 8 cabezas KV, bloques de atención y MLP paralelos, ventana deslizante y atención completa en ratio 3:1, y embeddings atados de 262k tokens.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo base es `CohereLabs/North-Micro-Vision-Instruct`, entrenado para 11 idiomas, y esta conversión aplica cuantización y ajustes de grafo para el runtime LiteRT-LM (`fast_vlm`) sin reentrenamiento adicional.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline `image-text-to-text`) con respuestas fundamentadas en la imagen adjunta.
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre fotografías y razonamiento sobre contenido visual.
- Modo multimodal con hasta 256 tokens de imagen por entrada.
- Capacidad multilingüe (11 idiomas declarados por el autor original).
- Inferencia completamente en dispositivo sin conexión.
- Múltiples variantes de cuantización para balancear calidad y memoria (int8 para mayor fidelidad, int4 para dispositivos con memoria limitada).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente de accesibilidad en móvil: describir fotografías o leer texto en imágenes sin enviar datos personales a la nube. El tamaño int4 (2,19 GB) permite ejecutarlo en GPU de smartphone con 23,3 tokens/s de decodificación en Snapdragon.
- Análisis de documentos en el borde: procesar capturas de recibos, formularios o tarjetas de visita directamente en el dispositivo, manteniendo la privacidad y evitando costes de API.
- Modo avión o entornos sin conectividad: aplicaciones de campo (técnicos, inspección visual) que necesitan clasificar o describir imágenes sin cobertura.
- Prototipado multimodal offline en Mac: con la variante `_wi8_mac_gpu_v0200`, evaluar respuestas sobre imágenes (3 de 4 en demo) antes de desplegar en producción.
- Aplicación de lectura de contexto visual en conversación multi-turno: con 4096 tokens de contexto KV, mantener diálogos sobre una imagen o varias a lo largo de varias interacciones.
- Integración en pipelines de automatización local: usar el runtime LiteRT-LM desde scripts para categorizar imágenes en lote sin salida a internet.
- Evaluación educativa de modelos VLM pequeños: comparar arquitecturas Cohere 2B con alternativas (Gemma, Qwen2-VL) en escenarios on-device.

## Benchmarks y rendimiento

Mediciones de rendimiento publicadas en la model card (no son benchmarks de calidad, sino de inferencia):

| Dispositivo | Runtime | Modo | Decode (tok/s) | Prefill (tok/s) | TTFT | Notas |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | 10,4 | 280 | 810 ms | 1380/1380 ops delegadas, archivo `_wi8` previo, prompt 199 tok |
| Pixel 8a | LiteRT-LM 0.16.1 | GPU | 4,3 | 124 | 2,41 s | 1380/1380 ops delegadas, archivo `_wi8` previo, prompt 271 tok |
| iPhone 17 Pro | LiteRT-LM 0.16.0 | GPU | 13,6 | 244 | 685 ms | archivo `_wi8` previo |
| Galaxy S26 | LiteRT-LM 0.19.0 | GPU | 23,3 | 241 | no disponible | archivo `_int4` actual, 1024 tok prefill, 1,7–1,9× más rápido que int4 anterior |
| Apple M5 Max | LiteRT-LM 0.21.0 | GPU | 1,88× vs `_wi8` | 1,40× vs `_wi8` | no disponible | archivo `_mac_gpu_v0200`, contexto 2048, solo texto |

Calidad: en la demo de cuatro preguntas sobre fotografías, el archivo `_int4` acertó 3 de 4, mientras que el `_mac_gpu_v0200` acertó 4 de 4.

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, VQAv2, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~2,2–3,1 GB de pesos según variante (`_int4` 2,19 GB, `_wi8` 3,07 GB, `_mac_gpu_v0200` 3,04 GB), más cache KV para 4096 tokens. En Galaxy S26 la GPU asignó 6,02 GB con int4 en producción (contador `kgsl_page_alloc`).
- GPU recomendadas: GPU de smartphone (Snapdragon SM8850 / Galaxy S26, Pixel 8a, Pixel 9 Pro, Pixel 11 Pro), GPU de iPhone 17 Pro, GPU de Apple Silicon (M5 Max medido para la variante Mac). En PC no hay pruebas publicadas; la model card recomienda probar primero `_wi8`.
- Consumer GPU: sí, cabe en móviles de gama alta recientes y Apple Silicon. En GPUs de sobremesa de consumo el modelo cabe probablemente en 8 GB, pero no hay mediciones publicadas.
- Opciones de despliegue: LiteRT-LM (`.litertlm`), con versiones 0.16.0, 0.16.1, 0.19.0, 0.19.1–0.19.2, 0.20.0 y 0.21.0 documentadas; también accesible vía Google AI Edge. La variante base está en Hugging Face como `CohereLabs/North-Micro-Vision-Instruct`.
- Latencia y throughput: ver tabla de benchmarks. TTFT entre 685 ms y 2,41 s según dispositivo; decode 4,3–23,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Distribución | Rendimiento on-device |
|---|---|---|---|---|---|
| North-Micro-Vision-Instruct (LiteRT-LM) | 2,48B (400M visión + 2B decoder) | 4096 | Apache 2.0 | `.litertlm` (litert-community) + HF base | 4,3–23,3 tok/s decode en móviles |
| Gemma 3n (LiteRT-LM) | no disponible | no disponible | no disponible | `.litertlm` | no disponible |
| Qwen2-VL-2B (cuantizado) | 2B | no disponible | Apache 2.0 | GGUF y otros | no disponible en esta info |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa fiable con modelos alternativos. La model card indica explícitamente que esta es la primera conversión de un modelo de la familia Cohere a formato LiteRT-LM.

## Limitaciones y advertencias

- El reparto de idiomas concretos entre los 11 soportados no se detalla; la calidad multilingüe puede variar.
- Las imágenes se redimensionan a 512×512 estático, con resolución de 16 píxeles por parche y fusión 2×2. Imágenes con texto muy pequeño pueden perder detalle.
- El archivo `_int4` bajó la precisión respecto al `_wi8` en la demo (3/4 vs 4/4 respuestas correctas): usar int4 solo en dispositivos con memoria limitada.
- Requiere versiones concretas del runtime: el `_int4` actual solo se probó con LiteRT-LM 0.19.0–0.19.2; la variante `_mac_gpu_v0200` exige LiteRT-LM 0.20.0 o superior; con runtime 0.19 usar `_wi8`.
- En PC no hay pruebas publicadas de ejecución en GPU; probar primero `_wi8`.
- Riesgo de alucinación inherente a los VLM pequeños (2,48B): validar respuestas críticas.
- No hay documentación de sesgos ni de composición del entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el modelo base `CohereLabs/North-Micro-Vision-Instruct` por si tuviera términos adicionales (no disponibles en esta información).
- La model card advierte de que los números medidos al principio correspondieron a un archivo `_wi8` anterior; los rendimientos publicados comparan versiones concretas y no deben extrapolarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/North-Micro-Vision-Instruct
- Modelo base: https://huggingface.co/CohereLabs/North-Micro-Vision-Instruct
- Runtime LiteRT-LM de Google AI Edge: https://github.com/google-ai-edge/litert-lm
- Ficha de la medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/north-micro-vision-instruct-wi8/CARD.md
