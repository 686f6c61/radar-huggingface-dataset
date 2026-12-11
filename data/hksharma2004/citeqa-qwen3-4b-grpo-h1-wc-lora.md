# hksharma2004/citeqa-qwen3-4b-grpo-h1-wc-lora

## Resumen

citeqa-qwen3-4b-grpo-h1-wc-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo citeqa-qwen3-4b-sft, que a su vez parte de la familia Qwen3 de 4.000 millones de parametros. Lo desarrolla el usuario hksharma2004 en el marco de la competicion White Circle Halo, y su proposito es especializar al modelo en question answering con citas verificables (grounded QA), de modo que cada afirmacion de la respuesta quede respaldada por un fragmento del contexto aportado. El adaptador esta pensado para integrarse en pipelines de generacion aumentada por recuperacion (RAG) donde la trazabilidad de las fuentes es un requisito, no un extra.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) en modo offline mediante la herramienta Halo, con una funcion de recompensa compuesta por un verificador de citas mas 0,5 veces la puntuacion de cinco politicas de White Circle. Se trata de un adaptador de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atencion y MLP, entrenado durante una epoca con tasa de aprendizaje 1e-5 sobre el dataset citeqa-grpo-h1-wc.

Su relevancia es acotada pero especifica: no es un modelo de proposito general, sino un componente de ajuste fino que, fusionado con su modelo base, produce citeqa-qwen3-4b-grpo-h1-wc, el modelo enviado a la competicion. Resulta util para quien necesite un modelo pequeno (4B) capaz de citar evidencia de forma verificable en ingles, con licencia Apache 2.0 y un coste de inferencia contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3-4B); rango 32, alpha 64, aplicado a todas las proyecciones de atencion y MLP |
| Parametros totales | No disponible (el adaptador LoRA; el modelo base Qwen3 es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre citeqa-qwen3-4b-sft, un modelo derivado de Qwen3 de 4.000 millones de parametros con arquitectura transformer decoder. El LoRA tiene rango 32 y alpha 64 y se inserta en todas las proyecciones de atencion y MLP, lo que permite un ajuste relativamente amplio de la representacion interna sin modificar los pesos originales. El repositorio ocupa 0,1 GB, coherente con un adaptador de estas caracteristicas.

El entrenamiento emplea GRPO offline a traves de Halo, durante una epoca y con tasa de aprendizaje 1e-5, sobre el dataset citeqa-grpo-h1-wc. La innovacion principal esta en la funcion de recompensa: combina un verificador de citas con la puntuacion agregada de cinco politicas de White Circle (ponderada por 0,5). Esto empuja al modelo a producir citas que superen la verificacion automatica y, al mismo tiempo, a alinearse con criterios de calidad definidos por esas politicas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con formato de QA fundamentado en contexto.
- Citacion verificable: el modelo produce referencias a fragmentos del contexto que un verificador puede comprobar.
- Question answering sobre documentos recuperados (grounded QA), orientado a pipelines RAG.
- Entrenamiento con recompensa basada en verificacion de citas, lo que favorece la atribucion correcta de afirmaciones.
- Formato conversacional (pipeline text-generation, tag conversational).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistentes documentales con trazabilidad: el modelo responde preguntas sobre un corpus recuperado y adjunta citas verificables, lo que permite auditar cada afirmacion contra la fuente original en entornos legales, regulatorios o cientificos.
- RAG en atencion al cliente: integrado en un pipeline que recupera articulos de ayuda, genera respuestas en ingles citando el articulo concreto, reduciendo el riesgo de respuestas sin respaldo.
- Verificacion de afirmaciones en revision de contenido: dado un texto y una base de evidencia, el modelo puede generar justificaciones citadas que un revisor humano comprueba rapidamente.
- Generacion de respuestas en buscadores internos: sobre un indice corporativo, produce respuestas con referencias a los documentos fuente, adecuado para intranets con requisitos de auditoria.
- Investigacion academica asistida: resumen de literatura con citas a pasajes concretos del corpus cargado, util para revisiones sistematicas en ingles.
- Evaluacion de sistemas RAG: al estar entrenado con un verificador de citas, sirve como componente de referencia para medir la calidad de atribucion de otros pipelines.
- Prototipado de sub-4B en produccion: su tamano (4B) y licencia Apache 2.0 permiten desplegarlo en infraestructura modesta para pruebas de concepto de QA con citas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo fusionado citeqa-qwen3-4b-grpo-h1-wc para consultar resultados y formato de prompt, pero dichos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo base de 4B en precision bf16, se requieren aproximadamente 8-10 GB; en cuantizacion de 4 bits, alrededor de 3-4 GB (estimacion general, no confirmada para este modelo).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de 4B cabe en GPU de consumo como RTX 3060 de 12 GB o superiores en bf16, y en RTX 4090 con holgura; para despliegue en servidor, A100 o H100 no serian necesarias por capacidad, aunque si por throughput.
- Cabe en GPU de consumo: previsiblemente si, en funcion de la cuantizacion; no confirmado en la documentacion.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers y peft segun el ejemplo de la model card (AutoModelForCausalLM + PeftModel.from_pretrained). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeqa-qwen3-4b-grpo-h1-wc-lora (este) | LoRA sobre base 4B | No disponible | QA con citas verificables, GRPO | Apache 2.0 | Hugging Face (adaptador PEFT) |
| citeqa-qwen3-4b-sft (modelo base) | 4B | No disponible | SFT sobre Qwen3-4B | No disponible en la informacion | Hugging Face |
| citeqa-qwen3-4b-grpo-h1-wc (fusionado) | 4B | No disponible | Version fusionada del adaptador | No disponible en la informacion | Hugging Face |
| Qwen3-4B (familia original) | 4B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |

No se han identificado en la informacion disponible otros adaptadores especializados en QA con citas comparables en tamano y enfoque.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base citeqa-qwen3-4b-sft para funcionar.
- Riesgo de alucinacion inherente a modelos de 4B: aunque el entrenamiento con verificador de citas reduce la atribucion incorrecta, no la elimina; las citas deben validarse en produccion.
- No se documentan sesgos conocidos, pero al derivar de Qwen3 y entrenarse en un dataset no descrito en detalle, los sesgos del corpus de entrenamiento no son auditables con la informacion disponible.
- Longitud de contexto no documentada: no es posible garantizar el comportamiento con contextos largos sin pruebas propias.
- El modelo esta vinculado a una competicion (White Circle Halo) y su recompensa depende de politicas externas; la generalizacion fuera de ese dominio no esta validada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base citeqa-qwen3-4b-sft antes de desplegar en produccion, ya que no se detalla en la informacion proporcionada.
- Con 21 descargas y 0 likes en el momento de la consulta, hay poca validacion externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc-lora
- Modelo base SFT: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-sft
- Modelo fusionado enviado a la competicion: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc
- Dataset de entrenamiento: https://huggingface.co/datasets/hksharma2004/citeqa-grpo-h1-wc
- Demo y verificador de citas (Space): https://huggingface.co/spaces/hksharma2004/citeqa
- Herramienta Halo: https://github.com/whitecircle/halo
