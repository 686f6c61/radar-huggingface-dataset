# flintglass/PrismTest-35B-A3B-GGUF

## Resumen

PrismTest-35B-A3B-GGUF es la distribucion en formato GGUF del modelo PrismTest-35B-A3B, desarrollado por Flintglass Labs. Se trata de un modelo especializado en la generacion de tests unitarios para casos limite (edge cases) y en la deteccion de mutaciones de codigo, pensado para integrarse en flujos de trabajo de desarrollo local mediante llama.cpp, Ollama, Cline, Continue y LM Studio. El modelo parte de una base Qwen3.6-35B-A3B afinada mediante LoRA y fusionada posteriormente en BF16.

La relevancia del modelo reside en su enfoque vertical: no es un asistente generalista, sino una herramienta de ingenieria de software orientada a la calidad del testing. Segun los datos de la model card, supera a su base sin afinar en la tasa de deteccion de mutantes (63,65 % frente a 34,40 %) generando ademas tests mucho mas concisos (22,3 lineas de media frente a 63,8). Esto lo hace atractivo para equipos que quieran automatizar la generacion de pruebas sin depender de servicios en la nube.

Esta ficha cubre exclusivamente la version cuantizada GGUF, que incluye dos variantes: Q4_K_M (20,22 GB) y Q6_K (27,20 GB). El repositorio ocupa 50,9 GB en total y los pesos completos del modelo base suman 35.505.251.456 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (heredada de Qwen3.6-35B-A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), segun se deduce de la nomenclatura A3B y de su base Qwen3.6-35B-A3B. El afinamiento se realizo mediante LoRA sobre el modelo Qwen3.6-35B-A3B y posteriormente se fusiono en BF16 para producir el modelo final. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

El corpus de entrenamiento declarado es flintglass/PrismTest-Hard-Corpus, orientado a la generacion de tests unitarios de casos limite y a la deteccion de mutaciones. La innovacion principal no es arquitectonica sino de especializacion: el modelo genera tests significativamente mas cortos y con mayor tasa de deteccion de mutantes que su base sin afinar, lo que sugiere un entrenamiento dirigido a la concision y a la cobertura efectiva de casos limite. Las cuantizaciones GGUF fueron verificadas con llama-cli, aunque la evaluacion de benchmarks se realizo sobre el modelo BF16 fusionado, no sobre las versiones cuantizadas.

## Capacidades

- Generacion de tests unitarios, con enfasis en casos limite y escenarios de error.
- Deteccion de mutaciones (mutation testing): genera pruebas capaces de matar mutantes introducidos en el codigo.
- Generacion de codigo orientada a testing en pipelines de agente de codificacion.
- Integracion con herramientas de desarrollo local: llama.cpp, Ollama, Cline, Continue y LM Studio.
- Generacion de texto conversacional (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: no disponible en la informacion, aunque las etiquetas coding-agent sugieren uso en ese contexto.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion.

## Casos de uso

- Generacion automatica de tests unitarios en CI/CD: el modelo puede producir suites de pruebas para modulos recien modificados, con una media de 22,3 lineas por test, lo que reduce el ruido en las revisiones de codigo.
- Mutation testing asistido: dado un conjunto de mutantes generados por herramientas como Stryker o mutmut, el modelo puede proponer tests que los detecten, elevando la tasa de kill rate del 34,40 % al 63,65 % respecto a la base sin afinar.
- Revision de cobertura de casos limite: el modelo identifica entradas frontera (valores nulos, cadenas vacias, desbordamientos) y genera tests especificos para cubrirlas.
- Asistente local en el IDE: integrado mediante Continue o Cline, permite generar tests sin enviar codigo propietario a servicios externos, gracias a su despliegue en llama.cpp u Ollama.
- Automatizacion de pruebas de regresion: el modelo puede generar tests que capturen el comportamiento actual de un modulo antes de un refactor, sirviendo como red de seguridad.
- Formacion y mentorizacion: equipos junior pueden usar el modelo para aprender patrones de testing efectivos, ya que los tests generados son concisos y centrados en casos limite.
- Evaluacion de calidad de codigo en auditorias: el modelo puede analizar modulos y proponer baterias de pruebas para validar su robustez antes de un despliegue.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto PrismTest-Hard (n = 500 modulos, 2.000 mutantes ocultos, evaluacion en BF16):

| Modelo | Clean Mutation Kill Rate | All-4 Kill@1 | Clean Pass Rate | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismTest-35B-A3B (BF16) | 63,65 % | 50,20 % | 71,00 % | 22,3 | 211,4 |
| Qwen/Qwen3.6-35B-A3B (base sin afinar) | 34,40 % | 25,60 % | 38,80 % | 63,8 | 768,0 |

La mejora en kill rate es de +29,25 puntos porcentuales, con una reduccion del 72,5 % en tokens generados. No se han publicado resultados de benchmarks en la informacion disponible para las versiones cuantizadas GGUF; solo se indica que fueron verificadas con llama-cli.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 20,22 GB de pesos, por lo que se recomienda al menos 24 GB de VRAM para dejar margen al contexto y a los calculos intermedios. Q6_K requiere aproximadamente 27,20 GB, lo que exige 32 GB o mas.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden ser suficientes; para Q6_K se recomienda A100 40 GB, H100 o RTX 6000 Ada. En configuraciones multi-GPU, dos RTX 4090 permiten ejecutar Q6_K con comodidad.
- Cabe en GPU de consumo: Q4_K_M si, en GPUs de 24 GB o mas; Q6_K no en GPUs de consumo de 24 GB, salvo con offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Cline y Continue, segun la model card. No se mencionan vLLM ni TGI para esta version GGUF.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Kill rate (PrismTest-Hard) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| PrismTest-35B-A3B-GGUF | 35,5B (MoE) | no disponible | 63,65 % (BF16) | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3.6-35B-A3B | 35,5B (MoE) | no disponible | 34,40 % | no disponible | Hugging Face |
| Alternativas generalistas de testing | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base sin afinar, ya que no se dispone de datos de otros modelos especializados en generacion de tests con los que contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: inherente a los modelos generativos; los tests generados pueden contener aserciones incorrectas o referencias a APIs inexistentes, por lo que requieren revision humana antes de integrarse en produccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles, lo que limita su uso en bases de codigo con documentacion o comentarios en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indiquen los cambios.
- Caveat para produccion: los benchmarks se midieron sobre el modelo BF16 fusionado, no sobre las cuantizaciones GGUF; el rendimiento real de Q4_K_M y Q6_K puede diferir. Ademas, el modelo no ha sido evaluado en tareas generales de codigo, solo en generacion de tests.
- Fecha de creacion del repositorio: 14 de diciembre de 2026, con actualizacion el mismo dia, lo que sugiere un lanzamiento reciente y sin validacion externa por parte de la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismTest-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismTest-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Cline: https://github.com/cline/cline
- Continue: https://github.com/continuedev/continue
- LM Studio: https://lmstudio.ai
