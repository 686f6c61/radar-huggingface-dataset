# karthikeyan-ranasthala/Unlimited-SVG-LiteRT-LM

## Resumen

Unlimited-SVG-LiteRT-LM es una conversión directa al formato `.litertlm` del modelo baidu/Unlimited-SVG, un modelo de visión-lenguaje orientado a la vectorización de imágenes a SVG, realizada por el desarrollador independiente karthikeyan-ranasthala. El modelo parte del checkpoint BF16 safetensors original de Baidu y se distribuye como artefactos autónomos listos para ejecutarse con LiteRT-LM en dispositivos locales (macOS, iOS, Android y navegadores con WebGPU), sin dependencias de artefactos intermedios de terceros.

Arquitectónicamente sigue el diseño de DeepSeek-OCR VLM con un MoE disperso de top-6 (64 expertos enrutados, 2 compartidos): 3,34 mil millones de parámetros totales pero solo 574 millones activos por token. Incorpora un DeepEncoder FP16 a resolución 2048×2048 que conserva las 1.057 incrustaciones de visión originales y reduce a la mitad el peso del codificador visual. Se publican variantes con ventanas de 4K, 8K, 16K y 32K y cuantizaciones `int4_b32` e `int8_ch`.

Su relevancia radica en que demuestra inferencia multimodal de alta resolución completamente delegada a GPU en hardware de consumo (Apple M4 Pro, iPhone 15, tabletas Android con Mali) con velocidades de decodificación de 198 a 224 tok/s, y con una evaluación estratificada de 50 imágenes del banco Unlimited-SVG-Bench que alcanza un 94 % de SVG XML válido en `int4_b32` y un 98 % en `int8_ch` con escalado adaptativo de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformada con MoE disperso top-6 (64 expertos enrutados + 2 compartidos), DeepSeek-OCR VLM con DeepEncoder 2048×2048 |
| Parametros totales | 3,34 mil millones (3.34B) |
| Parametros activos | 574 millones (574M) |
| Longitud de contexto | 4.096, 8.192, 16.384 o 32.768 según artefacto |
| Tipos de cuantizacion | `int4_b32` y `int8_ch` (checkpoint base BF16 safetensors; encoder visual en FP16, decoder en FP32) |
| Idiomas soportados | No disponible |
| Licencia | MIT (Copyright (c) 2026 Baidu) |
| Formato de pesos | `.litertlm` (LiteRT-LM); checkpoint base en safetensors BF16 |
| Tamano del repositorio | 30,8 GB en total; artefactos individuales entre 2,734 GB y 3,813 GB |
| Pipeline | image-text-to-text |
| Libreria | litert-lm (0.21.0 / 0.22.0 nightly) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del checkpoint baidu/Unlimited-SVG (revision `63a509cb`): un modelo de visión-lenguaje basado en DeepSeek-OCR con capa MoE dispersa de top-6 sobre 64 expertos enrutados más 2 expertos compartidos fusionados, router en FP32, reducción ponderada y activación SwiGLU con SiLU. La softmax top-6 es exacta y no normalizada (`norm_topk_prob=False`). El codificador visual es un DeepEncoder a resolución nativa 2048×2048 con 1.057 incrustaciones de visión, convertido a FP16 en esta conversión para reducir su peso de 1.678,59 MB a 841,25 MB (factor 2,00×) y la latencia en caliente de 5,07 s a 3,20 s (1,58×).

La conversión aplica grafos de cómputo completamente delegados a GPU (`prefill_1060` 711/711, `decode` 684/684, `vision_encoder` 6.555/6.555) con SDPA fusionado (`odml.sdpa_transposed`) y caché KV actualizada in situ (`odml.cache_update`). El decoder mantiene precisión FP32 (`prefer_activation_type: fp32`) mientras que el encoder visual usa FP16, y el adaptador de visión de 4 nodos y el embedder se ejecutan en CPU con XNNPACK por diseño. El tamaño máximo estimado de tensor activo estático es de 192,0 MiB en escritorio y 96,0 MiB en móvil/navegador.

