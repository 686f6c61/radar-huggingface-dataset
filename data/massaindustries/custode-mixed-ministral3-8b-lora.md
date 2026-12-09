# massaindustries/custode-mixed-ministral3-8b-lora

## Resumen

IL CUSTODE es un adaptador LoRA de tipo "mixed" publicado por el usuario massaindustries sobre una base Ministral 3 de 8B parametros, presumiblemente de Mistral AI. El adaptador forma parte de la submission denominada "ft-mistral" para la competicion White Circle Halo, y su proposito declarado es el ajuste fino de un modelo de lenguaje para tareas de estimacion de confianza por campo ("flat per-field confidence priors") bajo un presupuesto de error silencioso del 1%.

La model card indica que esta version es la "first-run" (primera ejecucion) del adaptador mixed, con una metrica de cobertura de titular ("headline coverage") de 0.270823 bajo ese presupuesto de error. El autor senala explicitamente que esta version ha sido superada por `massaindustries/custode-mixed-ministral3-8b-lora-cal3` y que se conserva unicamente por trazabilidad de linaje y posibilidad de rollback.

Se trata, por tanto, de un artefacto de investigacion de nicho, no de un modelo generalista. El repositorio pesa 0,4 GB, lo que es coherente con un adaptador LoRA (no con pesos completos de un modelo de 8B), y no se proporcionan datos sobre licencia, idiomas, pipeline ni benchmarks mas alla de la metrica citada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre base Ministral 3 8B, presumiblemente transformer denso |
| Parametros totales | no disponible (adaptador LoRA; base de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA (Low-Rank Adaptation) en formato safetensors de aproximadamente 0,4 GB, pensado para aplicarse sobre un modelo base Ministral 3 de 8B parametros. La model card no detalla el rango del adaptador, los modulos objetivo ni la configuracion exacta del entrenamiento.

El objetivo declarado del ajuste es producir "flat per-field confidence priors", es decir, priors de confianza planos por campo, evaluados bajo un presupuesto de error silencioso del 1%. La metrica reportada es una "headline coverage" de 0.270823. No se especifican el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Ajuste fino orientado a la estimacion de confianza por campo (confidence priors) en el marco de la competicion White Circle Halo.
- Hereda las capacidades del modelo base Ministral 3 8B, si bien estas no se documentan en la model card.
- No se declara soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles.
- Uso previsto: linaje y rollback de la submission ft-mistral; no se describe como modelo de proposito general.

## Casos de uso

- Trazabilidad de experimentos: conservar esta version permite reproducir el primer run del adaptador mixed y comparar su comportamiento frente a la version posterior `cal3`.
- Rollback en produccion experimental: si la version `cal3` degrada alguna metrica, este adaptador sirve como punto de retorno documentado.
- Investigacion sobre calibracion de confianza: el adaptador puede emplearse para estudiar como se comportan los priors planos por campo bajo un presupuesto de error silencioso del 1%.
- Evaluacion comparativa de linajes LoRA: util para analizar el efecto de sucesivas iteraciones de ajuste sobre una misma base Ministral 3 8B.
- Reproduccion de la submission ft-mistral: necesario para replicar los resultados declarados en la competicion White Circle Halo.
- Base para nuevos ajustes: al ser un adaptador LoRA ligero (0,4 GB), puede servir como punto de partida para experimentos de calibracion adicionales sin necesidad de reentrenar desde cero.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Headline coverage (presupuesto de error silencioso 1%) | 0.270823 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador LoRA sobre una base de 8B, los requisitos vendran determinados por el modelo base y la cuantizacion empleada.
- GPU recomendadas: no disponible. Para una base de 8B en precision completa se requeririan del orden de 16-24 GB de VRAM, aunque este dato no lo confirma la model card.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion del modelo base, pero no confirmado por el autor.
- Opciones de despliegue: no documentadas (vLLM, llama.cpp, Ollama, TGI no se mencionan).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| custode-mixed-ministral3-8b-lora (este) | LoRA sobre 8B | no disponible | headline coverage 0.270823 | no disponible | Hugging Face |
| custode-mixed-ministral3-8b-lora-cal3 | LoRA sobre 8B | no disponible | no disponible (version sucesora) | no disponible | Hugging Face |
| Modelo base Ministral 3 8B | 8B | no disponible | no disponible | no disponible | no disponible en esta informacion |

No se dispone de datos suficientes para una comparativa tecnica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Version superada: el propio autor indica que esta reemplazada por `custode-mixed-ministral3-8b-lora-cal3`; no deberia usarse en produccion salvo para rollback o linaje.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Sin benchmarks generales: solo se reporta una metrica especifica de la competicion, insuficiente para evaluar calidad general.
- Riesgo de alucinacion: inherente al modelo base, no mitigado de forma documentada por el adaptador.
- Sesgos: no documentados por el autor.
- Artefacto de investigacion: no esta pensado como modelo de proposito general ni se documentan pipelines de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/massaindustries/custode-mixed-ministral3-8b-lora
- Version sucesora: https://huggingface.co/massaindustries/custode-mixed-ministral3-8b-lora-cal3
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
