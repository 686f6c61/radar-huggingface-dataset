# Hippo0x0/MNN-Pocket-0.3B-VL

## Resumen
MNN-Pocket-0.3B-VL es una adaptacion multimodal (vision-lenguaje) bilingue chino-ingles del modelo de texto taobao-mnn/MNN-Pocket-0.3B, publicada por el usuario Hippo0x0 bajo licencia Apache-2.0. Combina un codificador visual SigLIP2-NaFlex completamente descongelado (85,8 M de parametros) con un proyector de 3,56 M y el backbone LLM congelado de 310 M, al que se acopla un adaptador LoRA de 14,34 M, para un total de aproximadamente 412 M de parametros.

El modelo esta disenado para percepcion visual en dispositivo (edge AI), OCR de escenas naturales, rechazo ante alucinaciones y conmutacion a modo texto puro sin degradacion. Su principal innovacion practica es el doble modo: con la imagen desactivada se desactivan los 196 adaptadores LoRA y el comportamiento de texto coincide exactamente con el modelo base congelado.

Se distribuye como preview de investigacion reproducible en menos de 100 unidades de computo de Colab, con empaquetado MNN para movil (INT4 en el LLM, INT8 en vision) y pesos en safetensors para PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: SigLIP2-NaFlex (vision) + proyector PixelShuffle + LLM Qwen3 con LoRA |
| Parametros totales | ~412 M (85,8 M vision + 3,56 M proyector + 310 M LLM + 14,34 M LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (LLM backbone) |
| Tipos de cuantizacion | INT4 (LLM movil), INT8 (pesos visuales), BF16 (inferencia PyTorch) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors 198 MB, model_merged.safetensors 860 MB), paquete MNN |

## Arquitectura y entrenamiento
La arquitectura encadena tres bloques: un codificador visual google/siglip2-base-patch16-naflex de 12 capas con relacion de aspecto nativa y resolucion dinamica, un proyector NaFlexPixelShuffleProjector (shuffle 2x2, MLP GELU de 2 capas, RMSNorm y tokens especiales 2D image_newline y tile_sep) y el backbone LLM taobao-mnn/MNN-Pocket-0.3B (28 capas, dimension 896, familia Qwen3). Sobre el LLM se aplica LoRA con rango 32 y alpha 32 en las proyecciones q/k/v/o/gate/up/down, con dropout 0,05 y 196 adaptadores en total; el backbone permanece 100 % congelado.

El entrenamiento consta de dos fases: Stage-V1 con aproximadamente 520 K imagenes de alineacion y Stage-V2/V3 con aproximadamente 590 K muestras de SFT multimodal y OCR en chino, durante 1,0 epoca y 4.610 pasos sin valores NaN, con planificacion I.I.D. determinista por offsets de bytes en archivos .npz. Entre las innovaciones destacan el soporte de relacion de aspecto dinamica con bucketing NaFlex-AnyRes (pantallas 9:16, terminales 16:9, documentos A4), una guarda anti-repeticion de OCR que exime los digitos individuales de la penalizacion por repeticion para evitar borrado silencioso de cifras, y el modo dual que permite desactivar LoRA para texto puro con degradacion 0,00 %.

## Capacidades
- Generacion de texto e interpretacion de imagenes (image-text-to-text) en chino e ingles.
- OCR de escenas naturales, documentos, graficos y texto artistico o manuscrito, con precision parcial segun los benchmarks.
- Razonamiento visual sobre preguntas y respuestas de escena (Scene VQA, Doc VQA, ChartQA).
- Modo texto puro con conmutacion exacta: al desactivar LoRA con image=None se preserva el comportamiento del modelo base.
- Guarda anti-repeticion especifica para OCR de digitos.
- Soporte de relacion de aspecto nativa y resolucion dinamica de imagen.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de audio o thinking mode: no disponibles.

## Casos de uso
- OCR en movil: el modelo puede leer texto en capturas de pantalla, documentos o carteles directamente en un iPhone mediante el paquete MNN, con pesos INT4/INT8 que caben en memoria de dispositivo; es adecuado por su tamano de 412 M y su soporte de relacion de aspecto nativa.
- Asistente de accesibilidad en dispositivo: descripcion de imagenes y respuesta a preguntas sobre fotos sin conexion a servidor, aprovechando el modo bilingue zh/en y la inferencia local en Apple Silicon MPS.
- Digitalizacion de graficos y tablas: extraccion de valores de ChartQA y documentos con el proyector NaFlexPixelShuffle, adecuado para informes con relacion de aspecto variable (A4, 16:9).
- Chat multimodal de bajo coste en produccion: despliegue en servidores modestos con PyTorch en bfloat16 o exportacion a MNN, usando el modo texto puro para turnos sin imagen sin perder calidad del LLM base.
- Filtrado y moderacion visual: verificacion de imagenes con rechazo ante alucinaciones (POPE F1 78,25) para pipelines que requieren respuestas conservadoras.
- Prototipado de investigacion: base reproducible con menos de 100 CU de Colab para experimentos de adaptacion LoRA sobre VLM pequenos con evaluacion auditables mediante archivos .predictions.jsonl.

