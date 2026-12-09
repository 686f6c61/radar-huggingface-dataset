# dendriteholdings/Ingot-XLVIII-27B-MLX-2bit

## Resumen

Ingot-XLVIII-27B-MLX-2bit es un modelo de lenguaje de 27.359.638.768 parámetros (unos 27,36 mil millones) cuantizado en formato ternario de 2 bits para Apple Silicon mediante la librería MLX. Lo publica el usuario dendriteholdings como espejo público de un modelo ganador de Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se le aproxima. El modelo deriva de Prism ML Ternary Bonsai 2 27B, a su vez un refinamiento de Qwen3.8-27B, y conserva los códigos ternarios del original reajustando el resto de pesos para acercarse al profesor.

La relevancia del modelo es doble. Por un lado, demuestra que es posible comprimir un transformer de 27B a 2,25 bits por peso (8,60 GB de safetensors) manteniendo una divergencia KL de 0,07698 frente al profesor en BF16, ligeramente mejor que la del modelo que ostentaba el trono (0,07819). Por otro, valida un formato de cuantización concreta (bloques de 128 pesos con códigos ternarios y escala/bias en fp16) que decodifica a los mismos valores que el kernel gguf equivalente, lo que permite portar los pesos entre ecosistemas sin pérdida.

El pack está pensado exclusivamente para inferencia en Apple Silicon y requiere MTPLX, ya que el layout `prism_hadamard_qwen35` no lo carga mlx-lm de serie. No se trata de un modelo entrenado desde cero, sino de un artefacto de cuantización competitiva: su valor está en la fidelidad al profesor y en el rendimiento de decodificación en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B, layout `prism_hadamard_qwen35`) |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario (2,25 bits por peso: códigos de 2 bits, escala fp16 y bias fp16 por bloque de 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit), 8,60 GB en un único `model.safetensors` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,36B parámetros cuya arquitectura subyacente procede de Qwen3.8-27B, según indica la model card. La torre de visión, la configuración, el tokenizer y los vectores de signo de Hadamard provienen de Prism ML Ternary Bonsai 2 27B y no se modifican durante la competición. La innovación técnica principal es el esquema de cuantización: cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16, empaquetados como valores affine 2-bit de MLX con escala `d` y bias `-d`, de modo que cada peso decodifica exactamente al mismo número que usa el kernel gguf del modelo gemelo.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron RLHF o DPO. El proceso de "entrenamiento" en el contexto de Ingot consiste en el reajuste de los pesos no ternarios por parte del minero para minimizar la divergencia KL respecto al profesor BF16; la model card reporta KL(profesor ‖ modelo) de 0,07698 en la evaluación ganadora, frente a 0,07819 del modelo que ostentaba el trono en la misma evaluación. No se documenta decodificación especulativa nativa en este repo (no incluye cabeza MTP), aunque existe un drafter DFlash 2 separado para la familia.

## Capacidades

- Generación de texto y conversación multirretorno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generación de código: la model card menciona prompts de código en las mediciones de velocidad y un drafter específico que eleva el throughput en respuestas de código.
- Capacidades de visión: la torre de visión se hereda de Prism ML Ternary Bonsai 2 27B, aunque no se documenta su funcionamiento en este pack concreto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 8,60 GB de pesos, el modelo cabe en equipos Apple Silicon de gama alta (por ejemplo, Mac Studio M3 Ultra con 512 GB) y permite ejecutar un modelo de 27B en local sin GPU dedicada, usando MTPLX como servidor compatible con OpenAI.
- Servicio de generación de texto autohospedado: MTPLX expone una API compatible con OpenAI (`mtplx serve --port 8080`), lo que facilita integrar el modelo en aplicaciones existentes que ya consumen ese formato.
- Prototipado y experimentación con cuantización ternaria: investigadores interesados en esquemas de 2 bits pueden estudiar el layout `prism_hadamard_qwen35` y comparar la fidelidad al profesor mediante la métrica KL reportada.
- Generación de código asistida en local: la model card mide rendimiento específicamente en prompts de código y ofrece un drafter DFlash 2 que eleva la decodificación a unos 90 tok/s en respuestas de código, adecuado para asistentes de programación en estación de trabajo.
- Evaluación de modelos ganadores de subnets de Bittensor: sirve como referencia reproducible para comparar submissions de Ingot y verificar la fidelidad de cuantizaciones alternativas frente al profesor.
- Despliegue en entornos con restricciones de memoria: al ocupar 8,60 GB, el modelo es viable en portátiles Apple con 16-32 GB de memoria unificada, aunque el throughput será menor que en un Mac Studio.
- Investigación sobre destilación por cuantización: la comparación KL frente al profesor BF16 permite estudiar hasta qué punto una cuantización agresiva preserva el comportamiento del modelo original.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de calidad es la divergencia KL frente al profesor BF16 en la evaluación de Ingot:

