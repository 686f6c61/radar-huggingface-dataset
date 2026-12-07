# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4

## Resumen

Llama-3.1-8B-Instruct-SciQ-QLoRA-e4 es un adaptador PEFT de tipo QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos LoRA (aproximadamente 0,2 GB en el repositorio) que debe combinarse con el modelo base de Meta para su uso. El objetivo declarado es el ajuste fino para generacion de respuestas de tipo pregunta-respuesta cientifica sobre el dataset ahmedelgebaly/SciQ_Alpaca, derivado del corpus SciQ en formato Alpaca.

El adaptador forma parte de una ablacion de epocas (e1 a e5) dentro de la coleccion "AAST 2026 SciQ QLoRA Epoch Ablation Scenario 3.1", y esta es la variante correspondiente a 4 epocas. Segun la model card, la variante recomendada por menor perdida de validacion es la e2, no esta e4, lo que conviene tener en cuenta al seleccionar el checkpoint. El entrenamiento se realizo con Axolotl y PEFT, con cuantizacion 4-bit NF4, r=16, alpha=32 y una perdida de validacion de 1,0651 (perplejidad 2,901).

La relevancia de esta ficha es acotada: se trata de un adaptador de investigacion con 63 descargas y 0 likes en el momento de la consulta, orientado a experimentos de QA cientifica de dominio estrecho, no a un uso general en produccion. Hereda la licencia Llama 3.1 Community License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Llama 3.1 8B Instruct); entrenamiento QLoRA 4-bit NF4 |
| Parametros totales | No disponible para el adaptador (el modelo base tiene 8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Llama 3.1 soporta 128 000 tokens, pero el entrenamiento uso secuencias de 512 tokens |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors sin cuantizar; el base admite cuantizaciones habituales (GGUF, AWQ, GPTQ) por separado |
| Idiomas soportados | No disponible (la model card no los declara; hereda los del base, predominantemente ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atencion por cabezas agrupadas (GQA) y RoPE, preentrenado por Meta y alineado mediante instrucciones. El ajuste se realizo con QLoRA: el modelo base se congela y se cuantiza a 4 bits NF4, y se entrenan matrices de bajo rango con r=16, alpha=32 y dropout 0,05. El entrenamiento uso Axolotl junto con PEFT, con 1040 pasos, 4 epocas, longitud de secuencia de 512 tokens, tasa de aprendizaje 2e-4 con scheduler coseno y tamano de lote efectivo de 16. La perdida de validacion final fue 1,0651 y la perplejidad de validacion 2,901.

El dataset es ahmedelgebaly/SciQ_Alpaca, una version en formato Alpaca (instruction / input / output) del corpus SciQ, orientado a preguntas de ciencia de nivel escolar y divulgativo. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales sobre el adaptador. Tampoco se describe ninguna innovacion tecnica mas alla del propio procedimiento QLoRA estandar.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas de tematica cientifica, especialidad declarada del ajuste.
- Razonamiento basico y explicaciones de conceptos de ciencia, heredados del modelo base y reforzados por el dataset SciQ.
- Capacidad de seguir instrucciones en formato Alpaca (instruccion, entrada, salida).
- Soporte multilingue no documentado para el adaptador; el comportamiento plurilingue dependera del modelo base y puede degradarse tras el ajuste.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso especifico de este adaptador, aunque el base Llama 3.1 Instruct si lo soporta de forma nativa.
- No se documentan modos de razonamiento extendido (thinking), vision ni audio.

## Casos de uso

- Evaluacion academica de QLoRA: comparar la variante de 4 epocas con sus hermanas e1, e2, e3 y e5 para estudiar el efecto de las epocas en la perdida de validacion y la calidad de respuesta.
- Banco de pruebas de QA cientifica: medir la exactitud en preguntas de ciencia de nivel escolar frente al modelo base sin ajustar para cuantificar la ganancia del adaptador.
- Generacion de material divulgativo: producir explicaciones breves de conceptos cientificos a partir de una instruccion, aprovechando el formato Alpaca del dataset.
- Prototipado de tutoria educativa: construir un asistente de refuerzo para preguntas de ciencias en entornos controlados, con supervision humana dada la limitada validacion del adaptador.
- Investigacion sobre olvido catastrofico: analizar como un ajuste estrecho en un dominio cientifico afecta a las capacidades generales del base Llama 3.1 8B Instruct.
- Reproducibilidad de experimentos: servir como artefacto de referencia para replicar el pipeline Axolotl + PEFT descrito en la model card con hiperparametros concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (1,0651) y la perplejidad de validacion (2,901) del adaptador, sin comparacion con el modelo base ni con otros modelos.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,2 GB, pero requiere cargar el modelo base Llama 3.1 8B Instruct completo para inferencia.
- VRAM estimada para el base en precision completa (FP16/BF16): en torno a 16 GB de pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- VRAM estimada con cuantizacion 4-bit: aproximadamente 5-6 GB de pesos, viable en GPUs de consumo con 8-12 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para FP16; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 8 GB o mas, y en FP16 en tarjetas de 24 GB.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM y TGI fusionando previamente el adaptador con el base, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e4 (este) | Adaptador sobre 8B | Entrenado a 512 tokens; base con 128 000 | PEFT safetensors | llama3.1 | Ajuste estrecho en QA cientifica, 4 epocas |
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e2 | Adaptador sobre 8B | Igual | PEFT safetensors | llama3.1 | Variante recomendada por el autor (menor perdida de validacion) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128 000 | safetensors, GGUF | llama3.1 | Modelo base sin ajuste, capacidades generales |
| Mistral-7B-Instruct | 7B | 32 000 | safetensors, GGUF | Apache 2.0 | Alternativa generalista de tamano similar con licencia permisiva |

## Limitaciones y advertencias

- El adaptador no es autonomo: sin el modelo base Llama 3.1 8B Instruct no puede utilizarse, y el acceso a este esta sujeto a la aceptacion de la licencia de Meta.
- El ajuste es de dominio muy estrecho (QA cientifica en formato Alpaca); puede degradar capacidades generales del base, incluido el multilingue y el razonamiento fuera de dominio.
- La model card del propio autor recomienda la variante e2 por menor perdida de validacion, no esta e4, lo que sugiere que e4 puede estar sobreajustada.
- Riesgo de alucinacion en respuestas cientificas: no se documentan evaluaciones factuales ni verificacion contra fuentes.
- No se documentan sesgos especificos, pero el adaptador hereda los del modelo base y los del corpus SciQ, de cobertura limitada.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial, requisitos de atribucion y clausulas de escala de usuarios que deben revisarse antes de un despliegue en produccion.
- El adaptador se entreno con secuencias de 512 tokens; no hay evidencia de que mantenga calidad con contextos largos aunque el base soporte 128 000 tokens.
- Proyecto de investigacion con escasa adopcion (63 descargas, 0 likes) y sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4
- Dataset SciQ_Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante e1: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e1
- Variante e2 (recomendada por el autor): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e2
- Variante e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3
- Variante e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
