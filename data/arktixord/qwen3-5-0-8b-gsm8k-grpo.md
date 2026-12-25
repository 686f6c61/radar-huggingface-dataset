# arktixord/qwen3.5-0.8b-gsm8k-grpo

## Resumen

Qwen3.5-0.8B GSM8K GRPO es un adaptador LoRA de tipo PEFT publicado por el usuario arktixord sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only denso de 0,8 mil millones de parametros. El adaptador ha sido entrenado con GRPO (Group Relative Policy Optimization) mediante el `GRPOTrainer` de TRL, con una recompensa de RLVR que premia la respuesta numerica final tras el marcador `####` en tareas de tipo GSM8K. Se trata de un trabajo academico (LLM MIPT HW4) orientado a mejorar el razonamiento aritmetico de un modelo pequeno sin incrementar el coste computacional del modelo completo.

El adaptador anade 10.223.616 parametros entrenables sobre el modelo base y no almacena los pesos completos: solo se distribuyen los pesos del adaptador. En el conjunto de desarrollo de 300 tareas alcanza una precision de 0,4367 con un 98,33 % de respuestas con marcador `#### <numero>`, y en el conjunto de test de 1319 tareas produce una respuesta formateada en el 97,04 % de los casos. Es relevante para desarrolladores que quieran evaluar tecnicas de refuerzo con verificacion automatica sobre modelos muy pequenos desplegables en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base) con adaptador LoRA PEFT sobre 10 modulos lineales |
| Parametros totales | No disponible (pesos base Qwen3.5-0.8B no incluidos en el repositorio) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA r=16, alpha=32, dropout=0,05) |

Adicionalmente: 10.223.616 parametros entrenables, libreria `peft`, `pipeline_tag = text-generation`, modelo base `Qwen/Qwen3.5-0.8B`, tamano del repositorio 0,0 GB.

## Arquitectura y entrenamiento

El repositorio contiene unicamente los pesos del adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only denso de 0,8B parametros. El adaptador emplea rank r=16, alpha=32, dropout=0,05 y cubre los 10 modulos lineales objetivo, con 10.223.616 parametros entrenables.

El entrenamiento se realizo con el `GRPOTrainer` de TRL sobre las mismas 100 tareas `train.jsonl` de estilo GSM8K empleadas en una ejecucion previa de DPO: 4 generaciones por prompt, 50 pasos del optimizador con 8 completions por paso (batch 2 x grad_accum 4), totalizando 400 generaciones, un presupuesto equivalente al de la coleccion de pares DPO. La recompensa combina 1,0 si el numero final tras `####` es correcto (segun `score.is_correct` oficial) mas un bonus de formato de 0,1 si aparece un marcador `####` numerico. Hiperparametros: lr=5e-5, beta=0, temperatura 1,0, `max_completion_length=256`, fp32 en GPU T4 con los kernels FLA del hub desactivados. La curva de recompensa media pasa de 0,298 en los pasos 1-5 a 0,493 en los pasos 46-50 (`reward_curve.png` en el envio).

## Capacidades

- Generacion de texto en castellano o cualquier idioma soportado por el modelo base (idiomas no especificados en la ficha).
- Razonamiento aritmetico y resolucion de problemas de palabras de estilo GSM8K, con formato de respuesta verificado (`#### <numero>`).
- Emision consistente del marcador `####` seguido de un numero: 98,33 % en dev y 97,04 % de respuestas no vacias en test.
- Inferencia en modo greedy con hasta 256 tokens nuevos por generacion, tal como se especifica en la model card.
- Al ser un adaptador PEFT sobre Qwen3.5-0.8B, hereda las capacidades del modelo base, aunque la ficha no las detalla.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio, modo de razonamiento explicito ni multi-step reasoning en la informacion proporcionada.

## Casos de uso

