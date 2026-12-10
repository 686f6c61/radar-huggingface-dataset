# balllvin/LFM3-1.7B-MLX

## Resumen

LFM3-1.7B-MLX es una conversión al formato MLX del modelo LFM3-1.7B desarrollado originalmente por Liquid AI. Se trata de una versión cuantizada a 8 bits pensada para su ejecución eficiente en hardware Apple Silicon (chips M1, M2, M3 y M4), aprovechando el framework MLX de Apple. El repositorio lo mantiene el usuario balllvin, no Liquid AI, y se distribuye bajo la licencia LFM Open License v1.0 con acceso restringido (gated) en Hugging Face.

El modelo subyacente, LFM3-1.7B, pertenece a la familia Liquid Foundation Models (LFM) de Liquid AI, una arquitectura propietaria diseñada para ofrecer eficiencia computacional y buena calidad de generación en un tamaño compacto. Con 1.728.801.536 parámetros totales (aproximadamente 1,7 mil millones), está orientado a tareas de generación de texto y conversación, y resulta relevante para desarrolladores que necesitan desplegar un modelo de lenguaje pequeño en portátiles o equipos de sobremesa con chip de Apple sin depender de GPUs dedicadas.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura de Liquid AI poco documentada públicamente, una cuantización 8-bit específica para MLX y un acceso restringido que obliga a aceptar condiciones antes de descargar los pesos. Todo ello condiciona su evaluación y su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; requiere `custom_code`) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (formato MLX); no se documentan otras variantes en este repo |
| Idiomas soportados | no disponible (el tag de idioma es `en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | safetensors (cuantizados para MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-1.7B. La presencia del tag `custom_code` indica que la implementacion requiere codigo personalizado para cargar el modelo, lo que sugiere que no se apoya exclusivamente en las clases estandar de transformers. Liquid AI ha descrito publicamente sus modelos LFM como arquitecturas propias orientadas a eficiencia, pero esta ficha no puede confirmar detalles concretos sobre atencion, capas recurrentes o mezcla de expertos sin la model card original.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. El repositorio es una conversion a MLX con cuantizacion 8-bit, no un modelo entrenado desde cero, por lo que las decisiones de entrenamiento corresponden a Liquid AI y no al autor de esta conversion. Cualquier afirmacion sobre innovaciones tecnicas del modelo base (decodificacion especulativa, atencion lineal, etc.) requeriria consultar la documentacion oficial de Liquid AI, que no se ha incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es `text-generation` y el tag `conversational` indica uso orientado a dialogos multi-turno.
- Ejecucion nativa en Apple Silicon mediante MLX, con pesos ya cuantizados a 8 bits.
- Carga mediante codigo personalizado (`custom_code`), lo que exige seguir las instrucciones del repositorio para instanciar el modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el unico idioma declarado en los tags es `en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local en Mac: un desarrollador puede cargar el modelo con MLX en un MacBook con chip M-series y probar prompts conversacionales sin conexion a servicios en la nube, gracias a la cuantizacion 8-bit que reduce el peso en memoria.
- Asistentes de escritorio integrados en aplicaciones macOS: al ejecutarse sobre MLX, el modelo puede incorporarse en apps nativas que necesiten generacion de texto en local, evitando enviar datos a terceros.
- Generacion de borradores y resumenes en flujos de trabajo personales: para tareas de redaccion asistida donde la latencia y la privacidad importan mas que la calidad puntera.
- Evaluacion comparativa de arquitecturas Liquid AI: investigadores que quieran medir el comportamiento de LFM3-1.7B frente a transformers convencionales del mismo tamano en hardware Apple.
- Base para fine-tuning experimental en MLX: al ser un checkpoint cuantizado, sirve como punto de partida para experimentos de adaptacion (siempre que la licencia lo permita y se respeten las condiciones de acceso).
- Educacion y demos: util para talleres o articulos que expliquen como convertir y ejecutar modelos de Hugging Face en MLX con cuantizacion 8-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: con 1,73 mil millones de parametros en 8 bits, el peso ronda los 1,7-1,9 GB; en la practica conviene reservar entre 3 y 4 GB de memoria unificada para margen de activaciones y contexto.
- GPU recomendadas: no aplica en el sentido tradicional; el formato MLX esta pensado para chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; en GPUs NVIDIA no es el formato objetivo (habria que reconvertir los pesos).
- Opciones de despliegue: MLX (`mlx-lm`) es la via natural; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-MLX (este) | 1,73 B | no disponible | LFM Open License v1.0 | Gated en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | no disponible | LFM Open License v1.0 | Hugging Face (Liquid AI) |
| Modelos transformer ~1,5-2 B de uso comun (p. ej. familias tipo Qwen o Llama pequenas) | ~1,5-2 B | variable segun modelo | variable | publicos |

La comparacion cuantitativa con alternativas no puede completarse porque no se han proporcionado datos de benchmarks ni especificaciones del modelo base mas alla del numero de parametros.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia LFM Open License v1.0: conviene revisar los terminos antes de cualquier uso comercial; no es una licencia permisiva tipo Apache 2.0 o MIT.
- Repositorio mantenido por un tercero (balllvin), no por Liquid AI; la calidad de la conversion y su soporte no estan garantizados por el desarrollador original.
- Requiere `custom_code` para cargar el modelo, lo que puede complicar la integracion con herramientas estandar.
- Cuantizacion 8-bit: puede introducir degradacion de calidad frente al modelo en precision completa, especialmente en tareas de razonamiento o codigo.
- Idiomas: solo se declara `en`; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no disponible informacion sobre sesgos conocidos.
- Contexto maximo: no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Popularidad muy baja (8 descargas, 0 likes en el momento de la consulta): escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Framework MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX-LM: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Liquid AI (organizacion): https://huggingface.co/LiquidAI
