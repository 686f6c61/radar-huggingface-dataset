# ewin-reg/MiniCPM5-2B-RotSVDMix-Quantized

## Resumen

MiniCPM5-2B-RotSVDMix es una compilación cuantizada del modelo openbmb/MiniCPM5-2B, publicada por el usuario ewin-reg. Su objetivo es empaquetar el modelo base en un fichero de menos de 2,00 GB sin sacrificar de forma apreciable la calidad de generación, algo que ni la cuantización estándar de 4 bits (que degrada la precisión al acumularse a lo largo de las 42 capas del transformer) ni la de 6 bits (que ocupa 2,11 GB) consiguen por sí solas. El resultado es un `model.safetensors` de exactamente 1.985.213.632 bytes (1,98 GB), con 14,79 MB de margen bajo el umbral de 2 GB.

La técnica empleada combina rotaciones ortogonales tipo Hadamard (inspiradas en QuaRot) para redistribuir los valores atípicos antes de cuantizar, descomposición en valores singulares de bajo rango (SVD) y una mezcla de cuantización ternaria/INT4/INT8 según la sensibilidad de cada capa, en un esquema denominado RotSVDMix v2 y apilado ExTernD. El modelo conserva la arquitectura y el tokenizador del MiniCPM5-2B original (2.721.476.896 parámetros, familia LLaMA), por lo que se carga con Transformers estándar y es compatible con vLLM y TGI sin necesidad de kernels C++ personalizados.

Es relevante para quienes necesitan desplegar un modelo conversacional de ~2,7B parámetros en entornos con restricciones estrictas de almacenamiento: aplicaciones móviles, bundles de escritorio, instancias GPU gratuitas o dispositivos edge. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo LLaMA (MiniCPM5), 42 capas |
| Parametros totales | 2.721.476.896 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa secuencias de 512 tokens) |
| Tipos de cuantizacion | Mezcla RotSVDMix v2: ternaria, INT4 e INT8 por capa, con rotacion Hadamard y SVD de bajo rango; pesos en 4 bits |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico `model.safetensors`, 1,98 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del MiniCPM5-2B, un transformer causal denso de 42 capas con 2.721.476.896 parametros. No se ha reentrenado ni ajustado con RLHF o DPO en esta publicacion: los pesos derivan directamente del modelo base mediante un pipeline de compresion. La innovacion central es RotSVDMix v2, que aplica una transformacion ortogonal de Hadamard a las activaciones y pesos para eliminar los valores atipicos que rompen la cuantizacion uniforme, seguida de una descomposicion SVD de bajo rango para las capas mas sensibles y una asignacion diferenciada de precision (ternaria, INT4 o INT8) segun la contribucion de cada capa al error final. El esquema apilado ExTernD combina estas tecnicas de forma secuencial.

El resultado es un fichero que se carga como un modelo Transformers convencional con `torch_dtype=torch.float16` y `trust_remote_code=True`; el tokenizador debe tomarse del repositorio base `openbmb/MiniCPM5-2B`. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni detalles sobre la decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional y causal en ingles y chino.
- Razonamiento tecnico y explicativo (la model card incluye ejemplos sobre rotaciones ortogonales y cuantizacion).
- Generacion de codigo, con ejemplos de funciones Python y PyTorch en los widgets de la model card.
- Resumen de textos tecnicos.
- Compatibilidad con tool calling y function calling: no confirmada explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es exclusivamente text-generation.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Aplicaciones moviles con limite de tamano de bundle: el fichero de 1,98 GB encaja en el limite de 2 GB de muchas tiendas de aplicaciones y permite empaquetar un LLM conversacional sin descargas adicionales en el primer arranque.
- Inferencia en dispositivos edge con poca memoria: al ocupar menos de 2 GB en disco y cargarse en FP16, puede ejecutarse en GPUs integradas o aceleradores con 4-6 GB de memoria compartida, cubriendo asistentes locales sin conexion.
- Prototipado en instancias GPU gratuitas: el modelo cabe en los 14,56 GB de una Tesla T4 y en instancias de 16 GB, lo que permite desplegar demos de generacion de texto con Transformers o vLLM sin aprovisionar hardware dedicado.
- Asistente de documentacion tecnica en ingles y chino: con 2,7B parametros y una perplexity de 20,92 en WikiText-2, es adecuado para resumir y responder preguntas sobre manuales, siempre que el contexto requerido no supere la ventana real del modelo base.
- Generacion de codigo en entornos de CI/CD ligeros: los ejemplos de la model card muestran generacion de funciones Python y PyTorch; puede integrarse como paso de sugerencia o autocompletado en pipelines con recursos limitados.
- Chatbot de atencion al cliente en despliegues de bajo coste: su naturaleza conversacional y su tamano permiten servirlo en contenedores pequenos con vLLM o TGI, aunque la cobertura linguistica se limita a ingles y chino.
- Educacion y experimentacion con cuantizacion: sirve como caso de estudio reproducible de RotSVDMix v2, con metricas de similitud de logits (0,987) y coincidencia top-1 (0,96) frente al modelo FP16, util para investigar tecnicas de compresion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo, medidos en una NVIDIA Tesla T4 (14,56 GB de VRAM) con CUDA 12.x sobre 10.240 tokens de WikiText-2 (20 fragmentos de 512 tokens de contexto):