No se dispone de información detallada sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Vectorización de imágenes a SVG: convierte diagramas, iconos y escenas en código SVG XML válido, con escalado adaptativo de 8K a 16K y 32K en casos complejos.
- Comprensión multimodal de imagen y texto (pipeline image-text-to-text) con vision encoder a resolución nativa 2048×2048.
- Generación de código XML/SVG estructurado sujeto a validación de formato.
- Ejecución completamente local y en el dispositivo (on-device): macOS, iOS, Android y navegadores con WebGPU.
- MoE disperso: solo se activan 6 expertos enrutados por token, lo que permite 574M parámetros activos sobre 3,34B totales.
- Soporte mediante LiteRT-LM de grafos delegados a GPU (Metal, OpenCL, WebGPU) con aceleración XNNPACK en CPU para componentes ligeros.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni capacidades multilingües verificadas.

## Casos de uso

- Digitalización de diagramas técnicos: convertir archivos de planos, esquemas de red o diagramas de arquitectura en SVG escalable que pueda editarse o incrustarse en documentación técnica, aprovechando la resolución 2048×2048 del encoder y el escalado adaptativo a 16K o 32K para escenas complejas.
- Vectorización de iconografía para aplicaciones móviles: ejecutar el artefacto de 4K en un iPhone 15 o tableta Android para convertir capturas de fuentes rasterizadas en iconos SVG dentro de un flujo de diseño offline.
- Generación de ilustraciones vectoriales en el navegador: usar el artefacto de 8K con WebGPU (180-190 tok/s) en una aplicación web que permita a un usuario trazar un diagrama y obtener un SVG descargable sin enviar imágenes a la nube.
- Preprocesado de documentos escaneados para archivos digitales: transformar figuras de artículos científicos o manuales escaneados en SVG vectorial para publicaciones web accesibles y ligeras.
- Edición asistida de gráficos: integrar el modelo en un editor de diagramas que permita a partir de una captura de pantalla regenerar el SVG editable para un control de versiones en texto plano.
- Aplicaciones educativas sin conectividad: servir el modelo en móvil para que estudiantes conviertan apuntes fotografiados y figuras de texto en SVG anotables sin red, aprovechando los packs de 2,7 a 3,8 GB.
- Flujo de conversión por lotes en escritorio: procesar cientos de capturas de pantalla a diagramas SVG mediante el artefacto `int4_b32` de 16K a 198-224 tok/s en un Apple M4 Pro, con control de calidad basado en el porcentaje de XML válido.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto estratificado de 50 imágenes (10 %) que abarca las 15 categorías de `ernie-research/Unlimited-SVG-Bench`, con escalado adaptativo 8K → 16K → 32K cuando la salida alcanza el límite:

| Metrica | int4_b32 | int8_ch |
|---|---|---|
| SVG XML valido | 47/50 (94,0 %) | 49/50 (98,0 %, 0 truncadas) |
| PSNR alineado | 13,67/25 | 14,72/25 |
| Repeticiones en bucle | 0 | 0 |
| Advertencias de fallback GPU→CPU | 0 | 0 |

Rendimiento de inferencia declarado en Apple M4 Pro (GPU, WebGPU/Metal):

