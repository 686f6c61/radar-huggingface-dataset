# badoot/gemma-4-e4b-zero-trust-GGUF

## Resumen

`badoot/gemma-4-e4b-zero-trust-GGUF` es la versión cuantizada en formato GGUF del modelo `badoot/gemma-4-e4b-zero-trust`, un ajuste fino de `google/gemma-4-E4B-it` desarrollado por el equipo liderado por `@Badoot` para la competición White Circle Halo (pista `ft-gemma`). El modelo está orientado a un uso de herramientas ("tool-use") bajo un paradigma que el autor denomina "zero-trust", entrenado con la técnica Halo SMPO.

Se distribuye como un único fichero GGUF con cuantización `Q4_K_M` generada mediante imatrix, con atención y embeddings en `Q6_K`, lo que sitúa el peso total en 5,46 GB repartidos en 720 tensores. Está pensado para ejecutarse localmente con `llama.cpp` y su servidor `llama-server`, con soporte de plantillas Jinja y ventana de contexto configurable hasta 32.768 tokens según el ejemplo de invocación del autor.

La relevancia principal es doble: por un lado, ofrece una vía de despliegue en hardware de consumo de un modelo Gemma 4 de la variante E4B; por otro, documenta un caso de ajuste fino orientado a gobernanza de llamadas a herramientas. No obstante, la información pública disponible es muy limitada (0 descargas, 0 likes, sin pipeline declarado) y los detalles técnicos completos remiten a la model card del modelo base BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-E4B-it`); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (variante E4B de Gemma 4; cifra exacta no confirmada en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `llama-server` del autor); maximo nativo no confirmado |
| Tipos de cuantizacion | `Q4_K_M` con imatrix; embeddings de tokens, embeddings por capa y tensores de atencion `q/k/v/o` en `Q6_K` |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | GGUF (720 tensores, 5,46 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-4-E4B-it`, la variante E4B de la familia Gemma 4 de Google. El entrenamiento se realizo con la tecnica Halo SMPO, en el marco de la competicion White Circle Halo (pista `ft-gemma`), y el objetivo declarado es un uso de herramientas gobernado bajo un enfoque "zero-trust". No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO adicionales.

La version distribuida aqui es una conversion directa a GGUF del checkpoint BF16 `badoot/gemma-4-e4b-zero-trust`, cuantizada con imatrix a `Q4_K_M` y con precision elevada (`Q6_K`) en los tensores mas sensibles: embeddings de tokens, embeddings por capa y proyecciones de atencion `q/k/v/o`. Esta estrategia de cuantizacion mixta busca preservar la calidad en las capas de mayor impacto numerico mientras reduce el peso total a 5,46 GB. El autor remite a la model card del modelo base y a una pagina interactiva para benchmarks completos, procedencia y reproduccion en un solo comando.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Uso de herramientas y function calling, con un enfoque de gobernanza "zero-trust" declarado por el autor (los detalles del mecanismo no se especifican en la informacion disponible).
- Ejecucion local mediante `llama.cpp` con soporte de plantillas Jinja (`--jinja`), lo que habilita el formateo de turnos y de llamadas a herramientas en el servidor.
- Ventana de contexto ampliable a 32.768 tokens en la configuracion de ejemplo.
- Capacidades de razonamiento y codigo heredadas del modelo base Gemma 4 E4B (no verificadas con benchmarks en la informacion disponible).
- Capacidades multilingues: la model card declara unicamente ingles.

## Casos de uso

- Asistente local con uso de herramientas: desplegado con `llama-server` y `--jinja`, el modelo puede recibir definiciones de funciones y emitir llamadas estructuradas para integrarse con APIs internas, manteniendo la inferencia en local.
- Automatizacion de agentes en entornos con requisitos de gobernanza: el enfoque "zero-trust" del ajuste encaja en pipelines donde cada llamada a herramienta debe validarse antes de ejecutarse, por ejemplo en orquestadores con permisos por accion.
- Prototipado en estaciones de trabajo sin GPU de datacenter: con 5,46 GB en `Q4_K_M`, cabe en GPUs de consumo y permite iterar sobre flujos de agentes sin coste de API.
- Procesamiento de documentos largos en ingles: la ventana de 32.768 tokens permite resumir o extraer informacion de contratos, informes o transcripciones en una sola pasada.
- Backend de chat para herramientas de desarrollo: integracion en editores o CLIs que necesiten un modelo local capaz de invocar funciones del sistema (busqueda, ejecucion de comandos controlada, consultas a bases de datos).
- Evaluacion comparativa de tecnicas de ajuste: util como referencia reproducible para estudiar el efecto de Halo SMPO y de la cuantizacion mixta `Q4_K_M`/`Q6_K` frente al checkpoint BF16.
- Filtrado y clasificacion con contexto largo: clasificacion de tickets o correos en ingles con contexto extendido, siempre que se valide la calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la model card del modelo base `badoot/gemma-4-e4b-zero-trust` y a la pagina `pixel-perfect-pagecraft-374.lovable.app` para benchmarks completos, pero esos datos no forman parte del material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB solo para los pesos en `Q4_K_M`; con contexto de 32.768 tokens y cache KV, el consumo real sera superior (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo en `Q4_K_M` con contexto moderado; GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) permiten contexto amplio. Para el checkpoint BF16 se requiere hardware de mayor capacidad (A100, H100 o GPUs de 24 GB o mas).
- Cabe en GPU de consumo: si, en configuraciones de 8 GB o mas con cuantizacion `Q4_K_M`; el autor usa `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` (comando documentado por el autor), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.), aunque no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `badoot/gemma-4-e4b-zero-trust-GGUF` | No disponible (variante E4B) | 32.768 (config. de ejemplo) | GGUF `Q4_K_M` (5,46 GB) | Gemma | Ajuste fino para tool-use "zero-trust"; solo ingles |
| `badoot/gemma-4-e4b-zero-trust` (BF16) | No disponible (variante E4B) | No disponible | Safetensors (presumiblemente) | Gemma | Checkpoint de referencia del que deriva esta version |
| `google/gemma-4-E4B-it` | No disponible (variante E4B) | No disponible | No disponible | Gemma | Modelo base instruct original de Google |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Datos de evaluacion ausentes: no hay benchmarks publicados en la informacion disponible, por lo que no es posible validar la calidad del ajuste frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el modo "zero-trust" no elimina la posibilidad de llamadas a herramientas erroneas o mal formadas, que deben validarse en el orquestador.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de licencia de Google Gemma, que imponen restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- Madurez del artefacto: 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo dia; sin senales de validacion por parte de la comunidad.
- Procedencia limitada: los detalles de entrenamiento (datos, tokens, fases de alineamiento) no se documentan en la informacion disponible; la trazabilidad depende de la model card del modelo base.
- Cuantizacion: `Q4_K_M` introduce perdida de precision frente al BF16; para tareas sensibles conviene comparar contra el checkpoint original.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/badoot/gemma-4-e4b-zero-trust-GGUF
- Modelo base BF16: https://huggingface.co/badoot/gemma-4-e4b-zero-trust
- Pagina interactiva del autor (benchmarks y reproduccion): https://pixel-perfect-pagecraft-374.lovable.app
- Modelo original de Google: `google/gemma-4-E4B-it` (referenciado en la model card; enlace directo no incluido en la informacion proporcionada)