| Metrica | Resultado | Referencia FP16 | Notas |
|---|---|---|---|
| Perplexity (WikiText-2, test) | 20,92 | 20,46 | Degradacion del +2,25% |
| Similitud coseno de logits | 0,987 | 1,000 | Media sobre 25 prompts diversos |
| Coincidencia top-1 de token | 0,96 | 1,000 | 24 de 25 tokens con argmax identico |
| Solapamiento top-5 de tokens | 1,000 | 1,000 | 25 de 25 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en FP16 tras cargar los pesos cuantizados (el fichero pesa 1,98 GB y el runtime mantiene copias en FP16); con offloading parcial puede reducirse, aunque no se documentan cifras exactas.
- GPU recomendadas: NVIDIA Tesla T4 (validada por el autor), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; en GPUs integradas o Apple Silicon requiere cuantizacion adicional o ejecucion en CPU.
- Opciones de despliegue: PyTorch + Hugging Face Transformers (validado), vLLM y TGI (declarados compatibles), asi como text-generation-inference por el tag `endpoints_compatible`. No se menciona soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; solo se indica que las mediciones se realizaron en una Tesla T4 sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-RotSVDMix (este) | 2,72B | No disponible | PPL 20,92 en WikiText-2; similitud coseno 0,987 vs FP16 | Apache 2.0 | Hugging Face, safetensors |
| openbmb/MiniCPM5-2B (base FP16) | 2,72B | No disponible | PPL 20,46 en WikiText-2 | Apache 2.0 | Hugging Face, 4,69 GB |
| Cuantizacion 6-bit estandar del base | 2,72B | No disponible | Calidad superior al 4-bit segun el autor | Apache 2.0 | No disponible como release concreto |
| Cuantizacion 4-bit estandar del base | 2,72B | No disponible | Degradacion acumulada en 42 capas segun el autor | Apache 2.0 | Multiples releases de la comunidad |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, Qwen2.5-3B o Llama-3.2-3B) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: +2,25% de perplexity y un 4% de tokens con argmax distinto al modelo FP16, lo que puede afectar a tareas de razonamiento de alta precision.
- Solo soporta ingles y chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- La longitud de contexto no se documenta; la evaluacion se limita a secuencias de 512 tokens, por lo que no se recomienda asumir ventanas largas sin verificacion previa.
- Riesgo de alucinacion inherente a un modelo de 2,7B parametros, agravado por la compresion; requiere validacion en produccion.
- No se han publicado evaluaciones de sesgo, toxicidad o seguridad en la informacion disponible.
- El repositorio tiene muy poca traccion (36 descargas, 2 likes en el momento de la consulta) y las metricas estan marcadas como no verificadas (`verified: false`); conviene reproducirlas antes de adoptarlo.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo comprimido.
- El tokenizador debe cargarse desde `openbmb/MiniCPM5-2B`, no desde este repositorio, y se requiere `trust_remote_code=True`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ewin-reg/MiniCPM5-2B-RotSVDMix-Quantized
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Paper ExTernD: https://arxiv.org/abs/2607.13511
- Paper Tequila: https://arxiv.org/abs/2509.23809
- Paper Sherry: https://arxiv.org/abs/2601.07892
- Paper QuaRot: https://arxiv.org/abs/2404.00456
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Documentacion de safetensors: https://huggingface.co/docs/safetensors
