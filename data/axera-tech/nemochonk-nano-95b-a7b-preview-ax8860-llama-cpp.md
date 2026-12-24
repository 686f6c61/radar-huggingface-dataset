# AXERA-TECH/NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp

## Resumen
NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp es un empaquetado para el acelerador NPU AX8860 / AX8860P de AXERA-TECH que permite ejecutar el modelo NemoChonk-Nano-95B-A7B-Preview directamente con llama.cpp mediante el backend ggml-axera, sin reconversión offline de pesos ni compilación previa de ficheros .axmodel. El modelo subyacente es un transformer MoE multimodal (texto e imagen) de 95.000 millones de parámetros totales con 7.000 millones activos, construido sobre una arquitectura Latent-MoE con 128 expertos y Top-8, atención QSA dispersa, Rank-3 GDN y 3-stream HC, y una ventana de contexto de hasta 256K tokens.

Es relevante porque demuestra la ejecución de un modelo de casi 100.000 millones de parámetros en una única placa AX8860 con 112 GiB de memoria CMM: el repo incluye binarios aarch64 estáticos (llama-server, llama-completion, llama-mtmd-cli, llama-perplexity), scripts de arranque y pesos GGUF en formato MXFP4 para el modelo principal, Q8_0 para el codificador visual Pixtral y BF16 para el borrador de decodificación especulativa DFlash2. El paquete expone un servidor compatible con la API de OpenAI, con soporte de texto, imagen (image-text-to-text), tool calling y decodificación especulativa opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal: Latent-MoE (128 expertos, Top-8), Rank-3 GDN, QSA (atencion dispersa), 3-stream HC; codificador visual Pixtral 2D-RoPE ViT |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 262.144 tokens (256K) |
| Tipos de cuantizacion | Modelo principal MXFP4; codificador visual Q8_0; borrador DFlash2 BF16; pesos MTP en MXFP4 |
| Idiomas soportados | Ingles (en) y chino (zh) según tags de la model card |
| Licencia | mistral-research-license (etiqueta `license: other` en HF; enlace a LICENSE.md) |
| Formato de pesos | GGUF (llama.cpp), con binarios aarch64 estaticos para AX8860 |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura híbrida Mixture-of-Experts con 128 expertos y enrutamiento Top-8, denominada Latent-MoE, que activa aproximadamente 7.000 millones de parámetros por token. A ello se suman Rank-3 GDN (una variante de atención linealizable), atención QSA dispersa que se activa automáticamente cuando el número de tokens en la caché KV supera los 2K y un esquema de estado 3-stream HC. El componente de visión es un ViT Pixtral con RoPE 2D, empaquetado aparte como mmproj en Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. Como innovaciones técnicas del paquete de despliegue destacan: decodificación especulativa opcional DFlash2 mediante un borrador de 5 capas BF16 (1,84 GB) con retroceso sin pérdida mediante Rank-3 GDN (`rs_replay`), y la ejecución de la red completa (4.856 nodos) directamente en NPU sin segmentación a CPU. El modelo base es ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno, con servidor compatible con OpenAI (`/v1/chat/completions`).
- Comprensión de imágenes (image-text-to-text): codificador Pixtral 2D-RoPE ViT que se ejecuta en NPU; en el ejemplo de la model card se reconoce texto en una imagen de un autobús EMT Madrid.
- Soporte de tool calling / function calling: la model card reporta escenarios de llamada a herramientas y salida JSON estructurada.
- Contexto largo: hasta 256K tokens, con atención QSA dispersa activada por encima de 2K tokens.
- Decodificación especulativa opcional (DFlash2) orientada a matemáticas, plantillas JSON y edición de texto repetitivo.
- Capacidad de generación de SVG a partir de una instrucción (ejemplo: pelícano en bicicleta generado en la placa).
- Pensamiento multi-step / agentes: no disponible como afirmación explícita en la información proporcionada.
- Capacidades de audio: no disponibles.
- Idiomas: inglés y chino según las etiquetas del modelo.

## Casos de uso
- Asistente conversacional multi-turno con contexto muy largo: con 256K tokens de ventana, cabe una conversación larga o un documento técnico extenso sin truncamiento agresivo; en la placa AX8860 el modelo mantiene 20,51 t/s de decodificación a 128K.
- Comprensión de imágenes en el borde: el ViT Pixtral en Q8_0 codifica una imagen de 1.080×810 en 0,98 s en caliente, lo que permite inspección de fotografías, lecturas de texto en carteles o formularios en un dispositivo sin GPU dedicada.
- Generación de código y SVG dentro de un pipeline de automatización: la salida de código y de SVG generados en la placa (ejemplo pelican.svg a 36,09 t/s) sirve para prototipado de herramientas de generación de gráficos y código en entornos con NPU.
- Integración en un servicio HTTP interno: el binario llama-server expone la API de OpenAI y permite sustituir llamadas a un endpoint en la nube por inferencia local en el AX8860, manteniendo privacidad de datos.
- Decodificación especulativa para tareas estructuradas: con DFlash2 (`n_max=4`) y un borrador de 5 capas BF16, se alcanzan 31,64 t/s en matemáticas y 30,86 t/s en tool calling o JSON, adecuado para rellenado de plantillas repetitivas.
- Evaluación de modelos MoE en el borde: el repo incluye bench.sh, binarios y pesos para reproducir las cifras de prefill (1.356,93 t/s a 4K; 306,37 t/s a 128K), lo que facilita experimentación con modelos de 95B en hardware NPU.
- Razonamiento matemático asistido: con la variante DFlash2 y n_max=15 se logra un promedio de 3,08–3,16 tokens aceptados por ronda, útil en derivaciones con pasos cortos y repetitivos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las cifras que la model card reporta son de rendimiento de despliegue en la placa AX8860, no de benchmarks académicos.

