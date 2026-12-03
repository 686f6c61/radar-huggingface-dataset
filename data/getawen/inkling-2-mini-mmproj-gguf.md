# GetAwen/Inkling-2-Mini-mmproj-GGUF

## Resumen

Inkling-2-Mini-mmproj-GGUF es la cuantizacion en formato GGUF del proyector multimodal (vision projector, mmproj) del modelo thinkingmachines/Inkling-2-Mini. Lo publica el usuario GetAwen en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje completo, sino del componente que traduce las representaciones visuales del codificador ViT al espacio de embeddings del modelo base, de modo que este pueda procesar imagenes junto con texto.

El artefacto principal es un unico fichero de 185.642.432 bytes (177,0 MiB) que contiene 140 tensores de atencion y FFN del ViT 2D, ademas de las proyecciones, cuantizados a Q4_0. Los tensores 1D (LayerNorm, LayerScale, sesgos) y los embeddings de parches, posicion y clase se mantienen en F32 para preservar la precision en las partes mas sensibles a la cuantizacion.

Su relevancia practica es acotada pero concreta: permite ejecutar la ruta de vision de Inkling-2-Mini en el ecosistema llama.cpp, que consume proyectores multimodales en GGUF. El recuento de parametros del repositorio (318.256.128) corresponde en realidad al ViT del modelo base, no a un LLM completo, por lo que este repositorio debe entenderse como una pieza del pipeline y no como un modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) sobre ViT 2D de 318M parametros; modelo base de tipo transformer multimodal |
| Parametros totales | 318.256.128 (corresponden al ViT del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 para 140 tensores 2D de atencion/FFN y proyeccion; F32 para LayerNorm, LayerScale, sesgos y embeddings de parche, posicion y clase |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero mmproj-Inkling-2-Mini-Q4_0.gguf, 185.642.432 bytes / 177,0 MiB) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base ni del proyector; la model card solo describe el proceso de cuantizacion. Por los datos disponibles, el componente es un proyector multimodal asociado a un ViT 2D de 318M parametros (denominado inkling2v en la model card), con 140 tensores de atencion y FFN cuantizados a Q4_0. La decision de mantener en F32 los tensores 1D y los embeddings de parche, posicion y clase responde a la practica habitual de preservar en alta precision las capas de normalizacion y las entradas posicionales, que son mas sensibles a la cuantizacion agresiva.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del modelo base. El fichero incluye un SHA-256 (`3122e2d1a9dd9ad3183d93410f893603ef2eb4beb6fec7b68bc251649161da71`) que permite verificar la integridad de la descarga.

## Capacidades

- Proyeccion de caracteristicas visuales al espacio de embeddings del modelo base Inkling-2-Mini, habilitando entrada de imagenes.
- Integracion con el ecosistema llama.cpp mediante el formato mmproj en GGUF.
- Conservacion en F32 de los tensores criticos (LayerNorm, LayerScale, sesgos, embeddings de parche, posicion y clase) para reducir la perdida de calidad en la ruta de vision.
- El modelo base Inkling-2-Mini, segun su identificador, es multimodal (vision), pero las capacidades de texto, razonamiento, codigo o tool calling no estan documentadas en la informacion disponible.
- No se documentan capacidades multilingues, modo thinking ni soporte de audio.

## Casos de uso

- Despliegue local de la ruta de vision de Inkling-2-Mini en llama.cpp: el fichero mmproj se carga junto con los pesos del LLM base para habilitar la entrada de imagenes en entornos de escritorio o servidor sin dependencias de frameworks propietarios.
- Prototipado de asistentes que describen imagenes: al combinarse con el modelo base, permite construir un pipeline de captioning o VQA ligero para pruebas internas.
- Verificacion de integridad en pipelines de CI: el SHA-256 publicado permite automatizar la comprobacion de que el artefacto descargado no ha sido alterado antes de desplegarlo.
- Evaluacion comparativa de cuantizaciones: al estar cuantizado a Q4_0 con tensores 1D en F32, sirve para medir el impacto de la cuantizacion del proyector frente a una version en mayor precision.
- Entornos con VRAM limitada: sus 177 MiB permiten anadir capacidad de vision a un despliegue existente de Inkling-2-Mini con un coste de memoria minimo.
- Reproducibilidad de experimentos: al ser un artefacto versionado y con hash publico, facilita la replicacion de resultados en investigacion sobre proyectores multimodales cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el proyector: aproximadamente 177 MiB para el fichero mmproj en Q4_0; hay que sumar la memoria del LLM base y del codificador visual completo.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el modelo base; el proyector por si solo no impone requisitos significativos.
- Cabe en GPU de consumo: si, el proyector cabe en cualquier GPU consumer actual (por ejemplo, RTX 3060 en adelante); el limite real lo marca el modelo base.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, servidores compatibles con llama.cpp) que acepten ficheros mmproj en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GetAwen/Inkling-2-Mini-mmproj-GGUF | 318M (ViT) | no disponible | GGUF (mmproj) | Apache 2.0 | Proyector multimodal cuantizado Q4_0 |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base multimodal del que deriva este artefacto |
| Otros proyectores mmproj en GGUF | variable | no disponible | GGUF | variable | Dependen del modelo base correspondiente; no comparables directamente |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere los pesos del LLM base thinkingmachines/Inkling-2-Mini para funcionar; por si solo no genera texto.
- La cuantizacion Q4_0 del proyector puede introducir perdida de calidad en la representacion visual frente a una version en F16 o F32; no se publican metricas que cuantifiquen esa perdida.
- La model card no documenta sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base, ya que el repositorio no la detalla.
- El recuento de parametros del repositorio (318M) corresponde al ViT, no al modelo completo; no debe interpretarse como el tamano total del sistema.
- El autor del repositorio (GetAwen) es un tercero distinto del desarrollador del modelo base (thinkingmachines); la calidad del artefacto no esta respaldada oficialmente por el autor original.
- No se documentan requisitos de version minima de llama.cpp ni compatibilidad con otras herramientas de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GetAwen/Inkling-2-Mini-mmproj-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
