# mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF

## Resumen

Este repositorio contiene una colección de cuantizaciones GGUF estáticas del modelo Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1, publicado originalmente por el colectivo OBLITERATUS. Se trata de una variante "abliterated" (también llamada "obliterated") del Qwen2.5-7B-Instruct de Alibaba, en la que se han eliminado o atenuado las direcciones de rechazo del espacio de activaciones para reducir la reticencia del modelo ante ciertas peticiones. El trabajo de cuantización lo firma mradermacher, un conocido publicador de quants GGUF en Hugging Face.

El modelo subyacente es un transformer decoder-only de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) basado en la arquitectura Qwen2.5, con la misma tokenización y ventana de contexto que el modelo original de Alibaba. Al estar derivado de Qwen2.5-7B-Instruct, hereda las capacidades conversacionales, de generación de código y de soporte multilingüe del modelo base, aunque la modificación de rechazo puede alterar el comportamiento en dominios sensibles.

La relevancia de esta ficha radica en que ofrece un formato práctico (GGUF) para ejecutar localmente un modelo de 7B con distintos niveles de compresión, desde Q2_K (3,1 GB) hasta f16 (15,3 GB), pasando por las recomendadas Q4_K_M (4,8 GB) y Q8_0 (8,2 GB). Es útil para quienes necesitan desplegar el modelo en hardware de consumo o en entornos con llama.cpp/Ollama, pero conviene tener presente que la licencia es "other" y que el modelo base arrastra las condiciones de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun model card); el modelo base Qwen2.5 soporta multiples idiomas, pero no se detalla en esta ficha |
| Licencia | other (enlaza a la licencia de Qwen/Qwen2.5-7B-Instruct) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original esta en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5, con 7,6 mil millones de parametros. La variante "OBLITERATED" procede de un proceso de abliteration aplicado sobre Qwen2.5-7B-Instruct: se identifican las direcciones de activacion asociadas al rechazo y se proyectan fuera del espacio de pesos/activaciones para que el modelo deje de negarse a responder ciertas peticiones. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original de Qwen2.5, el numero de tokens, ni sobre si hubo RLHF/DPO en esta variante concreta; se sabe que Qwen2.5-7B-Instruct fue entrenado por Alibaba con datos multilingues y ajuste por instrucciones, pero esos datos no se detallan aqui.

La innovacion tecnica de este repositorio no esta en la arquitectura, sino en el empaquetado: mradermacher genera cuantizaciones GGUF estaticas (sin imatrix) a partir del checkpoint BF16 de OBLITERATUS, con una version separada de quants ponderados/imatrix en otro repositorio. El proceso de cuantizacion sigue el pipeline habitual de llama.cpp, con tipos K-quant y IQ-quant. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media, propio de un modelo de 7B.
- Generacion de codigo y soporte de lenguajes de programacion habituales (capacidad heredada del base).
- Matematicas basicas e intermedias.
- Soporte de tool calling / function calling (heredado de Qwen2.5-Instruct, aunque no se verifica en esta ficha).
- Capacidades multilingues del modelo base Qwen2.5 (no detalladas en la informacion proporcionada).
- Comportamiento "abliterated": menor tendencia al rechazo ante peticiones que el modelo original rechazaria.
- No se documentan capacidades de vision, audio ni modo thinking en esta ficha.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (4,8 GB) el modelo cabe en GPUs de consumo de 8 GB o en CPU con RAM suficiente, lo que permite ejecutar un 7B conversacional sin conexion.
- Prototipado rapido de asistentes conversacionales: usar Q8_0 (8,2 GB) en una RTX 4090 o A100 para obtener la mejor calidad dentro de los quants disponibles y validar flujos multi-turno antes de pasar a produccion.
- Investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparando respuestas con el Qwen2.5-7B-Instruct original.
- Generacion de codigo en entornos controlados: integrable en pipelines locales con llama.cpp para autocompletado o generacion de fragmentos, siempre con revision humana.
- Filtrado y reescritura de texto: tareas de resumen, parafraseo o clasificacion en lotes usando la cuantizacion Q2_K (3,1 GB) cuando el hardware es muy limitado y la calidad no es critica.
- Educacion y experimentacion: servir el modelo con Ollama o llama.cpp en un portatil con GPU integrada para practicar tecnicas de prompting y evaluacion de modelos.
- Evaluacion de cuantizaciones: comparar la degradacion de calidad entre Q2_K, Q4_K_M y Q8_0 sobre el mismo checkpoint para decidir el equilibrio tamano/calidad en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto):
  - Q2_K: ~3,1 GB de pesos; ~4 GB de VRAM total con contexto moderado.
  - Q4_K_M: ~4,8 GB de pesos; ~6-7 GB de VRAM total.
  - Q8_0: ~8,2 GB de pesos; ~9-10 GB de VRAM total.
  - f16: ~15,3 GB de pesos; ~16-17 GB de VRAM total.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q8_0; RTX 4090 para f16; A100/H100 para despliegues con mayor concurrencia o contexto largo.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en tarjetas de 8-12 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repo original en BF16 usa transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 (este, GGUF) | 7,6B | no disponible | other | GGUF | Variante abliterated, cuantizada por mradermacher |
| Qwen2.5-7B-Instruct (original) | 7,6B | no disponible | Qwen license | safetensors, GGUF | Modelo base sin modificacion de rechazo |
| OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 | 7,6B | no disponible | other | BF16 safetensors | Checkpoint original sin cuantizar |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo, lo que puede producir respuestas inapropiadas, inseguras o no alineadas en dominios sensibles; no es recomendable para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 7B; la cuantizacion agresiva (Q2_K, Q3_K_S) puede incrementar la incoherencia.
- La model card solo declara ingles como idioma; el soporte multilingue del base Qwen2.5 no se verifica en esta ficha.
- Licencia "other" que enlaza a la licencia de Qwen2.5-7B-Instruct; es imprescindible revisar las condiciones de uso comercial del modelo base antes de desplegar.
- El repositorio incluye unicamente cuantizaciones estaticas; para quants ponderados/imatrix hay que acudir al repositorio i1-GGUF del mismo autor.
- No se documentan garantias de calidad ni evaluaciones formales de la variante abliterated frente al original.
- El tamano del repo (68,1 GB) refleja la suma de todos los quants; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF
- Modelo base (checkpoint BF16): https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF
- Licencia del modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
