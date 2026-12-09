# jadro-dev/Nejtron-25M-Base

## Resumen

Nejtron-25M-Base es un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una coleccion de relatos infantiles sencillos en ingles. Se trata de un modelo base, es decir, unicamente realiza continuacion de texto: no ha sido ajustado para mantener conversaciones ni para seguir instrucciones. Su relevancia radica en ser un ejemplo de entrenamiento reproducible y de bajo coste (2,9 horas en una unica GPU AMD Radeon RX 6800) de una arquitectura tipo Llama a escala muy reducida.

El modelo emplea una arquitectura LlamaForCausalLM con 6 capas, dimension oculta de 512, 8 cabezas de atencion, tamano feed-forward de 1536, RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida compartidos. Su ventana de contexto es de 512 tokens y utiliza un tokenizador SentencePiece BPE propio de 8192 tokens entrenado sobre TinyStories.

Por su tamano y dominio, Nejtron-25M-Base esta pensado para experimentacion, docencia y estudio de dinamicas de entrenamiento de modelos pequenos, no para aplicaciones de produccion general. La perdida de validacion final reportada es de 1,192 (perplejidad 3,3) sobre el split de validacion de TinyStoriesV2-GPT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (LlamaForCausalLM) |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 en safetensors; versiones GGUF en repo aparte (tipos concretos no disponibles) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 99 MB); GGUF en jadro-dev/Nejtron-25M-Base-GGUF |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Llama: 6 capas transformer decoder-only con 512 de dimension oculta, 8 cabezas de atencion, feed-forward de 1536, normalizacion RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU y embeddings de entrada y salida compartidos. El tokenizador es un SentencePiece BPE propio de 8192 tokens entrenado especificamente sobre TinyStories.

El entrenamiento se realizo sobre el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), viendo aproximadamente 500 millones de tokens en unas 61.035 iteraciones con batch de 16 x 512 tokens. Se uso el optimizador AdamW con weight decay 0,1, learning rate 5e-4 con 600 pasos de calentamiento y decaimiento coseno hasta 5e-5, recorte de gradiente 1,0 y precision mixta fp16. Todo el entrenamiento se completo en 2,9 horas sobre una unica AMD Radeon RX 6800 con ROCm. No se menciona RLHF ni DPO; es un modelo puramente preentrenado.

## Capacidades

- Generacion y continuacion de texto narrativo sencillo en ingles, especialmente en el dominio de historias infantiles.
- Finalizacion autonoma de historias mediante el token `<|endoftext|>` (id 3).
- Generacion con muestreo (temperatura, top-k) y control de longitud.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No soporta vision, audio ni otras modalidades.
- No sigue instrucciones ni mantiene conversaciones (es un modelo base).
- Multilingue: no; solo ingles.

## Casos de uso

- Docencia y formacion en entrenamiento de modelos de lenguaje: permite reproducir un pipeline completo de preentrenamiento en una sola GPU consumer en pocas horas, ideal para cursos y talleres.
- Investigacion sobre scaling laws a pequena escala: sirve como punto de referencia para estudiar la relacion entre tokens vistos, parametros y perdida en dominios controlados.
- Generacion de cuentos infantiles sinteticos: dado un comienzo de historia, produce continuaciones coherentes dentro del estilo de TinyStories, util para aumentar datasets de narrativa simple.
- Pruebas de infraestructura de inferencia: su tamano minimo permite validar integraciones con vLLM, llama.cpp, Ollama o TGI sin coste de hardware significativo.
- Benchmarking de tecnicas de cuantizacion: al ser un modelo diminuto con pesos fp32 y versiones GGUF, es adecuado para medir el impacto de la cuantizacion en calidad y latencia.
- Educacion en seguridad y limitaciones de LLM: permite demostrar de forma tangible como un modelo fuera de dominio produce salidas incoherentes o deriva hacia narrativa infantil.
- Prototipado rapido de interfaces de generacion de texto: sirve como modelo de relleno en demos y pruebas de UI antes de integrar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final de 1,192 (perplejidad 3,3) sobre el split de validacion de TinyStoriesV2-GPT4.

| Metrica | Valor |
|---|---|
| Perdida de validacion (TinyStoriesV2-GPT4) | 1,192 |
| Perplejidad (TinyStoriesV2-GPT4) | 3,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (99 MB de pesos mas activaciones y cache KV para 512 tokens); aun menos en cuantizacion GGUF.
- GPU recomendadas: cualquier GPU consumer moderna; el propio entrenamiento se hizo en una AMD Radeon RX 6800. Tambien funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, RX 6800, etc.) e incluso en entornos integrados.
- Opciones de despliegue: transformers (con sentencepiece), llama.cpp, LM Studio, Ollama, text-generation-inference (el repo incluye el tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-25M-Base | 24,6 M | 512 | TinyStories (ingles infantil) | Apache-2.0 | Hugging Face (jadro-dev) |
| TinyStories-1M / 33M (Eldan y Li) | 1 M / 33 M | ~512 | TinyStories | no disponible en la informacion | Referencia del paper TinyStories |
| Modelos Llama pequenos (p. ej. Llama 3.2 1B) | ~1,2 B | 128 K | Generalista multilingue | Llama Community License | Hugging Face (Meta) |

La comparacion con TinyStories-1M/33M es la mas directa por dominio y escala; los datos concretos de esos modelos no se detallan en la informacion disponible. Frente a un Llama 3.2 1B, Nejtron-25M-Base es aproximadamente 50 veces menor en parametros y carece de capacidades generalistas, instruccion o contexto largo.

## Limitaciones y advertencias

- Solo conoce el mundo de las historias infantiles simples: hechos, matematicas, codigo u otros idiomas se convierten en narrativa infantil o en texto sin sentido.
- No responde preguntas ni sigue instrucciones; unicamente continua texto.
- Puede generar contenido incoherente o autocontradictorio, especialmente en textos largos.
- Entrenado exclusivamente en ingles; no soporta castellano ni otros idiomas.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- No dispone de ajuste por RLHF/DPO, por lo que no incorpora alineamiento ni salvaguardas de seguridad.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero los datos de entrenamiento (TinyStories) se distribuyen bajo CDLA-Sharing-1.0 y no se redistribuyen en el repo; conviene revisar las implicaciones de esa licencia de datos si se reutilizan derivados.
- Sin descargas ni likes en el momento de la consulta; ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jadro-dev/Nejtron-25M-Base
- Version GGUF: https://huggingface.co/jadro-dev/Nejtron-25M-Base-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Paper Llama (Touvron et al., 2023): https://arxiv.org/abs/2302.13971
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio SentencePiece: https://github.com/google/sentencepiece
