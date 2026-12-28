# Malte-Code/nemochonk-basalt-recipe

## Resumen

`Malte-Code/nemochonk-basalt-recipe` no es un modelo de pesos, sino una receta de despliegue (`recipe`) para la herramienta ai-stack que configura y arranca el modelo Mistral 5 Nano Preview (NemoChonk 95B-A7B) sobre el motor Basalt. La receta la publica el usuario Malte-Code y apunta al checkpoint `jesdga/Mistral-5-Nano-Basalt`, a su vez derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

El modelo subyacente es un Mixture of Experts de 95.000 millones de parametros totales con 7.000 millones activos por token, orientado a tareas exigentes de razonamiento y codigo con soporte de tool calling, hasta 32 peticiones en paralelo y decodificacion especulativa mediante MTP (multi-token prediction). La receta fija una configuracion cuantizada MXFP4 para pesos, MXFP8 para KV cache e INT8 para ciertos tensores, con resultados medidos de 61,3 tokens/s en una peticion y 168 tokens/s agregados en ocho peticiones sobre una DGX Spark (GB10, 128 GB).

Su relevancia radica en que documenta una puesta en produccion reproducible y verificada mediante sumas SHA-256 de los ficheros de configuracion, con metricas de fidelidad (divergencia KL media de 0,00511 frente a la ejecucion de referencia), lo que permite evaluar el impacto de la cuantizacion antes de adoptar la receta en un entorno propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun la nomenclatura 95B-A7B; detalles internos no disponibles |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | no disponible (las pruebas de rendimiento usan prompts de 8.192 tokens) |
| Tipos de cuantizacion | MXFP4 (pesos), MXFP8 (KV cache), KVINT8; identificador de configuracion `MXFP4-MXFP8-KVINT8-S32-CC40` |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (la licencia de los pesos del checkpoint base es la que aplica) |
| Formato de pesos | Baseline Basalt (repositorio de receta sin pesos; el checkpoint fuente esta en Basalt) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo subyacente como Mistral 5 Nano Preview, con arquitectura Mixture of Experts de 95B parametros totales y 7B activos por token, y con soporte de MTP (multi-token prediction) para decodificacion especulativa. El checkpoint consumido por la receta es `jesdga/Mistral-5-Nano-Basalt`, una conversion al formato Basalt del modelo original de Mistral AI. No se detallan en la informacion proporcionada la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO.

La receta no modifica los pesos: la model card afirma que «the experts are the released bits, unchanged», es decir, los pesos se mantienen sin tocar y la receta solo define el entorno de ejecucion (imagen de contenedor, configuracion de cuantizacion y plan de arranque). Las mediciones de fidelidad frente a la ejecucion de referencia con los mismos pesos reportan una divergencia KL media de 0,00511, presentada como perdida despreciable dentro del limite de medida. La configuracion cuantiza los pesos a MXFP4, la cache KV a MXFP8 y ciertos tensores a INT8.

## Capacidades

- Generacion de texto y razonamiento para tareas consideradas dificiles, segun la propia model card («stronger model for hard tasks»).
- Soporte de tool calling y tareas de agente con herramientas: la medicion de «agent task» ejecuta pequenas tareas de codigo con herramientas en dos ejecuciones.
- Servicio concurrente: hasta 32 peticiones en paralelo segun la model card, con mediciones a 1 y 8 peticiones.
- Decodificacion especulativa mediante MTP (multi-token prediction), que reduce la latencia de generacion aprovechando los 7B parametros activos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles; la model card menciona un parametro de servidor «thinking effort» con valor por defecto, pero no detalla su comportamiento.

## Casos de uso

- Asistente de programacion con herramientas: el modelo ejecuta tareas de codigo pequenas con tool calling; la medicion de agente reporta 39,9 segundos hasta la solucion usando Basalt sobre GB10, lo que lo hace adecuado para agentes de edicion y ejecucion de comandos en entornos controlados.
- Atencion a equipos de desarrollo en un mismo nodo: con hasta 32 peticiones paralelas y 168 tokens/s agregados en ocho peticiones, puede servir a un equipo pequeno de desarrolladores desde una unica maquina con 128 GB de memoria.
- Evaluacion de cuantizacion en produccion: la receta documenta KL de 0,00511 frente a la ejecucion de referencia, de modo que se puede comparar el comportamiento MXFP4/MXFP8 frente a pesos de mayor precision antes de fijar la configuracion definitiva.
- Reproducibilidad de despliegues: los ficheros `recipe.toml` y `config.toml` van acompanados de checksums SHA-256, lo que permite auditar que la configuracion desplegada es exactamente la validada por el autor.
- Prototipado de pipelines agenticos multi-paso sobre hardware ARM con GPU GB10: el ejemplo de instalacion (`recipe.sh show`, `recipe.sh install`, `serve.sh`) arranca el servicio en un solo nodo aarch64 de memoria unificada.
- Investigacion sobre modelos MoE dispersos: con 95B totales y 7B activos, sirve para estudiar el compromiso entre calidad y coste de inferencia en una maquina de sobremesa de gama alta con 115 GiB de memoria disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de sistema, no de calidad:

