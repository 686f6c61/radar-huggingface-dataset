# flintglass/Gemma-4-E4B-PrismTest

## Resumen

Gemma-4-E4B-PrismTest es un ajuste fino por LoRA SFT (r=64) del modelo instructivo google/gemma-4-e4b-it, desarrollado por Flintglass Labs y publicado con licencia Apache-2.0. Su proposito es especializarse en la generacion automatica de pruebas unitarias de alta calidad, concretamente tests de casos limite verificados por mutacion y sin comentarios, orientados a flujos de trabajo de agentes de codificacion.

El modelo se entrena exclusivamente sobre el corpus sintetico flintglass/PrismTest-Hard-Corpus, compuesto por tests unitarios de casos limite en 14 dominios de ingenieria, generados mediante un pipeline dual de oraculos de mutacion (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La propuesta de valor es reducir la verbosidad y aumentar la tasa de deteccion de mutantes ocultos: segun la model card, pasa de un 18,20% a un 41,45% en Clean Mutation Kill Rate respecto al modelo base, con una reduccion del 68,4% en tokens generados.

Es relevante para equipos que necesitan generar suites de tests compactas y efectivas en pipelines de CI/CD, y demuestra que un ajuste fino pequeno y especializado puede superar en su nicho a modelos frontier mucho mayores. El tamano exacto de parametros no esta verificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-e4b-it); detalles no disponibles |
| Parametros totales | no disponible (alcance del recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; versiones GGUF en flintglass/Gemma-4-E4B-PrismTest-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it y se ajusta mediante LoRA SFT con rango 64 sobre el corpus sintetico PrismTest-Hard-Corpus. El corpus se compone de tests unitarios de casos limite en 14 dominios de ingenieria, con los comentarios eliminados mediante el modulo tokenize de Python y verificados por mutacion. Los splits de entrenamiento, validacion y test usan dominios de ingenieria disjuntos y modulos unicos, sintetizados por un pipeline dual de oraculos de mutacion (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b).

El checkpoint final corresponde a la epoca 3, seleccionado estrictamente sobre validation.jsonl (300 modulos, mejor Clean Mutation Kill Rate de validacion del 39,58%). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La innovacion principal es el enfoque de evaluacion por mutantes ocultos: los 4 mutantes sutiles por modulo nunca se muestran en el prompt y la metrica Clean Mutation Kill Rate se condiciona a un 100% de acierto en clean_code (0% falsos positivos).

## Capacidades

- Generacion de pruebas unitarias de casos limite en Python, orientadas a deteccion de mutaciones.
- Generacion de codigo de test compacto (media de 21,2 lineas y 229,8 tokens por test en la evaluacion).
- Razonamiento sobre codigo y comportamiento esperado de funciones para derivar aserciones.
- Soporte de flujos de agente de codificacion (tag coding-agent) dentro de la triada Flintglass (PrismDiff, PrismTest, PrismPatch).
- Capacidades conversacionales y de generacion de texto heredadas del modelo base.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking.

## Casos de uso

- Generacion de suites de tests en CI/CD: el modelo produce tests compactos (unas 21 lineas de media) que pueden insertarse en pipelines para cubrir casos limite de funciones Python antes de fusionar cambios, reduciendo el coste de tokens frente al modelo base.
- Auditoria de cobertura por mutacion: integrado en un pipeline de mutation testing, genera tests dirigidos a matar mutantes especificos, aprovechando su tasa de deteccion de mutantes ocultos del 41,45%.
- Agente de codificacion especializado: dentro de la triada Flintglass, actua como el componente encargado de escribir tests mientras PrismDiff y PrismPatch cubren diffs y parches.
- Refuerzo de tests en proyectos legacy: dado un modulo sin tests, el modelo genera casos limite sin comentarios que se pueden revisar y fusionar manualmente.
- Evaluacion comparativa de calidad de tests: sirve como referencia para medir la efectividad de otros generadores de tests mediante la metrica Clean Mutation Kill Rate.
- Formacion y revision de practicas de testing: los tests generados, verificados por mutacion, pueden usarse como ejemplos de casos limite bien construidos en documentacion interna o sesiones de formacion.
- Generacion de tests para dominios de ingenieria concretos: al haberse entrenado en 14 dominios disjuntos, es adecuado para tareas de testing en dominios similares a los del corpus.

## Benchmarks y rendimiento

Evaluacion sobre PrismTest-Hard (hard_test, n=500 modulos / 2.000 mutantes ocultos, 4 dominios no vistos), con temperature=0.0 y max_tokens=768 en sandbox Python 3.10 aislado:

| Modelo | Clean Mutation Kill Rate | All-4 Kill@1 | Clean Pass Rate | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismTest (Ep 3) | 41,45% | 28,20% | 48,80% | 21,2 | 229,8 |
| google/gemma-4-e4b-it (base sin ajustar) | 18,20% | 15,40% | 20,40% | 50,3 | 727,5 |
| google/gemma-4-31b-it | 64,10% | 57,60% | 71,40% | 41,9 | 578,6 |
| openai/gpt-oss-120b | 39,60% | 35,80% | 41,80% | 50,2 | 664,3 |
| qwen/qwen3.6-35b-a3b | 33,05% | 25,60% | 36,80% | 64,0 | 768,0 |
| qwen/qwen3.8-27b | 24,30% | 20,80% | 40,60% | 68,7 | 765,7 |
| deepseek/deepseek-v3.2 | 18,10% | 17,40% | 32,40% | 70,7 | 763,1 |

Los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus. El modelo ajustado supera al base en 23,25 puntos de Clean Mutation Kill Rate y reduce el consumo de tokens un 68,4%.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano exacto de parametros no esta verificado y no debe inferirse del tamano del repo (15,9 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamano real del modelo, no verificado.
- Opciones de despliegue: transformers con safetensors en BF16; llama.cpp u Ollama mediante el repo GGUF flintglass/Gemma-4-E4B-PrismTest-GGUF. vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean Mutation Kill Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismTest | no disponible | no disponible | 41,45% | Apache-2.0 | Hugging Face |
| google/gemma-4-e4b-it | no disponible | no disponible | 18,20% | no disponible en la ficha | Hugging Face |
| openai/gpt-oss-120b | no disponible | no disponible | 39,60% | no disponible en la ficha | Hugging Face |
| qwen/qwen3.6-35b-a3b | no disponible | no disponible | 33,05% | no disponible en la ficha | Hugging Face |

La comparativa se limita a la metrica de mutacion del corpus PrismTest-Hard; no hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta evaluado.
- Especializado en generacion de tests unitarios Python; su rendimiento en otras tareas de codigo o lenguajes no esta documentado.
- El corpus de entrenamiento es 100% sintetico y generado por el mismo pipeline de oraculos de mutacion usado en la evaluacion, lo que puede inflar las metricas frente a codigo real.
- Clean Pass Rate del 48,80%: mas de la mitad de los tests generados no pasan en limpio, por lo que requieren revision humana antes de integrarse.
- Riesgo de alucinacion en aserciones sobre comportamiento no documentado del codigo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-e4b-it.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente de la comunidad.
- El alcance del recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir del tamano del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTest
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTest-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset PrismTest-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Dataset PrismDiff-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Dataset PrismPatch-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Paper, blog o demo: no disponibles en la informacion proporcionada.