- Evaluacion de RLVR (reinforcement learning with verifiable rewards) en modelos pequenos: el adaptador sirve como referencia reproducible para comparar GRPO frente a DPO sobre un mismo presupuesto de generaciones (400 completions en ambos casos).
- Clasificacion y resolucion de problemas aritmeticos de nivel escolar: el 43,67 % de precision en 300 tareas de dev lo hace adecuado para prototipos de tutoria matematica automatica donde el resultado se valida con un verificador independiente.
- Extraccion robusta de respuestas numericas: el 98,33 % de marcadores `#### <numero>` permite usar el modelo como generador de datos etiquetados para entrenar verifiers o modelos de destilacion.
- Investigacion academica sobre ajuste por refuerzo con modelos de 0,8B: permite reproducir experimentos de GRPO con recursos de una sola GPU T4 en fp32.
- Generacion de pares prompt-respuesta para aumento de datos en tareas matematicas: las respuestas formateadas alimentan conjuntos de entrenamiento supervisado o bases para un futuro SFT.
- Despliegue ligero en entornos con memoria muy limitada como componente de un pipeline de razonamiento aritmetico, dado el tamano reducido del modelo base (0,8B) mas el adaptador (10,2M parametros entrenables).
- Validacion de pipelines de inferencia con `transformers` y `peft`: la carga del adaptador sobre el base verifica integraciones con `predict.py` y formatos de entrada JSONL.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en dev (300 tareas) | 0,4367 |
| Respuestas con `#### <numero>` en dev | 0,9833 |
| Cobertura de respuesta en test (1319 tareas) | 0,9704 |
| Recompensa media, pasos 1-5 | 0,298 |
| Recompensa media, pasos 46-50 | 0,493 |
| Presupuesto de entrenamiento | 400 generaciones (50 pasos x 8 completions) |

No se han publicado resultados de benchmarks como MMLU, HumanEval u otros estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; dado el modelo base de 0,8B en fp32 (entrenamiento), la inferencia en fp16/BF16 ocuparia aproximadamente 1,6-2 GB de pesos, y en cuantizacion 8 bits o 4 bits por debajo de 1 GB, aunque el repositorio no documenta estas cifras.
- GPU recomendadas: la model card menciona T4 para el entrenamiento en fp32 con los kernels FLA del hub desactivados; modelos del rango de 0,8B caben tambien en RTX 3060, RTX 4070 o RTX 4090 sin problemas.
- ¿Cabe en consumer GPU? Si, cualquier GPU consumer con 4 GB o mas de VRAM puede alojar el modelo base y el adaptador.
- Despliegue: `predict.py --adapter <repo-id> --input data/test_inputs.jsonl --output test_answers_grpo.jsonl` usando `transformers` + `peft`; para servidores de produccion se pueden usar vLLM, TGI o llama.cpp una vez convertido el modelo fusionado, aunque no se documenta compatibilidad directa con esas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mencion de rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| arktixord/qwen3.5-0.8b-gsm8k-grpo (adaptador) | 10,2M entrenables sobre base 0,8B | no disponible | 0,4367 acc en 300 tareas dev | no disponible | safetensors (PEFT LoRA) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | no disponible | safetensors |
| Ejecucion DPO del mismo autor (HW4) | mismo presupuesto de 400 generaciones | no disponible | no disponible | no disponible | no especificado |

No se han proporcionado datos de modelos alternativos con benchmarks comparables; la unica referencia directa es la ejecucion DPO del mismo trabajo academico, con presupuesto identico pero sin metricas publicadas en esta ficha.

## Limitaciones y advertencias

- Precisión limitada: 0,4367 sobre 300 tareas de dev indica que mas de la mitad de las respuestas no aciertan el numero final, por lo que no debe usarse como solucion autonomo sin verificacion.
- Entrenado sobre solo 100 tareas de entrenamiento y 400 generaciones totales: riesgo alto de sobreajuste y de generalizacion pobre fuera de tareas GSM8K de estilo similar.
- Se distribuyen unicamente los pesos del adaptador LoRA; es obligatorio descargar y cargar el modelo base Qwen/Qwen3.5-0.8B para poder ejecutarlo.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial del adaptador o del modelo base.
- Idiomas no disponibles: no se garantiza el soporte multilingue del adaptador fuera de lo que ofrezca el base.
- Riesgo de alucinacion numerica en problemas aritmeticos complejos; use el verificador `score.is_correct` o una comprobacion equivalente antes de confiar en las respuestas.
- La generacion se restringe a 256 tokens nuevos en modo greedy, lo que puede truncar razonamientos largos.
- El entrenamiento se realizo con kernels FLA del hub desactivados; puede haber diferencias al ejecutar con kernels activados.
- Sin descargas ni likes en el momento de la consulta (0 y 0): el repositorio es reciente y no ha sido validado por la comunidad.
- No hay informacion sobre sesgos, safety tuning ni comportamiento en dominios ajenos a matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/arktixord/qwen3.5-0.8b-gsm8k-grpo
- Modelo base: Qwen/Qwen3.5-0.8B (no se ha incluido enlace directo en la informacion proporcionada)
- Repositorio HW4 mencionado en la model card (no se ha incluido URL especifica en la informacion proporcionada)
- Fichero de curva de recompensa: `reward_curve.png` en el envio del autor (sin URL en la informacion proporcionada)
