# mrsladoje/halo-sport-gemma4-stage3-grpo-seed303

## Resumen

Halo-Sport Gemma 4 stage 3 (seed 303) es un adaptador LoRA de tipo PEFT publicado por el usuario mrsladoje sobre el modelo base google/gemma-4-26B-A4B-it, un transformer Mixture-of-Experts de Google con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El adaptador constituye la tercera y ultima etapa de una submission a la competicion White Circle Halo (track ft-gemma) y ensena al modelo a tomar decisiones de futbol dentro de un simulador propietario, devolviendo la eleccion de accion junto con las magnitudes numericas asociadas (probabilidad, velocidad o coste, justificacion, aritmetica y linea de auditoria).

El problema que aborda es el ajuste fino por refuerzo (GRPO) con recompensa procedente de un entorno, en lugar de un reward model aprendido: el simulador de futbol puntua cada respuesta comparando la decision y los numeros escritos contra la simulacion. Se entreno con 1.451 prompts del linaje grpo_v4c y se detuvo en el paso 60, con pesos de recompensa explicitos por componente (eleccion 0,1092, probabilidad 0,1971, velocidad/coste 0,3929, justificacion 0,1938, aritmetica 0,0646, auditoria 0,0424).

Es relevante ahora por dos motivos: demuestra un patron de RL con verificador simbolico sobre un MoE grande con adaptadores de bajo rango, y publica el pipeline completo (datos, evaluacion, configuraciones y manifiestos de integridad SHA-256) de forma reproducible. El repositorio es pequeno (0,2 GB) porque solo contiene los adaptadores, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4); adaptador LoRA sobre las capas de texto |
| Parametros totales | 26B (modelo base google/gemma-4-26B-A4B-it) |
| Parametros activos | Aproximadamente 4B (sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma 4) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, rango 64) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE de Gemma 4 con 26B de parametros totales y unos 4B activos, con LoRA de rango 64 unicamente en las proyecciones de atencion q_proj, k_proj, v_proj y o_proj de las capas de texto. El entrenamiento es la etapa 3 de 3: parte del adaptador de la etapa 2 (mrsladoje/halo-sport-gemma4-stage2-schema-sft en la revision 6ecce719, fusionado en el base) y aplica GRPO con recompensa de entorno. El simulador de futbol puntua cada respuesta comprobando la eleccion de accion y los numeros escritos (p, v/c, la razon, la aritmetica y la linea de auditoria) contra la simulacion.

Los datos son 1.451 prompts del fichero lineage/grpo_v4c/grpo.jsonl del dataset de entrenamiento, con configuracion halo_sport/jobs/grpo_v3c_gemma4.yaml, semilla 303 y parada en el paso 60 (se conserva tambien checkpoint-30, no usado en la submission). La innovacion tecnica destacable es el uso de un verificador simbolico determinista como funcion de recompensa, con pesos desglosados por componente, lo que evita el reward hacking tipico de los reward models neuronales y permite auditar por que se premia cada respuesta. Los estados de entrenamiento provienen de IDSSE (DFL, Bassek et al. 2025, CC BY 4.0) y de SkillCorner Open Data (MIT).

## Capacidades

- Razonamiento aplicado a decision-making deportivo: seleccion de accion de futbol con justificacion y magnitudes numericas verificables.
- Generacion de texto estructurado con esquema fijo (eleccion, p, v/c, razon, aritmetica, linea de auditoria).
- Calculo aritmetico explicito dentro de la respuesta, evaluado por el simulador.
- Ajuste por refuerzo con recompensa de entorno (GRPO), orientado a consistencia entre decision y numeros.
- Capacidades heredadas del base Gemma 4 (generacion de texto, codigo, matematicas, tool calling, agentes y multilingues): no documentadas en esta model card, por lo que deben considerarse no verificadas para este adaptador.
- No se documenta modo thinking, vision ni audio en el adaptador.

## Casos de uso

