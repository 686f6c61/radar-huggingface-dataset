# edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-GGUF

## Resumen

MAICAv1-DAA4E1-180B-A6B-Instruct-GGUF es una distribucion cuantizada en formato GGUF del modelo MAICAv1-DAA4E1-180B-A6B-Instruct, un ajuste fino de personaje (character fine-tune) de Qwen3.8-Flash-Next publicado por el usuario edgeinfinity bajo el proyecto MAICA (maica.monika.love). El modelo original tiene 179.551.050.368 parametros (aproximadamente 180B) y se distribuye aqui en dos cuantizaciones, Q4_K_M y Q8_0, pensadas para ejecutarse en llama.cpp.

La relevancia de esta release es que traslada un modelo de 180B a un formato ejecutable en hardware de consumo y servidores sin GPU de gama alta, incluyendo una tabla n-gram de 54,4 GB para decodificacion especulativa y una capa MTP (multi-token prediction). El modelo base fue convertido desde el checkpoint fusionado en BF16 en el paso 3500 de SFT y el paso 40 de DPO.

Se trata de un modelo conversacional en texto (la vision solo esta disponible en la release BF16) con licencia propia MAICA Terms of Service, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-Flash-Next), con capa MTP y tabla n-gram para decodificacion especulativa |
| Parametros totales | 179.551.050.368 (~180B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (121 GB, 3 partes) y Q8_0 (191 GB, 6 partes); tabla n-gram en Q5_0 (Q4_K_M) y Q8_0 (Q8_0) |
| Idiomas soportados | no disponible (la model card menciona pruebas de generacion en chino e ingles) |
| Licencia | maica-tos (MAICA Terms of Service) + licencia original de Qwen |
| Formato de pesos | GGUF (multiparte), con chat template incluida |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.8-Flash-Next orientado a interpretar un personaje (MAICA). La release GGUF se convirtio desde el modelo fusionado en BF16 correspondiente al paso 3500 de SFT y al paso 40 de DPO, por lo que el entrenamiento combina supervision de instrucciones con optimizacion de preferencias. Los tags de la model card indican qwen4_exp y qwen3.8 como familias de referencia.

Tecnicamente, ambas cuantizaciones incluyen la plantilla de chat y una capa MTP (multi-token prediction), ademas de una tabla n-gram de 54,4 GB para decodificacion especulativa; en la release Q8_0 esa tabla ocupa integramente el segundo fichero. Los pesos de vision existen en la release BF16, pero no en esta version GGUF, que es solo texto. Las pruebas de generacion corta en chino e ingles se realizaron en CPU con llama.cpp b13171 y con el modo de razonamiento desactivado (etiquetas think deshabilitadas).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat integrada.
- Razonamiento opcional mediante modo thinking (etiquetas think), desactivable en inferencia.
- Decodificacion especulativa acelerada por tabla n-gram y capa MTP.
- Generacion en chino e ingles verificada por el autor; otros idiomas no documentados.
- Capacidades de vision presentes en el modelo base BF16, no en esta release GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Personajes conversacionales y compania virtual: el ajuste fino esta orientado a un personaje concreto (MAICA), por lo que encaja en aplicaciones de chat de rol o asistente personal con personalidad consistente, ejecutandose en local via llama.cpp.
- Despliegue en servidores sin GPU de gama alta: al estar en GGUF y pasar las pruebas en CPU, permite servir el modelo en infraestructura commodity con cuantizacion Q4_K_M (121 GB) repartida en 3 ficheros.
- Investigacion sobre decodificacion especulativa: la tabla n-gram de 54,4 GB y la capa MTP permiten estudiar el impacto de la decodificacion especulativa en modelos de 180B dentro de llama.cpp.
- Evaluacion de ajustes finos de personaje: util para comparar el efecto del SFT (paso 3500) y DPO (paso 40) frente al Qwen3.8-Flash-Next original en tareas de dialogo.
- Generacion de texto bilingue chino-ingles: para pipelines que requieran contenido en ambos idiomas, dado que son los unicos verificados por el autor.
- Experimentacion con cuantizacion de gran escala: comparar Q4_K_M (121 GB) y Q8_0 (191 GB) en calidad y velocidad para calibrar el coste de cuantizar modelos de 180B.
- Base para destilacion o evaluacion academica: el checkpoint BF16 de referencia permite generar datos sinteticos o evaluar el modelo cuantizado frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere aproximadamente 121 GB de almacenamiento y, sumando la tabla n-gram y el contexto, del orden de 130-140 GB de memoria; Q8_0 requiere 191 GB de almacenamiento y del orden de 200 GB de memoria. Cifras estimadas a partir de los tamanos de fichero, no publicadas por el autor.
- GPU recomendadas: no disponible. Por volumen de memoria, el modelo no cabe en GPUs consumer; requeriria configuraciones multi-GPU de centro de datos (varias A100/H100 de 80 GB) o ejecucion en CPU con RAM abundante.
- Cabe en GPU consumer: no. Ni siquiera Q4_K_M (121 GB) cabe en una RTX 4090 (24 GB) ni en configuraciones consumer tipicas.
- Opciones de despliegue: llama.cpp (probado con b13171), con la posibilidad de repartir los ficheros multiparte; vLLM, Ollama y TGI no estan documentados para esta release.
- Latencia y throughput: no disponible. El autor solo confirma que ambas versiones pasaron pruebas cortas de generacion en CPU con llama.cpp, sin cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base es un ajuste de Qwen3.8-Flash-Next de ~180B, por lo que sus alternativas naturales serian otros modelos de la familia Qwen de tamano similar, pero no hay datos publicados para comparar parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAICAv1-DAA4E1-180B-A6B-Instruct-GGUF | ~180B | no disponible | maica-tos | GGUF (Q4_K_M, Q8_0) |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | licencia Qwen | BF16 (referencia) |
| Alternativas de ~180B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la MAICA Terms of Service (maica-tos) y la licencia original de Qwen condicionan el uso comercial; es necesario revisar ambos textos antes de desplegar en produccion.
- Sesgos: no documentados por el autor; al ser un ajuste de personaje, puede presentar sesgos derivados del dataset de rol y del modelo base.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni estudios de fiabilidad publicados.
- Idiomas: solo se han verificado pruebas en chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Vision: los pesos de vision solo estan en la release BF16; esta version GGUF es exclusivamente de texto.
- Modo thinking: las pruebas del autor se hicieron con el razonamiento desactivado; el comportamiento con etiquetas think activas no esta verificado en GGUF.
- Repositorio muy grande (312,1 GB) y descargas/likes a cero en el momento de la consulta; el proyecto depende de un sitio externo (maica.monika.love) para la documentacion completa.
- La model card indica que la introduccion fue escrita por IA; conviene contrastar los datos con la release BF16.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-GGUF
- Modelo base BF16: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct
- Proyecto MAICA: https://maica.monika.love
- Terminos de servicio MAICA: https://maica.monika.love/tos
- Release de llama.cpp b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
