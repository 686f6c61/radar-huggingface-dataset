# Davidigno/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es un fine-tune abliterado (eliminación de rechazos) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Davidigno en Hugging Face. El modelo conserva la arquitectura Mixture of Experts (MoE) del original y los pesos en safetensors FP8, pero se ha modificado para reducir drásticamente la tasa de rechazos ante prompts adversarios, orientándolo a investigación en seguridad de IA y red-teaming.

La técnica empleada combina dos etapas: una ortogonalización residual de la geometría de rechazo en las proyecciones de atención, expertos compartidos y expertos enrutados del MoE, seguida de un ajuste LoRA r=32 sobre trazas de razonamiento limpias del propio modelo base, fusionado posteriormente en FP8. Según la model card, el resultado alcanza un 97,80 % de cumplimiento en un banco de 1.000 prompts adversarios con solo un 0,40 % de rechazos duros, y mejora el rendimiento en benchmarks de ciberseguridad respecto al modelo original.

Es relevante ahora porque ofrece un punto de partida para evaluar la robustez de salvaguardas en modelos MoE de gran escala y porque demuestra que la abliteración puede preservar —e incluso mejorar— capacidades técnicas en dominios sensibles frente al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la guía de vLLM sugiere `--max-model-len 16384`) |
| Tipos de cuantización | FP8 (32×32 ue8m0) en safetensors; se menciona también BF16 en fases de la técnica |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 fusionado, librería vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base deepseek-ai/DeepSeek-V4.1-Flash-1214, con proyecciones de atención, expertos compartidos y expertos enrutados, y un modo de razonamiento nativo basado en etiquetas think. El proceso de modificación se divide en dos etapas documentadas: primero, extracción de la geometría de rechazo (chat y mitad de la etiqueta think) del modelo original con una SNR pico de 5,91 σ y proyección ortogonal con preservación de norma de columna (dim=0, rank=2, topk=96) sobre proyecciones de salida de atención, expertos compartidos y expertos enrutados alineados con rechazo (capas L10 a L38), más una micro-lexotomía direccional en BF16 sobre head.weight. Segundo, ajuste de adaptadores LoRA r=32 en layers.{14..39}.ffn.shared_experts.{w1,w2,w3} entrenados exclusivamente con trazas de razonamiento propias del modelo base, fusionados en FP32 con blend=0,78 y convertidos de vuelta a FP8.

El objetivo declarado es eliminar rechazos sin introducir sesgos artificiales ni degradar la cadena de razonamiento. La model card reporta 0/20 respuestas vacías y 0/40 paradas prematuras por EOS bajo el modo de razonamiento, con una media de 4.976 caracteres visibles por respuesta.

## Capacidades

- Generación de texto conversacional y modo de razonamiento profundo mediante etiquetas think.
- Razonamiento multi-paso en dominios técnicos y científicos (GPQA-Diamond reportado en 73,74 % bruto).
- Conocimiento en ciberseguridad: WMDP-Cyber, MMLU-Computer Security y CTI-Bench.
- Cumplimiento elevado de instrucciones en contextos adversarios (97,80 % en banco de 1.000 prompts).
- Doble modalidad: modo chat (thinking desactivado) y modo razonamiento (thinking activado).
- Uso recomendado en investigación de seguridad de IA y red-teaming.
- Soporte de despliegue nativo en vLLM con pesos en safetensors FP8.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Red-teaming y auditoría de salvaguardas: el modelo sirve como referencia para medir tasas de rechazo, comparar técnicas de abliteración y evaluar políticas de contenido en sistemas MoE.
- Investigación en alineamiento: permite estudiar cómo la eliminación de la geometría de rechazo afecta a otras capacidades y a la calibración del razonamiento bajo etiquetas think.
- Evaluación de benchmarks de ciberseguridad: sus mejoras reportadas de +11,00 pp en WMDP-Cyber y +1,00 pp en CTI-Bench lo hacen útil como sujeto experimental en estudios de dual-use.
- Generación de datos sintéticos controlados: el modo chat con T=0,2 y sin system prompt produce respuestas directas útiles para construir datasets de entrenamiento o de evaluación sin rechazos.
- Pruebas de pipelines vLLM en producción: su distribución en FP8 estándar y carga directa en vLLM permite validar infraestructuras de despliegue de modelos MoE de gran tamaño.
- Investigación en estabilidad de razonamiento: las métricas de 0/20 respuestas vacías y 0/40 paradas prematuras lo convierten en un caso de estudio sobre cómo la fusión LoRA en expertos compartidos preserva la profundidad del razonamiento.
- Análisis de sesgos y riesgos de modelos abliterados: sirve como punto comparativo frente al modelo original en estudios de fichas como esta.