- Investigacion en RL con verificadores: reproducir el pipeline GRPO con recompensa de simulador usando los datos, configuraciones y manifiestos publicados para estudiar estabilidad y reward hacking en MoE grandes.
- Analisis tactico asistido: dado un estado de partido con tracking de jugadores, el adaptador propone una accion y explicita la probabilidad y el coste asociados, utiles como borrador para analistas que revisan la sugerencia.
- Evaluacion de modelos de decision deportiva: emplear halo-sport-eval como banco de pruebas para comparar variantes de adaptadores (por ejemplo, checkpoint-30 frente a checkpoint-60) con la misma metrica del simulador.
- Generacion de datos sinteticos etiquetados: producir pares estado-decision con justificacion y aritmetica para aumentar datasets de futbol, filtrando por la linea de auditoria.
- Docencia y divulgacion: ilustrar como se disena una funcion de recompensa multiobjetivo con pesos explicitos y como se valida numericamente la salida de un LLM.
- Prototipado de asistentes de scouting: combinar el adaptador con recuperacion de estados historicos para generar informes preliminares de decisiones en situaciones concretas, siempre con revision humana.
- Baseline para competiciones: punto de partida reproducible (semilla 303, paso 60) para participantes en el track ft-gemma de White Circle Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta los pesos de la funcion de recompensa (eleccion 0,1092, p 0,1971, v/c 0,3929, justificacion 0,1938, aritmetica 0,0646, auditoria 0,0424) y la parada en el paso 60, sin metricas agregadas de evaluacion.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,2 GB; la inferencia requiere cargar el base Gemma 4 26B-A4B. En bf16, aproximadamente 52 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 4 bits, del orden de 14-16 GB, aunque la cuantizacion exacta no esta documentada para este adaptador.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; L40S 48 GB o A6000 48 GB quedan ajustadas; RTX 4090 24 GB solo con cuantizacion agresiva y contexto corto.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion de 4 bits, con limitaciones de contexto y latencia no medidas.
- Despliegue: PEFT sobre transformers, vLLM o TGI fusionando el adaptador en el base; llama.cpp/Ollama requeririan conversion del base a GGUF y aplicacion del adaptador, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-Sport Gemma 4 stage 3 (este) | 26B totales / ~4B activos + LoRA r64 | no disponible | GRPO con recompensa de simulador de futbol | Apache-2.0 | Hugging Face (adaptador) |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | Base instruct generalista | Apache-2.0 (segun la card) | Hugging Face |
| mrsladoje/halo-sport-gemma4-stage2-schema-sft | 26B totales / ~4B activos + LoRA | no disponible | SFT de esquema (etapa previa) | Apache-2.0 | Hugging Face |
| mrsladoje/halo-sport-gemma4-ev-grpo | 26B totales / ~4B activos | no disponible | Checkpoint fusionado de la submission | Apache-2.0 | Hugging Face |

La comparacion con alternativas de otros autores en la misma categoria (decision-making deportivo con LLM) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el adaptador se entrena exclusivamente con estados de tracking de IDSSE y SkillCorner, por lo que hereda los sesgos de cobertura de esas ligas y competiciones.
- Alucinacion: aunque la recompensa verifica numeros, no garantiza correccion fuera de la distribucion del simulador; las justificaciones pueden ser plausibles pero erroneas.
- Ambito muy estrecho: el modelo esta especializado en el esquema de decision de futbol del simulador; su uso generalista puede degradar respecto al base.
- Contexto e idiomas: no documentados; no se garantiza comportamiento multilingue ni ventanas largas.
- Licencia: Apache-2.0 en el adaptador, pero el uso del base Gemma 4 queda sujeto a los terminos de Google; verificar antes de uso comercial.
- Uso restringido por el autor: solo investigacion, no para apuestas ni decisiones criticas de seguridad.
- Integridad: los pesos se publican con SHA-256 en _manifests y _verified.json; conviene verificar antes de desplegar.
- Sin benchmarks publicos ni descargas/likes, por lo que no hay evidencia externa de calidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mrsladoje/halo-sport-gemma4-stage3-grpo-seed303
- Modelo enviado (fusionado en bf16): https://huggingface.co/mrsladoje/halo-sport-gemma4-ev-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/mrsladoje/halo-sport-training-data
- Dataset de evaluacion: https://huggingface.co/datasets/mrsladoje/halo-sport-eval
- Codigo y configuraciones: https://github.com/mrsladoje/halo/tree/work (directorio halo_sport/)
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Etapa 2 (SFT de esquema): https://huggingface.co/mrsladoje/halo-sport-gemma4-stage2-schema-sft
