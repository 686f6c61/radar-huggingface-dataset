# EmotionMachine/PyraLM-10M

## Resumen

PyraLM-10M es un modelo de lenguaje causal (decoder-only) en ingles de 9.987.600 parametros, desarrollado por EmotionMachine y publicado bajo licencia MIT. Se trata de un modelo entrenado desde cero con una arquitectura propia denominada pyramid-tapered, que reduce progresivamente el tamano de las capas feed-forward a lo largo de sus 18 capas, y con un tokenizador BPE propio de solo 5.120 tokens. Forma parte de la familia PyraLM, que abarca desde 3M hasta 100M de parametros.

El modelo esta disenado como un small language model (SLM) de proposito experimental y educativo, orientado a la investigacion sobre arquitecturas eficientes y al estudio del comportamiento de modelos por debajo de los 10M de parametros. Su ventana de contexto es de 512 tokens, lo que lo situa en el rango bajo de la categoria. Emplea atencion con GQA (8 cabezas de consulta, 2 de clave/valor), RoPE, QK-Norm por cabeza y convoluciones causales ligeras para mezcla local.

Su relevancia actual radica en que sirve como referencia en el Open SLM Leaderboard para el tramo de 5M-10M de parametros, y en que documenta de forma transparente una arquitectura alternativa a la transformer estandar en un regimen de parametros muy reducido. No es un modelo pensado para produccion real, sino para experimentacion, docencia y como baseline de comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con FFN pyramid-tapered (`PyraLMForCausalLM`), 18 capas |
| Parametros totales | 9.987.600 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: `d_model` de 256, atencion GQA con 8 cabezas de consulta y 2 de clave/valor (`head_dim = 32`), RoPE con `theta = 10000`, QK-Norm por cabeza, puerta de salida por cabeza, ventana local de 16 en la capa 0, FFN SwiGLU con reparto `[624x5, 408x5, 312x4, 232x4]`, Peri-LN con RMSNorm y convoluciones causales depthwise Canon-A/C con kernel 4 y mascara de documento. Tokenizador BPE propio de 5.120 tokens (`bos_token = null`, `pad = 0`, `eos = 1`). Checkpoint unico sin promediado, merging, soup, SWA ni EMA. SHA-256 de los pesos: `457f89e1606e066b70e9e0f4724a4a588c17a041acc3839da0334f2eed923fa2`.

## Arquitectura y entrenamiento

PyraLM-10M es un transformer decoder-only de 18 capas con una innovacion central: el reparto del tamano de las capas FFN no es uniforme, sino que decrece en forma de piramide (`624x5, 408x5, 312x4, 232x4`), pasando de una asignacion uniforme de 721 en 12 capas a una asignacion taperada en 18 capas. La atencion usa GQA con solo 2 cabezas KV para reducir coste, RoPE con theta 10000, QK-Norm por cabeza y una puerta de salida por cabeza. La mezcla local se realiza con convoluciones causales depthwise (Canon-A/C, kernel 4, con mascara de documento) y la normalizacion es Peri-LN con RMSNorm. La capa 0 incorpora una ventana de atencion local de 16 tokens.

El modelo fue entrenado desde cero con un pipeline de preentrenamiento de 20B tokens y una fase posterior de post-entrenamiento no orientada a benchmarks. No se especifica en la informacion disponible la composicion del dataset, el uso de RLHF/DPO ni detalles de la fase de alineamiento. El codigo de atencion, Peri-LN y Canon esta adaptado de Ethoric-10M (MIT), mientras que la asignacion pyramid-tapered del FFN, el tokenizador BPE de 5.120 tokens y el pipeline de entrenamiento son propios. El checkpoint publicado es un unico checkpoint de entrenamiento, sin promediado de pesos.

## Capacidades

