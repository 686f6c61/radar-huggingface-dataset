# CYHcyh66/AI_Material_mechanics_assistant

## Resumen

AI Material Mechanics Assistant es un modelo de generacion de texto en chino especializado en mecanica de materiales y mecanica de ingenieria introductoria, desarrollado por Yanghao Chen (CYHcyh66). Se trata de un ajuste fino mediante LoRA sobre la familia Qwen2.5-7B, orientado a resolver preguntas conceptuales, explicar formulas y desarrollar calculos numericos con verificacion de unidades en el dominio de resistencia de materiales.

El modelo aborda un nicho concreto: asistir a estudiantes y profesionales en la conexion entre hipotesis fisicas, seleccion de formulas y comprobacion dimensional de resultados. La relevancia actual radica en que demuestra un flujo completo de especializacion de bajo coste (dataset propio de 238 ejemplos, LoRA con Unsloth y exportacion de checkpoint completo en BF16), replicable para otros dominios tecnicos.

La arquitectura es `Qwen2ForCausalLM` con 28 capas transformer y pesos almacenados en BF16, distribuidos en cuatro shards de Safetensors. El repositorio ocupa 15,3 GB y se publica como checkpoint completo, no como adaptador aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen2ForCausalLM`), 28 capas |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el valor en `config.json` no constituye evidencia de rendimiento validado en contexto largo) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (cuatro shards BF16 + indice) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `Qwen2ForCausalLM` de la familia Qwen2.5-7B, con 28 capas transformer y pesos en precision BF16. La adaptacion se realizo mediante ajuste fino por instrucciones con LoRA (low-rank adaptation), tecnica en la que se entrenan dos matrices de rango reducido mientras los pesos base permanecen congelados. El repositorio registra el uso de Unsloth 2025.3.19 y Transformers 4.50.3, aunque estas son versiones de software empleadas, no requisitos minimos verificados.

El dataset asociado, `CYHcyh66/Material-mechanics`, contiene 238 registros publicos con tres campos (`instruction`, `input`, `output`). Los ejemplos cubren relaciones tension-deformacion, constantes elasticas, deformacion axial, cortante, torsion, flexion de vigas, modelos constitutivos y metodos energeticos, incluyendo preguntas conceptuales, explicaciones de formulas y calculos numericos. No se documentan el numero de tokens de entrenamiento, la composicion completa del dataset, la existencia de RLHF/DPO ni la particion interna de entrenamiento y validacion. Tampoco se incluyen script de entrenamiento, configuracion LoRA ni registros de entrenamiento en el repositorio.

## Capacidades

- Generacion de texto en chino orientada a mecanica de materiales y mecanica de ingenieria introductoria.
- Explicacion conceptual de terminos y fenomenos (tension-deformacion, torsion, flexion, cortante).
- Discusion de las hipotesis y condiciones de aplicabilidad de formulas de resistencia de materiales.
- Desarrollo de calculos numericos de estilo libro de texto con comprobacion de unidades.
- Resolucion de problemas que distinguen magnitudes relacionadas (por ejemplo, radio frente a momento polar de inercia en torsion).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso estructurado, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al chino segun la metadata del repositorio.

## Casos de uso

- Apoyo al estudio de resistencia de materiales: el modelo responde preguntas conceptuales en chino y desarrolla derivaciones paso a paso, adecuado para estudiantes que necesitan revisar hipotesis y formulas antes de calcular.
- Verificacion de formulas y unidades: util como asistente de revision para comprobar que una expresion de tension cortante o momento flector es dimensionalmente coherente, aunque el resultado debe validarse manualmente.
- Generacion de material docente en chino: puede producir explicaciones de problemas tipo libro de texto sobre torsion, flexion o deformacion axial, aprovechable como borrador para apuntes o guiones de clase.
- Preparacion de sesiones de tutoria: el modelo sirve para explorar variantes de un mismo problema (por ejemplo, cambios en el diametro de un eje) y discutir como afectan al esfuerzo resultante.
- Prototipado de asistentes educativos especializados: su publicacion como checkpoint completo en Transformers facilita integrarlo en demos o entornos de experimentation para dominios tecnicos en chino.
- Punto de partida para nuevas especializaciones: el flujo LoRA + Unsloth documentado y el dataset publico de 238 ejemplos sirven como plantilla para adaptar modelos Qwen2.5-7B a otros temarios de ingenieria.
- Revision de terminologia tecnica: consulta de definiciones y convenciones en chino dentro del ambito de mecanica de materiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluacion cuantitativa en held-out, comparacion reproducible frente al modelo base ni script de evaluacion. La model card declara explicitamente que no realiza afirmaciones medidas de mejora en precision de mecanica ni de rendimiento experto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El checkpoint se publica en BF16 y el repositorio ocupa 15,3 GB, pero el recuento de parametros no esta verificado y no se infiere tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponibles en la documentacion proporcionada.
- Compatibilidad con GPU de consumo: no determinada; depende del tamano real del checkpoint y de la cuantizacion aplicada, que no se documenta.
- Opciones de despliegue: Hugging Face Transformers (formato nativo del repositorio, con tokenizer y configuracion incluidos); el tag `text-generation-inference` y `endpoints_compatible` aparece en la metadata del Hub. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones verificadas de parametros, contexto o licencia, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa de categoria:

| Modelo | Familia base | Dominio | Idioma | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| AI Material Mechanics Assistant | Qwen2.5-7B (LoRA) | Mecanica de materiales | Chino | No disponible | No disponible |
| Qwen2.5-7B (base) | Qwen2.5 | Generalista | Multilingue | No disponible en esta ficha | No disponible en esta ficha |
| Alternativas especializadas en ingenieria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte de que las respuestas pueden contener formulas incorrectas, errores aritmeticos, unidades erroneas o hipotesis mecanicas inadecuadas.
- Cobertura del dataset: los 238 ejemplos publicos no establecen un rendimiento fiable en todos los temas cubiertos; el conjunto de entrenamiento completo y la particion train/validation no estan documentados.
- Ausencia de evaluacion: no hay resultados en held-out ni comparacion reproducible con el modelo base; no debe asumirse mejora de precision frente a Qwen2.5-7B.
- Plantilla de chat: el `tokenizer_config.json` publicado no define chat template, por lo que el formato de prompt usado en el ajuste fino debe confirmarse antes de adoptar ejemplos genericos de inferencia con chat template.
- Contexto largo: el valor de longitud de contexto en la configuracion exportada no debe interpretarse como evidencia de rendimiento validado en tareas de mecanica con contexto largo.
- Idioma: el modelo esta orientado al chino; no se documenta soporte para castellano u otros idiomas.
- Licencia: no disponible, lo que impide confirmar condiciones de uso comercial o redistribucion.
- Reproducibilidad: no se incluyen script de entrenamiento, configuracion LoRA ni logs; los hiperparametros exactos, hardware y tiempo de computo no estan especificados.
- Modelo base: la configuracion exportada no identifica el repositorio ni la revision exactos del modelo base upstream.
- Uso en produccion: dado el tamano reducido del dataset y la ausencia de evaluacion, no es adecuado como fuente de verdad en entornos criticos sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CYHcyh66/AI_Material_mechanics_assistant
- Dataset asociado: https://huggingface.co/datasets/CYHcyh66/Material-mechanics
- Archivo del dataset: https://huggingface.co/datasets/CYHcyh66/Material-mechanics/blob/main/shujuji_demo.json
- Visor interactivo del flujo de ajuste fino: https://cyhcyh070126-bot.github.io/research-viewer/?project=mechanics-llm&file=%2Fimages%2Fresearch%2Fllm_finetuning_workflow.gif&from=cv
- GIF original del flujo: https://cyhcyh070126-bot.github.io/images/research/llm_finetuning_workflow.gif
