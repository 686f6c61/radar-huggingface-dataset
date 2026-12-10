# 79Labs/astraforge-8b-TCR

## Resumen

astraforge-8b-TCR es un adaptador LoRA (r=16, alpha=32) desarrollado por 79Labs sobre el modelo base `unsloth/Meta-Llama-3.1-8B-Instruct`. Su proposito es especializar al modelo en la emision de llamadas a herramientas (tool calling / function calling) mediante una superficie XML propia denominada ATEM, con soporte para llamadas multiples, paralelas y, de forma destacada, la capacidad de abstenerse de invocar herramientas cuando ninguna encaja con la peticion del usuario.

La version 3.0.0 sustituye a la 2.0.0 e introduce una mejora sustancial en los conjuntos de "irrelevancia" del benchmark BFCL-v4: pasa de una puntuacion de 0.010 a 0.930 en `bfcl_irrelevance` y de 0.050 a 0.790 en `bfcl_live_irrelevance`. El resultado agregado sobre 840 filas es 0.829, frente a 0.556 de la version anterior, con intervalos de confianza al 95% que no se solapan.

El modelo se distribuye como adaptador PEFT (pesos en safetensors, ~0.5 GB) y requiere cargar el modelo base por separado junto con la plantilla de chat ATEM. Esta entrenado exclusivamente en ingles y su licencia es Apache 2.0. Es relevante para desarrolladores que necesiten un modelo compacto de 8B con comportamiento fiable de invocacion y abstencion de herramientas, desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (r=16, alpha=32) sobre las siete proyecciones |
| Parametros totales | 8B en el modelo base; adaptador LoRA de ~0.5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero la model card no lo confirma para este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el base `unsloth/Meta-Llama-3.1-8B-Instruct` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Meta-Llama-3.1-8B-Instruct`, un transformer decoder-only de 8B parametros. El LoRA tiene rango 16 y alpha 32, aplicado sobre los siete modulos de proyeccion del modelo base, con una tasa de aprendizaje de 5e-6. La superficie de salida es XML con etiquetas propias del formato ATEM: `atem:function_calls`, `atem:invoke name=...` y `atem:parameter name=...`, que el modelo debe emitir de forma estructurada.

El entrenamiento es una destilacion desde un profesor local DeepSeek-V4.1-Flash. Al profesor se le proporciona el mismo system prompt y el mismo catalogo de herramientas, y produce hasta tres rondas de llamadas a herramientas, cada una alimentada con el resultado real registrado de la herramienta, seguidas de una respuesta escrita. El corpus es `corpus_distill_astra_frozen1`, con 419 filas. Segun el autor, esta linea de trabajo esta acotada por el corpus y no por el numero de pasos: los checkpoints 25, 50 y 54 se situan dentro del ruido entre si. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Llama 3.1 8B Instruct.
- Emision de llamadas a herramientas en formato XML ATEM con parametros nombrados.
- Soporte de llamadas multiples en un mismo turno (`bfcl_multiple`) y llamadas paralelas (`bfcl_parallel`, `bfcl_parallel_multiple`).
- Abstencion de llamada cuando ninguna herramienta del catalogo encaja con la peticion (comportamiento de irrelevancia).
- Razonamiento multi-turno con resultados reales de herramientas intercalados (hasta tres rondas segun el esquema de entrenamiento).
- Generalizacion a familias de herramientas no vistas durante el entrenamiento (`unseen_family` = 1.000).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes de atencion al cliente con catalogo de acciones: el modelo decide entre invocar una herramienta (consultar pedido, abrir incidencia) o responder directamente, gracias a su alta tasa de abstencion en casos irrelevantes (0.930 en `bfcl_irrelevance`), lo que evita llamadas espurias en produccion.
- Orquestacion de pipelines internos con multiples herramientas: su soporte de llamadas paralelas (0.850 en `bfcl_parallel`) permite resolver en un solo turno peticiones que requieren consultar varias fuentes de datos a la vez.
- Integracion en asistentes de desarrollo con function calling: el modelo puede emitir llamadas estructuradas a herramientas de busqueda de codigo, ejecucion de tests o consulta de documentacion dentro de un bucle de agente.
- Enrutamiento de intenciones en backends: dado un catalogo de APIs, el modelo clasifica la peticion y emite la llamada correcta o ninguna, actuando como capa de decision previa a la ejecucion.
- Prototipado rapido de agentes en hardware modesto: al ser un adaptador sobre un base de 8B, se puede servir en una unica GPU consumer o en vLLM con cuantizacion del base, reduciendo el coste de experimentacion frente a modelos mayores.
- Evaluacion y regresion de sistemas de tool calling: los JSON de benchmark publicados en `benchmarks/` permiten reproducir la comparacion head-to-head con la version 2.0.0 en las mismas particiones BFCL-v4.
- Sustitucion de un modelo mayor en tareas de invocacion acotadas: con 0.829 agregado en BFCL-v4 y un intervalo que solapa con el profesor DeepSeek-V4.1-Flash (0.857), puede evaluarse como alternativa de menor coste en dominios bien cubiertos por el catalogo.

## Benchmarks y rendimiento

Resultados sobre particiones derivadas de BFCL-v4 (`n=840`), comparando v3.0.0 con v2.0.0 en la misma sesion de vLLM y el mismo modelo base:

| Particion | n | v3.0.0 | v2.0.0 |
|---|---|---|---|
| bfcl_simple | 100 | 0.940 | 0.860 |
| bfcl_multiple | 100 | 0.900 | 0.850 |
| bfcl_parallel | 100 | 0.850 | 0.750 |
| bfcl_parallel_multiple | 100 | 0.850 | 0.730 |
| bfcl_live_simple | 100 | 0.690 | 0.660 |
| bfcl_live_multiple | 100 | 0.750 | 0.600 |
| bfcl_live_parallel | 16 | 0.688 | 0.312 |
| bfcl_live_parallel_multiple | 24 | 0.625 | 0.458 |
| bfcl_irrelevance | 100 | 0.930 | 0.010 |
| bfcl_live_irrelevance | 100 | 0.790 | 0.050 |
| multi_domain | 100 | 0.730 | 0.740 |
| unseen_family | 100 | 1.000 | 1.000 |
| **bfcl_all** | **840** | **0.829 [0.802, 0.853]** | **0.556 [0.522, 0.589]** |

Referencia del profesor: DeepSeek-V4.1-Flash obtiene 0.857 [0.832, 0.879] en las mismas particiones, 0.028 por encima y con intervalos de confianza que se solapan. El autor no reclama paridad con el profesor.

## Requisitos de hardware

- El adaptador pesa ~0.5 GB; el modelo base de 8B requiere su propio espacio en memoria.
- VRAM estimada para inferencia del base en FP16/BF16: aproximadamente 16 GB, mas overhead de contexto y KV cache.
- VRAM estimada con cuantizacion de 4 bits del base: aproximadamente 5-6 GB, lo que permite ejecucion en GPUs consumer.
- GPUs recomendadas: A100 o H100 para serving de alta concurrencia con vLLM; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 y similares con cuantizacion 4-bit.
- Cabe en GPU consumer: si, con cuantizacion del modelo base (no se publican GGUF del adaptador; la cuantizacion aplica al base).
- Opciones de despliegue: vLLM (usado por el autor en la evaluacion, con la plantilla de chat ATEM), TGI y llama.cpp/Ollama con el base cuantizado y el adaptador fusionado o cargado como LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | BFCL agregado | Licencia |
|---|---|---|---|---|---|
| astraforge-8b-TCR v3.0.0 | 8B (LoRA) | No disponible | Tool calling XML ATEM | 0.829 [0.802, 0.853] | Apache 2.0 |
| DeepSeek-V4.1-Flash (profesor) | No disponible | No disponible | Tool calling general | 0.857 [0.832, 0.879] | No disponible |
| astraforge-8b-TCR v2.0.0 | 8B (LoRA) | No disponible | Tool calling XML ATEM | 0.556 [0.522, 0.589] | Apache 2.0 |
| Meta-Llama-3.1-8B-Instruct (base) | 8B | 128K (segun Llama 3.1) | Instrucciones generales | No evaluado en esta ficha | Llama 3.1 Community License |

No se dispone de datos de benchmarks de otros adaptadores de tool calling comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo entrenado y evaluado en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El formato de salida es XML ATEM propietario; requiere la plantilla de chat `train/templates/llama31_atem.jinja` y un parser compatible, lo que limita la portabilidad frente a formatos estandar como JSON function calling de OpenAI.
- El corpus de entrenamiento es pequeno (419 filas), por lo que la cobertura de dominios y familias de herramientas puede ser limitada fuera de los catalogos vistos.
- La particion `multi_domain` (0.730) es ligeramente inferior a la version anterior (0.740), lo que sugiere un posible compromiso entre abstencion y cobertura multdominio.
- Rendimiento en `bfcl_live_simple` (0.690) y `bfcl_live_parallel_multiple` (0.625) por debajo del 0.75, con margen de mejora en escenarios live.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B; el adaptador no corrige sesgos del base.
- El adaptador no incluye el modelo base: es necesario descargar `unsloth/Meta-Llama-3.1-8B-Instruct` y cumplir su licencia (Llama 3.1 Community License) ademas de la Apache 2.0 del adaptador.
- No se documentan limites de contexto especificos del adaptador; conviene validar el comportamiento con contextos largos antes de produccion.
- Modelo con muy baja adopcion (17 descargas, 0 likes) y sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/79Labs/astraforge-8b-TCR
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct
- Repositorio de benchmarks: `benchmarks/` dentro del repositorio de Hugging Face (JSON de ambas ejecuciones)
- Plantilla de chat ATEM: `train/templates/llama31_atem.jinja` dentro del repositorio
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
