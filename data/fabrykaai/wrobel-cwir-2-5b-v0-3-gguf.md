# FabrykaAI/Wrobel-Cwir-2.5B-v0.3-GGUF

## Resumen

Wrobel-Cwir-2.5B-v0.3-GGUF es la version cuantizada en formato GGUF del modelo SlayerLab/Wrobel-Cwir-2.5B-v0.3, desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un modelo de lenguaje de 2,46 mil millones de parametros orientado al polaco, disenado para actuar como agente autonomo de programacion y uso de herramientas en entornos locales como Oh-My-Pi (OMP v19.7.1 o posterior), LM Studio y `llama-server --jinja`.

El modelo emplea una arquitectura hibrida de 36 capas que combina ShortConv y Grouped-Query Attention, lo que lo situa en la familia de modelos LFM3, con soporte de ventana de contexto de hasta 65.536 tokens. Su relevancia radica en que ofrece capacidades de tool calling multi-turno compatibles con la API de OpenAI en un modelo compacto ejecutable en portatiles, con cuantizaciones de 1,43 GiB (Q4_K_M) y 2,44 GiB (Q8_0).

La distribucion se publica bajo la licencia LFM Open License v1.0, que restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares estadounidenses. Es un checkpoint experimental de investigacion, por lo que sus salidas y llamadas a herramientas requieren ejecucion en sandbox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 36 capas ShortConv + Grouped-Query Attention (familia LFM3) |
| Parametros totales | 2.458.992.960 (2,46B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens (recomendado `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (2,44 GiB), Q4_K_M (1,43 GiB) |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (generado con llama.cpp release b13561 desde bf16) |
| Tamano del repositorio | 4,2 GB |
| Runtime requerido | llama.cpp release b11960 o posterior (soporte LFM3) |

## Arquitectura y entrenamiento

El modelo base es SlayerLab/Wrobel-Cwir-2.5B-v0.3, una arquitectura hibrida de 36 capas que intercala bloques ShortConv con capas de Grouped-Query Attention. Esta combinacion busca reducir el coste computacional del mecanismo de atencion manteniendo la capacidad de modelado de secuencias largas, y encaja en la familia arquitectonica LFM3 (Liquid Foundation Model 3).

El entrenamiento reportado en la model card del modelo base incluye depth up-scaling con inicializacion de bloques identidad, un control CPT con igualdad de computo y un SFT multi-turno de 32K verificado por ejecucion. No se proporcionan en la informacion disponible el numero exacto de tokens totales de entrenamiento ni detalles de composicion del dataset mas alla de las noticias de atribucion a terceros. Las cifras de evaluacion mencionadas incluyen una precision de decision retenida en OMP v19.7.1 que pasa de 24,64% a 60,87%, junto con evaluaciones en NARZĘDZIA-PL e IFEVAL-PL v4.

La conversion a GGUF, realizada directamente desde los pesos bf16 con llama.cpp b13561, solo modifica la plantilla de chat Jinja incrustada: `enable_thinking` es `false` por defecto (emitiendo un prefijo cerrado con etiquetas think), y los argumentos de tool call serializados como cadena JSON se parsean mediante `fromjson`, lo que permite bucles de herramientas multi-turno compatibles con OpenAI sin flags adicionales en el cliente.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Uso de herramientas (tool calling / function calling) compatible con la API de OpenAI.
- Agentica multi-turno: bucles de llamadas a herramientas encadenadas definidos por la plantilla Jinja.
- Operacion como agente de programacion autonomo dentro de Oh-My-Pi (OMP v19.7.1+) con herramientas de `glob` y `grep`.
- Modo de razonamiento controlado mediante el parametro `enable_thinking` (desactivado por defecto en la plantilla GGUF).
- Ejecucion local en CPU o GPU via llama.cpp, LM Studio y `llama-server --jinja`.
- Compatible con el campo `endpoints_compatible` del Hub para servir a traves de clientes OpenAI-compatibles.

## Casos de uso

- Agente de programacion local en repositorios: con la herramienta `glob`/`grep` de OMP, el modelo puede explorar directorios del proyecto y decidir acciones sobre ficheros; ejecutar `omp` dentro del directorio del repositorio acota los escaneos y reduce falsos positivos.
- Subagentes concurrentes en portatil: la cuantizacion Q4_K_M (1,43 GiB) permite lanzar varios subagentes `task` en paralelo en una GPU de consumo de 8-12 GB o incluso en CPU.
- Automatizacion de flujos de trabajo multi-turno: la plantilla parsea `fromjson` en argumentos de tool call, permitiendo que un cliente OpenAI-compatible ejecute bucles completos de planificacion-accion sin reconfiguracion adicional.
- Atencion al usuario en polaco: el modelo esta entrenado en polaco como idioma principal y con contexto de hasta 65.536 tokens, apto para conversaciones largas o documentos extensos.
- Prototipado de asistentes con reasoning controlable: desactivando `enable_thinking` se obtienen respuestas rapidas; activandolo se obtiene un modo de razonamiento mas detallado, util para bucles de depuracion o analisis de codigo.
- Integracion en pipelines de CI que requieren inspeccion de ficheros: al combinarse con `llama-server --jinja` en un contenedor CPU-only (Q4_K_M), puede usarse para clasificacion de cambios, revision de mensajes de commit o generacion de resumenes de diff.
- Evaluacion de modelos LFM3 en entornos sin GPU: el checkpoint es util para validar el rendimiento de arquitecturas hibridas ShortConv + GQA en estaciones de trabajo modestas.

## Benchmarks y rendimiento

La model card cita evaluaciones realizadas sobre el modelo base (SlayerLab/Wrobel-Cwir-2.5B-v0.3). No se han publicado resultados numericos completos para el checkpoint GGUF especifico en la informacion disponible; las cifras cualitativas reportadas son:

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| OMP v19.7.1, precision de decision retenida | 24,64% -> 60,87% | Mejora tras SFT verificado por ejecucion; cifras del modelo base |
| NARZĘDZIA-PL | Evaluado (sin valores disponibles) | Benchmark de herramientas en polaco |
| IFEVAL-PL v4 | Evaluado (sin valores disponibles) | Seguimiento de instrucciones en polaco |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) para este modelo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB para Q4_K_M y 2,6 GB para Q8_0, mas overhead de contexto (crece con `-c 65536`).
- GPU recomendadas: NVIDIA RTX 3060 / 4060 o superiores para Q8_0; cualquier GPU con 8 GB soporta ambas cuantizaciones.
- Cabe en consumer GPU: si, incluso en GPUs de gama media (GTX 1660 6 GB, RTX 3050 8 GB) y en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (b11960+), LM Studio, `llama-server --jinja`, cualquier cliente OpenAI-compatible contra endpoint local. Las versiones antiguas de LM Studio reportan "unsupported architecture".
- Latencia y throughput: no disponibles en la informacion proporcionada. La cuantizacion Q4_K_M esta pensada explicitamente para inferencia en CPU y subagentes concurrentes, lo que sugiere throughputs modestos en hardware sin aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.3-GGUF | 2,46B | 65.536 | pl, en | LFM Open License v1.0 | Hub, GGUF, LM Studio, llama.cpp |
| Qwen2.5-3B-Instruct-GGUF | ~3B | 32.768 (no verificado en esta ficha) | multilingue | Apache-2.0 (no verificado) | Hub |
| Llama-3.2-3B-Instruct-GGUF | 3,2B | 128.000 | multilingue | Llama 3.2 Community | Hub |

La comparativa debe tomarse con cautela: los datos de los modelos alternativos no proceden de la informacion proporcionada en esta busqueda y se citan solo como referencias de categoria conocidas. El diferencial especifico de Wrobel-Cwir es el enfoque polaco, el tool calling multi-turno en plantilla Jinja y la arquitectura hibrida LFM3 orientada a agentes locales.

## Limitaciones y advertencias

- Modelo experimental de investigacion: la model card advierte que las salidas y llamadas a herramientas requieren ejecucion en sandbox y no constituyen asesoramiento profesional.
- Restriccion de licencia: la LFM Open License v1.0 permite uso comercial unicamente a personas o entidades con ingresos anuales inferiores a 10 millones de USD; revisar `LICENSE` y `MODIFIED.txt` antes de cualquier despliegue comercial.
- Cobertura linguistica limitada: solo polaco e ingles; no hay evaluaciones publicadas en castellano.
- Riesgo de alucinacion propio de un modelo de 2,46B, especialmente en tool call argumentos y rutas de fichero.
- El agente `glob`/`grep` de OMP puede escanear directorios extensos si se lanza fuera del repo (la model card recomienda ejecutarlo dentro del directorio objetivo).
- Version de runtime critica: llama.cpp anterior a b11960 no soporta la arquitectura LFM3 y reporta "unsupported architecture".
- Modo de razonamiento desactivado por defecto en la plantilla GGUF: `enable_thinking=false` emite prefijo con etiquetas think cerradas; los clientes que esperen bloques de razonamiento visibles deben activarlo explicitamente.
- No hay datos publicados de rendimiento en benchmarks generales (MMLU, HumanEval, GSM8K) ni de throughput; no extrapolar resultados desde el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.3-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Proyecto Oh-My-Pi (OMP): no disponible en la informacion proporcionada
- Paper o blog de arquitectura LFM3: no disponible en la informacion proporcionada
- Documentacion de llama.cpp: no disponible en la informacion proporcionada
