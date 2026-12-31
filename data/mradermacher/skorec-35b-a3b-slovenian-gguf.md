# mradermacher/Skorec-35B-A3B-Slovenian-GGUF

## Resumen

Skorec-35B-A3B-Slovenian-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Skorec-35B-A3B-Slovenian, publicado por el usuario mradermacher a partir del modelo base MediaAtlas/Skorec-35B-A3B-Slovenian. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros nominales (56.376.690.560 parametros totales segun los metadatos del Hub) y aproximadamente 3.000 millones de parametros activos por token, orientado a razonamiento, tool calling y uso como agente, con soporte principal para esloveno (sl) e ingles (en).

El modelo resulta relevante porque combina una arquitectura MoE de gran capacidad total con un coste de inferencia reducido (solo una fraccion de los parametros se activa en cada paso), y porque el esloveno es un idioma con pocos modelos abiertos de calidad comparable. La publicacion de cuantizaciones GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas derivadas, algo impracticable con los pesos en precision completa.

El repositorio ocupa 413 GB e incluye 13 variantes de cuantizacion estaticas (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB) mas dos ficheros mmproj (f16 y Q8_0) que actuan como suplemento multimodal. La licencia es Apache 2.0. El pipeline no esta disponible en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el nombre indica 35B) |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del nombre del modelo; valor exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | Esloveno (sl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |
| Tamano del repositorio | 413,0 GB |
| Cuantizador | mradermacher |
| Modelo base | MediaAtlas/Skorec-35B-A3B-Slovenian |

## Arquitectura y entrenamiento

La arquitectura es Mixture of Experts (MoE) segun las etiquetas del repositorio. El nombre del modelo (35B-A3B) indica un modelo con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque los metadatos del Hub registran 56.376.690.560 parametros totales, una discrepancia que la informacion disponible no permite resolver. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de expertos ni mecanismo de enrutamiento.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas. Las etiquetas del modelo indican que esta orientado a reasoning, tool-calling y agent, y que incluye un suplemento multimodal (ficheros mmproj), lo que sugiere capacidad de vision, aunque no se detalla la arquitectura del componente visual. Las cuantizaciones son estaticas (no se han publicado cuantizaciones ponderadas/imatrix en el momento de la captura).

## Capacidades

- Generacion de texto conversacional en esloveno e ingles.
- Razonamiento (etiqueta "reasoning" en el repositorio; no se detalla si usa etiquetas think).
- Tool calling / function calling (etiqueta "tool-calling").
- Uso como agente y razonamiento multi-paso (etiqueta "agent").
- Capacidad multimodal: el repositorio incluye ficheros mmproj-f16 (1,0 GB) y mmproj-Q8_0 (0,7 GB), lo que indica soporte de entrada visual cuando se usan junto con el GGUF principal en runtimes compatibles.
- Capacidades multilingues limitadas a esloveno e ingles segun los metadatos.
- No se dispone de informacion sobre capacidades de codigo, matematicas o audio.

## Casos de uso

- Atencion al cliente en esloveno: el modelo puede gestionar conversaciones multi-turno en esloveno e ingles, un caso poco cubierto por modelos abiertos; la longitud de contexto no esta disponible, por lo que habria que validar el limite real en produccion.
- Agentes con tool calling: gracias a la etiqueta "agent" y "tool-calling", puede integrarse en flujos que requieran invocar APIs o funciones externas, por ejemplo asistentes de reservas o consulta de datos.
- Analisis de documentos con imagenes: los ficheros mmproj permiten usar el modelo con entrada visual en runtimes como llama.cpp, por ejemplo para extraer informacion de capturas o formularios.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en equipos con 48 GB de VRAM o en configuraciones con RAM del sistema suficiente, algo inviable con pesos completos.
- Procesamiento de texto en esloveno a escala: para clasificacion, resumen o generacion en esloveno en entornos con recursos limitados, usando Q3_K_M (29,6 GB) o IQ4_XS (31,8 GB) con la perdida de calidad asociada.
- Razonamiento multi-paso en entornos de investigacion: la arquitectura MoE con ~3B activos reduce el coste por token frente a un modelo denso de 35B, adecuado para experimentos con presupuesto de computo ajustado.
- Integracion en pipelines de CI/CD para revision de texto o generacion de documentacion en esloveno, siempre que se valide la calidad de la cuantizacion elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB; Q3_K_M: 29,6 GB; Q3_K_L: 31,0 GB
  - IQ4_XS: 31,8 GB
  - Q4_K_S: 35,3 GB; Q4_K_M: 36,7 GB
  - Q5_K_S: 40,8 GB; Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
  - Suplemento multimodal: mmproj-Q8_0 0,7 GB; mmproj-f16 1,0 GB
- GPU recomendadas: no hay datos especificos del autor. Por tamano, Q4_K_M (36,7 GB) encaja en una A100 40GB o en dos RTX 4090 de 24 GB; Q8_0 (60,4 GB) requiere A100 80GB, H100 o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en ninguna cuantizacion; las variantes Q2_K (25,7 GB) y Q3_K_S (27,9 GB) quedan cerca pero superan 24 GB, por lo que requeririan offload parcial a RAM o GPUs con 32 GB o mas (por ejemplo RTX 5090).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) por el formato GGUF; el modelo base en transformers puede servirse con vLLM o TGI, pero no se ha confirmado compatibilidad especifica.
- Latencia y throughput: no disponibles. La arquitectura MoE con ~3B activos sugiere throughput superior a un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de MoE abiertos de ~30-60B totales con pocos parametros activos, pero no se dispone de cifras para comparar con alternativas concretas.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skorec-35B-A3B-Slovenian (GGUF) | 56,4B (metadatos) | ~3B | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar especializado en esloveno e ingles, el rendimiento en otros idiomas sera previsiblemente pobre.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de contexto e idioma: solo esloveno e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base MediaAtlas/Skorec-35B-A3B-Slovenian, ya que la cuantizacion hereda sus obligaciones.
- Discrepancia de parametros: el nombre indica 35B pero los metadatos registran 56,4B; verificar antes de dimensionar hardware.
- Cuantizaciones de baja precision (Q2_K, Q3_K_M marcada como "lower quality") degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- Las cuantizaciones son estaticas; no habia cuantizaciones ponderadas/imatrix publicadas en el momento de la captura, lo que puede afectar la calidad respecto a versiones imatrix.
- El repositorio no tiene descargas ni likes registrados y el pipeline no esta disponible; el soporte y mantenimiento no estan garantizados.
- El uso multimodal requiere cargar los ficheros mmproj junto al GGUF principal en un runtime compatible; no todos los clientes lo soportan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Skorec-35B-A3B-Slovenian-GGUF
- Modelo base: https://huggingface.co/MediaAtlas/Skorec-35B-A3B-Slovenian
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Skorec-35B-A3B-Slovenian-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
