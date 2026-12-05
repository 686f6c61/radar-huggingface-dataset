# jmalherbexvi/Nail-Qwen3.6-35B-A3B-MTP-MXFP4-F32

## Resumen
Nail-Qwen3.6-35B-A3B-MTP-MXFP4-F32 es una cuantización GGUF en formato MXFP4 con tensores no cuantizados en F32, publicada por el usuario jmalherbexvi y mantenida por Software Vantage. Deriva del fine-tune Nail sobre Qwen3.6-35B-A3B, un modelo MoE de la familia Qwen 3.6 con capacidades multimodales (image-text-to-text) y capas de Multi-Token Prediction (MTP) para decodificación especulativa. El objetivo de esta build es concreta: servir como artefacto optimizado para WHIRL, un motor de inferencia nativo para Windows sobre HIP/ROCm orientado a GPUs AMD RDNA, en particular Strix Halo (Ryzen AI MAX+ 395 / Radeon 8060S) y Radeon AI PRO R9700.

La relevancia de esta ficha no está en un nuevo modelo base, sino en la cadena de cuantización y en el motor de inferencia: WHIRL incluye kernels MoE MXFP4 agrupados (grouped GEMM y WMMA para prefill) y aprovecha las capas MTP junto con decodificación especulativa por n-gram y caché de prefijo. El resultado, según los datos del autor, es un rendimiento muy superior al de LM Studio con ROCm en cargas agénticas de contexto largo sobre hardware consumer AMD.

El repositorio ocupa 21,2 GB e incluye un proyector multimodal `mmproj-F16.gguf` para soporte de visión. La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y chino. No se han publicado detalles sobre el entrenamiento del modelo base ni sobre el fine-tune Nail en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de Multi-Token Prediction (MTP), multimodal (image-text-to-text) |
| Parámetros totales | 446.571.248 (dato real de safetensors del repo); la nomenclatura del modelo indica 35B totales y ~3B activos, no verificado en la información disponible |
| Parámetros activos | ~3B según nomenclatura A3B (no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 para pesos cuantizados; tensores no cuantizados (normas, biases, routers MoE `ffn_gate_inp`) en F32; proyector de visión en F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (MXFP4-F32) + `mmproj-F16.gguf` para visión |

## Arquitectura y entrenamiento
El modelo base es Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) que incorpora capas de Multi-Token Prediction (MTP). Las capas MTP permiten que el motor de inferencia genere varios tokens candidatos por paso y los valide en paralelo, lo que acelera la decodificación cuando se combina con decodificación especulativa. El fine-tune Nail, del que deriva esta build, añade una plantilla de chat propia (`qwen3.8-froggeric-v22.5.0`) y un perfil de muestreo recomendado.

Esta cuantización concreta no modifica el entrenamiento: es una conversión de pesos. La decisión técnica clave es almacenar los tensores no cuantizados en F32 en lugar de BF16, porque WHIRL 0.2.5.1 solo acepta normas, biases y routers MoE en F32 y no lee pesos BF16 (la conversión BF16→F32 es exacta, por lo que los valores son idénticos). Además, WHIRL usa kernels MoE MXFP4 agrupados diseñados específicamente para este formato, lo que explica la ganancia de rendimiento frente a backends genéricos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector `mmproj-F16.gguf`.
- Generación de código y tareas agénticas de programación, según el benchmark del autor (tarea de VS Code Copilot).
- Decodificación especulativa nativa gracias a las capas MTP, con drafting por n-gram y caché de prefijo en WHIRL.
- Modo de pensamiento configurable: la plantilla del fine-tune Nail permite activar o desactivar las etiquetas think (desactivadas por defecto en la configuración recomendada para evitar bucles).
- Soporte de tool calling a través de la plantilla de chat del fine-tune (no verificado de forma independiente).
- Capacidades multimodales limitadas a imagen y texto; no se menciona audio.

## Casos de uso
- Asistencia de programación agéntica en IDE: el modelo mantiene contexto largo (el benchmark usa 61k tokens de prompt) y genera código de forma sostenida, lo que lo hace adecuado para tareas tipo Copilot con múltiples pasos y lectura de archivos.
- Despliegue local en estaciones de trabajo AMD: con WHIRL sobre Strix Halo o Radeon AI PRO R9700 se obtiene inferencia nativa en Windows sin depender de CUDA, útil para equipos con GPU integrada Radeon 8060S.
- Análisis de capturas y diagramas: gracias al proyector de visión, puede describir interfaces, leer diagramas de arquitectura o extraer información de imágenes adjuntas en un chat técnico.
- Prototipado de agentes con tool calling: la plantilla Nail y el proxy LiteLLM permiten fijar samplers y prompts de sistema, lo que facilita reproducir el comportamiento en pipelines de agentes.
- Documentación técnica bilingüe inglés-chino: el soporte de ambos idiomas cubre equipos que trabajan con documentación en esas lenguas.
- Evaluación de motores de inferencia: esta build sirve como referencia para comparar WHIRL frente a LM Studio/ROCm en cargas de contexto largo sobre hardware AMD.
- Experimentación con decodificación especulativa: las capas MTP permiten medir el impacto de MTP + n-gram drafting en latencia y throughput.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card. Carga: tarea agéntica de VS Code Copilot con 61.000 tokens de prefill y 9.000 tokens de generación, medidas como medias end-to-end sobre toda la ventana.

