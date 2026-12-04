# mseo3/klear8b-planswap-pcdpo-h256-v1-final

## Resumen

klear8b-planswap-pcdpo-h256-v1-final es un ajuste fino por DPO de contraste de planes (plan-contrast DPO, abreviado pcdpo) sobre el modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez parte de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face con licencia Apache 2.0 y un total de 8.190.735.360 parametros (unos 8,19 mil millones), empaquetados en safetensors con un repositorio de 16,4 GB.

El objetivo del entrenamiento es alinear la generacion del cuerpo de respuesta con el plan que lo precede: se construyen pares en los que el mismo cuerpo verificado por un juez se empareja con el plan correcto (elegido) y con un plan de contraste (rechazado), de modo que el modelo aprenda a producir respuestas coherentes con su plan declarado. Se trata de un experimento de investigacion muy especifico, con solo 28 descargas y sin pipeline declarado, orientado a estudiar el formateo de planes y la consistencia plan-respuesta mas que a un uso generalista.

La relevancia es acotada: es un artefacto de investigacion reproducible (se documentan hashes, scripts y configuracion exacta) que sirve como referencia para quienes trabajan en DPO aplicado a estructuras de planificacion, no como un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (derivado del modelo base indicado) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, de linaje Qwen3 y aproximadamente 8,19 mil millones de parametros. El entrenamiento consiste en una fase de DPO de contraste de planes: se parte de 5.427 pares construidos a partir del dataset privado mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d), donde el cuerpo de respuesta y verificado por un juez se mantiene identico y solo cambia el plan que lo precede (plan correcto como elegido, plan de contraste como rechazado).

La configuracion reportada es: beta 2.0, learning rate constante de 1e-6, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 epoca equivalente a 169 pasos (el checkpoint publicado corresponde al paso 169, brazo h256). La perdida se calcula sobre el span de los primeros 256 tokens del cuerpo tras la cabeza de plan (train_pcdpo_h256.parquet). El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200; los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto y se publica un MANIFEST.md5 con el md5 de cada fichero.

## Capacidades

- Generacion de texto y razonamiento estructurado en formato de plan seguido de cuerpo de respuesta, que es el eje del ajuste.
- Consistencia plan-respuesta: el entrenamiento busca que el cuerpo generado sea coherente con el plan declarado.
- Herencia de las capacidades del modelo base Qwen3 de ~8B (generacion, codigo, matematicas), aunque no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa replay de agente de respuesta fija, pero no se documenta como capacidad de inferencia.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en alineacion con DPO: replicar o analizar el efecto de condicionar la respuesta al plan mediante pares de contraste, usando la configuracion documentada (beta 2.0, lr 1e-6, 169 pasos).
- Estudio de consistencia plan-respuesta: evaluar si el modelo mantiene coherencia entre el plan declarado y el cuerpo generado en tareas de planificacion.
- Base para experimentos de formateo de planes: punto de partida para nuevos ajustes sobre el mismo linaje (el autor documenta el modelo base y el commit del dataset).
- Reproducibilidad de entrenamiento: verificar la integridad de los pesos con MANIFEST.md5 y reproducir la fusion FSDP a Hugging Face con verl.model_merger.
- Evaluacion comparativa de metodos DPO: contrastar pcdpo frente a otras variantes sobre el mismo modelo base en tareas de estructura de respuesta.
- Prototipado interno de agentes con planificacion explicita: en entornos controlados, probar si el formato plan-cuerpo mejora la trazabilidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB de pesos, por lo que se necesitan aproximadamente 18-20 GB de VRAM contando overhead de activaciones y cache KV.
- GPU recomendadas: A100 40/80 GB, H100/H200 (el entrenamiento uso 4x H200), L40S 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB seria necesario cuantizar, aunque no se publican pesos cuantizados.
- Opciones de despliegue: vLLM, TGI o transformers para bf16; llama.cpp/Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-v1-final | 8,19B | no disponible | Apache 2.0 | Hugging Face (28 descargas) |
| Modelo base mseo3/klear8b-planfmt-sftg-...-s800 | ~8,19B (por linaje) | no disponible | no disponible | Hugging Face |
| Qwen3 8B (familia de origen) | ~8B | no disponible en esta ficha | Apache 2.0 (familia Qwen3) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con muy poca traccion (28 descargas, 0 likes) y sin pipeline declarado; no hay evidencia de validacion externa.
- No se documentan benchmarks, idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento en produccion.
- El ajuste DPO se limita a los primeros 256 tokens del cuerpo tras el plan; el efecto sobre respuestas largas no esta caracterizado.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al heredar el modelo base, arrastra sus sesgos sin mitigaciones documentadas.
- El dataset de entrenamiento es privado, lo que dificulta la auditoria completa del proceso.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos antes de un uso comercial.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-v1-final
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset (privado): mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d)
