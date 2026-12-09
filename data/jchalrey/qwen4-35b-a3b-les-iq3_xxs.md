# jchalrey/Qwen4-35B-A3B-LES-IQ3_XXS

## Resumen

Qwen4-35B-A3B-LES-IQ3_XXS es un reempaquetado del modelo Qwen4-35B-A3B en cuantizacion IQ3_XXS, preparado especificamente para el runtime LES. No se trata de una nueva cuantizacion ni de un reentrenamiento: todos los tensores conservan exactamente los mismos bytes que el GGUF de origen publicado por ISTA-DASLab. El autor, jchalrey, se limita a reorganizar los pesos para que el runtime LES pueda cargarlos de forma eficiente.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B asi lo indica), derivado de la familia Qwen4. La innovacion principal de este reempaquetado es que separa la parte densa (atencion, router, experto compartido, embeddings, cabeza de salida y capa MTP) de los expertos enrutados, que se almacenan en ficheros binarios por capa. Esto permite al runtime LES hacer streaming de los pesos de los expertos desde SSD capa a capa, de modo que un modelo de 35B puede ejecutarse en un Mac con 16 GB de memoria unificada.

Es relevante ahora porque demuestra una via practica para desplegar modelos MoE grandes en hardware de consumo mediante carga selectiva de expertos desde disco, un patron que reduce drasticamente los requisitos de memoria a costa de latencia de E/S. La licencia Apache-2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capa MTP/next-n; reempaquetado para runtime LES |
| Parametros totales | 35B (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (cuantizacion de origen de ISTA-DASLab); tabla n-gram PLE en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (partido en fichero denso + ficheros binarios de expertos por capa + manifest.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y unos 3B activos, que incluye un experto compartido, un router de enrutamiento y una capa MTP (multi-token prediction) o next-n en la posicion 40. El reempaquetado separa la parte densa (atencion, router, experto compartido, embeddings, cabeza de salida y capa MTP) en un unico GGUF, mientras que los expertos enrutados se distribuyen en ficheros `layer_000.bin` a `layer_040.bin` con layout `layer_major_expert`, acompanados de un `manifest.json` con offsets y tamanos por experto. No se modifico ningun peso: cada tensor conserva los bytes del GGUF de origen.

Una particularidad tecnica es la dependencia de una tabla de embeddings n-gram (PLE) que no se incluye en este repositorio y debe descargarse por separado del repo de ISTA-DASLab (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`, 21.760.487.616 bytes, sha256 `537fac733dd303202d4d13e517fd27eb0726b4e6452a45ae6540fa5db067ba0e`). El servidor debe arrancarse con el flag `--ple` (alias `--shard`) apuntando a esa tabla. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, si bien no se detallan en la informacion disponible.
- Codigo y matematicas: presumiblemente soportadas por la familia Qwen4, aunque no se confirman en la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas no esta relleno.
- Capacidades especiales: prediccion multi-token (capa MTP/next-n) y uso de tabla de embeddings n-gram (PLE) como componente auxiliar del runtime.

## Casos de uso

- Ejecucion local de un MoE de 35B en un Mac de 16 GB: gracias al streaming de expertos por capa desde SSD que implementa LES, el modelo puede correr en hardware Apple Silicon con memoria unificada limitada, algo inviable con carga completa en RAM. Adecuado para desarrolladores que quieren probar modelos grandes sin GPU dedicada.
- Prototipado e investigacion en entornos con recursos restringidos: permite experimentar con un MoE de 35B en estaciones de trabajo modestas, aceptando mayor latencia por la lectura de disco de los expertos.
- Evaluacion de tecnicas de carga selectiva de expertos: util para estudiar el equilibrio entre memoria y latencia en despliegues MoE con offloading a SSD.
- Despliegue en estaciones de trabajo con SSD NVMe rapido: si el almacenamiento tiene buen throughput aleatorio, el streaming de expertos puede ofrecer una latencia tolerable para tareas interactivas no criticas.
- Pruebas de integracion del runtime LES: sirve como caso de referencia para validar el flag `--ple`/`--shard` y el manejo del manifest de expertos en pipelines propios.
- Experimentacion con la tabla n-gram PLE: permite reproducir el comportamiento del modelo base con su componente de embeddings n-gram en Q8_0, util para comparativas de calidad frente a configuraciones sin PLE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo completo en IQ3_XXS ocupa aproximadamente 15,5 GB en el repositorio, pero el diseno de LES permite ejecutarlo en un Mac con 16 GB de memoria unificada haciendo streaming de expertos desde SSD.
- GPU recomendadas: no se especifican; el caso objetivo declarado es un Mac de 16 GB (Apple Silicon).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el runtime LES es un fork de llama.cpp orientado a streaming desde disco, por lo que el cuello de botella pasa a ser la E/S del SSD.
- Opciones de despliegue: runtime LES (fork de llama.cpp) con el flag `--ple`/`--shard` apuntando a la tabla n-gram; requiere tambien el fichero denso `Qwen4-35B-A3B-kern-00001-of-00002.gguf` y el directorio `experts/`.
- Latencia y throughput: no disponibles; dependen fuertemente del throughput aleatorio del SSD y del numero de expertos activados por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LES-IQ3_XXS (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF reempaquetado para LES | Streaming de expertos desde SSD |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (origen) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF con cuantizacion GSQ-RCO | Incluye tabla n-gram; requiere mas memoria para carga completa |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Pesos originales | Referencia de calidad; no ejecutable en 16 GB sin offloading |

## Limitaciones y advertencias

- No es una nueva cuantizacion: la calidad es identica a la del GGUF de origen de ISTA-DASLab; cualquier limitacion del modelo base se hereda.
- Dependencia externa obligatoria: sin la tabla n-gram PLE (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`) el modelo no funciona correctamente; hay que descargarla por separado y verificar el sha256 indicado.
- Requiere el runtime LES especifico (fork de llama.cpp); no es directamente compatible con llama.cpp, Ollama, vLLM ni TGI estandar.
- El rendimiento depende criticamente del SSD: la latencia de lectura aleatoria de los ficheros de expertos condiciona el throughput; discos lentos degradan gravemente la experiencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no declarados; no se puede garantizar cobertura multilingue sin verificar el modelo base.
- Uso comercial: permitido por Apache-2.0, pero conviene revisar las condiciones del modelo base Qwen4 y de la tabla n-gram de ISTA-DASLab.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria; conviene verificar la integridad de los ficheros antes de usarlo en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/jchalrey/Qwen4-35B-A3B-LES-IQ3_XXS
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla n-gram PLE: `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` → `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`
- Runtime LES: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
