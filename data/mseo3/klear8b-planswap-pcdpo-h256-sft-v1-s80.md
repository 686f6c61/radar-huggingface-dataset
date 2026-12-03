# mseo3/klear8b-planswap-pcdpo-h256-sft-v1-s80

## Resumen

klear8b-planswap-pcdpo-h256-sft-v1-s80 es un ajuste fino experimental de un modelo de la familia Qwen3 con 8.190.735.360 parametros, publicado por el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. Se trata de un checkpoint derivado de mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, entrenado con una variante de DPO denominada "plan-contrast DPO" (pcdpo) orientada a alinear la generacion de un cuerpo de respuesta con el plan que lo precede.

El objetivo del entrenamiento es que, dado un plan, el modelo genere el cuerpo de respuesta coherente con ese plan y no con un plan de contraste. Para ello se construyeron 5.427 pares en los que el mismo cuerpo verificado por un juez se empareja como elegido bajo el plan que lo sigue y como rechazado bajo un plan alternativo. El entrenamiento se realizo sobre 4 GPU H200 con FSDP y el checkpoint final se convirtio a formato Hugging Face en bf16 exacto.

Es un modelo de investigacion con muy poca traccion (26 descargas, 1 like) y una model card extremadamente escueta, centrada en los hiperparametros del run mas que en las capacidades del modelo. No se publican resultados de benchmarks ni detalles sobre datos de entrenamiento originales, idiomas o contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tag del repo); detalles no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder-only de la familia Qwen3 con aproximadamente 8.200 millones de parametros. El modelo parte de un checkpoint previo del mismo autor (klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800) que actua simultaneamente como inicializacion y como modelo de referencia durante el entrenamiento.

El ajuste se realizo mediante plan-contrast DPO: se construyen pares (chosen, rejected) donde el mismo cuerpo de respuesta y, verificado por un juez, se presenta bajo el plan al que efectivamente sigue (elegido) y bajo un plan de contraste (rechazado). La perdida se calcula sobre el span de los primeros 256 tokens del cuerpo tras la cabecera del plan, con normalizacion por media, tokens de respuesta y KL desactivada. Hiperparametros: beta 2.0, learning rate constante de 1e-6, 32 pares por paso, 1 epoch equivalente a 169 pasos; este checkpoint corresponde al paso 80. El dataset de pares (5.427) proviene de un repositorio privado del autor. El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5) sobre 4 GPU H200, con replay de agente de respuesta fija.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.
- Generacion de respuestas condicionadas por un plan explicito (plan-conditioned generation), que es el objetivo directo del ajuste.
- Razonamiento multi-paso estructurado en formato de plan seguido de cuerpo, segun el pipeline de entrenamiento (plan format, plan head).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion plan-cuerpo: el modelo sirve como referencia para estudiar como el DPO con contraste de planes afecta a la coherencia entre un plan y su desarrollo, comparando contra el checkpoint inicial s800.
- Generacion de respuestas largas con estructura planificada: en pipelines que primero producen un plan y luego el cuerpo, el modelo esta ajustado para mantener la fidelidad al plan en los primeros 256 tokens del cuerpo.
- Experimentos de ablacion de DPO: util para replicar el setup (beta 2.0, lr 1e-6, 32 pares/paso) y medir el efecto del numero de pasos sobre la calidad.
- Evaluacion de robustez a planes alternativos: permite medir si el modelo rechaza cuerpos incoherentes con el plan dado, aprovechando la construccion de pares con plan de contraste.
- Base para nuevos ajustes: al ser Apache 2.0 y estar en safetensors, puede servir de punto de partida para SFT o RL posteriores en tareas de planificacion.
- Prototipado academico de agentes con planificacion explicita: el formato plan+cuerpo encaja en pipelines de agentes que separan la fase de planificacion de la de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto largo se recomienda al menos 24 GB.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, H200 para bf16 con contexto amplio; RTX 4090 (24 GB) suficiente para bf16 en contextos moderados o para cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion o bf16 con contexto limitado; en GPUs de 12 GB solo con cuantizacion agresiva.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (previa conversion a GGUF); al ser un modelo de 8B de la familia Qwen3, el soporte de herramientas es habitual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-sft-v1-s80 | 8,19 B | no disponible | Apache 2.0 | Ajuste experimental de plan-contrast DPO; sin benchmarks publicados |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Modelo base de la familia; capacidades generales, con benchmarks publicados por el autor original |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8,19 B | no disponible | Apache 2.0 | Checkpoint inicial y de referencia de este ajuste |

No se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion con validacion externa practicamente nula: 26 descargas y 1 like en el momento de la consulta.
- Sin benchmarks, sin evaluacion de calidad ni comparaciones publicadas; no hay evidencia de que supere al checkpoint inicial.
- El ajuste se limita a los primeros 256 tokens del cuerpo tras el plan; el efecto sobre el resto de la respuesta no esta documentado.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- No se documenta la longitud de contexto efectiva del checkpoint.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; hereda los del modelo base Qwen3 sin mitigaciones documentadas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint experimental sin garantias de calidad, no es recomendable para produccion sin evaluacion propia.
- El dataset de pares de entrenamiento es privado, lo que dificulta la reproducibilidad completa del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-sft-v1-s80
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Repositorio de datos de entrenamiento (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit @19ca293d)
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- Paper, blog o demo: no disponibles
