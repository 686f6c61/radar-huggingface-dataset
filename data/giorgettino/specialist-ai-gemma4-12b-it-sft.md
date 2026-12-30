# giorgettino/Specialist-ai-gemma4-12b-it-sft

## Resumen

Specialist-ai-gemma4-12b-it-sft es un adaptador LoRA de ajuste fino supervisado (SFT) publicado por el usuario giorgettino sobre el modelo base google/gemma-4-12B-it. Se distribuye como repositorio PEFT (0,1 GB de tamano, frente a los pesos completos del modelo base) y esta orientado a generacion de texto conversacional en italiano, ingles, espanol y chino. El autor ha publicado el adaptador sin documentacion tecnica: la model card mantiene la plantilla generica de Hugging Face con todos los campos marcados como "[More Information Needed]".

La relevancia del artefacto reside en que permite reproducir un ajuste fino sobre Gemma 4 12B sin redistribuir los pesos completos, cargando el adaptador sobre el checkpoint original. No obstante, no existen datos publicados sobre el dataset de entrenamiento, hiperparametros, configuracion LoRA (rango, alpha, modulos objetivo) ni evaluacion, por lo que su utilidad en produccion debe considerarse no verificada hasta realizar una evaluacion propia.

La licencia declarada es AGPL-3.0, mas restrictiva que la de la familia Gemma original, lo que condiciona cualquier uso comercial o distribuido del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base google/gemma-4-12B-it); el repositorio contiene un adaptador LoRA/PEFT |
| Parametros totales | 12 mil millones en el modelo base (el adaptador ocupa 0,1 GB en disco) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se puede combinar con cuantizaciones del modelo base, pero no se documenta) |
| Idiomas soportados | italiano (it), ingles (en), espanol (es), chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base requiere pesos separados de google/gemma-4-12B-it |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) con las librerias Transformers, TRL y PEFT 0.22.0, segun los tags del repositorio. La arquitectura subyacente es la del modelo google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 12.000 millones de parametros, pero la model card no detalla configuracion de capas, atencion ni ventana de contexto.

No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, la existencia de RLHF o DPO, el regimen de precision (fp16, bf16, fp8) ni los hiperparametros del LoRA. Tampoco se documentan innovaciones tecnicas propias del autor: el repositorio es una plantilla sin rellenar.

## Capacidades

- Generacion de texto conversacional en modo instrucciones, heredada del modelo base Gemma 4 12B-it.
- Multilingue declarado para italiano, ingles, espanol y chino.
- El tag "conversational" indica uso previsto en dialogos multi-turno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio), modo de pensamiento (thinking) u otras: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en italiano, ingles, espanol o chino: al ser un SFT sobre un modelo instruct de 12B, puede atender dialogos multi-turno en esos cuatro idiomas, siempre que el contexto maximo del modelo base se confirme antes de desplegar.
- Experimentacion academica con PEFT: el reducido tamano del adaptador (0,1 GB) permite estudiar el efecto del SFT sobre un modelo 12B sin necesidad de almacenar y distribuir pesos completos.
- Fine-tuning incremental en dominios concretos: investigadores que ya tengan google/gemma-4-12B-it pueden cargar este adaptador como punto de partida y continuar el ajuste sobre datos propios.
- Evaluacion comparativa de adaptadores LoRA: al no existir benchmarks publicados, el repositorio sirve como caso de estudio de reproducibilidad y como base para ejecutar evaluaciones propias frente al modelo base sin ajustar.
- Prototipos de generacion de texto en entornos con almacenamiento limitado: los 0,1 GB del adaptador facilitan la distribucion del ajuste junto con una referencia al modelo base.
- Procesos de traduccion y redaccion multilingue supervisada entre los cuatro idiomas declarados, en escenarios internos y no expuestos al publico, dadas las restricciones de la licencia AGPL-3.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluacion alguna (MMLU, HumanEval, GSM8K ni ningun otro conjunto) ni comparacion con el modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base google/gemma-4-12B-it y de la precision o cuantizacion elegida para cargarlo, junto con el adaptador LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; debe verificarse segun la cuantizacion del modelo base.
- Opciones de despliegue: el repositorio esta etiquetado como libreria PEFT y puede cargarse con Transformers + PEFT; el soporte con vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Specialist-ai-gemma4-12b-it-sft (este) | 12B base + LoRA de 0,1 GB | no disponible | no publicados | AGPL-3.0 | Hugging Face, 0 descargas |
| google/gemma-4-12B-it | 12B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | licencia del modelo base, no disponible en la informacion proporcionada | Hugging Face (modelo base referenciado) |
| Alternativas de 12B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar el rendimiento frente a otros adaptadores SFT de la misma familia.

## Limitaciones y advertencias

- Repositorio sin documentacion: la model card es una plantilla generica con todos los campos como "[More Information Needed]". No hay informacion sobre datos, hiperparametros, configuracion LoRA ni intencion de uso.
- Sin evaluacion: no existen benchmarks ni pruebas cualitativas del ajuste, por lo que no puede confirmarse que el LoRA mejore al modelo base ni que no degrade su comportamiento.
- Sin popularidad ni validacion de la comunidad: 0 descargas y 0 likes en el momento de la ficha.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion especifica del adaptador, el riesgo no puede acotarse.
- Sesgos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos de google/gemma-4-12B-it y de un dataset desconocido.
- Licencia AGPL-3.0: restringe el uso comercial y obliga a liberar el codigo de las obras derivadas distribuidas; puede entrar en conflicto con las condiciones de uso del modelo base Gemma, que deben revisarse por separado.
- Idiomas: solo se declaran italiano, ingles, espanol y chino; no hay garantias para otras lenguas, incluido el castellano de Espana frente a otras variantes.
- Caveat de produccion: al requerir el modelo base completo, los requisitos de memoria y la latencia vienen dados por Gemma 4 12B, no por el adaptador; no se recomienda su despliegue sin una evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giorgettino/Specialist-ai-gemma4-12b-it-sft
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper referenciado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto energetico: https://mlco2.github.io/impact
