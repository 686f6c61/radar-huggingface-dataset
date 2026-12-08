# hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier-lora

## Resumen

citeqa-qwen3-4b-grpo-h1-verifier-lora es un adaptador LoRA (PEFT) desarrollado por el usuario hksharma2004 para la competicion White Circle Halo. Se entrena sobre el checkpoint hksharma2004/citeqa-qwen3-4b-sft, que a su vez deriva de la familia Qwen3 de 4.000 millones de parametros. El objetivo del adaptador es especializar el modelo base en generacion de respuestas con citas verificables (grounded QA) para flujos de recuperacion aumentada (RAG), de modo que cada afirmacion generada quede anclada a un pasaje de la evidencia recuperada.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) en modo offline mediante la herramienta Halo, y la unica recompensa utilizada proviene de un verificador de citas. Es decir, el modelo se optimiza para que las citas que emite sean correctas segun ese verificador, no para maximizar una metrica generica de calidad. Este adaptador corresponde a la "rama de comparacion" del experimento; al fusionarse con el modelo base produce hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier, cuya model card compara ambos resultados.

El modelo es relevante para quienes trabajan en sistemas RAG que necesitan trazabilidad de fuentes: en lugar de un modelo generalista que cite de forma aproximada, se ofrece un adaptador pequeno (0,1 GB) que puede cargarse sobre Qwen3-4B y ajustar el comportamiento de citacion sin reentrenar el modelo completo. La licencia Apache 2.0 y el formato PEFT facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3-4B); rank 32, alpha 64, aplicado a todas las proyecciones de atencion y MLP |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Qwen3 con 4.000 millones de parametros. La configuracion LoRA usa rank 32 y alpha 64 sobre todas las proyecciones de atencion y MLP, lo que permite un ajuste relativamente amplio del comportamiento del modelo base sin modificar sus pesos originales. El entrenamiento consistio en 1 epoca con tasa de aprendizaje 1e-5 sobre el dataset hksharma2004/citeqa-grpo-h1-verifier.

La innovacion principal es el uso de GRPO offline con una unica funcion de recompensa: un verificador de citas. Halo genera grupos de respuestas candidatas y el verificador puntua si las citas emitidas son correctas respecto a la evidencia, de modo que la optimizacion empuja al modelo hacia respuestas con citas verificables. No se documentan en la informacion disponible detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Respuestas con citas verificables sobre evidencia recuperada (grounded QA), optimizadas mediante un verificador de citas.
- Integracion en pipelines RAG: el modelo esta disenado para recibir contexto documental y citar los pasajes relevantes.
- Formato de adaptador PEFT cargable con transformers y peft.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Atencion al cliente con trazabilidad: el modelo puede generar respuestas a partir de una base de conocimiento recuperada y citar el fragmento exacto que respalda cada afirmacion, lo que facilita la auditoria de respuestas en entornos regulados.
- Asistentes documentales internos: sobre un corpus de politicas o manuales, el adaptador produce respuestas con referencias a los pasajes fuente, reduciendo el riesgo de afirmaciones sin respaldo.
- Verificacion de hechos en redaccion: integrado en un pipeline RAG, permite redactar borradores con citas que un revisor humano puede comprobar rapidamente contra los documentos citados.
- Investigacion academica asistida: el modelo puede resumir literatura recuperada y anclar cada afirmacion a los papers o fragmentos correspondientes, agilizando la revision de fuentes.
- Cumplimiento normativo y legal: en la generacion de resumenes de contratos o normativa, las citas verificables permiten justificar cada punto ante auditores.
- Evaluacion de sistemas RAG: al ser un adaptador de comparacion en la competicion Halo, sirve como referencia para medir el efecto de optimizar exclusivamente la precision de citas frente a otras recompensas.
- Prototipado rapido: al ocupar 0,1 GB y cargarse sobre Qwen3-4B con peft, permite experimentar con comportamiento de citacion en una GPU consumer sin desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base Qwen3-4B requiere aproximadamente 8-9 GB en FP16 (sin cuantizar) y en torno a 3-4 GB en cuantizacion de 4 bits, aunque estos valores no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, una RTX 4090 o A100 son opciones razonables, pero no se confirma.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se documenta explicitamente.
- Opciones de despliegue: carga con transformers y peft segun el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeqa-qwen3-4b-grpo-h1-verifier-lora | Adaptador LoRA sobre Qwen3-4B | no disponible | GRPO con recompensa de verificador de citas | Apache 2.0 | Hugging Face |
| citeqa-qwen3-4b-sft (modelo base del adaptador) | 4.000 millones | no disponible | SFT sobre Qwen3-4B | no disponible | Hugging Face |
| citeqa-qwen3-4b-grpo-h1-verifier (fusion del adaptador) | 4.000 millones | no disponible | GRPO con verificador de citas, pesos fusionados | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo se ha entrenado y evaluado en ingles; su comportamiento en castellano u otros idiomas no esta documentado.
- Al optimizarse unicamente con la recompensa de un verificador de citas, puede priorizar la citabilidad sobre la calidad global de la respuesta; el equilibrio entre ambas no se ha publicado.
- Riesgo de alucinacion: aunque el objetivo es anclar las respuestas a la evidencia, un verificador imperfecto puede dejar pasar citas incorrectas o fomentar respuestas que citan pasajes poco relevantes.
- No se documentan sesgos conocidos del adaptador ni del modelo base en la informacion disponible.
- La longitud de contexto soportada no se especifica; para RAG con documentos largos conviene verificar el limite real del modelo base.
- El adaptador depende de la version concreta de Qwen3-4B sobre la que se entreno (hksharma2004/citeqa-qwen3-4b-sft); cargarlo sobre otros checkpoints puede degradar el comportamiento.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del dataset de entrenamiento antes de un uso comercial en produccion.
- Con 0 descargas y 1 like en el momento de la consulta, no existe validacion comunitaria independiente del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier-lora
- Modelo base SFT: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-sft
- Modelo fusionado: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier
- Dataset de entrenamiento: https://huggingface.co/datasets/hksharma2004/citeqa-grpo-h1-verifier
- Herramienta Halo: https://github.com/whitecircle/halo
