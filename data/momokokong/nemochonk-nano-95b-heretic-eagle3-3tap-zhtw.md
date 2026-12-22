# momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW

## Resumen

NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW es un drafter de decodificación especulativa EAGLE-3 de 210 MB (25 tensores) publicado por el usuario momokokong, afinado sobre el modelo base sintetic0x/NemoChonk-Nano-95B-A7B-Heretic (compatible con mistralai/NemoChonk-Nano-95B-A7B-Preview). No es un modelo de lenguaje completo: es un módulo auxiliar que predice tokens futuros para acelerar la inferencia del modelo principal sin alterar su distribución de salida (delta KL del trunk de 0.0000).

El drafter está especializado en chino tradicional (zh-TW), emoji, trazas de razonamiento con etiquetas think y tool calling en formato Mistral v15 ([AVAILABLE_TOOLS] / [TOOL_CALLS] / [ARGS]). Se entrenó con datos on-policy generados por el propio modelo, en dos nodos NVIDIA DGX Spark (GB10, sm_121a) sobre RoCE v2 con NCCL DDP, en aproximadamente 2 horas y 25 minutos.

Su relevancia es práctica: mejora la tasa de aceptación de la decodificación especulativa y, con ello, el throughput de inferencia del modelo principal en cargas zh-TW y de tool calling, con un coste de almacenamiento mínimo (210 MB) y sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter EAGLE-3 de 3 taps con residual zero-init y HASS (K=5); se acopla a un modelo base MoE (A7B) |
| Parametros totales | No disponible en la informacion proporcionada (el artefacto ocupa 210 MB en 25 tensores) |
| Parametros activos | No disponible (el modelo base es A7B, es decir, ~7B activos sobre ~95B totales) |
| Longitud de contexto | No disponible para el drafter; el stack de inferencia referenciado opera con 2M KV / 262K max_seq / 8 slots |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el despliegue se hace via spark.cu v7) |
| Idiomas soportados | zh (zh-TW), en |
| Licencia | mistral-5-ecosystem-open-weight (campo license: other, LICENSE.md incluido) |
| Formato de pesos | safetensors (eagle3_v7_heretic_zhtw_oc.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificación especulativa EAGLE-3 con tres taps (taps={2,20,39}, topk=16) y residual zero-init, más un mecanismo HASS con K=5. Se inicializa (warm-start) desde eagle3_v7_blackfrost_wild_full3600.safetensors del repositorio andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap y se entrena con scheduled sampling de 0 a 0.25, learning rate 6e-5, factor 1.5 en la capa fc3tap, batch size 8 con acumulacion 1 y world size 2 (16 secuencias por paso), durante 3 epochs y 573 pasos.

El entrenamiento se dividió en tres fases: generación on-policy de 3.200 secuencias de 512 tokens (1,64M tokens en total, con 35% zh-TW, 20% tool calling, 20% código/SQL/JSON, 15% inglés y 10% multilingüe; 69,66% con etiquetas think y 657 secuencias de tool calling, mezclando temperatura 0.0 y 1.0 con min_p=0.005); volcado de teacher 3-tap con spark-cu --dump-teacher-3tap (30,4 GB); y entrenamiento DDP en dos nodos. El resultado declarado es un delta KL de trunk de 0.0000, lo que implica que el drafter no degrada la calidad del modelo base.

## Capacidades

- Decodificación especulativa de 3 taps acoplada a NemoChonk-Nano-95B-A7B-Heretic (y compatible con el Preview), con tasa de aceptación global del 32,8% según /metrics en el banco de pruebas del autor.
- Especialización en chino tradicional (zh-TW): tasa de aceptación a0 del 68,2% en held-out, frente al 49,9% del drafter previo.
- Soporte reforzado de tool calling en formato Mistral v15 ([AVAILABLE_TOOLS], [TOOL_CALLS], [ARGS]): aceptación a0 del 51,1% frente al 22,3% anterior.
- Trazas de razonamiento con etiquetas think (69,66% de las secuencias de entrenamiento las contienen).
- Mejora en emoji y prosa zh-TW, con ganancias medidas en pruebas openclaw_zh_emoji y zh_prose.
- Cobertura secundaria de inglés, código, SQL, JSON, matemáticas y multilingüe (francés).
- Integración con visión Pixtral OCR a través del stack spark.cu v7 (4/4 aciertos en la prueba OCR del autor).
- No es un modelo autónomo: no genera respuestas por sí mismo, solo acelera al modelo base.

## Casos de uso

- Atención al cliente en chino tradicional: desplegar el modelo base con este drafter reduce la latencia por token en conversaciones multi-turno en zh-TW, donde la aceptación a0 sube 18,3 puntos respecto al drafter anterior; el stack soporta hasta 2M de KV y 262K de secuencia máxima.
- Agentes con tool calling en producción: el formato Mistral v15 está explícitamente reforzado (aceptación a0 del 51,1%), lo que acelera pipelines de agentes que emiten llamadas a funciones y argumentos JSON en bucle.
- Generación de código y SQL en zh-TW: el drafter mantiene ganancias en código (aceptación E[L]@K3 +10,2%) y permite servir asistentes de programación en Traditional Chinese con menor latencia.
- Razonamiento con trazas think: al estar entrenado con un 69,66% de secuencias con etiquetas think, acelera la decodificación de cadenas de razonamiento largas sin cambiar la salida del modelo base (delta KL 0.0000).
- Procesamiento de documentos con OCR y visión: combinado con spark.cu v7 y el parche de visión Pixtral, sirve para extraer texto de imágenes y continuar la generación en zh-TW con 77,40 tok/s medidos tras decodificación de visión.
- Servicio concurrente multiusuario: en la prueba conc_4_zh con 4 vías concurrentes alcanza 118,31 tok/s agregados (+22,7% frente a la línea base), adecuado para backends con varias sesiones simultáneas.
- Despliegue en hardware compacto DGX Spark: el stack spark.cu v7 está orientado a GB10 (sm_121a) con CUDA 13, lo que permite ejecutar el modelo de 95B en dos nodos de escritorio.

## Benchmarks y rendimiento

Validación held-out E[L] sobre 74.892 anchors (comparativa blackfrost → esta versión):

| Dominio | a0 (antes → después) | E[L]@K3 (antes → después) | E[L]@K5 (antes → después) | Mejora E[L]@K3 |
|---|---:|---:|---:|---:|
| ToolCall | 22,3% → 51,1% (+28,8 pt) | 1,340 → 2,005 | 1,382 → 2,223 | +49,6% |
| zh-TW | 49,9% → 68,2% (+18,3 pt) | 1,909 → 2,492 | 2,041 → 2,934 | +30,5% |
| French/Multilingual | 62,4% → 71,8% | 2,217 → 2,606 | 2,414 → 3,107 | +17,5% |
| English | 59,9% → 67,9% | 2,166 → 2,465 | 2,398 → 2,889 | +13,8% |
| Code | 62,2% → 68,2% | 2,236 → 2,465 | 2,501 → 2,879 | +10,2% |
| JSON/Math | 69,1% → 75,2% | 2,479 → 2,732 | 2,843 → 3,290 | +10,2% |
| OVERALL | 50,2% → 65,7% (+15,5 pt) | 1,952 → 2,421 | 2,124 → 2,829 | +24,0% |

A/B en un solo DGX Spark con spark.cu v7 (v7-lossless, 2M KV / 262K max_seq / 8 slots):

| Prueba | Run 0 (base) | Run 1 (CJK Band 0 + blackfrost) | Run 3 (CJK Band 0 + esta versión) | R3 vs R0 |
|---|---:|---:|---:|---:|
| zh_prose_low_t0 | 67,90 | 69,20 | 76,64 (pico 77,95) | +12,9% |
| zh_prose_high_t0 | 60,14 | 62,73 | 65,98 | +9,7% |
| openclaw_zh_emoji_t1 | 58,59 | 65,29 | 67,08 (pico 72,26) | +14,5% |
| zh_code_t1 | 67,92 | 74,97 | 74,39 (pico 74,89) | +9,5% |
| en_code_t0 | 76,32 | 75,38 | 80,02 (pico 80,05) | +4,8% |
| ja_fallback_t0 | 66,25 | 65,03 | 62,09 | -6,3% |
| conc_4_zh (4 vías) | 96,44 | 107,95 | 118,31 tok/s agg | +22,7% |
| post_vision_decode | 64,93 | 72,07 | 77,40 tok/s | +19,2% |
| Tech2Wild C1 | 99,4 | 101,4 | 100,7 | +1,3 |
| Aceptación global (/metrics) | 31,6% | 29,3% | 32,8% | +1,2 pt |

## Requisitos de hardware

- El drafter ocupa 210 MB en disco (25 tensores en safetensors) y se carga junto al modelo base; la VRAM adicional en inferencia es marginal frente al modelo de 95B.
- El modelo base NemoChonk-Nano-95B-A7B requiere hardware de gama alta; el autor lo ejecuta en 2× NVIDIA DGX Spark (GB10, sm_121a) con CUDA 13.
- No hay datos publicados sobre ejecución en GPU de consumo (RTX 4090 y similares) en la información disponible.
- Despliegue soportado: spark.cu v7 (binario precompilado del autor, con parche de visión Pixtral y CJK Band 0 W2 LM head) mediante scripts/launch_heretic_v7.sh, configurando MODEL_DIR y EAGLE3_FILE.
- No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Throughput medido en un DGX Spark: 118,31 tok/s agregados con 4 vías concurrentes en zh y 77,40 tok/s tras decodificación de visión.
- El entrenamiento del drafter se completó en ~2 h 25 min en 2× DGX Spark con ConnectX-7 RoCE v2.

## Comparativa con modelos similares

| Modelo | Rol | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW (este) | Drafter EAGLE-3 + HASS | 210 MB (25 tensores) | No disponible (stack: 262K max_seq) | mistral-5-ecosystem-open-weight | Especializado en zh-TW, emoji, think y tool calling; aceptación global 32,8% |
| andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap (blackfrost) | Drafter EAGLE-3 base | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Punto de partida del warm-start; aceptación a0 de 50,2% frente a 65,7% de esta versión |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | Modelo base MoE | 95B totales / A7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Modelo principal que consume el drafter; sin drafter no hay aceleración especulativa |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base MoE | 95B totales / A7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Compatible con el drafter según el autor |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: solo funciona como drafter acoplado a NemoChonk-Nano-95B-A7B-Heretic o al Preview; no produce respuestas por sí solo.
- El rendimiento degrada en japonés: ja_fallback_t0 cae un 6,3% frente a la línea base (de 66,25 a 62,09), por lo que no es adecuado para cargas ja.
- La aceptación en tool calling, aunque mejora mucho respecto al drafter previo, se queda en el 51,1% en a0; no es un valor alto en términos absolutos.
- El despliegue documentado depende de spark.cu v7 y de hardware GB10 (sm_121a) con CUDA 13; no hay evidencia publicada de funcionamiento en otros backends (vLLM, llama.cpp, TGI).
- La licencia mistral-5-ecosystem-open-weight (campo license: other) impone condiciones específicas de uso comercial que deben revisarse en LICENSE.md antes de producción.
- El repositorio solo contiene los pesos del drafter; no incluye los pesos del modelo base, que deben obtenerse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular; no hay validación independiente de los resultados declarados.
- El entrenamiento se hizo con 1,64M tokens on-policy, un volumen reducido que puede limitar la generalización fuera de los dominios cubiertos (zh-TW, tool calling, código, inglés).
- Riesgo de alucinación heredado del modelo base; el drafter no lo mitiga, solo acelera la decodificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Binario spark.cu v7 + parches de visión/CJK: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark
- Fork de spark.cu y scripts de entrenamiento: https://github.com/momokokong/spark.cu
- Modelo base Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo base Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter de partida (blackfrost): https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap
