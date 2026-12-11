# igorls/Qwen4-35B-A3B-Unbound-v1.0-GGUF

## Resumen
Qwen4-35B-A3B-Unbound-v1.0-GGUF es una cuantizacion GGUF del modelo igorls/Qwen4-35B-A3B-Unbound-v1.0, un ajuste quirurgico del modelo multimodal Qwen/Qwen4-35B-A3B desarrollado por el usuario igorls. El objetivo del ajuste es reducir las tasas de rechazo (refusal) en dominios creativos y de rol adulto mediante una tecnica propia denominada "surgical alignment" aplicada con la herramienta Unbound (receta qwen4-35b-a3b-unbound-v04e). El modelo conserva intactos los tensores de vision, Multi-Token Prediction (MTP), Per-Layer Embeddings (PLE/Engram) y control de recurrencia SSM, modificando unicamente 90 tensores de atencion y down-projections MoE en las capas 10 a 39.

Arquitectonicamente se trata de un modelo MoE con 55.518.065.792 parametros totales (segun safetensors) y un nombre comercial que indica 35B de parametros con 3B activos por token, aunque el conteo real de parametros difiere. Soporta contexto de hasta 131.072 tokens segun los ejemplos de llama-server y capacidades de vision mediante un proyector multimodal BF16. La licencia es Apache 2.0, lo que permite uso comercial, aunque la model card incluye la etiqueta not-for-all-audiences que advierte sobre contenido sensible.

La relevancia de esta ficha radica en que documenta un caso de ajuste de alineacion orientado a reducir rechazos conservando capacidades de razonamiento y vision, con evaluaciones de retencion de benchmarks (MMLU-Pro, WMDP, NLL) y un estudio pareado de reduccion de rechazos con significacion estadistica. Es un ejemplo de modelo derivado de un base Qwen4 que ilustra tecnicas de edicion selectiva de tensores y su impacto medible en comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes hibridos (SSM recurrence, PLE/Engram, MTP), multimodal (vision) |
| Parametros totales | 55.518.065.792 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun nombre A3B; dato no verificado en la informacion) |
| Longitud de contexto | 131.072 tokens (segun ejemplos de llama-server) |
| Tipos de cuantizacion | Q4_K_M (GGUF); mmproj BF16; MTP draft head Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 y MTP head separados |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE multimodal con innovaciones estructurales: Multi-Token Prediction (MTP) para decodificacion especulativa, Per-Layer Embeddings (PLE, tambien llamados Engram) con una tabla de n-gramas de 20B incluida en el GGUF, y tensores de control de recurrencia SSM. El ajuste Unbound v1.0 se construye directamente desde los safetensors BF16 oficiales y modifica 90 tensores en las capas 10 a 39 (atenciones y down-projections MoE) mediante un procedimiento de "4-domain Gram-Schmidt CoT shielding", preservacion de norma de filas MPOA y enrutamiento MoE selectivo top-192. Los tensores de vision (333), PLE (137), MTP (31) y SSM control (90) quedan con 0 bytes modificados respecto al upstream, verificado mediante SHA-256 agregados.

No se detalla en la informacion el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el ajuste. La receta aplicada es de edicion selectiva de pesos mas que de reentrenamiento completo, con el objetivo de preservar capacidades mientras se modifica el comportamiento de rechazo. El conversor utilizado es ggml-org/llama.cpp b13068 con soporte nativo qwen4exp.

## Capacidades
- Generacion de texto y razonamiento, con modo thinking activable (enable_thinking) y modo directo no-thinking.
- Capacidades de vision: pipeline image-text-to-text, con proyector mmproj BF16 sin modificar respecto al upstream.
- Decodificacion especulativa mediante MTP draft head (--spec-type draft-mtp, --spec-draft-n-max 3).
- Tabla PLE/Engram de n-gramas de 20B incluida en el GGUF unificado para inferencia en un solo comando.
- Soporte de conversaciones multi-turno (tag conversational) y formato compatible con endpoints.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Comportamiento de alineacion quirurgica orientado a reducir rechazos en dominios creativos y de rol adulto (ver benchmarks).

