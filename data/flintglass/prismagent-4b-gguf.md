# flintglass/PrismAgent-4B-GGUF

## Resumen

PrismAgent-4B es un modelo de lenguaje compacto de 4.326 millones de parametros (4,3B) desarrollado por Flintglass Labs, disenado especificamente como agente de borde ("edge agent") para tareas de tool calling, function calling y generacion estructurada. Se distribuye bajo licencia Apache 2.0 y esta afinado mediante una tecnica propietaria denominada Pure On-Policy 4-Verifier GRPO, que segun el autor mejora simultaneamente cinco benchmarks de referencia (BFCL Live, tool calling en paralelo, JSONSchema, SQLite y HumanEval+). El repositorio aqui descrito contiene las cuantizaciones oficiales en formato GGUF para su uso con llama.cpp y Ollama.

El modelo parte de una base etiquetada como `qwen3_5`, lo que sugiere una arquitectura transformer derivada de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna ni la composicion del dataset de entrenamiento. Su propuesta de valor es clara: ofrecer capacidades de agente (function calling fiable, salida JSON valida contra esquema, generacion de SQL y codigo) en un tamano que cabe en GPUs de consumo e incluso en portatiles, con velocidades superiores a 80 tokens por segundo en la cuantizacion Q4_K_M.

Es relevante ahora porque la mayoria de modelos con buen rendimiento en tool calling superan los 7B-30B de parametros, lo que encarece el despliegue en produccion y en el borde. PrismAgent-4B apunta a cubrir ese hueco con licencia permisiva (Apache 2.0) y cuantizaciones listas para llama.cpp, lo que facilita su integracion en pipelines de agentes sin dependencia de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base etiquetada como `qwen3_5`; detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de `llama-server` de la model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles y multilingue (sin listado detallado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 y LoRA en el repo base `flintglass/PrismAgent-4B` |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. La etiqueta `qwen3_5` y el tamano de 4,3B parametros apuntan a un transformer denso derivado de la familia Qwen 3.5, si bien no se especifica el numero de capas, dimensiones ocultas ni el tipo de atencion. Tampoco se documenta la longitud de contexto nativa del modelo base; el valor de 16.384 tokens aparece unicamente como parametro de ejemplo en el comando de arranque de `llama-server`.

El dato tecnico mas relevante es el metodo de alineacion: Pure On-Policy 4-Verifier GRPO. Se trata de una variante de Group Relative Policy Optimization (GRPO) con cuatro verificadores que evaluan las respuestas durante el entrenamiento on-policy. Segun el autor, este esquema permite mejorar de forma simultanea cinco benchmarks (BFCL Live Macro, tool calling en paralelo, JSONSchema, SQLite y HumanEval+), algo que habitualmente no ocurre con el ajuste supervisado clasico, donde mejorar una tarea suele degradar otras. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Function calling y tool use: el modelo esta entrenado especificamente para invocar herramientas y emitir llamadas estructuradas.
- Tool calling en paralelo: segun el autor, alcanza un 87,50% en esta tarea (mejora de +18,75 puntos).
- Generacion de JSON valido contra esquema (JSONSchema): 93,40% reportado.
- Generacion de SQL (SQLite): 79,60% reportado.
- Generacion de codigo (HumanEval+): 78,05% reportado.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues (sin detalle de idiomas concretos).
- Integracion con llama.cpp, Ollama y servidores compatibles con la API de endpoints (`endpoints_compatible`).

## Casos de uso

- Agentes de automatizacion en el borde: el modelo cabe en 4 GB de VRAM en Q4_K_M y corre a mas de 80 tok/s, por lo que puede desplegarse en portatiles o dispositivos con GPU modesta para orquestar tareas de agente sin conexion a la nube.
- Backend de function calling en asistentes: con un 78,82% de media en cinco benchmarks y un 87,50% en tool calling en paralelo, es adecuado para enrutar llamadas a APIs internas (busqueda, calendario, CRM) en produccion con latencia baja.
- Generacion de JSON estructurado para pipelines de datos: su 93,40% en JSONSchema lo hace util para extraer informacion de texto libre y volcarla a bases de datos o colas de mensajes con validacion de esquema.
- Generacion de consultas SQL: con un 79,60% en SQLite, puede emplearse en asistentes de analitica que traduzcan preguntas en lenguaje natural a consultas sobre bases de datos relacionales.
- Asistencia de codigo en IDE o CI/CD: el 78,05% en HumanEval+ permite integrarlo en herramientas de autocompletado, generacion de tests o revision de parches dentro de pipelines automatizados.
- Chatbot de atencion al cliente con contexto de 16.384 tokens: suficiente para mantener conversaciones multi-turno con historial e informacion de cuenta sin truncar.
- Prototipado rapido de agentes con Ollama: al estar disponible en formato GGUF y con compatibilidad con Ollama, permite levantar un agente funcional en local en minutos para validar flujos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card del repositorio GGUF (media de 5 benchmarks: 78,82%):

| Benchmark | Resultado reportado | Nota |
|---|---|---|
| BFCL Live Macro | +4,75 pts (mejora) | Valor absoluto no disponible en la informacion |
| Tool calling en paralelo | 87,50% | Mejora de +18,75 pts |
| JSONSchema | 93,40% | Valor absoluto |
| SQLite | 79,60% | Valor absoluto |
| HumanEval+ | 78,05% | Valor absoluto |
| Media 5-Bench | 78,82% | Media agregada |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni comparaciones numericas directas con otros modelos. La tabla completa de evaluacion (4.775 tareas) se referencia en el repo base `flintglass/PrismAgent-4B`, no en este.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB en Q4_K_M, 3,1 GB en Q5_K_M, 3,5 GB en Q6_K y 4,5 GB en Q8_0, segun los tamanos de fichero indicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060/4060 y superiores para cuantizaciones mayores; A100/H100 no son necesarias dado el tamano, pero permiten mayor throughput en batching.
- Cabe en GPU de consumo: si, en Q4_K_M en tarjetas de 4 GB o mas; el autor indica ejecucion en portatiles a 80+ tok/s.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, y cualquier runtime compatible con GGUF. El autor documenta el arranque con `llama-server -hf flintglass/PrismAgent-4B-GGUF:Q4_K_M --jinja --ctx-size 16384`.
- Latencia y throughput: superior a 80 tok/s en Q4_K_M segun el autor (hardware no especificado). No hay datos de latencia p99 ni de throughput con batching.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables de la misma categoria (agentes compactos de 3B-5B con function calling). La comparativa numerica no esta disponible. Como referencia cualitativa, el modelo compite en el segmento de modelos de 4B orientados a tool calling con licencia permisiva, pero no se aportan cifras de alternativas como Qwen 2.5/3 de 4B, Llama 3.2 3B o Phi-3.5-mini en los mismos benchmarks.

| Modelo | Parametros | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|
| PrismAgent-4B | 4,3B | 16.384 (segun ejemplo) | Apache 2.0 | 78,82% media 5-Bench (autor) |
| Alternativas de 3B-5B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; el modelo no ha pasado por un proceso de red-teaming publico segun la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 4B: aunque el entrenamiento con verificadores reduce errores en tareas estructuradas, la generacion de texto libre puede contener imprecisiones.
- El contexto maximo real no esta confirmado: los 16.384 tokens provienen del ejemplo de arranque, no de una especificacion oficial del modelo base.
- El soporte multilingue se declara de forma generica; no hay evaluacion por idioma, por lo que el rendimiento en castellano no esta verificado.
- Los benchmarks son autodeclarados por el autor y no han sido replicados de forma independiente en la informacion disponible; la tabla completa de 4.775 tareas esta en el repo base, no en este.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base subyacente (`qwen3_5`) por si aplican terminos adicionales.
- Al ser un modelo de 4B, su capacidad de razonamiento complejo y conocimiento factual es limitada frente a modelos de 30B o superiores; no es adecuado para tareas que requieran conocimiento enciclopedico extenso.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/flintglass/PrismAgent-4B-GGUF
- Modelo base (BF16 y LoRA): https://huggingface.co/flintglass/PrismAgent-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
