# Lazyshu/PyraLM-50M

## Resumen

PyraLM-50M es un modelo de lenguaje decoder-only de 49.814.726 parametros entrenado desde cero por el autor Lazyshu (organizacion EmotionMachine en Hugging Face) con una arquitectura propia denominada PyraLMNext. Se trata de un modelo pequeno (SLM, small language model) pensado para experimentacion y para el ecosistema de leaderboards de modelos por debajo de 50M de parametros, como el Open SLM Leaderboard. Su interes principal no es competir con modelos grandes, sino servir como referencia reproducible de disenos arquitectonicos alternativos en el regimen de los 50M.

La arquitectura combina un transformer de 20 capas con un FFN SwiGLU de tipo piramidal (mas ancho en las primeras capas y mas estrecho en las ultimas), atencion GQA con QK-Norm por cabeza, RoPE, residuales de atencion por bloques y convoluciones depthwise causales para mezcla local. Usa un tokenizador BPE propio de 16.384 tokens y una ventana de contexto de 1.024 tokens. El checkpoint publicado es un unico checkpoint de entrenamiento sin promediar, lo que sugiere que no ha pasado por fases de alineamiento tipo RLHF o DPO.

Es relevante ahora porque el autor lo situa en la estela de la familia PyraLM (3M, 10M, 50M, 100M) y lo evalua frente a otros SLM de menos de 50M en tareas de sentido comun y razonamiento basico. Los resultados declarados son modestos pero coherentes con su tamano, y destacan especialmente en ARC-Easy y PIQA frente a pares comparables de la misma franja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only piramidal (PyraLMNextForCausalLM), 20 capas |
| Parametros totales | 49.814.726 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se menciona evaluacion en FP32 local) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

PyraLM-50M es un transformer decoder-only de 20 capas con `d_model = 512`. La atencion usa GQA con 8 cabezas de query y 2 cabezas KV (`head_dim = 64`), RoPE con `theta = 10000`, QK-Norm por cabeza y una compuerta de salida por cabeza. La capa 0 incorpora ademas una ventana local de 16 tokens. El FFN es un SwiGLU piramidal con dimensiones `[1376x5, 992x5, 752x3, 736x2, 544x5]`, es decir, mas ancho en las primeras capas y progresivamente mas estrecho. Sobre esta base se anaden dos mecanismos de mezcla: residuales de atencion por bloques (`block_attnres_size = 4`) y reutilizacion de las representaciones de valor de la primera capa (Layer-0 Value Residual). Tambien incorpora convoluciones depthwise causales con mascara de documento y kernel 4 para mezcla local.

El tokenizador es un BPE byte-level propio de 16.384 tokens (`bos_token = null`, `pad = 0`, `eos = 1`). El modelo se entrena desde cero; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El checkpoint publicado es un unico checkpoint de entrenamiento sin promediar y se describe como inferencia densa de una sola pasada. El SHA-256 de los pesos es `3b74d96cca3d5313739d551bf65f98710425a121e7d823341d6ddfd76bcf52ff`.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico de sentido comun y respuesta a preguntas de opcion multiple (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Aritmetica elemental, segun el benchmark ArithMark-3.0 declarado por el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Experimentacion arquitectonica: sirve como banco de pruebas para estudiar el efecto del FFN piramidal, los residuales por bloques y las convoluciones depthwise en modelos de ~50M, comparando frente a pares del Open SLM Leaderboard.
- Investigacion de tokenizadores: su BPE propio de 16.384 tokens permite analizar el impacto del vocabulario en modelos pequenos y en tareas de sentido comun.
- Educacion y docencia: por su tamano y licencia MIT, es adecuado para explicar el entrenamiento desde cero de un transformer en cursos y talleres, con inferencia en CPU.
- Generacion de texto corto en ingles: completado de frases o parrafos breves dentro de la ventana de 1.024 tokens, en prototipos y demos.
- Evaluacion comparativa de SLM: util como referencia en pipelines de evaluacion tipo lm-evaluation-harness para modelos por debajo de 50M.
- Pruebas de despliegue ligero: al ocupar unos 0,2 GB en safetensors, permite validar flujos de carga con `trust_remote_code` y `transformers` en entornos con recursos minimos.
- Fine-tuning de bajo coste: su tamano permite ajuste fino en una sola GPU consumer para tareas especificas de clasificacion o generacion muy acotada, siempre en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluacion local en FP32, no verificados de forma independiente):

