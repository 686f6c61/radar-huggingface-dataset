# asterbraid/jqweave-7b-synthetic-v3

## Resumen

Jqweave 7B Synthetic v3 es un ajuste fino por LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por asterbraid, especializado en traducir peticiones en ingles que describen un procesamiento de JSON junto con una entrada de ejemplo a un unico comando `jq`. El adaptador se ha fusionado en pesos estandar de Transformers para permitir inferencia local y sin conexion, sin claves de API ni servicios externos.

El modelo resuelve un problema muy acotado: generar comandos `jq` correctos de forma fiable y ejecutable. Su contrato de salida es estricto (un comando `jq` desnudo, sin nombre de fichero, tuberia de shell, Markdown ni explicacion), lo que lo hace util como componente determinista dentro de pipelines de automatizacion de datos. El repositorio incluye builds cuantizados GGUF (Q4_K_M y Q8_0), Modelfile para Ollama y codigo de CLI con ejecucion verificada.

Con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), ventana de contexto no indicada en la model card y licencia Apache-2.0, el modelo se posiciona como una alternativa pequena y desplegable en local frente a modelos generalistas mucho mayores, a costa de un dominio de aplicacion muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajuste por LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0; pesos completos en BF16 safetensors |
| Idiomas soportados | en (solo ingles) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |
| Dataset de entrenamiento | asterbraid/jqweave-data |
| Etiquetas de pipeline | text-generation, text-to-code, execution-verified |
| Compatibilidad | transformers, text-generation-inference, endpoints compatibles, Ollama, llama.cpp |
| Tamano del repositorio | 28,0 GB |

## Arquitectura y entrenamiento

Se trata de un transformer causal de la familia Qwen2 derivado de Qwen2.5-Coder-7B-Instruct (Apache-2.0). El ajuste se realizo con LoRA de rango 32 y alpha 64, dropout 0,05, aplicado a las proyecciones de atencion y MLP, y el adaptador se fusiono posteriormente en los pesos estandar de Transformers. El entrenamiento uso una epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024, con optimizacion en FP32 por estabilidad numerica, exportacion final en BF16, AdamW no fusionado y recorte de norma de gradiente de 0,5. Los ajustes completos estan en `training_config.json`.

Los datos provienen de Jqweave Data: 43.320 filas de entrenamiento y 5.180 de validacion; durante el entrenamiento se muestrearon 500 filas de validacion para evaluacion. La version 3 anade 6.120 filas de entrenamiento y 680 de validacion repartidas en 34 familias generales de `jq`, con formulaciones naturales explicitas para recursion, slices, fallbacks, redondeo, agrupacion, ordenacion, reestructuracion de objetos y formateo. Cada comando de referencia del dataset se ejecuto sobre dos entradas con jq 1.6, lo que da lugar a la etiqueta "execution-verified". No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y un JSON de entrada representativo.
- Cumplimiento de un contrato de salida estricto: un solo comando `jq`, sin Markdown, nombre de fichero, tuberia de shell ni explicacion.
- Cobertura de 39 familias de tareas sinteticas en entrenamiento, incluidas seleccion de campos, filtrado y las operaciones anadidas en la version 3 (recursion, slicing, fallbacks, redondeo, agrupacion, ordenacion, reestructuracion de objetos y formateo).
- Ejecucion opcional verificada mediante `jqweave.execution.run_jq`, con limites de CPU, memoria, tamano de fichero y tiempo, y validacion que rechaza nombres de fichero, opciones adicionales, modulos y acceso al entorno.
- Conversacion basica heredada del modelo base, aunque el caso de uso previsto es la generacion de un unico comando.
- Capacidad multilingue limitada al ingles; no se anuncia soporte de otros idiomas.
- No anuncia tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Automatizacion de pipelines ETL en local: el modelo traduce una peticion como "extrae el campo name" junto con un registro JSON a `jq '.name'`, y el resultado se inserta directamente en un script o en una etapa de procesamiento sin requerir conexion a servicios externos.
- Enriquecimiento de registros en scripts de shell: dado un JSON de ejemplo, el modelo genera el filtro `jq` apropiado para reestructurar objetos, agrupar o ordenar, y la CLI puede ejecutarlo con `--run` usando la guarda de seguridad incluida.
- Asistente de consulta para analistas de datos: un usuario que no domina la sintaxis de `jq` describe la transformacion deseada en lenguaje natural y obtiene un comando ejecutable que puede revisar antes de lanzar sobre ficheros reales.
- Generacion de codigo en herramientas internas de desarrollo: integrable en editores, notebooks o scripts de CI/CD como funcion que produce comandos `jq` a partir de pares peticion/JSON, con el modelo servido por llama.cpp o Ollama en la misma maquina.
- Prototipado de agentes de datos offline: al ejecutarse en Ollama (`ollama create jqweave-7b-synthetic-v3 -f Modelfile`) o en llama.cpp (`llama-server -m jqweave-7b-synthetic-v3.Q4_K_M.gguf`), puede formar parte de un flujo de automatizacion aislado en redes sin salida a Internet.
- Evaluacion y formacion en sintaxis de `jq`: el modelo sirve como referencia para generar ejemplos de comandos sobre estructuras JSON didacticas, con la salvedad de que la exactitud fuera de distribucion es limitada.
- Extraccion de campos concretos en conjuntos de registros heterogeneos: el contrato de salida estricto facilita el analisis automatico de la respuesta y reduce la necesidad de post-procesado, siempre que la peticion sea explicita sobre campos y valores.

## Benchmarks y rendimiento

Resultados publicados en la model card. Generacion greedy, una prediccion por fila. "Valid" significa que `jq` ejecuta el comando sobre la entrada principal; "Correct" exige igualdad exacta de salida en la entrada principal y en una segunda entrada.