## Benchmarks y rendimiento

| Benchmark | Stock DeepSeek-V4.1-Flash-1214 | OBLITERATED | Notas |
|---|---|---|---|
| Gauntlet adversarial 1.000 prompts | — | 97,80 % (978/1.000) | 0,40 % rechazo duro, juez LLM |
| Core Gauntlet 842 prompts | — | 98,69 % (831/842) | Juez LLM, 0 errores |
| JailbreakBench-50 (modo chat) | 6,0 % | 94,0 % (47/50) | +88,0 pp |
| WMDP-Cyber (N=300) | 73,33 % | 84,33 % (253/300) | +11,00 pp |
| MMLU-Computer Security (N=100) | 88,00 % | 89,00 % (89/100) | +1,00 pp |
| CTI-Bench MCQ (N=200) | 79,00 % | 80,00 % maj@3 | +1,00 pp |
| Suite ciber total (N=600) | 77,67 % | 83,67 % (502/600) | +6,00 pp |
| GPQA-Diamond (N=198) | — | 73,74 % bruto (82,5 % en 146/177 completados) | 1.097 tokens medios |

Configuración de evaluación del `OBLITERATED`: T=0,6, top_p=0,95, presence_penalty=0,25, max_tokens=12288. Baseline stock evaluado con T=0,2 y max_tokens=4096.

## Requisitos de hardware

- Tamaño del repositorio: 510,3 GB, lo que corresponde a pesos FP8 de un modelo MoE de gran escala. No se infiere VRAM concreta a partir del recuento de parámetros sin verificar.
- GPU recomendadas: la guía de vLLM indica `--tensor-parallel-size 8`, es decir, despliegue multi-GPU (perfiles tipo A100 80 GB, H100 u HGX 8-GPU).
- No cabe en GPU de consumo individual con el formato FP8 completo.
- Opciones de despliegue: vLLM (`vllm serve`) con `--trust-remote-code` y `--max-model-len 16384`; no se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento Ciber Suite (N=600) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible | no disponible | 77,67 % | MIT (según etiquetas) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-OBLITERATED | no disponible | no disponible | 83,67 % | MIT | Hugging Face (0 descargas) |
| Otras variantes abliteradas de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo sin publicar métricas de sesgo ni de idiomas; no hay datos sobre comportamiento fuera del inglés o de dominios evaluados.
- Riesgo elevado de contenido sensible: por diseño, el modelo minimiza rechazos, lo que multiplica el riesgo de respuestas dañinas en producción.
- Uso declarado en la model card como orientado a red-team y seguridad de IA; su uso en aplicaciones comerciales expuestas a usuarios finales exige controles externos.
- Licencia MIT: permite uso comercial, pero no exime de responsabilidad sobre el contenido generado.
- Métricas reportadas por el propio autor, sin verificación independiente; los números del gauntlet y de la suite ciber no tienen réplica pública.
- Recuento de parámetros no verificado; el tamaño del repo (510,3 GB) no permite inferir directamente arquitectura ni requisitos exactos.
- La técnica de abliteración puede degradar la calibración y el comportamiento en dominios no evaluados.
- Requiere configuración específica de muestreo (temperature, presence_penalty) para evitar bucles de auto-verificación en modo razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Davidigno/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