| Benchmark | Metrica | PyraLM-50M |
|---|---|---|
| HellaSwag (validation) | acc_norm | 36,47 |
| ARC-Easy (test) | acc_norm | 58,92 |
| ARC-Challenge (test) | acc_norm | 32,34 |
| PIQA (validation) | acc_norm | 65,45 |
| ArithMark-3.0 (test) | acc_norm | 61,80 |

Comparativa de pares recogida en la model card (pares de 25M a 50M de parametros, puntuaciones de leaderboard salvo las de PyraLM, que son autodeclaradas):

| Modelo | Parametros | HellaSwag | ARC-Easy | ARC-Challenge | PIQA |
|---|---:|---:|---:|---:|---:|
| PyraLM-50M | 49,81M | 36,47 | 58,92 | 32,34 | 65,45 |
| Kyro-2-45M | 45,35M | 35,38 | 46,84 | 26,02 | 66,59 |
| Boris-2-50M | 48,95M | 34,77 | 48,32 | 26,79 | 67,25 |
| Nessim-48M | 48,13M | 35,39 | 47,69 | 26,28 | 63,49 |
| Mantis-50M | 49,32M | 34,24 | 44,61 | 26,37 | 65,89 |
| 50M-pro | 49,59M | 33,25 | 45,62 | 25,51 | 64,80 |
| Peregrine-V1 | 48,38M | 32,85 | 52,57 | 26,96 | 62,51 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,2 GB para los pesos (49,8M parametros x 4 bytes) mas overhead de activaciones; en FP16/BF16, alrededor de 0,1 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (arquitectura custom, requiere el codigo del repositorio). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al tratarse de una arquitectura custom, la conversion a GGUF no esta disponible de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la inferencia en CPU es viable y en GPU practicamente instantanea para secuencias de hasta 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|---|
| PyraLM-50M | 49,81M | 1.024 | 36,47 | 58,92 | 32,34 | 65,45 | MIT | Hugging Face, ModelScope |
| Kyro-2-45M | 45,35M | no disponible | 35,38 | 46,84 | 26,02 | 66,59 | no disponible | Hugging Face |
| Boris-2-50M | 48,95M | no disponible | 34,77 | 48,32 | 26,79 | 67,25 | no disponible | Hugging Face |
| Peregrine-V1 | 48,38M | no disponible | 32,85 | 52,57 | 26,96 | 62,51 | no disponible | Hugging Face |

PyraLM-50M destaca en ARC-Easy y ARC-Challenge frente a los pares listados, mientras que en PIQA queda ligeramente por detras de Kyro-2-45M y Boris-2-50M. Las puntuaciones de PyraLM son autodeclaradas y las de los pares provienen de leaderboard, por lo que la comparacion debe tomarse con cautela.

## Limitaciones y advertencias

- Modelo muy pequeno (50M): la calidad de generacion libre es limitada y propensa a incoherencias y repeticiones fuera de tareas muy acotadas.
- Riesgo alto de alucinacion: al no haber pasado por alineamiento documentado (RLHF/DPO), no dispone de mecanismos de rechazo ni de calibracion de incertidumbre.
- Ventana de contexto corta (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ingles; no se documenta capacidad multilingue.
- Arquitectura custom (`PyraLMNextForCausalLM`): requiere `trust_remote_code=True` y el codigo del repositorio, lo que anade riesgo de seguridad y dependencia del autor para mantenerlo.
- No hay soporte documentado de tool calling, agentes ni cuantizacion GGUF, lo que limita su integracion en pipelines de produccion.
- Los benchmarks son autodeclarados y no verificados de forma independiente (`verified: false`); no deben usarse como garantia de rendimiento en produccion.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para tareas de alta responsabilidad (medicina, legal, finanzas) sin validacion adicional.
- Sesgos: no se documenta analisis de sesgos; al entrenarse en ingles, hereda los sesgos de su corpus, que no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-50M
- Hugging Face (organizacion EmotionMachine): https://huggingface.co/EmotionMachine/PyraLM-50M
- Coleccion de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-50M
- PyraLM-100M: https://huggingface.co/EmotionMachine/PyraLM-100M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- Kyro-2-45M (par comparable): https://huggingface.co/Astrosully/Kyro-2-45M
- Boris-2-50M (par comparable): https://huggingface.co/opencerebral/Boris-2-50M
- Nessim-48M (par comparable): https://huggingface.co/Nessim/Nessim-48M-Base
- Mantis-50M (par comparable): https://huggingface.co/kash8080/Mantis-50M-Base
- 50M-pro (par comparable): https://huggingface.co/fromziro/50M-pro
- Peregrine-V1 (par comparable): https://huggingface.co/juinron/Peregrine-V1