| Metrica | Valor |
|---|---|
| Decodificacion (fixtures cortos, 4K-32K) | 198-224 tok/s |
| Decodificacion sostenida (7K-19K tokens) | 104-151 tok/s |
| Prefill | 3.062-4.191 tok/s |
| Navegador WebGPU (8K) | 180-190 tok/s aproximados |
| Latencia de vision en caliente | 3,20 s (reducida de 5,07 s) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Escritorio (16K, `int4_b32`): artefacto de 2,888 GB; tensor activo máximo estimado de 192,0 MiB; validado en MacBook Pro M4 Pro (Dawn WebGPU sobre Metal y CPU).
- Escritorio máxima fidelidad (32K, `int8_ch`): artefacto de 3,813 GB; tensor activo de 192,0 MiB.
- Escritorio compacto (8K): artefactos de 2,884 GB (`int4_b32`) o 3,801 GB (`int8_ch`).
- Movil (4K, `int4_b32`): artefacto de 2,734 GB; tensor activo máximo de 96,0 MiB; verificado en iPhone 15 (Metal nativo, prueba única), iQOO Z10R (CPU y GPU OpenCL Mali-G615) y OnePlus Pad Lite (CPU y Mali-G57).
- Navegador (8K, `int4_b32`): artefacto de 2,736 GB; tensor activo de 96,0 MiB; validado en Chrome WebGPU sobre M4 Pro con `@litert-lm/core@0.22.0-nightly.20261220`.
- Despliegue: LiteRT-LM (runtime `litert-lm==0.21.0` en macOS, `CLiteRTLM.xcframework v0.21.0` en iOS, `litertlm-android:0.21.0` en Android y paquete `@litert-lm/core` para WebGPU).
- No se proporcionan cifras de VRAM ni requisitos para GPU de NVIDIA; la ejecución documentada se restringe a hardware Apple y Android con aceleración gráfica.

## Comparativa con modelos similares

| Aspecto | Unlimited-SVG-LiteRT-LM | baidu/Unlimited-SVG | Modelos comparables (no disponibles) |
|---|---|---|---|
| Parametros totales | 3,34B (574M activos, MoE top-6) | 3,34B (574M activos, MoE top-6) | no disponible |
| Contexto | 4K, 8K, 16K, 32K segun artefacto | Segun checkpoint original | no disponible |
| Formato | `.litertlm` cuantizado `int4_b32` / `int8_ch` | Safetensors BF16 | no disponible |
| Licencia | MIT | MIT | no disponible |
| Ejecucion en dispositivo | Si, en macOS, iOS, Android y WebGPU | No verificada en edge en esta informacion | no disponible |
| Evaluacion mostrada | 94-98 % SVG valido en subconjunto de 50 imagenes | No detallada aqui | no disponible |

No se dispone de datos suficientes para comparar contra alternativas específicas como DeekSeek-OCR o modelos de vectorización dedicados.

## Limitaciones y advertencias

- Las métricas de rendimiento son sobre fixtures cortos y un subconjunto de 50 imágenes (10 %) de Unlimited-SVG-Bench; no se informan resultados en el conjunto completo ni sobre entradas arbitrarias.
- La decodificación cae de 198-224 tok/s a 104-151 tok/s en generaciones largas (7K-19K tokens), por lo que el tiempo en escenas grandes es mayor.
- No hay información sobre idiomas soportados, sesgos, fuentes de entrenamiento ni composición del dataset, por lo que no se puede evaluar su comportamiento multilingüe o sesgos sistemáticos.
- Las pruebas en iPhone 15 y dispositivos Android se describen como "single-fixture smoke": son verificaciones mínimas de un único caso, no una validación exhaustiva.
- El adaptador de visión de 4 nodos y el embedder siempre ejecutan en CPU XNNPACK, por lo que en dispositivos con mucha carga de CPU la latencia puede variar.
- El modelo depende de un runtime específico (LiteRT-LM) y cuantizaciones propietarias (`int4_b32`, `int8_ch`), lo que limita la portabilidad frente a pesos safetensors estándar.
- La licencia MIT permite uso comercial, pero al derivar de Baidu el usuario debe conservar el aviso de copyright y no debe atribuir a Baidu usos no avalados por él.
- La fecha de publicación (diciembre de 2026) y la dependencia de versiones nightly del runtime sugieren fiabilidad limitada en entornos de producción sin fijar versiones.

## Enlaces

- Hugging Face: https://huggingface.co/karthikeyan-ranasthala/Unlimited-SVG-LiteRT-LM
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de código fuente: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert
- Release v0.1.0: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/releases/tag/v0.1.0
- Pruebas de presets y buffers: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/blob/main/tests/test_presets_and_buffers.py
- Demo WebGPU en navegador: https://huggingface.co/spaces/karthikeyan-ranasthala/Unlimited-SVG-LiteRT-WebGPU
- Referencia arXiv: arxiv:2612.24780
