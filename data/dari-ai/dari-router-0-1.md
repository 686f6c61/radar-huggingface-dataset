# dari-ai/dari-router-0.1

## Resumen

Dari Router 0.1 es un adaptador LoRA (PEFT) publicado por dari-ai sobre el modelo base Qwen/Qwen3.6-35B-A3B. No es un modelo de chat de proposito general, sino una politica de enrutamiento de modelos: recibe un conjunto de acciones candidatas anonimizadas (etiquetadas como A, B, etc.), sus puntuaciones de evaluacion, los costes proyectados, la accion previa y la conversacion de un agente de codificacion, y devuelve exactamente una etiqueta de accion anonima. El llamador se encarga de mapear esa etiqueta de vuelta al modelo y nivel de razonamiento reales.

El proposito del adaptador es decidir, turno a turno, que modelo (y con que esfuerzo de razonamiento) debe atender la siguiente intervencion de un agente de codificacion, equilibrando calidad esperada y coste. La anonimizacion de candidatos evita que la politica aprenda sesgos por nombre de proveedor o modelo, y la salida esta restringida mediante decodificacion estructurada (JSON schema estricto con un unico campo `action` limitado a un enum).

El repositorio tiene un tamano de 0,7 GB y 23 descargas en el momento de la consulta. La model card indica que esta version ha sido reemplazada por dari-router-0.2, que introduce un protocolo de acciones basado en leases. El acceso al repositorio y el acceso a un endpoint de servicio son permisos separados: el adaptador no incluye credenciales ni un servidor de inferencia independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen/Qwen3.6-35B-A3B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 35B con 3B activos segun su nomenclatura) |
| Parametros activos | no disponible para el adaptador; el modelo base declara 3B activos en su nombre |
| Longitud de contexto | no disponible (la model card menciona "fullctx150" en el ID de despliegue por defecto, sin detallar la ventana) |
| Tipos de cuantizacion | el despliegue por defecto es NF4 (ID `router-grpo-fullctx150-nf4`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (la politica opera sobre JSON estructurado, no sobre lenguaje natural libre) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.6-35B-A3B, un modelo Mixture of Experts de 35 mil millones de parametros totales y 3 mil millones activos por token segun su denominacion. El adaptador en si es un LoRA de bajo rango entrenado para una tarea de clasificacion restringida: elegir una etiqueta entre un conjunto de acciones anonimizadas. El identificador del despliegue por defecto (`router-grpo-fullctx150-nf4`) sugiere entrenamiento con GRPO (Group Relative Policy Optimization), contexto completo y despliegue en cuantizacion NF4, aunque la model card no detalla hiperparametros, numero de pasos ni composicion del dataset.

El contrato de inferencia exige decodificacion restringida mediante JSON schema estricto (`additionalProperties: false`, campo `action` con enum de etiquetas validas) y temperatura 0. El sistema incluye una validacion posterior en el cliente: si la respuesta no contiene exactamente la clave `action` o el valor no pertenece al conjunto de acciones, se lanza un error. La politica recibe puntuaciones de evaluacion normalizadas (con `min_score` y `max_score`), estimaciones de coste por accion (coste de entrada, coste de salida por millon de tokens, tokens calidos, y una proyeccion de coste fijo por turno con numero de turnos, tokens de salida por turno y esfuerzo de razonamiento asumido) y la accion previa, lo que permite modelar continuidad entre turnos.

## Capacidades

- Enrutamiento de modelos: selecciona una accion anonima entre un conjunto de candidatos dado el contexto de la conversacion del agente de codificacion.
- Salida estructurada estricta: genera JSON validado contra un schema con un unico campo `action` restringido a un enum.
- Razonamiento coste-calidad: incorpora puntuaciones de evaluacion y proyecciones de coste para preferir opciones mas baratas solo cuando la probabilidad de exito es suficiente.
- Memoria de accion previa: acepta `previous_action` para mantener coherencia entre turnos del agente.
- Integracion con endpoints OpenAI-compatibles: el ejemplo oficial usa el cliente `openai` contra `/v1/chat/completions`.
- No soporta tool calling general, vision, audio ni generacion de texto libre: su uso esta limitado al contrato documentado.
- Capacidades multilingues: no disponibles; la entrada es JSON con contenido de conversacion, no texto libre evaluado por idioma.

## Casos de uso

- Enrutamiento de agentes de codificacion en produccion: el adaptador decide, en cada turno, si conviene invocar un modelo fuerte con esfuerzo alto o un modelo rapido con esfuerzo medio, usando las puntuaciones de evaluacion y el coste proyectado para minimizar gasto sin degradar la tasa de exito.
- Control de costes en pipelines multi-turno: gracias a la proyeccion de coste fijo por turno (`projected_turns`, `output_tokens_per_turn`), el enrutador puede cambiar de modelo a medida que la conversacion se alarga y el coste acumulado crece.
- Orquestacion de agentes con continuidad: el campo `previous_action` permite mantener coherencia entre turnos, evitando cambios de modelo innecesarios que rompan el contexto o el estado del agente.
- Evaluacion A/B de proveedores de modelos: al anonimizar los candidatos, el enrutador puede integrarse en un sistema que compare proveedores sin que la politica favorezca sistematicamente a una marca concreta.
- Investigacion sobre politicas de enrutamiento: el adaptador sirve como referencia reproducible para estudiar como una politica entrenada con GRPO equilibra calidad y coste en tareas de codificacion.
- Integracion en plataformas internas de LLM gateway: un gateway propio puede cargar el adaptador y aplicar el contrato de cable documentado (anonimizacion, decodificacion restringida, validacion) para enrutar peticiones entre varios backends.
- Sustitucion controlada por version: dado que 0.1 esta reemplazado por 0.2 con un protocolo distinto, puede usarse para mantener compatibilidad con despliegues existentes que aun esperan el protocolo de acciones anonimas de 0.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de tasa de exito del enrutamiento.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB, pero requiere cargar el modelo base Qwen/Qwen3.6-35B-A3B para inferencia.
- VRAM estimada: no disponible de forma oficial; el despliegue por defecto usa cuantizacion NF4, lo que reduce el peso del modelo base respecto a BF16, pero no se publican cifras exactas.
- GPU recomendadas: no disponibles; por el tamano del modelo base (35B totales, 3B activos) se requeririan GPU de datacenter (A100, H100) o configuraciones consumer de gama alta con cuantizacion, sin confirmacion oficial.
- Cabe en GPU consumer: no confirmado; la cuantizacion NF4 del despliegue por defecto sugiere que se busca reducir huella, pero no hay datos publicados.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con librerias compatibles (PEFT, vLLM, TGI) siempre que se implemente el contrato de cable documentado; el repositorio no incluye servidor de inferencia independiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores de enrutamiento comparables con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de chat de proposito general: su uso fuera del contrato documentado (anonimizacion, decodificacion restringida, validacion) no esta soportado.
- La model card marca esta version como reemplazada por dari-router-0.2, con un protocolo de acciones distinto; usar 0.1 en nuevos despliegues puede generar incompatibilidades.
- El repositorio no publica credenciales ni servidor de inferencia; el acceso al endpoint es un permiso separado del acceso al repositorio.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles: la politica opera sobre JSON estructurado y no se ha evaluado su comportamiento multilingue.
- Riesgo de salida invalida: aunque se usa decodificacion restringida, el ejemplo oficial valida la respuesta y lanza error si no cumple el schema, lo que indica que la validacion en cliente es obligatoria.
- Sesgos: al anonimizar candidatos se mitiga el sesgo por nombre de proveedor, pero no se documentan evaluaciones de sesgo de la politica.
- Alucinacion: el riesgo se limita al espacio de acciones (elegir una accion suboptima), no a la generacion de texto libre, dado el schema estricto.
- Dependencia del modelo base: cualquier cambio en Qwen/Qwen3.6-35B-A3B o en su disponibilidad afecta al adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/dari-ai/dari-router-0.1
- Version sucesora: https://huggingface.co/dari-ai/dari-router-0.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
