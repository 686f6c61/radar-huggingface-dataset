# mradermacher/DSA-BRO-AI-7B-Instruct-i1-GGUF

## Resumen

DSA-BRO-AI-7B-Instruct-i1-GGUF es una cuantizacion en formato GGUF del modelo DSA-BRO-AI-7B-Instruct, un ajuste fino supervisado (SFT) construido sobre la base de Qwen2.5-7B. El modelo original lo desarrolla el usuario UX4567 y la cuantizacion corre a cargo de mradermacher, especialista en generar versiones optimizadas con imatrix para inferencia local. La familia de pesos esta pensada para tareas de generacion de codigo e instrucciones, con soporte declarado de ingles e hindi/hinglish.

El interes practico de esta publicacion reside en que ofrece el modelo en un abanico muy amplio de cuantizaciones (desde IQ1_S de 2,0 GB hasta Q6_K de 6,4 GB), lo que permite ejecutarlo en hardware de consumo con distintas relaciones calidad/tamano. Al derivar de Qwen2.5, hereda una arquitectura transformer densa de aproximadamente 7.615 millones de parametros y una ventana de contexto nativa amplia, aunque la model card no explicita el valor exacto.

Se trata de un modelo nicho, con muy poca traccion (0 likes, ~2.282 descargas) y documentacion tecnica escasa: no se publican detalles de dataset, tokens de entrenamiento ni resultados de benchmarks. Es relevante para quienes buscan un modelo de codigo pequeno, ligero y desplegable en local, pero debe evaluarse con cautela por la falta de validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix i1: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (en), hindi (hi); tag adicional hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); safetensors en el modelo base |
| Tamano del repo | 89,0 GB |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo base DSA-BRO-AI-7B-Instruct se construye sobre Qwen2.5-7B, un transformer denso de tipo decoder-only con atencion por grupos (GQA) y embeddings rotatorios, del que hereda la arquitectura. El ajuste se realizo mediante SFT (supervised fine-tuning) usando las librerias Unsloth y TRL, segun los tags de la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Los tags indican orientacion a codigo ("coding") y a instrucciones ("instruct"), ademas de un enfasis en hindi e hinglish.

La cuantizacion de mradermacher emplea el metodo "i1" con fichero imatrix (importance matrix), que pondera la cuantizacion segun la importancia de los pesos y suele ofrecer mejor perplejidad que las cuantizaciones estaticas equivalentes en tamano. Se ofrecen tanto cuantizaciones IQ (importancia + tamano optimizado) como Q_K clasicas. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto e instrucciones en ingles e hindi/hinglish.
- Generacion de codigo y asistencia a la programacion (tag "coding").
- Conversacion multi-turno en formato instruct.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues limitadas a en/hi segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede autocompletar y explicar fragmentos en ingles, integrandose en editores o CLI mediante llama.cpp u Ollama, gracias a su tamano de 7,6 B que cabe en una GPU de consumo.
- Prototipado rapido de chatbots: al ser un modelo instruct pequeno, permite iterar en local sin coste de API, adecuado para pruebas de concepto de atencion al cliente en ingles o hindi.
- Generacion de codigo en pipelines de desarrollo: puede usarse como paso de revision o generacion de snippets en CI/CD, aunque sin garantias de tool calling declarado.
- Traduccion y asistencia bilingue en/hi: util para aplicaciones dirigidas a usuarios de hindi o hinglish, con la salvedad de que el castellano no esta declarado.
- Educacion y soporte tecnico en regiones hindi-parlantes: el modelo puede responder dudas de programacion en hinglish, un nicho poco cubierto por modelos generalistas.
- Despliegue en hardware modesto: con cuantizaciones IQ2/IQ3 (2,4-3,7 GB) puede ejecutarse en portatiles o GPUs de gama baja para tareas de generacion corta.
- Experimentacion e investigacion: sirve como banco de pruebas para comparar calidad entre cuantizaciones imatrix y estaticas sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): ~2,0-3,1 GB (IQ1/Q2), ~3,2-4,2 GB (IQ3/Q3), ~4,3-5,0 GB (IQ4/Q4), ~5,4-6,4 GB (Q5/Q6). Anadir margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100, H100 (estas ultimas sobredimensionadas para 7 B).
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ3/IQ4; en 12-16 GB con Q5/Q6 y contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (endpoints_compatible segun tags). vLLM y TGI requieren los pesos safetensors del modelo base, no el GGUF.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DSA-BRO-AI-7B-Instruct (este) | ~7,6 B | no disponible | Apache 2.0 | GGUF / safetensors | Ajuste SFT sobre Qwen2.5, en/hi, sin benchmarks |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (nativo Qwen2.5) | Apache 2.0 | safetensors, GGUF | Base del modelo; benchmarks publicados por Alibaba |
| Mistral-7B-Instruct | ~7,2 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa generalista en ingles |
| Llama-3.1-8B-Instruct | ~8,0 B | 131.072 tokens | Llama 3.1 Community | safetensors, GGUF | Mayor contexto y ecosistema, licencia mas restrictiva |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia objetiva de calidad frente al modelo base Qwen2.5.
- Documentacion tecnica muy escasa: se desconocen dataset, tokens de entrenamiento y proceso de alineacion.
- Riesgo de alucinacion inherente a modelos de 7 B sin validacion publica; requiere evaluacion propia antes de produccion.
- Soporte idiomatico limitado a ingles e hindi/hinglish; no se declara castellano ni otros idiomas.
- Longitud de contexto no confirmada en la model card; no asumir la ventana nativa de Qwen2.5 sin verificacion.
- Tool calling y capacidades de agente no declaradas: no disenar flujos que dependan de ellas sin pruebas.
- Las cuantizaciones IQ1/IQ2 (2,0-2,9 GB) degradan notablemente la calidad; el propio autor las marca como "for the desperate" o "very low quality".
- Licencia Apache 2.0 permite uso comercial, pero la falta de validacion y trazabilidad del ajuste aconseja auditoria previa.
- Modelo con muy baja adopcion (0 likes): ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/DSA-BRO-AI-7B-Instruct-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/DSA-BRO-AI-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/UX4567/DSA-BRO-AI-7B-Instruct
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#DSA-BRO-AI-7B-Instruct-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