| Metrica | Valor | Condiciones |
|---|---|---|
| Tokens/s, 1 peticion | 61,3 | Prompt sintetico de 8.192 tokens, hasta 400 tokens de respuesta |
| Tokens/s, 8 peticiones (total) | 168 | Mismo prompt, 8 peticiones en paralelo |
| Time to first token (prompt frio) | 1,92 s | Una peticion, 8.000 tokens, sin acierto de cache |
| Tarea de agente, tiempo hasta la solucion | 39,9 s | Tareas pequenas de codigo con herramientas, 2 ejecuciones, temperatura 1,0 |
| Fidelidad a los pesos | KL media de 0,00511 | Frente a la ejecucion de referencia con los mismos pesos |

Hardware de medida: DGX Spark (GB10, 128 GB), un solo nodo, el 28 de diciembre de 2026.

## Requisitos de hardware

- Memoria: al menos 115 GiB de MemTotal y 70 GiB de disco para la imagen y el modelo. La receta esta pensada para memoria unificada, no para VRAM discreta.
- GPU recomendadas: DGX Spark con GPU GB10 (128 GB). No se documentan otras GPU (A100, H100, RTX 4090) en la informacion disponible.
- Cabida en consumer GPU: no disponible; el requisito de 115 GiB de memoria y el tamaño de 95B parametros (aunque con 7B activos) descartan tarjetas de consumo estandar con 24 GB sin una cuantizacion mucho mas agresiva no documentada.
- Plataforma: aarch64, un solo nodo, imagen `basalt-local:main-147e2209` construida por ai-stack (plan `basalt-main`), ai-stack 0.2.0 o posterior.
- Opciones de despliegue: motor Basalt gestionado por ai-stack (`./scripts/recipe.sh install nemochonk-basalt` y `./scripts/serve.sh basalt:NemoChonk-Nano-95B-A7B-jesdga-MXFP4-MXFP8-KVINT8-S32-CC40-main`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas soportadas.
- Latencia y throughput: 1,92 s hasta el primer token con prompt frio de 8k; 61,3 tokens/s en una peticion y 168 tokens/s agregados en ocho.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Formato |
|---|---|---|---|---|---|
| `Malte-Code/nemochonk-basalt-recipe` (sobre Mistral-5-Nano-Basalt) | 95B totales, 7B activos | no disponible | 61,3 tok/s (1 req), 168 tok/s (8 req) en GB10 | mistral-5-ecosystem-open-weight-license | Receta Basalt (sin pesos) |
| `jesdga/Mistral-5-Nano-Basalt` | 95B totales, 7B activos (hereda la nomenclatura del base) | no disponible | no disponible | no disponible | Basalt |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales, 7B activos | no disponible | no disponible | La indicada en su repositorio (no detallada) | Pesos originales de Mistral |

No se dispone de datos comparativos de otros modelos de referencia (por ejemplo, alternativas MoE de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Idioma: no se especifican idiomas soportados; no hay garantia de calidad en castellano.
- Contexto maximo: no declarado. Las pruebas usan 8.192 tokens de prompt, pero la ventana real del modelo no aparece en la documentacion.
- Licencia: la receta no lleva licencia propia; se aplica la `mistral-5-ecosystem-open-weight-license` del checkpoint base. Hay que revisar sus condiciones de uso comercial antes de desplegar, y no se detallan en la informacion disponible.
- Plataforma muy restringida: exige ai-stack 0.2.0 o superior, arquitectura aarch64 y un nodo GB10 con al menos 115 GiB de memoria. No es desplegable en un servidor x86 estandar sin cambios no documentados.
- El repositorio no contiene pesos: descargarlo no permite ejecutar el modelo si no se descarga ademas `jesdga/Mistral-5-Nano-Basalt` en la revision `3a5683425369909fd2b9cb48fb8793567c6e156b`.
- Las mediciones de rendimiento proceden de una unica configuracion y una sola maquina (DGX Spark, GB10), por lo que pueden no ser trasladables a otro hardware.
- Los valores por defecto de temperatura y «thinking effort» del servidor no se concretan, lo que dificulta reproducir exactamente las cifras de la tabla de mediciones.
- El proyecto no registra descargas ni «likes» en el momento de la consulta y su ultima actualizacion es del mismo dia de creacion, por lo que su madurez en produccion es limitada.

## Enlaces

- Repositorio de la receta: https://huggingface.co/Malte-Code/nemochonk-basalt-recipe
- Checkpoint base: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Basalt: https://github.com/jesdga95/basalt
