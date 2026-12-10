# hangerrits/Qwen3.8-27B-oQ3.5e-mtp

## Resumen

Qwen3.8-27B-oQ3.5e-mtp es una cuantizacion de precision mixta del modelo Qwen3.8-27B, publicada por el usuario hangerrits mediante la herramienta oQ (oMLX v0.6.4). No se trata de un modelo entrenado desde cero, sino de una redistribucion de pesos de un modelo base de la familia Qwen3.5 en formato MLX safetensors, pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX. El repositorio ocupa 14,8 GB y contiene 27.781.427.952 parametros reales segun los tensores de safetensors.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de aproximadamente 27,8 mil millones de parametros en un MacBook Air M5 con 32 GB de RAM unificada, algo inviable con los pesos en precision completa (que rondarian los 55 GB en bf16). La cuantizacion a 3 bits con group size 64 reduce el peso a menos de la mitad, a costa de una perdida de calidad que el autor no documenta.

La informacion disponible es muy limitada: la model card solo describe los parametros de cuantizacion, sin detallar el modelo base exacto, los datos de entrenamiento, los idiomas soportados ni la licencia. El sufijo "mtp" del nombre sugiere multi-token prediction, pero no se confirma en la documentacion. Todo lo que no consta se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun el campo model type de la model card; detalles internos no disponibles) |
| Parametros totales | 27.781.427.952 (27,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits, group size 64, precision mixta (oQ / oMLX v0.6.4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5, segun el campo model type declarado en la model card. Se trata, por tanto, de un transformer de la serie Qwen3.5, aunque la informacion proporcionada no especifica si emplea mezcla de expertos, atencion lineal, atencion completa o una combinacion hibrida. El sufijo "mtp" del identificador apunta a multi-token prediction, una tecnica de entrenamiento que anade cabeceras auxiliares para predecir varios tokens futuros y que suele mejorar la eficiencia de decodificacion, pero no hay confirmacion documental en la model card.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, las fases de RLHF o DPO ni innovaciones tecnicas del modelo original. La unica transformacion documentada es la cuantizacion: oQ aplica precision mixta con 3 bits y group size 64, lo que asigna un presupuesto de bits distinto segun la sensibilidad de cada capa. Esta estrategia busca preservar mejor la calidad que una cuantizacion uniforme a 3 bits, aunque el autor no publica metricas de degradacion respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen3.5, sin verificar en esta publicacion.
- Generacion de codigo y matematicas: previsible en la familia Qwen, pero no documentado en la model card.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLX: confirmada por el autor, que indica funcionamiento en un MacBook Air M5 con 32 GB de RAM.

## Casos de uso

- Inferencia local en portatiles Apple: el modelo cabe en un MacBook Air M5 con 32 GB de memoria unificada, lo que permite disponer de un modelo de 27,8 mil millones de parametros sin conexion a la nube, util para prototipado y demos en movilidad.
- Asistentes de codigo en el editor: con 27,8 mil millones de parametros y cuantizacion a 3 bits, puede integrarse en flujos de autocompletado y explicacion de codigo en local, evitando enviar codigo propietario a servicios externos.
- Procesamiento de documentos confidenciales: al ejecutarse integramente en el dispositivo, es adecuado para resumir contratos, informes o historiales que no pueden salir de la maquina.
- Experimentacion con cuantizacion: sirve como banco de pruebas para comparar la calidad de oQ a 3 bits frente al modelo original en tareas de razonamiento y generacion, midiendo la degradacion real.
- Desarrollo de aplicaciones MLX: util para desarrolladores que construyen pipelines con la libreria MLX y necesitan un modelo de tamano medio para validar integraciones antes de escalar a hardware mayor.
- Educacion e investigacion: permite estudiar el comportamiento de un modelo de casi 28 mil millones de parametros en hardware de consumo, con coste energetico bajo y sin dependencia de GPU dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 14,8 GB, por lo que la inferencia requiere al menos unos 16 GB de memoria libre; con cache KV y overhead del runtime, 20-24 GB es un margen razonable.
- Cabe en consumer hardware Apple: confirmado por el autor en un MacBook Air M5 con 32 GB de RAM unificada.
- GPU recomendadas: no aplica de forma directa, ya que el formato es MLX safetensors y esta pensado para Apple Silicon; para CUDA no hay pesos GGUF ni safetensors estandar publicados en este repositorio.
- Opciones de despliegue: MLX y oMLX (oQ); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ3.5e-mtp | 27,8 mil millones | no disponible | MLX safetensors 3 bits | no disponible | Hugging Face, 12 descargas |
| Modelo base Qwen3.8-27B | 27,8 mil millones (estimado) | no disponible | safetensors | no disponible | no disponible en la informacion |
| Alternativas de ~27B en MLX | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparacion cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 3 bits con group size 64 puede degradar la calidad en tareas sensibles, como razonamiento matematico o generacion de codigo, sin que el autor publique metricas de perdida.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Qwen3.5 antes de cualquier despliegue en produccion.
- El repositorio tiene 12 descargas y 0 likes, lo que indica una validacion comunitaria practicamente nula.
- Solo es compatible con MLX y Apple Silicon; no hay pesos en GGUF ni safetensors estandar para CUDA, lo que limita su uso en servidores con GPU.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling, lo que impide garantizar su comportamiento en aplicaciones multilingues o agenticas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion publicada tras la cuantizacion.
- El sufijo "mtp" no esta explicado en la model card; no debe asumirse que la decodificacion multi-token este activa o funcione en este formato cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hangerrits/Qwen3.8-27B-oQ3.5e-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
