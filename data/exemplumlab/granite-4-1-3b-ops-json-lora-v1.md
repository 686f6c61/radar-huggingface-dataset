# ExemplumLab/granite-4.1-3b-ops-json-lora-v1

## Resumen

Granite 4.1 3B Ops JSON LoRA v1 es un adaptador LoRA de ajuste supervisado (SFT) desarrollado por ExemplumLab sobre el modelo base ibm-granite/granite-4.1-3b de IBM. No es un modelo independiente, sino un conjunto de pesos de adaptador PEFT (0,1 GB en el repositorio) que especializa al modelo base de 3.000 millones de parametros en cinco flujos de trabajo concretos basados en JSON y uso de herramientas: extraccion estructurada, enrutamiento semantico, analisis de logs, recuperacion de APIs HTTP y planificacion de tareas.

El objetivo es cubrir los cinco flujos con un unico adaptador en despliegues compactos, evitando mantener cinco adaptadores especializados. El autor recomienda usar un adaptador de tarea unica si solo se necesita una de las cinco funciones. La relevancia practica esta en que el adaptador mejora las tasas de exito de su modelo base en los paquetes de evaluacion publicos (por ejemplo, de 21/30 a 30/30 en http-api y de 15/30 a 25/30 en planning) y reduce la latencia mediana en todos ellos.

La huella de memoria medida es de 8,17 GiB en bf16 con vLLM 0.10.2 y contexto de 4096 tokens, lo que permite desplegarlo en GPU de consumo medio-alto o en instancias economicas de nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only ibm-granite/granite-4.1-3b |
| Parametros totales | 3B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (perfil de servicio bf16-vllm) |
| Tipos de cuantizacion | bf16 en el perfil evaluado; no se incluyen GGUF ni MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) dentro de un repositorio PEFT |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de ajuste supervisado sobre ibm-granite/granite-4.1-3b (revision base c0650403e44e78ec0262dab1c90914c65b196c4e). La receta empleada es ops-json-sft-lora-v2, con 150 pasos de entrenamiento y tasa de aprendizaje de 0,0001. El conjunto de entrenamiento consta de 2250 ejemplos y el de validacion de 750, procedentes de cinco paquetes de entrenamiento: structured-extraction-basics, semantic-routing-basics, log-parsing-basics, http-api-basics y planning-basics. Los hashes SHA-256 de los datos de entrenamiento y validacion estan publicados en la model card.

El repositorio no incluye pesos fusionados con el modelo base. El adaptador se carga con PEFT (`PeftModel.from_pretrained`) sobre la revision fijada del modelo base, y se recomienda usar el tokenizador y la plantilla de chat incluidos en el directorio `adapter/` para reproducir el formato de prompt evaluado. El perfil de servicio declarado usa vLLM 0.10.2 con el parser de herramientas `hermes` y cuantizacion bf16.

## Capacidades

- Extraccion estructurada: generacion de JSON conforme a esquemas definidos por el usuario.
- Enrutamiento semantico: clasificacion de peticiones hacia destinos o categorias definidas.
- Analisis de logs: extraccion e interpretacion de campos relevantes en registros de sistema.
- Recuperacion de APIs HTTP: generacion de llamadas HTTP correctas a partir de peticiones en lenguaje natural.
- Planificacion de tareas: descomposicion de objetivos en pasos estructurados.
- Soporte de tool calling / function calling: el perfil de servicio evaluado emplea el parser `hermes` de vLLM.
- Multilingue: no disponible; el autor no documenta idiomas soportados.
- Modos especiales (vision, audio, thinking): no disponibles.

## Casos de uso

- Atencion al cliente automatizada con enrutamiento: el adaptador clasifica la consulta entrante y la envía al equipo o flujo adecuado mediante la tarea de enrutamiento semantico, con 28/30 casos superados en el paquete `semantic-match` frente a 27/30 del modelo base.
- Integracion de sistemas via API: recuperacion de llamadas HTTP a partir de descripciones en lenguaje natural, con 30/30 casos en `http-api` y latencia mediana de 780 ms, adecuado para asistentes que operan sobre APIs internas.
- Normalizacion de datos no estructurados: extraccion de campos a JSON a partir de correos, facturas o formularios, con 27/30 casos en `structured-extraction` frente a 19/30 del base.
- Observabilidad y analisis de incidentes: parseo automatico de logs para extraer nivel, componente y eventos clave; 30/30 casos en `log-parsing` con 849 ms de latencia mediana.
- Orquestacion de agentes sencillos: descomposicion de una peticion en pasos ejecutables mediante la tarea de planificacion, que es la que menos mejora obtiene (25/30 frente a 15/30), por lo que conviene validar sus salidas en produccion.
- Despliegues en hardware limitado: al medir 8,17 GiB en bf16 y tener 3B de parametros, encaja en instancias unicas de GPU de 10-16 GB para servicios internos de extraccion y enrutamiento con 4096 tokens de contexto.
- Pipelines de procesamiento por lotes: una sola pasada con el adaptador cubre extraccion, parseo y enrutamiento sobre registros heterogeneos, util cuando no se quiere mantener cinco adaptadores separados.