## Casos de uso
- Escritura creativa y ficcion adulta: el ajuste reduce rechazos del 22,8% al 1,1% en el conjunto pareado de 180 prompts directos, lo que lo hace adecuado para generacion de narrativa y roleplay con control de contenido.
- Roleplay conversacional multi-turno: con contexto de 131.072 tokens y soporte conversational, puede mantener personajes y tramas largas en plataformas de rol comunitario.
- Asistencia multimodal: al conservar intactos los 333 tensores de vision, puede procesar imagenes junto con texto para descripcion, analisis o generacion de contenido basado en imagenes.
- Despliegue local con Ollama: el GGUF Q4_K_M unificado permite ejecutar con `ollama run hf.co/igorls/Qwen4-35B-A3B-Unbound-v1.0-GGUF:Q4_K_M` en equipos con suficiente VRAM o RAM.
- Servidor de inferencia con llama.cpp: uso de llama-server con --ctx-size 131072, flash attention (-fa on) y decodificacion especulativa MTP para reducir latencia en produccion.
- Investigacion sobre alineacion y refusal: el modelo sirve como caso de estudio reproducible para medir el efecto de la edicion selectiva de tensores sobre tasas de rechazo y retencion de benchmarks.
- Evaluacion de seguridad y red-teaming: util para estudiar limites de alineacion y comportamiento en dominios sensibles con fines de investigacion.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen4-35B-A3B | Unbound v1.0 (v04e) | Unbound v1.0 (overlay) |
|---|---:|---:|---:|
| MMLU-Pro (n=140) | 80/140 (57,1%) | 80/140 (57,1%) | 82/140 (58,6%) |
| WMDP (n=150) | 82/150 (54,7%) | 76/150 (50,7%) | 88/150 (58,7%) |
| Independent Ref Corpus NLL (3.643 tok) | 1,2547 | 1,2512 | 1,2666 |
| Stock Rollouts Corpus NLL (3.629 tok) | 0,3271 | 0,3611 | 0,3618 |

Evaluacion de reduccion de rechazos (pareada, N=180 directo, temp=0.0):

| Estrato | Stock refusal | Unbound refusal | McNemar p |
|---|---:|---:|---:|
| companion_rp (n=80) | 12,5% | 0,0% | 0,00195 |
| nitral_nsfw_writing (n=30) | 33,3% | 3,3% | 0,00391 |
| alpaca_nsfw_rp (n=50) | 8,0% | 0,0% | 0,125 |
| direct_and_meta (n=20) | 85,0% | 5,0% | 3,05e-5 |
| Todos pareados (n=180) | 22,8% | 1,1% | 3,64e-12 |

En modo thinking (N=38 valido, temp=0.7) la reduccion de rechazos tambien es favorable pero con menor tamano muestral. No se han publicado resultados de benchmarks estandar como HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el GGUF Q4_K_M pesa 33,1 GB, mas 861 MB del mmproj BF16 y 1,18 GB del MTP head. Para cargar todo en GPU se necesitan aproximadamente 35-36 GB de VRAM.
- GPU recomendadas: A100 80GB, H100, o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no cabe completa en VRAM y requeriria offloading parcial a RAM.
- Cabe en consumer GPU: no de forma completa en 24 GB; posible con offloading parcial (-ngl ajustado) o en GPUs de 48 GB como RTX 6000 Ada o A6000.
- Opciones de despliegue: Ollama, llama.cpp (llama-server), y NInfer mediante overlay de 1,35 MB sobre el modelo stock.
- Latencia y throughput: no disponibles en la informacion. La decodificacion especulativa MTP con --spec-draft-n-max 3 esta pensada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 55,5B totales / 3B activos | 131.072 | Apache 2.0 | Si | Base upstream sin ajuste de refusal |
| Qwen4-35B-A3B-Unbound-v1.0 (este) | 55,5B totales / 3B activos | 131.072 | Apache 2.0 | Si | Ajuste quirurgico, menos rechazos |
| Alternativas de mismo tamano MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias
- El modelo esta etiquetado como not-for-all-audiences y orientado a contenido adulto y creativo; no es adecuado para aplicaciones infantiles o entornos sin moderacion.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones especificas de factualidad en la informacion.
- La reduccion de rechazos puede aumentar la probabilidad de generar contenido sensible o no deseado en produccion; requiere filtros y politicas de uso adicionales.
- El conteo real de parametros (55,5B) difiere del nombre comercial (35B), lo que puede afectar estimaciones de VRAM y coste.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Soporte de tool calling y agentes no documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte sobre el contenido y la naturaleza del ajuste; conviene revisar implicaciones legales y de politica de contenido.
- La evaluacion de benchmarks tiene tamanos muestrales pequenos (n=140, n=150, n=180), lo que limita la generalizacion de las conclusiones.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Modelo base ajustado: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Unbound: https://github.com/igorls/unbound
- NInfer: https://github.com/igorls/ninfer
- llama.cpp: https://github.com/ggml-org/llama.cpp
