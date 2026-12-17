# i-dot-ai/welsh-translation-qwen2.5-1.5b

## Resumen

`i-dot-ai/welsh-translation-qwen2.5-1.5b` es un modelo de traduccion bidireccional gales-ingles (cy↔en) especializado en texto legislativo, desarrollado por i-dot-ai. Se trata de un fine-tune mediante LoRA sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, entrenado con el corpus `i-dot-ai/legislation-welsh-translation`, que contiene 63.163 pares paralelos extraidos de legislation.gov.uk.

El modelo resuelve un problema concreto: la traduccion fiable de legislacion entre gales y ingles, un dominio con terminologia juridica muy especifica y escasez de recursos paralelos de calidad. Al estar construido sobre un modelo de 1.5B parametros, es lo suficientemente ligero para desplegarse en hardware modesto, lo que facilita su integracion en flujos de trabajo administrativos o editoriales.

Su relevancia actual radica en que combina un enfoque de bajo coste (adaptador LoRA sobre un modelo abierto con licencia Apache 2.0) con metricas de evaluacion publicadas en un split de test de 1.000 pares en dominio, ofreciendo chrF++ de 81,00 en cy→en y 77,16 en en→cy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gales (cy), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros. El adaptador se distribuye en formato PEFT y debe cargarse sobre el modelo base mediante `PeftModel.from_pretrained`. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que solo se publican los pesos del adaptador, no el modelo completo.

El entrenamiento se realizo sobre el dataset `i-dot-ai/legislation-welsh-translation`, compuesto por 63.163 pares paralelos gales-ingles de texto legislativo extraidos de legislation.gov.uk bajo Open Government Licence v3.0. Cada par se duplico en ejemplos cy→en y en→cy para que un unico modelo aprendiera ambas direcciones. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion bidireccional gales→ingles y ingles→gales en un mismo modelo.
- Especializacion en dominio legislativo y juridico (terminologia de legislation.gov.uk).
- Generacion de texto condicionada por prompt conversacional (hereda la naturaleza instruct del modelo base).
- Soporte de conversacion multi-turno por herencia del modelo base Qwen2.5-1.5B-Instruct.
- Capacidad multilingue limitada a cy y en segun la model card.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Traduccion de legislacion oficial cy→en: el modelo traduce articulos, secciones y enmiendas legales del gales al ingles con terminologia consistente, adecuado para departamentos legales que necesitan versiones en ingles de normativa galesa.
- Traduccion de legislacion en→cy: genera versiones en gales de textos normativos en ingles, util para cumplir requisitos de publicacion bilingue en Gales.
- Asistencia editorial en boletines oficiales: integrado en un pipeline que recibe texto legislativo y produce traduccion automatica para revision humana posterior, reduciendo el coste frente a traduccion manual.
- Traduccion de documentacion administrativa derivada de normativa: contratos, guias y comunicados basados en legislacion que requieren versiones bilingues.
- Sistemas de recuperacion documental bilingue: como componente de traduccion en pipelines de busqueda o indexacion que necesitan normalizar documentos legales a un idioma comun.
- Prototipado de herramientas de traduccion juridica: al ser un adaptador ligero sobre un modelo de 1.5B, permite experimentar en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion en un split de test de 1.000 pares en dominio, retenido del corpus de entrenamiento (diciembre de 2026):

| Direccion | chrF++ | Metrica neuronal |
|---|---|---|
| cy→en | 81,00 | 0,88 COMET-22 |
| en→cy | 77,16 | 0,89 LaBSE (similitud coseno) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,1 GB; el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits puede bajar a ~1-1,5 GB (estimacion general para modelos de 1.5B; no se proporcionan cifras especificas en la model card).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien A100/H100 para despliegues en servidor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i-dot-ai/welsh-translation-qwen2.5-1.5b | 1.5B (base) + LoRA | no disponible | Traduccion cy↔en legislativa | apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible | Modelo instruct generalista | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-cy-en | no disponible | no disponible | Traduccion neuronal cy→en | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente con texto legislativo, por lo que su rendimiento fuera de ese dominio (conversacion general, textos tecnicos no legales) no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones plausibles pero incorrectas, especialmente en terminos juridicos ambiguos; se recomienda revision humana en contextos oficiales.
- Cobertura linguistica limitada a gales e ingles.
- El adaptador requiere cargar el modelo base Qwen2.5-1.5B-Instruct; no es un modelo autocontenido.
- Restricciones de licencia: los pesos del modelo derivan de Qwen2.5-1.5B-Instruct (Apache 2.0); los datos de entrenamiento estan bajo Open Government Licence v3.0, cuyos terminos de atribucion deben respetarse.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de robustez fuera del split en dominio.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican un modelo reciente y sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-dot-ai/welsh-translation-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/i-dot-ai/legislation-welsh-translation
- Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- Fuente del corpus legislativo: legislation.gov.uk