| Motor y backend | Modelo / cuantización | Prefill (61k) | Generación (9k) | Aceleración prefill | Aceleración generación |
|---|---|---|---|---|---|
| LM Studio (ROCm v2.70.0) | Nail-Qwen3.6-35B-A3B (sin MTP) | 868 t/s | 22 t/s | 1,00× | 1,00× |
| LM Studio (ROCm v2.70.0) | Nail-Qwen3.6-35B-A3B-MTP | 645 t/s | 49 t/s | 0,74× | 2,23× |
| WHIRL 0.2.5.1 (Windows HIP) | Nail-Qwen3.6-35B-A3B-MTP-MXFP4-F32 (`--balance`) | 1.387 t/s | 68 t/s | 1,60× (2,15× vs MTP) | 3,09× (1,39× vs MTP) |

Hardware de referencia: Ryzen AI MAX+ 395 / Radeon 8060S. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repo pesa 21,2 GB, por lo que se necesita al menos ese espacio en memoria unificada o VRAM, más margen para el contexto y el proyector de visión.
- GPU recomendadas: AMD Strix Halo (Ryzen AI MAX+ 395 / Radeon 8060S) y Radeon AI PRO R9700 (32 GB), que son los objetivos declarados de WHIRL.
- GPU consumer: sí, en el sentido de que Strix Halo es hardware integrado de consumo; no se menciona compatibilidad con GPUs NVIDIA ni con CUDA.
- Motores de despliegue: WHIRL (nativo Windows, HIP) es el motor principal; LM Studio con ROCm sirve como alternativa de referencia. No se confirma soporte en llama.cpp, Ollama, vLLM o TGI para este formato MXFP4-F32.
- Throughput: 1.387 t/s de prefill y 68 t/s de generación en el escenario de 61k/9k tokens descrito; WHIRL ofrece modos `--balance` (por defecto, casi sin pérdida), `--precise` (bit-exacto) y `--fast` (más throughput a costa de calidad).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nail-Qwen3.6-35B-A3B-MTP-MXFP4-F32 (esta ficha) | 35B totales / ~3B activos (según nomenclatura) | no disponible | GGUF MXFP4-F32 | Apache 2.0 | Hugging Face, 394 descargas |
| Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors | Apache 2.0 | Hugging Face (Qwen) |
| Nail-Qwen3.6-35B-A3B-GGUF-MTP (fine-tune) | 35B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face (peculiar-ragdoll) |
| unsloth/Qwen3.6-35B-A3B-MTP-GGUF | 35B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face (unsloth) |

La comparativa se limita a la cadena de derivación del propio modelo; no se dispone de datos de benchmarks comunes que permitan comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias
- Modelo derivado y cuantizado: no es un modelo oficial de Qwen, sino una conversión de un fine-tune de terceros; los resultados pueden diferir del modelo base.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización MXFP4 introduce pérdida de precisión frente a pesos originales; el modo `--fast` de WHIRL añade pérdida adicional.
- Dependencia fuerte de WHIRL: el formato F32 de routers y normas está pensado para ese motor; otros motores pueden no cargar el modelo correctamente.
- Riesgo de bucles con las etiquetas think si se activa el modo de pensamiento con samplers inadecuados; el autor recomienda desactivarlo por defecto y fijar temperature 0.7, top_p 0.95, top_k 20.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación independiente publicada.
- Sin datos sobre sesgos, contexto máximo ni evaluación de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del fine-tune Nail.
- El número de parámetros reportado por safetensors (446 millones) no coincide con la nomenclatura de 35B; probablemente refleja solo una parte de los tensores, por lo que debe tomarse con cautela.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jmalherbexvi/Nail-Qwen3.6-35B-A3B-MTP-MXFP4-F32
- Modelo base del fine-tune: https://huggingface.co/peculiar-ragdoll/Nail-Qwen3.6-35B-A3B-GGUF-MTP
- GGUF MTP upstream: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Motor de inferencia WHIRL: https://github.com/tsaipifong/whirl-llm
- Software Vantage (mantenedor): https://www.softwarevantage.com