- Generacion de texto autoregresiva en ingles, con un vocabulario BPE compacto de 5.120 tokens.
- Razonamiento basico de sentido comun y respuesta a preguntas de opcion multiple (evaluado en HellaSwag, ARC y PIQA).
- Aritmetica simple, evaluada en ArithMark-3.0 y ArithMark-4.
- Modelo causal de proposito general para experimentacion con arquitecturas eficientes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Baseline de investigacion en eficiencia de arquitecturas: sirve para comparar el reparto pyramid-tapered del FFN frente a transformers uniformes del mismo orden de parametros en tareas de modelado de lenguaje.
- Docencia y divulgacion: su tamano inferior a 10M de parametros y su codigo propio permiten ejecutarlo y analizarlo en un portatil, lo que lo hace util para explicar atencion, GQA y normalizacion en cursos de deep learning.
- Evaluacion de tokenizadores compactos: el BPE de 5.120 tokens permite estudiar el impacto de vocabularios pequenos en la calidad de generacion y en la longitud efectiva de secuencia.
- Pruebas de pipelines de evaluacion: se puede usar como sujeto de prueba en harnesses de benchmarks (HellaSwag, ARC, PIQA, ArithMark) para validar la infraestructura antes de escalar a modelos mayores.
- Generacion de texto de relleno en entornos de test: con 512 tokens de contexto y licencia MIT, es adecuado para generar texto sintetico de baja calidad controlada en pruebas de integracion de sistemas.
- Experimentos de destilacion o inicializacion: su checkpoint unico y su licencia permisiva permiten usarlo como punto de partida en estudios de inicializacion y ajuste fino a muy baja escala.

## Benchmarks y rendimiento

Resultados declarados por el autor y verificados oficialmente por el Open SLM Leaderboard (2026-12-05), todos en regimen 0-shot con `acc_norm`:

| Benchmark | Resultado (acc_norm) |
|---|---|
| HellaSwag (validation) | 28,44 |
| ARC-Easy (test) | 40,36 |
| ARC-Challenge (test) | 24,15 |
| PIQA (validation) | 58,32 |
| ArithMark-3.0 (test) | 57,90 |
| ArithMark-4 (held-out) | 30,06 |

Puntuacion agregada reportada: Open SLM II 9,59 y BETU Overall 22,55 (registros del leaderboard a 2026-12-08). El modelo se situa por debajo de PyraLM-10M-v2 (BETU 27,21) y de los modelos mayores de la familia (PyraLM-50M con 35,64 y PyraLM-100M con 45,87).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (unos 40 MB en fp32 para 10M de parametros, mas overhead de activaciones y KV cache); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien funciona en CPU sin problema.
- Cabe en GPU consumer: si, en todas las generaciones recientes (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el codigo custom del modelo); llama.cpp, Ollama o vLLM no estan confirmados como soportados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PyraLM-10M | 9,99M | 512 | 22,55 | MIT | Hugging Face, ModelScope |
| PyraLM-10M-v2 | 9,97M | 1.024 | 27,21 | MIT | Hugging Face, ModelScope |
| PyraLM-3M | 2,97M | 1.024 | 14,59 | MIT | Hugging Face, ModelScope |
| PyraLM-50M | 49,81M | 1.024 | 35,64 | MIT | Hugging Face, ModelScope |

La comparativa se limita a la propia familia PyraLM, ya que la informacion disponible no incluye resultados de modelos externos del mismo tramo de parametros. PyraLM-10M-v2 ofrece el doble de contexto y mejor puntuacion agregada con practicamente el mismo numero de parametros, por lo que es la alternativa natural dentro de la familia.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (512 tokens), insuficiente para tareas de contexto largo, resumen de documentos o conversaciones multi-turno extensas.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Con menos de 10M de parametros, la calidad de generacion es muy limitada y el riesgo de alucinacion y de texto incoherente es alto.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre procesos de alineamiento (RLHF/DPO), por lo que no se puede garantizar un comportamiento seguro.
- No se declaran capacidades de tool calling, agentes ni modos de razonamiento extendido.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion; el autor no ofrece garantias de calidad.
- Requiere `trust_remote_code=True` por su arquitectura custom, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar.
- El checkpoint es un unico checkpoint de entrenamiento sin promediado, lo que puede implicar mayor varianza que versiones con SWA o EMA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-10M
- Coleccion de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- PyraLM-100M: https://huggingface.co/EmotionMachine/PyraLM-100M
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- PyraLM-10M en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-10M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Ethoric-10M (origen del codigo de atencion/Peri-LN/Canon): https://huggingface.co/techdotus/Ethoric-10M