| Metrica | Este modelo | Modelo que ostentaba el trono |
|---|---|---|
| KL(profesor ‖ modelo), evaluación ganadora | 0,07698 | 0,07819 |

Rendimiento de decodificación (batch 1, Mac Studio M3 Ultra, 80-core GPU, 512 GB):

| Motor | Modo | Decode tok/s |
|---|---|---|
| MTPLX 2.12 (mlx 0.32) servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, in-process | plain | 59,9 |
| Con drafter DFlash 2 (greedy, single-stream) | especulativo | ~73 (hasta ~90 en código) |
| Gemelo gguf en fork de llama.cpp (misma Mac) | plain | 56,4 |
| Gemelo gguf en RTX PRO 6000 | plain | 137 |

## Requisitos de hardware

- VRAM/memoria: 8,60 GB de pesos en safetensors; en la práctica se necesita memoria unificada suficiente para pesos, KV cache y overhead del runtime.
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio M3 Ultra con 80-core GPU y 512 GB es el equipo de referencia de las mediciones). No está pensado para GPU NVIDIA, ya que el formato MLX no se carga en esos entornos; para NVIDIA existe el gemelo gguf.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente (portátiles Mac con 16-32 GB pueden alojarlo, con menor throughput). No aplica a GPU de consumo NVIDIA por el formato.
- Opciones de despliegue: MTPLX (servidor compatible con OpenAI, obligatorio porque mlx-lm no carga el layout `prism_hadamard_qwen35`); mlx-lm 0.31 con los kernels ternarios de MTPLX en proceso; drafter DFlash 2 para decodificación especulativa. El gemelo gguf corre en el fork de llama.cpp de Dendrite.
- Latencia y throughput: 55,3 tok/s en servidor MTPLX y 59,9 tok/s in-process en Mac Studio M3 Ultra; ~73 tok/s con drafter DFlash 2 y ~90 tok/s en respuestas de código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XLVIII-27B-MLX-2bit | 27,36B | no disponible | 2-bit ternario (MLX) | no disponible | Hugging Face (MLX) |
| Ingot-XLVIII-27B-Q2 | 27,36B | no disponible | 2-bit ternario (gguf) | no disponible | Hugging Face (gguf), fork de llama.cpp |
| Prism ML Ternary Bonsai 2 27B | 27,36B | no disponible | 2-bit ternario | no disponible | Hugging Face (gguf y mlx) |
| Qwen3.8-27B (profesor de referencia) | ~27B | no disponible | BF16 | no disponible | no disponible |

La comparativa se limita a la familia de la que deriva el modelo; no se dispone de datos de benchmarks estándar para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan los idiomas soportados ni el contexto máximo, lo que impide planificar despliegues multilingües o de contexto largo con garantías.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no se carga en mlx-lm estándar y requiere MTPLX, lo que limita su portabilidad.
- No incluye cabeza MTP, por lo que MTPLX decodifica un token por paso; para acelerar hace falta el drafter DFlash 2 separado.
- La métrica de calidad reportada (KL frente al profesor) es interna a la competición de Ingot y no equivale a un benchmark estándar; no hay datos de MMLU, HumanEval ni GSM8K.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al derivar de Qwen3.8-27B, hereda los sesgos del profesor, pero no se cuantifican.
- El modelo es un artefacto de cuantización competitiva con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- La torre de visión se hereda pero no se documenta su comportamiento en este pack concreto; no asumir capacidades multimodales sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLVIII-27B-MLX-2bit
- Modelo base (MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base (gguf): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Gemelo gguf del mismo modelo: https://huggingface.co/dendriteholdings/Ingot-XLVIII-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