## Benchmarks y rendimiento

Los datos provienen de los paquetes publicos de desarrollo del autor (version 2027-01). Miden la tarea concreta, no la calidad general del modelo.

| Paquete | Base | Adaptador | Latencia p50 base | Latencia p50 adaptador |
|---|---:|---:|---:|---:|
| `http-api` | 21/30 | 30/30 | 1056 ms | 780 ms |
| `log-parsing` | 27/30 | 30/30 | 1143 ms | 849 ms |
| `planning` | 15/30 | 25/30 | 1263 ms | 966 ms |
| `semantic-match` | 27/30 | 28/30 | 960 ms | 667 ms |
| `structured-extraction` | 19/30 | 27/30 | 1582 ms | 1217 ms |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria medida en el perfil bf16-vllm: 8,17 GiB; el autor recomienda reservar 10 GB.
- GPU recomendadas: no especificadas por el autor; por huella de memoria, encaja en tarjetas de 10-16 GB como RTX 4080/4090 o A10/L4 en bf16.
- GPU de consumo: cabe en RTX 4080 (16 GB) y RTX 4090 (24 GB) con amplio margen; no se documenta compatibilidad con tarjetas de 8 GB en bf16.
- Despliegue: vLLM 0.10.2 verificado con bf16 y parser `hermes`. PEFT + transformers es la via de carga minima segun la model card. No se incluyen GGUF ni MLX, por lo que llama.cpp u Ollama requeririan fusionar el adaptador y convertir manualmente.
- Latencia: medianas de 667 ms a 1217 ms segun tarea (ver tabla de evaluacion).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especificidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite 4.1 3B Ops JSON LoRA v1 | 3B (base) + adaptador | 4096 tokens | 5 tareas JSON/tool | Apache-2.0 | Adaptador PEFT publicado |
| ibm-granite/granite-4.1-3b (base) | 3B | no disponible | Generalista | Apache-2.0 | Pesos completos en Hugging Face |
| Adaptadores de tarea unica de ExemplumLab | 3B (base) | no disponible | 1 tarea | Apache-2.0 | Mencionados por el autor, no enlazados |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador especifico de tarea, no un modelo de chat generalista; fuera de las cinco tareas evaluadas su comportamiento no esta garantizado.
- Las puntuaciones publicadas provienen solo del split de desarrollo de paquetes fijos; la evidencia sellada es privada y no se incluye, por lo que pueden sobreestimar el rendimiento en datos nuevos.
- Requiere el modelo base fijado en la revision indicada; usar otra revision puede alterar el comportamiento.
- No incluye pesos fusionados, GGUF ni MLX; el despliegue en llama.cpp u Ollama exige fusion y conversion manuales.
- La mejora en planificacion es parcial (25/30) y deja un riesgo significativo de planes incompletos o incorrectos.
- No se documentan sesgos ni cobertura linguistica; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion en campos extraidos y en llamadas HTTP: conviene validar las salidas con esquemas estrictos antes de ejecutar acciones.
- Verificacion de integridad recomendada: ejecutar `sha256sum -c SHA256SUMS` y revisar `manifest.json` antes de cargar el adaptador.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta; no hay evidencia de produccion de terceros.

## Enlaces

- [Hugging Face: ExemplumLab/granite-4.1-3b-ops-json-lora-v1](https://huggingface.co/ExemplumLab/granite-4.1-3b-ops-json-lora-v1)
- [Modelo base: ibm-granite/granite-4.1-3b](https://huggingface.co/ibm-granite/granite-4.1-3b)
- Repositorio PEFT: no se ha encontrado enlace en la informacion disponible.
- Paper, blog y demo: no disponibles.
