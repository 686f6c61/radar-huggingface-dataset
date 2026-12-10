# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario charlie-halo en el marco de la White Circle Halo Competition (track ft-gpt-oss). Su proposito es especializar al modelo en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): el modelo lee la documentacion de un sistema de IA, razona en su canal de analisis sobre la clasificacion de riesgo (por ejemplo, si es de alto riesgo segun el articulo 6) y devuelve un informe JSON estricto con un estado por requisito (met, gap, insufficient_information, not_applicable o not_assessable).

El metodo sigue la etapa SFT de Deliberative Alignment (arxiv 2412.16339): aprender a razonar sobre las reglas antes de responder. Se trata de la version v6 Alpha, una de las diez ejecuciones SFT del participante, y esta explicitamente marcada por el autor como un experimento superado por la version v5 Charlie, que fue la enviada a la competicion.

El adaptador se entrena sobre la arquitectura MoE de gpt-oss-20b, con LoRA de rango 64 y alpha 128 aplicado a atencion y expertos, incluyendo entrenamiento del router. El repositorio ocupa 153,8 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE openai/gpt-oss-20b |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento propio; el modelo base es gpt-oss-20b) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre las capas de atencion y de expertos del modelo base openai/gpt-oss-20b, con el router tambien entrenado mediante bias_update. El ajuste se realizo con SFT a una tasa de aprendizaje de 5e-5, en un trabajo de HF Jobs (identificador 6b1525c1) sobre 2 GPU H200 con la imagen estandar Halo 1.3.0. El checkpoint elegido es el 260, que registro la menor perdida de evaluacion (0,6237).

Los datos de entrenamiento provienen del dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v6 (tag v1.0.0). Respecto a la mezcla v5, esta version anade 136 filas generales dificiles escritas por Kimi K3.1 Pro para las materias de MMLU en las que v5 Charlie perdia. Segun el autor, esas filas no estaban en la voz propia de gpt-oss y provocaron un olvido amplio, con caida de MMLU test hasta 0,670. El enfoque metodologico sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas antes de emitir la respuesta.

## Capacidades

- Generacion de texto y razonamiento deliberativo sobre normativa: analiza documentacion de sistemas de IA y razona sobre el Reglamento (UE) 2024/1689 en su canal de analisis.
- Evaluacion de brechas de cumplimiento: clasifica requisitos con estados met, gap, insufficient_information, not_applicable y not_assessable.
- Salida estructurada: produce informes JSON estrictos con un estado por requisito.
- Clasificacion de riesgo: determina si un sistema es de alto riesgo conforme al articulo 6 y que requisitos le aplican.
- Razonamiento de tipo examen (exam_qa): mantiene capacidad de respuesta a preguntas de opcion multiple, aunque degradada en esta version.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: canal de analisis con etiquetas think (herencia del modelo base); no se declaran vision ni audio.

## Casos de uso

- Auditoria interna de sistemas de IA: el modelo recibe la documentacion tecnica de un sistema y devuelve un informe JSON con el estado de cada requisito del AI Act, lo que permite generar listas de brechas accionables antes de una revision legal formal.
- Triaje de clasificacion de riesgo: dado un caso de uso descrito, el modelo razona si encaja en la categoria de alto riesgo del articulo 6 y que obligaciones se activan, util para equipos de compliance que necesitan una primera clasificacion rapida.
- Pre-revision de expedientes de proveedores: se introduce la documentacion de un proveedor tercero y el modelo marca que requisitos estan cubiertos y cuales presentan informacion insuficiente, filtrando casos antes de la revision humana.
- Generacion de checklists de cumplimiento: a partir de la descripcion de un sistema, el modelo produce la lista de requisitos aplicables y su estado, reutilizable como plantilla de evaluacion en procesos internos.
- Formacion y concienciacion normativa: el canal de razonamiento permite mostrar al equipo como se aplica cada articulo a un caso concreto, sirviendo como material didactico sobre el AI Act.
- Prototipado de asistentes legales especializados: el adaptador puede integrarse en un pipeline mayor (por ejemplo, con vLLM o TGI sobre el modelo base) para experimentar con flujos de evaluacion automatizada de conformidad, siempre con supervision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Conjunto / split | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases, test | Task score | 0,891 |
| EU AI Act gap assessment | EU AI Act Gap Cases, eval | Task score | 0,885 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0,702 |
| MMLU (Halo exam_qa) | cais/mmlu, test | Accuracy | 0,670 |

Comparativa interna de ejecuciones del autor (seleccion):

| Ejecucion | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v5 Charlie | 300 | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v6 Alpha (este) | 260 | 0,885 | 0,891 | 0,702 | 0,670 | 0,724 |
| v6 Bravo | 260 | 0,865 | 0,875 | 0,834 | 0,785 | 0,780 |
| v7 Alpha | 280 | 0,872 | 0,881 | 0,835 | 0,795 | 0,820 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base gpt-oss-20b y de su cuantizacion.
- GPU recomendadas: el entrenamiento se realizo sobre 2 GPU H200; para inferencia del modelo base se recomienda hardware de clase datacenter (A100, H100, H200) segun cuantizacion.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base openai/gpt-oss-20b mediante librerias compatibles con PEFT (por ejemplo, transformers + peft); no se documentan opciones especificas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6 | Adaptador sobre gpt-oss-20b | No disponible | Task score test 0,891; MMLU test 0,670 | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base) | 20b (MoE) | No disponible | Task score test 0,411; MMLU test 0,840 | Apache 2.0 | Hugging Face (openai/gpt-oss-20b) |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | Adaptador sobre gpt-oss-20b | No disponible | Task score test 0,887; MMLU test 0,794 | Apache 2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | Adaptador sobre gpt-oss-20b | No disponible | Task score test 0,881; MMLU test 0,795 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Version superada: el propio autor indica que es un experimento superado por v5 Charlie, la version enviada a la competicion; no debe considerarse la version recomendada.
- Olvido catastrofico: la incorporacion de filas de Kimi K3.1 Pro provoco una caida de MMLU test de 0,794 (v5 Charlie) a 0,670, con perdida amplia de capacidades generales.
- Sesgo de seleccion: el split de test no se entreno, pero si se uso durante la seleccion (comparacion de prompts, puntuacion de finalistas), por lo que los resultados de test pueden estar optimistas.
- Metricas no verificadas: todos los resultados del model-index estan marcados como verified: false y el task score es una metrica determinista propia del autor, no un benchmark estandar.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Alucinacion: al tratarse de un modelo de razonamiento juridico, existe riesgo de clasificaciones o estados incorrectos; requiere validacion humana en contextos de cumplimiento real.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la responsabilidad legal de una evaluacion de conformidad del AI Act recae en el revisor humano, no en el modelo.
- Restricciones de contexto: no se documenta la longitud de contexto efectiva del adaptador ni su comportamiento en documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v6
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Version enviada a la competicion (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Version v6 Bravo: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b
- Version v7 Alpha: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Modelo base en BF16 del autor: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Writeup / demo (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
