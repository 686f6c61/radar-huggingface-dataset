# dicksondickson/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-oQ8e-mtp

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-oQ8e-mtp es una cuantizacion de 8 bits del modelo inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, publicada por el usuario dicksondickson. Se trata de un checkpoint derivado de la familia Qwen 3.5, con 2.000 millones de parametros nominales segun el nombre del modelo base, orientado a ejecucion local en Apple Silicon mediante la libreria oMLX.

La cuantizacion se ha realizado con oMLX 0.8.9 empleando imatrix (calibracion basada en matriz de importancia) y el esquema oQe, dejando los tensores mas sensibles en bf16. Esta pensado para chips Apple M3 o posteriores, que soportan bf16 de forma nativa, lo que reduce la perdida de calidad frente a cuantizaciones puramente enteras.

Su relevancia es acotada pero practica: permite ejecutar un modelo de 2B en Mac con requisitos de memoria muy contenidos y con el formato optimizado para el framework de inferencia de Apple, lo que facilita prototipado local, pruebas offline y despliegues en portatiles. No es un modelo nuevo entrenado desde cero, sino una redistribucion cuantizada de un merge publicado por inclusionAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen 3.5 (detalle de capas no disponible) |
| Parametros totales | 2B segun nombre del checkpoint base (no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQe) con tensores importantes en bf16, calibracion con imatrix |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1. La familia Qwen 3.5 es una arquitectura transformer autoregresiva, pero la informacion disponible no detalla numero de capas, dimensiones, tipo de atencion ni ventana de contexto. El nombre "16in1" sugiere que el modelo base procede de un merge de multiples checkpoints afinados en dominios distintos, aunque no se documenta la composicion exacta del merge ni los datasets empleados.

El proceso de cuantizacion se ejecuto con oMLX 0.8.9 manteniendo bf16 en los tensores mas sensibles y aplicando imatrix para reducir el error de cuantizacion. No se dispone de informacion sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni innovaciones tecnicas adicionales. El sufijo "mtp" no aparece explicado en la model card; no se puede confirmar a que se refiere.

## Capacidades

- Generacion de texto autoregresiva en el formato propio de la familia Qwen 3.5.
- Razonamiento y generacion de codigo: capacidades esperables por linaje Qwen 3.5, aunque no documentadas en esta ficha.
- Soporte multilingue: no verificable, los idiomas figuran como no disponibles.
- Ejecucion local en Apple Silicon via oMLX, con pesos MI y bf16 nativo en M3 o superior.
- Tool calling, function calling y modo agente: no documentado para este checkpoint.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo en equipos Apple Silicon con oMLX permite validar prompts y flujos sin depender de servicios en la nube, gracias a que los pesos MI reducen el uso de memoria.
- Desarrollo offline en portatil: el tamano de 2B y la cuantizacion de 8 bits hacen viable la inferencia sin GPU dedicada, lo que encaja con escenarios de trabajo sin red o con restricciones de politica de datos.
- Generacion de texto de apoyo y resumenes en lotes pequeños: el modelo permite automatizar tareas de redaccion breve con latencias razonables en chips M3 o superiores.
- Experimentacion con merges de dominio: al derivar de un merge de 16 checkpoints, sirve para estudiar el efecto de la cuantizacion sobre modelos combinados en tareas acotadas.
- Base para pruebas de frameworks de inferencia: util como caso de prueba para integrar oMLX en pipelines internos y comparar rendimiento con otras cuantizaciones del mismo base.
- Evaluacion comparativa de cuantizaciones: su configuracion oQe con imatrix y bf16 parcial permite medir perdidas de calidad frente al checkpoint base bf16 en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: no cuantificada. El repo ocupa 2,7 GB, lo que da un orden de magnitud para cargar los pesos en memoria.
- GPU recomendadas: Apple Silicon M3 o posteriores, debido al uso de bf16 en tensores importantes. Otros chips Apple podrian cargar el modelo, pero no esta documentado.
- GPU de NVIDIA: no hay indicacion de compatibilidad, los pesos estan en formato MLX.
- Despliegue: exclusivamente oMLX (https://github.com/jundot/omlx); vLLM, llama.cpp, Ollama y TGI no estan soportados de forma directa con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B (segun nombre) | no disponible | safetensors | no disponible | Hugging Face |
| dicksondickson/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-oQ8e-mtp (esta ficha) | 2B (segun nombre) | no disponible | safetensors MLX, 8 bits | MIT | Hugging Face |
| Otras cuantizaciones Qwen 3.5 2B en MLX | no disponible | no disponible | MLX | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es una cuantizacion de 8 bits; la perdida de calidad respecto al checkpoint base bf16 no esta medida.
- Dependencia de oMLX y Apple Silicon; no es portable a ecosistemas NVIDIA sin reconversion de pesos.
- Riesgo de alucinacion y sesgos propios de un modelo de 2B, agravados por no haber documentacion de evaluaciones de seguridad.
- El nombre "16in1" indica un merge, pero no se detallan los checkpoints de origen ni posibles conflictos de licencia agregados.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento en castellano u otros idiomas.
- Sin pipeline definido en la tarjeta; la integracion en pipelines productivos requerira pruebas manuales.
- El recuento de parametros y el tamano efectivo no estan verificados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-oQ8e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- oMLX: https://github.com/jundot/omlx