| Medida de despliegue (AX8860) | Valor reportado |
|---|---|
| Decodificación, contexto corto | 36,11 t/s (27,7 ms/token) |
| Prefill / decodificación a 4K | 1.356,93 t/s / 23,34 t/s |
| Prefill / decodificación a 32K | 558,65 t/s / 30,30 t/s |
| Prefill / decodificación a 128K | 306,37 t/s / 20,51 t/s |
| Ocupación de CMM a 256K | 73,7 GiB |
| Codificación ViT (bus.jpg) | 0,98 s |
| Decodificación multimodal | 36,58 t/s |
| DFlash2 n_max=4 (matemáticas) | 2,70 tok/rodada, 42,2 % aceptación, 31,64 t/s |
| DFlash2 n_max=4 (tool calling / JSON) | 2,63 tok/rodada, 40,4 % aceptación, 30,86 t/s |

No se han reportado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware
- Placa objetivo: AX8860 / AX8860P con, como mínimo, SDK V0.9.0+; la model card recomienda la variante con 112 GiB de memoria CMM.
- Ocupación de memoria: 73,7 GiB de CMM con contexto de 256K tokens; acontextos cortos la huella es inferior, aunque no se especifica cifra exacta.
- GPU: no aplica; el paquete está pensado para la NPU AX8860. No hay cifras para A100, H100 ni RTX 4090.
- Consumidor: no cabe en GPU de consumo según la información disponible (modelo de 95B en GGUF; el repo ocupa 105 GB).
- Opciones de despliegue: llama.cpp con backend ggml-axera; binarios aarch64 estaticos llama-server, llama-completion, llama-mtmd-cli y llama-perplexity; scripts run.sh y bench.sh.
- Latencia y throughput: 27,7 ms/token en contexto corto; 42,8 ms/token a 4K; 48,0 ms/token a 128K; en DFlash2 el coste por ronda es de ~64 ms de verificación más 20 ms de borrador con n_max=4.
- Almacenamiento: el repo ocupa 105 GB, por lo que se requiere ese espacio en disco en la placa o en un almacenamiento accesible.
- Caché: la primera ejecución compila grafos y los guarda en `AXERA_CACHE_DIR` (por defecto `./.axera_cache`), con tiempos de arranque iniciales superiores a la reutilización en caliente.

## Comparativa con modelos similares
No se han facilitado datos comparativos con otros modelos en la información disponible. La información permite afirmar solo que este paquete reutiliza el modelo base ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF y que requiere hardware AX8860 para su ejecución nativa. Para una comparativa rigurosa con otros modelos MoE del mismo orden de magnitud, faltan cifras de benchmarks estándar y de otros despliegues.

## Limitaciones y advertencias
- Licencia `mistral-research-license` (etiqueta `license: other` en Hugging Face, con enlace a LICENSE.md): no queda confirmado el uso comercial sin revisar el texto de la licencia; hay que leerla antes de producción.
- Idiomas: la model card solo declara inglés y chino; no hay garantía de calidad en castellano pese a que el ejemplo de OCR reconoció texto en español.
- Riesgo de alucinación: no hay evaluación publicada de tasas de alucinación ni de exactitud en dominios concretos; como todo LLM MoE, no debe usarse sin verificación en aplicaciones sensibles.
- Contexto: aunque la ventana es de 256K, la atención QSA dispersa se activa a partir de 2K tokens y la decodificación cae de ~34 t/s a 20,51 t/s entre 4K y 128K; además la memoria CMM a 256K deja solo 38,3 GiB libres en la placa de 112 GiB.
- DFlash2: en un MoE con 128 expertos Top-8, la verificación multi-token activa aproximadamente 4 veces más expertos (64 ms frente a 28 ms); la model card desaconseja usarlo en conversación general y lo limita a tareas de alta aceptación (>3,0 tok/rodada).
- Dependencia estricta de hardware: el paquete está compilado para AX8860 aarch64 y SDK V0.9.0+; no es portable sin recompilación a otras NPU ni a GPU.
- Primer arranque lento: la compilación de grafos nuevos puede sufrir pausas; se recomienda dimensionar la caché `AXERA_CACHE_DIR` de forma persistente.
- Sin datos de evaluación de sesgos ni de seguridad; la model card no los incluye.
- Tamaño de pesos: el repo ocupa 105 GB, lo que puede exceder el almacenamiento disponible de la placa.
- El alcance del recuento de parámetros no está verificado por el repositorio; no deben inferirse tamaños de pesos ni VRAM a partir de dicho recuento.

## Enlaces
- Hugging Face: https://huggingface.co/AXERA-TECH/NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp
- Modelo base (GGUF): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia (LICENSE.md en el repo): https://huggingface.co/AXERA-TECH/NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp/blob/main/LICENSE.md
- Repositorio ggml: https://github.com/ggml-org/llama.cpp
- Documentación de AXERA: no disponible
- Paper y demo: no disponibles en la información proporcionada