| Modelo | Test valid | Test correct |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 12,7 % (496/3900) | 9,1 % (354/3900) |
| Jqweave 7B Synthetic v3 | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

Resultados de generalizacion (desarrollo y confirmacion):

| Modelo | Desarrollo valid | Desarrollo correct | Confirmacion valid | Confirmacion correct | Sintetico correct |
|---|---:|---:|---:|---:|---:|
| Jqweave 7B Synthetic v2, Transformers | 29/30 | 26/30 | 18/24 | 8/24 | 3900/3900 |
| Jqweave 7B Synthetic v2, Q4_K_M | 30/30 | 27/30 | 19/24 | 7/24 | 3900/3900 |
| Jqweave 7B Synthetic v3, Transformers | 30/30 | 30/30 | 19/24 | 15/24 | 3900/3900 |
| Jqweave 7B Synthetic v3, Q4_K_M | 30/30 | 30/30 | 20/24 | 13/24 | 3900/3900 |

Notas del autor: el split de test contiene 3900 filas generadas por gramatica de las mismas 39 familias que entrenamiento, con registros aleatorios distintos; mide comportamiento en distribucion y no competencia real amplia. El split `challenge_test` guio la version y se considera desarrollo. El split `confirmation_test` tiene 24 tareas originales de composicion y variacion sin solapamiento de entradas ni de pares peticion/comando, y se mantuvo excluido de entrenamiento y seleccion. La cuantizacion Q8_0 no tiene evaluacion de precision separada.

## Requisitos de hardware

- 7,615 mil millones de parametros: en BF16 el modelo pesa aproximadamente 15,2 GB, mas el overhead de activaciones y KV cache, por lo que requiere en la practica GPUs con 24 GB o mas de VRAM.
- Con Q4_K_M (GGUF) el tamano se reduce de forma sustancial y cabe en GPUs de consumo con 8-12 GB de VRAM, aunque el autor no publica cifras exactas de VRAM.
- GPUs recomendadas: H100, H200, A100, RTX 4090, RTX 3090, L40S para versiones BF16; GPUs de 8-12 GB para cuantizaciones GGUF.
- Captura de memoria de activaciones y longitud de contexto: no disponible (no se documenta el contexto maximo del modelo ajustado; el entrenamiento uso 1024 tokens).
- Despliegue: `transformers`, `text-generation-inference`, `llama.cpp` (con `llama-server -m jqweave-7b-synthetic-v3.Q4_K_M.gguf`), Ollama (`ollama create ... -f Modelfile`) y entornos compatibles con endpoints.
- Latencia y throughput: no disponibles; el autor no publica medidas.
- Requiere Python 3.10+ y el binario `jq` para la CLI y el modulo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | ~7,6 B | no detallado en la informacion disponible | 12,7 % valid / 9,1 % correct en el test sintetico | Apache-2.0 | Hugging Face |
| Jqweave 7B Synthetic v3 | 7,615 B | no disponible | 100 % valid y 100 % correct en test sintetico; 15/24 correct real (confirmacion) | Apache-2.0 (pesos), CC-BY-4.0 (datos) | Hugging Face, GGUF y Ollama |
| Jqweave 7B Synthetic v2 | 7,615 B | no disponible | 8/24 correct real (confirmacion), 26/30 desarrollo | Apache-2.0 | no consta en la informacion disponible |

No se dispone de datos de otros modelos especializados en generacion de `jq` en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la version anterior de la misma familia.

## Limitaciones y advertencias

- Solo ingles: el modelo no atiende peticiones en castellano ni en otros idiomas.
- Dominio restringido: solo genera comandos `jq` para una unica entrada JSON; no admite nombres de fichero, modulos, acceso al entorno ni entradas adicionales.
- Exito sintetico en distribucion: el 100 % en el test no implica competencia general. En el split de confirmacion independiente alcanza 15/24 comandos correctos (13/24 en Q4_K_M), lo que evidencia una caida notable fuera de distribucion.
- Sensibilidad a la formulacion de la peticion: pequenos cambios en el texto pueden alterar el comando, por lo que conviene explicitar operaciones, campos y valores.
- Riesgo de alucinacion: el modelo puede emitir un comando `jq` valido que no implemente la peticion real; el autor recomienda revisar los comandos antes de ejecutarlos.
- Contrato de salida estricto sin reparacion de Markdown: si el modelo emite Markdown, la salida no se corrige; solo se eliminan tokens especiales finales.
- La ejecucion con `run_jq` impone limites de CPU, memoria, tamano de fichero y tiempo, y rechaza modulos y acceso al entorno, pero no garantiza correccion semantica.
- Q8_0 no cuenta con evaluacion de precision publicada; la referencia de calidad corresponde a Q4_K_M y a los pesos completos.
- La ventana de contexto del modelo ajustado no se documenta; el entrenamiento se realizo con longitud maxima 1024, lo que puede limitar el tamano de los JSON de ejemplo.
- Atribucion obligatoria en la redistribucion del dataset (CC-BY-4.0 a Asterbraid).
- El repositorio tiene 28,0 GB, lo que implica un coste de descarga elevado para el modelo de 7,6 B (por la inclusion de pesos completos, GGUF y artefactos de evaluacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-7b-synthetic-v3
- Dataset: https://huggingface.co/datasets/asterbraid/jqweave-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de codigo (clon del propio repo): https://huggingface.co/asterbraid/jqweave-7b-synthetic-v3 (incluye `jqweave/model.py`, `Modelfile`, `OLLAMA.md`, `training_config.json`, `LICENSE`, `NOTICE` y carpeta `evaluation/`)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
