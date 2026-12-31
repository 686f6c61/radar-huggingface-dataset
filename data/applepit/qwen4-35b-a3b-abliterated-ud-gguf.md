# applepit/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion en formato GGUF de una variante "abliterated" (con menor tasa de rechazos) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador. La publicacion corresponde al usuario applepit y declara como modelo base `unsloth/Qwen4-35B-A3B-GGUF`, es decir, parte de las cuantizaciones dinamicas de Unsloth y aplica sobre ellas una modificacion de pesos orientada a reducir las negativas del modelo.

El objetivo practico es ofrecer una version con menos restricciones de rechazo manteniendo, en la medida de lo posible, las capacidades del modelo original, algo orientado a tareas de red-teaming, evaluacion de seguridad y experimentacion. Se distribuye en 12 niveles de cuantizacion con tamanos de fichero identicos a los niveles equivalentes de Unsloth, e incluye una LoRA P3 segun los tags de la model card. El repositorio ocupa 338,8 GB en total, lo que corresponde al conjunto de todos los niveles de cuantizacion, no a un unico fichero.

Resulta relevante porque combina tres elementos de interes para quien evalua modelos en local: una arquitectura MoE con solo unos 3.000 millones de parametros activos (lo que reduce el coste de inferencia frente a un denso de 35.000 millones), una ventana de contexto larga declarada en los tags y formatos GGUF listos para llama.cpp. No obstante, la informacion publicada en la model card es minima y faltan datos verificables de contexto, entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tags `moe` y `mixture-of-experts` |
| Parametros totales | 35.000 millones (segun la nomenclatura del identificador; no verificado) |
| Parametros activos | 3.000 millones (segun la nomenclatura del identificador; no verificado) |
| Longitud de contexto | no disponible (los tags indican `long-context` sin cifra) |
| Tipos de cuantizacion | GGUF dinamico en 12 niveles (UD-GGUF); no se detallan los nombres exactos de cada nivel en la informacion disponible |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) dentro de la familia Qwen4, con un total de aproximadamente 35.000 millones de parametros de los cuales solo unos 3.000 millones se activan por token. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base original admite entradas de imagen y texto, aunque en la ficha no se detalla el codificador visual, la resolucion soportada ni el tratamiento de las imagenes en los ficheros GGUF publicados.

