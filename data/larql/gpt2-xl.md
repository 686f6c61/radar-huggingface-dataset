# larql/gpt2-xl

## Resumen

`larql/gpt2-xl` es un contenedor VINDEX3 del modelo GPT-2 XL (1.500 millones de parametros) de OpenAI, publicado por el autor `larql` y destinado al runtime LARQL (a partir de la version 0.7.0). No es un modelo nuevo: empaqueta los pesos F32 originales de `openai-community/gpt2-xl`, sin modificar, junto con la estructura del modelo como un grafo ejecutable e inspeccionable. El commit de origen es `15ea56dee5df4983c59b2538573817e1667135e2`.

Su relevancia es practica para quien trabaja con interpretabilidad y edicion de modelos: permite ejecutar generacion de texto e intervenciones LQL sobre la estructura interna sin salir del formato VINDEX3. Es un modelo base, sin plantilla de chat, pensado para completar texto y para inspeccionar el grafo de atencion y MLP.

El repositorio ocupa 6,2 GB y se distribuye bajo licencia MIT, heredada de GPT-2. No consta informacion sobre soporte multilingue declarado ni sobre datos de entrenamiento en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (GPT-2 XL, decoder-only) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (GPT-2 XL admite 1024 tokens) |
| Tipos de cuantizacion | Pesos F32 originales; en Apple Silicon, backend `metal-lowered-f16` redondea a 16 bits |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | Contenedor VINDEX3 (grafo ejecutable e inspeccionable sobre los pesos F32 originales) |

## Arquitectura y entrenamiento

GPT-2 XL es un transformer decoder-only denso de 1.500 millones de parametros, 48 capas, 1.600 dimensiones de embedding y 25 cabezas de atencion, con atencion causal estandar y capas MLP feed-forward. Esta ficha es un reempaquetado: los pesos F32 se conservan sin cambios y se anaden metadatos de estructura que LARQL puede recorrer como grafo, lo que permite captura e intervenciones LQL sobre activaciones y componentes concretos.

No se han proporcionado datos sobre el corpus de entrenamiento original de GPT-2 XL (numero de tokens, composicion, uso de RLHF o DPO) ni sobre innovaciones tecnicas del reempaquetado mas alla del formato VINDEX3. Como modelo base, carece de plantilla de chat y no ha pasado por alineacion conversacional.

## Capacidades

- Generacion de texto por completado autoregresivo (modelo base, sin instrucciones ni chat).
- Captura de activaciones y estados intermedios mediante LQL.
- Intervenciones sobre el grafo del modelo mediante LQL (edicion de componentes internos).
- Ejecucion en CPU con el runtime LARQL (`larql run hf://larql/gpt2-xl "prompt"`).
- Ejecucion en GPU de Apple Silicon con el backend `metal-lowered-f16` desde LARQL 0.7.0 (a partir de ids de token), o con `larql run --metal` desde LARQL 0.8.0.
- Inspeccion estructural del modelo como grafo ejecutable.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision ni audio.
- No dispone de modo thinking ni plantilla de conversacion.

## Casos de uso

- Interpretabilidad mecanistica: recorrer el grafo VINDEX3 para inspeccionar cabezas de atencion y neuronas MLP concretas de un modelo base conocido, algo util para estudios de circuitos y atribucion de features.
- Intervenciones controladas (LQL): aplicar ediciones sobre componentes internos y medir el efecto en la distribucion de salida, por ejemplo para validar hipotesis de edicion de conocimiento.
- Evaluacion de backends: comparar la salida en CPU con la salida en Apple Silicon con `metal-lowered-f16` para cuantificar el error de redondeo a 16 bits (documentado en 3,5e-2 sobre log-probabilidades en 300 tokens).
- Validacion de pipelines de cuantizacion y formatos: usar los pesos F32 sin modificar como referencia para comprobar la fidelidad de implementaciones o conversiones posteriores.
- Investigacion educativa sobre modelos de lenguaje: disponer de un contenedor unico con pesos y estructura para ensenar como se organiza un transformer de 1,5B capas y tensores concretos.
- Generacion de texto simple en entornos sin GPU: completar promps de texto con LARQL en CPU para tareas de prototipado donde no se requiere calidad conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es el error maximo de log-probabilidad de 3,5e-2 sobre 300 tokens al ejecutar con el backend `metal-lowered-f16` frente a los pesos F32.

## Requisitos de hardware

- VRAM/RAM para inferencia en F32: aproximadamente 6 GB para los 1.500 millones de parametros, mas overhead de activaciones y KV cache; el repositorio ocupa 6,2 GB.
- Con redondeo a 16 bits en `metal-lowered-f16`: aproximadamente 3 GB de memoria para los pesos.
- GPU de Apple Silicon: soportado desde LARQL 0.7.0 con `larql vindex3 exec --backend metal-lowered-f16`; desde 0.8.0 mediante `larql run --metal`. La version 0.7.0 rechaza `--metal` para este modelo.
- CPU: la ruta de generacion de texto y las intervenciones LQL estan soportadas en CPU.
- GPU NVIDIA (A100, H100, RTX 4090): no se documenta soporte en la informacion disponible.
- Despliegue: runtime LARQL v0.7.0 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Objetivo |
|---|---|---|---|---|---|
| `larql/gpt2-xl` (esta ficha) | 1,5B | no disponible (1024 en GPT-2 XL) | Contenedor VINDEX3, pesos F32 | MIT | Inspeccion y ejecucion via LARQL |
| `openai-community/gpt2-xl` | 1,5B | 1024 | safetensors/PyTorch | MIT | Modelo base original de OpenAI |
| GPT-2 Large (774M) | 774M | 1024 | safetensors/PyTorch | MIT | Modelo base de menor tamano |
| GPT-2 Medium (355M) | 355M | 1024 | safetensors/PyTorch | MIT | Modelo base de menor tamano |

Los dos modelos comparables con mayor uso son el propio GPT-2 XL original y las variantes GPT-2 de menor tamano. La diferencia clave de esta ficha no es de rendimiento (los pesos son identicos a los del base model) sino de formato: el contenedor VINDEX3 anade la estructura como grafo ejecutable e inspeccionable.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones ni mantiene conversaciones; solo completa texto.
- Riesgo de alucinacion tipico de un modelo de 1,5B entrenado en una fecha temprana de GPT-2: baja fiabilidad factual y conocimiento desactualizado.
- Sesgos conocidos de GPT-2 (estereotipos de genero, raza y profesion en completados) al no existir alineacion posterior.
- Requiere LARQL v0.7.0 o superior; con versiones anteriores no funciona.
- En Apple Silicon, la ruta metalica redondea los pesos a 16 bits y introduce un error maximo de log-probabilidad de 3,5e-2 sobre 300 tokens: no es equivalente bit a bit a la ejecucion F32.
- La ejecucion en CPU puede ser lenta para un modelo de 1,5B comparada con GPU; no se proporcionan cifras de latencia.
- Licencia MIT heredada de GPT-2: no hay restricciones conocidas para uso comercial, pero conviene revisar los terminos del modelo base original.
- No hay informacion sobre idiomas soportados ni sobre evaluacion multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larql/gpt2-xl
- Modelo base: https://huggingface.co/openai-community/gpt2-xl
- Contenedor y formato VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Revision de origen: `openai-community/gpt2-xl@15ea56dee5df4983c59b2538573817e1667135e2`