## Benchmarks y rendimiento
Evaluacion al paso 4.610, splits oficiales completos, Apple Silicon MPS en bfloat16, decodificacion greedy.

| Benchmark | Metrica oficial | Resultado v1.0-preview | Desglose clave |
|---|---|---|---|
| OCRBench (test, 1.000) | Subtask-aware (HME100k exact) | 27,30 % (273 pts) | Regular 66,0 %, Artistic 64,0 %, Irregular 48,0 %, Handwriting 44,0 %, Scene VQA 43,0 %, Doc VQA 22,0 %, Non-Semantic 16,0 %, Digits 14,0 %, KIE 8,5 %, HMER 0,0 % |
| ChartQA (test, 2.500) | Relaxed Acc @5 % | 43,12 % (Year-exact 39,44 %) | Augmented 62,64 %, Human 23,60 % |
| TextVQA (val, 5.000) | EvalAI 10-Annotator LOO | 39,63 % | — |
| DocVQA (val, 5.349) | ICDAR ANLS (τ=0,5) | 32,88 % (Raw punct 26,84 %) | — |
| POPE (Full, 9.000) | 3-Split Macro Acc / F1 | 76,82 % / F1 78,25 | Random 79,87 % (F1 80,51) |

El modelo card menciona tambien 5 benchmarks de texto puro (7.194 items) y una comparativa con calibracion v0.1 sobre los mismos IDs, con mejoras notables (por ejemplo ChartQA de 7,50 % a 38,00 % en n=200/500). El throughput en texto puro indicado es de 55,2 tok/s en Apple Silicon MPS.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 1,5 GB; model.safetensors 198 MB y model_merged.safetensors 860 MB, por lo que la inferencia en BF16 requiere aproximadamente 1-2 GB de memoria.
- GPU recomendadas: Apple Silicon (MPS, entorno de evaluacion oficial); GPU de escritorio con al menos 2-4 GB de VRAM para PyTorch.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 4 GB o mas (RTX 3050, RTX 4090, etc.); en movil con el paquete MNN INT4/INT8.
- Opciones de despliegue: MNN (paquete movil y app iOS), PyTorch con safetensors; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: 55,2 tok/s en Apple Silicon MPS para texto puro; no se proporcionan datos de latencia para entrada multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MNN-Pocket-0.3B-VL | ~412 M | 32K | Apache-2.0 | VLM bilingue zh/en, edge AI, modo texto puro exacto |
| taobao-mnn/MNN-Pocket-0.3B | 310 M | 32K | no disponible | Modelo base solo texto, backbone congelado del anterior |
| Alternativas VLM pequenos (p. ej. familia SmolVLM) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- Es un preview de investigacion (v1.0-preview) con alcance declarado honesto; el rendimiento en OCR y documentos es bajo en terminos absolutos (OCRBench 27,30 %, DocVQA 32,88 %).
- La version movil puede leer mal texto pequeno y numeros de camiseta; los benchmarks corresponden al modelo PyTorch en Mac, no al build movil.
- Riesgo de alucinacion mitigado parcialmente con POPE (F1 78,25), pero no eliminado; el modelo card incluye rechazo ante alucinaciones como objetivo, no como garantia.
- Solo soporta chino e ingles; no hay datos de otros idiomas.
- El contexto de 32K corresponde al LLM backbone; no se especifica el limite efectivo con imagenes.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base taobao-mnn/MNN-Pocket-0.3B no tiene licencia listada en la informacion disponible, lo que conviene verificar antes de produccion.
- Sin datos de tool calling, agentes ni despliegue en servidores de inferencia estandar (vLLM, TGI).

## Enlaces
- Hugging Face: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Codificador visual: https://huggingface.co/google/siglip2-base-patch16-naflex
- Demo interactiva: https://huggingface.co/spaces/Hippo0x0/MNN-Pocket-0.3B-VL
- Repositorio iOS: https://github.com/Hippo0x0/MNN-Pocket-0.3B-VL/tree/main/ios
- Paquete MNN: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL/tree/main/mnn/MNN-Pocket-0.3B-VL
- Notas de despliegue: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL/blob/main/mnn/README.md
- Video demo: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL/resolve/main/demo_cases/Pocket-VL-iPhone17Pro-ZH-EN.mp4