Sobre el proceso de entrenamiento no hay informacion disponible: no se indica numero de tokens de preentrenamiento ni de postentrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion tecnica concreta de la model card es que la variante abliterated se obtiene modificando de forma precisa un subconjunto de los pesos para reducir los rechazos conservando el mayor rendimiento original posible, y que el resultado mantiene tamanos de fichero identicos a los niveles equivalentes de Unsloth. Los tags tambien mencionan `tensor-transplant`, `lora`, `dynamic` y `unsloth`, lo que sugiere cuantizacion dinamica y posible uso de LoRA en el proceso de publicacion, sin detalle adicional. Una advertencia importante: buena parte del README enlaza a paginas del usuario SC117, no a applepit, por lo que conviene verificar la trazabilidad del modelo.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y modo de pensamiento: los tags incluyen `reasoning`; la model card no detalla si existe modo think separado ni las etiquetas think empleadas.
- Capacidad multimodal declarada por el pipeline `image-text-to-text`: procesamiento de imagenes y texto, sin detalle de resolucion ni tareas concretas.
- Soporte de contexto largo segun el tag `long-context`, aunque sin cifra de tokens publicada.
- Comportamiento con menor tasa de rechazos (abliterated), orientado a red-teaming y pruebas de seguridad.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo se ofrece explicitamente con el tag `red-teaming` y con menos rechazos que la version base, por lo que sirve para generar y clasificar prompts adversarios, probar filtros de contenido y medir la robustez de otros sistemas desplegados.
- Investigacion sobre abliteration: comparar el comportamiento del modelo base `unsloth/Qwen4-35B-A3B-GGUF` frente a la variante modificada en tareas de rechazo, coherencia y calidad permite cuantificar el coste real de la edicion de pesos.
- Inferencia local en hardware de consumo: al ser MoE con unos 3.000 millones de parametros activos y distribuirse en GGUF dinamico, puede ejecutarse con llama.cpp en GPU de consumo usando los niveles bajos, reduciendo el coste por token frente a un modelo denso del mismo tamano.
- Analisis de documentos largos en ingles o chino: el tag `long-context` apunta a escenarios de resumen y extraccion de informacion en contexto extenso, siempre que se verifique la longitud real soportada con la configuracion de llama.cpp elegida.
- Prototipado de asistente multimodal para imagen y texto: el pipeline `image-text-to-text` habilita experimentos de descripcion de imagenes o respuesta a preguntas visuales, integrables en demos con llama.cpp o servidores compatibles.
- Evaluacion de cuantizacion: los 12 niveles con ficheros de igual tamano que los de Unsloth permiten medir el impacto de la cuantizacion en una arquitectura MoE, comparando perplejidad, latencia y tasas de rechazo entre niveles.
- Fine-tuning posterior sobre base desinhibida: por la licencia Apache 2.0 y el formato GGUF, el punto de partida es util para trabajar en terrenos donde la version alineada rechaza en exceso, aunque el fine-tuning real habria que hacerlo sobre los pesos originales, no sobre el GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra evaluacion numerica, tampoco comparativas con el modelo base sin abliterar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. La informacion del repositorio indica un total de 338,8 GB, que corresponde al conjunto de los 12 niveles GGUF; no desglosa el tamano por fichero. El identificador apunta a 35B de parametros totales y 3B activos, pero no se deben derivar cifras exactas de VRAM a partir de ese dato.
- GPU recomendadas: no indicadas por el autor. Para un modelo MoE de este rango, en terminos generales son candidatas GPU profesionales con 48-80 GB de VRAM (A100, H100) y configuraciones multi-GPU para los niveles altos, sin que haya cifras publicadas que lo confirmen.
- Cabe en GPU de consumo: no hay datos publicados. Dado el formato GGUF y la existencia de niveles bajos en la familia Unsloth, es esperable que los niveles mas agresivos entren en GPUs de 24 GB como la RTX 4090, pero la informacion proporcionada no lo confirma.
- Opciones de despliegue: llama.cpp es el runtime de referencia en los tags (`gguf`, `llama-cpp`); tambien son habituales Ollama y servidores compatibles con GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| applepit/Qwen4-35B-A3B-abliterated-UD-GGUF | ~35B totales, ~3B activos (no verificado) | no disponible | no disponible | Apache 2.0 | GGUF, 0 descargas, 1 like |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | ~35B totales, ~3B activos (no verificado) | no disponible | no disponible | no disponible en la informacion | GGUF, referenciado como base |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF, enlazado desde el README |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF, enlazado desde el README |

## Limitaciones y advertencias

- La abliteration edita pesos para reducir rechazos y puede degradar calidad y coherencia; no hay evaluaciones publicadas que midan esa perdida en esta variante concreta.
- Riesgo de alucinacion: no cuantificado; los modelos abliterated suelen ser menos fiables al seguir restricciones explicitas en el prompt.
- Idiomas: solo se declaran ingles y chino, por lo que el rendimiento en castellano no esta garantizado.
- El soporte multimodal (`image-text-to-text`) esta declarado en el pipeline, pero no hay detalle sobre el preprocesado de imagenes en los ficheros GGUF ni sobre la version de llama.cpp necesaria.
- No hay informacion de entrenamiento ni de datos de evaluacion, lo que impide auditar la alineacion del modelo.
- La discrepanvia entre el autor del repositorio (applepit) y los enlaces del README a paginas de SC117 debe aclararse antes de usar el modelo en produccion.
- La licencia Apache 2.0 ampara el repositorio, pero el modelo base original y los pesos derivados pueden tener condiciones adicionales no detalladas aqui.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion de la comunidad.
- El recuento de parametros de los metadatos figura como no verificado; no se deben inferir tamanos de fichero ni requisitos de VRAM a partir del identificador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/applepit/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- README en chino (enlazado desde la model card): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Documentacion tecnica (enlazada): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/TECHNICAL.md
- Sumas de verificacion (enlazadas): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/SHA256SUMS.txt
- Variante GSQ (enlazada): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata (enlazada): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt (enlazada): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift (enlazada): https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Sitio del autor de la plantilla (enlazado): https://sc117.org/
