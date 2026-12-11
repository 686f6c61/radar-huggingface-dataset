# mradermacher/Qwen4-35B-A3B-Rebel-Lite-i1-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Lite-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-Rebel-Lite, un ajuste fino de tipo "abliterated" o "decensored" derivado de la familia Qwen4. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF con tecnicas de imatrix, mientras que el modelo base lo publica richardyoung. La relevancia de esta ficha no esta en el modelo en si, sino en el hecho de que se trata de una variante sin censura (heretic/abliterated) de una arquitectura MoE de gran tamano, distribuida en cuantizaciones que permiten ejecucion local en hardware de consumo.

El nombre sugiere una arquitectura Mixture of Experts con 35B de parametros totales y 3B activos por token, aunque el dato real de safetensors del repositorio indica 56.376.690.560 parametros totales, una discrepancia que conviene tener en cuenta. El repositorio incluye cuantizaciones estaticas y dinamicas (imatrix) en un rango que va desde Q2_K hasta Q6_K, con tamanos que oscilan entre 25,7 GB y 51,8 GB. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque con las cautelas propias de un modelo derivado.

La model card es escasa: no aporta detalles sobre arquitectura interna, datos de entrenamiento, contexto nativo ni resultados de benchmarks. Toda la informacion tecnica disponible proviene de los metadatos del repositorio y de la tabla de cuantizaciones. Esta ficha refleja esa limitacion de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun tags y nomenclatura; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | 3B (segun nomenclatura A3B); no confirmado en metadatos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); estaticas en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix y estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no permite detallar la arquitectura interna mas alla de lo que indican los tags: se trata de un modelo MoE (mixture of experts) perteneciente a la familia Qwen4, con nomenclatura que sugiere 35B parametros totales y 3B activos. El dato real de safetensors (56,37B) contradice esa cifra y no hay aclaracion en la model card. No se especifican el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

El modelo base es un ajuste fino de tipo "abliterated" o "decensored", una tecnica que elimina o atenua las capas de rechazo del modelo original mediante intervenciones en los pesos o en las direcciones de activacion. No se documentan el proceso de alineamiento (RLHF, DPO), el volumen de tokens de entrenamiento ni las innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.). La cuantizacion realizada por mradermacher emplea ficheros imatrix, lo que mejora la calidad de las cuantizaciones de baja tasa de bits respecto a las estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Modo "uncensored" o "decensored": el ajuste abliterated reduce los rechazos ante peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente al original, comparando tasas de rechazo, sesgos y utilidad en tareas sensibles dentro de un entorno controlado.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o contenido narrativo donde el modelo original aplicaria filtros, gracias a la variante decensored.
- Procesamiento de documentos con vision: al ser un modelo multimodal, puede emplearse para extraer informacion de imagenes o capturas en pipelines locales, siempre que se disponga del fichero mmproj del repositorio estatico.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecutar el modelo en GPUs de 48 GB o en configuraciones multi-GPU, con llama.cpp u Ollama.
- Experimentacion con cuantizaciones imatrix: util para comparar la perdida de calidad entre i1-Q3_S, i1-IQ4_XS e i1-Q6_K en tareas concretas, dado que el autor proporciona la tabla completa de variantes.
- Chat conversacional en ingles con contexto largo: adecuado para prototipos de asistente siempre que se valide la ventana de contexto real, no documentada.
- Fine-tuning posterior sobre la variante abliterated: la licencia Apache 2.0 permite derivar y redistribuir, aunque conviene revisar las implicaciones eticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 26 GB (i1-Q2_K) y 52 GB (i1-Q6_K); la opcion recomendada i1-Q4_K_M ocupa 36,7 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x RTX 4090 de 24 GB, 2x RTX 3090) para las cuantizaciones de mayor tamano.
- En consumer GPU: las cuantizaciones Q2_K y Q3 caben en una RTX 4090 de 24 GB con margen ajustado; Q4_K_M requiere al menos 48 GB, por lo que necesita dos GPUs o una workstation con A6000.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye ficheros imatrix para crear cuantizaciones propias.
- Latencia y throughput: no disponibles; dependen fuertemente del numero de parametros activos (3B segun nomenclatura) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Lite-i1-GGUF (este) | 56,4B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF en HF | Variante abliterated, solo ingles |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors en HF | Modelo base alineado, con filtros |
| Qwen4-35B-A3B-Rebel-Lite (base de este) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors en HF | Ajuste abliterated de richardyoung |
| Otras variantes GGUF de Qwen4 | no disponible | no disponible | Apache 2.0 | HF | Cuantizaciones estaticas del mismo autor |

## Limitaciones y advertencias

- La discrepancia entre el nombre (35B) y los parametros reales de safetensors (56,37B) no esta explicada; conviene verificar el modelo base antes de confiar en las cifras.
- Modelo solo en ingles: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La variante abliterated elimina filtros de seguridad: puede generar contenido ofensivo, ilegal o danino; no es apta para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin validacion empirica.
- La model card no detalla el proceso de entrenamiento ni los datos utilizados, lo que dificulta evaluar sesgos.
- Aunque la licencia es Apache 2.0, el modelo base enlaza a la licencia de Qwen; conviene revisar los terminos del modelo original antes de uso comercial.
- El repositorio ocupa 475,9 GB; la descarga y el almacenamiento requieren planificacion.
- Sin likes ni pipeline declarado: senal de baja validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Lite-i1-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-Lite-i1-GGUF
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de TheBloke para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
