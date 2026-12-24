# listeningpost/decidevision

## Resumen
decidevision es un modelo multimodal de vision y decision de texto-imagen desarrollado por listeningpost, construido sobre el backbone Qwen/Qwen3.5-27B. Resuelve tareas de clasificacion y decision visual con un diseno de "single-backbone": un unico backbone de 27,78B de parametros mas un modulo diferencial SVD LoRA de 3,60 GB (rango 256/128) que anade 1,93B de parametros unicos, alcanzando 29,72B totales servidos.

El modelo se presenta como flagship de vision en el rango <=35B, con un Decision Index publico de 84,51 sobre 12.210 peticiones sin errores. Su relevancia reside en la verificacion completa en una sola GPU RTX PRO 6000 Blackwell (96 GB) con 58,2 GB de VRAM y latencias por debajo de 1 segundo en todos los percentiles. Incluye ademas OCR empaquetado (PP-OCRv5 mobile) sin descargas externas de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal sobre Qwen3.5-27B con modulo SVD LoRA diferencial (single-backbone) |
| Parametros totales | 29,72B (27,78B backbone + 1,93B unicos del LoRA + 8,6M readout) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (torch.float8_e4m3fn) en capas lineales de lenguaje; torres de vision en BF16/FP32; FP16 reversible en CPU |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors |
| Tarea | image-text-to-text |
| Tamano del repositorio | 114,2 GB |
| Modelo base | Qwen/Qwen3.5-27B |

## Arquitectura y entrenamiento
decidevision emplea una arquitectura de backbone unico: toma Qwen3.5-27B como columna vertebral multimodal (lenguaje y vision) y le superpone un modulo de diferencia en forma de LoRA de rango 256/128 (3,60 GB) que reconstruye localmente un segundo "experto" (expert2_peshi_reconstructed) a partir de expert1_singvl y metadata. Este enfoque permite disponer de dos comportamientos de decision sin duplicar todo el modelo, manteniendo 29,72B parametros unicos servidos.

El motor de inferencia LPApexVisionEngine cuantiza en streaming las capas lineales del lenguaje a FP8 nativo mientras conserva las torres de vision intactas en BF16/FP32 y los readouts de decision tipados (dual_gate_tau=0.58). Incorpora cache KV de prefijo causal multi-pregunta para amortizar contexto en tareas de vision con multiples preguntas, y diales CPU reversibles en FP16 (<2,5 GB RAM) con undo atomico en menos de 1 ms. No se documenta en la informacion disponible el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades
- Generacion de texto condicionada a imagen (image-text-to-text) y decision visual tipada.
- Clasificacion y extraccion de decisiones estructuradas mediante readouts dedicados (dual_gate_tau configurable).
- Reconocimiento optico de caracteres integrado (PP-OCRv5 mobile) para deteccion y reconocimiento de texto en imagenes.
- Procesamiento de imagenes de hasta 1,6 MP (max_pixels=1.638.400).
- Cache KV de prefijo causal multi-pregunta para escenarios con varias consultas sobre la misma imagen.
- Despliegue en una sola GPU con cuantizacion FP8 en capas de lenguaje.
- No se especifica soporte de tool calling, agentes, ni capacidades multilingues en la informacion disponible.

## Casos de uso
- Clasificacion documental a gran escala: el modelo procesa imagenes de hasta 1,6 MP y emite decisiones tipadas, adecuado para pipelines de triaje de documentos con latencia p50 de 278,5 ms.
- KYC y verificacion de identidad: la combinacion de OCR integrado (PP-OCRv5 mobile) y readouts de decision permite verificar documentos de identidad sin dependencias externas.
- Control de calidad industrial por imagen: el motor FP8 en una sola GPU y la cache de prefijo multi-pregunta sirven para inspeccionar multiples consultas sobre la misma imagen de producto.
- Enrutado visual en produccion: el Decision Index de 84,51 sobre 12.210 peticiones indica un comportamiento medido que puede usarse como componente de seleccion en sistemas de moderacion de contenido.
- Analisis de facturas y recibos: la extraccion OCR empaquetada y los readouts estructurados encajan en flujos de captura y validacion de gasto.
- Sistemas de atencion con adjuntos: el modelo puede combinar OCR y decision visual para responder preguntas sobre imagenes enviadas por el usuario, aunque no se documenta longitud de contexto.
- Procesamiento en borde con GPU profesional: la verificacion en RTX PRO 6000 Blackwell (58,2 GB VRAM) y las utilidades CPU con undo reversible facilitan despliegues con requisitos deterministas de latencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Vision Decision Index 0.3 | 84,51 (84,5068) |
| Peticiones evaluadas | 12.210 / 12.210 (0 errores, 0 faltantes) |
| Latencia mediana (p50) | 278,5 ms |
| Latencia media | 352,9 ms |
| Latencia p80 | 400,0 ms |
| Latencia p95 | 838,7 ms |
| Workers | 1 |
| Hardware | 1 x NVIDIA RTX PRO 6000 Blackwell Server Edition |
| VRAM usada | 58,2 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 58,2 GB verificada en el motor FP8 sobre RTX PRO 6000 Blackwell (96 GB).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (verificada); el resto de GPUs no esta documentado.
- GPU de consumo: no se indica compatible; el uso de VRAM (58,2 GB) supera lo habitual en RTX 4090 (24 GB) segun los datos disponibles.
- Almacenamiento: repositorio de 114,2 GB; reconstruccion local del segundo experto (3,60 GB LoRA) al primer load.
- Opciones de despliegue: motor propietario LPApexVisionEngine y utilidad `decision-index vision pipeline`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: p50 278,5 ms, media 352,9 ms, p80 400,0 ms, p95 838,7 ms con workers=1.
- Diales CPU reversibles en FP16 con <2,5 GB de RAM y undo atomico en <1 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| decidevision | 29,72B (multi-expert via SVD LoRA) | no disponible | mitnc-1.0 | Hugging Face, uso abierto bajo licencia propia |
| Qwen/Qwen3.5-27B | 27B | no disponible | depende del modelo base | Hugging Face |
| Alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma tarea de decision visual no esta disponible: el conjunto de benchmarks difiere (Decision Index propio frente a metricas estandar) y la informacion no proporciona resultados de terceros para comparar directamente.

## Limitaciones y advertencias
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: el modelo genera texto y readouts tipados; no se publica evaluacion de alucinacion fuera del Decision Index.
- Idiomas: no disponibles, lo que impide garantizar cobertura multilingue.
- Longitud de contexto: no disponible, con impacto directo en escenarios multi-turno y documentos largos.
- Licencia: mitnc-1.0 etiquetada como "other"; revisar los terminos de uso comercial en LICENSE antes de producción.
- Hardware: verificacion limitada a RTX PRO 6000 Blackwell (58,2 GB VRAM); el despliegue en GPUs de consumo no esta confirmado.
- Carga inicial: la reconstruccion local del segundo experto (LoRA r256) y la carga del OCR empaquetado requieren pasos de preparacion en el primer arranque.
- Resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) no disponibles, lo que dificulta la comparacion objetiva con modelos similares.

## Enlaces
- Hugging Face: https://huggingface.co/listeningpost/decidevision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia: incluida en el repositorio (archivo LICENSE, mitnc-1.0)
- No se han proporcionado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
