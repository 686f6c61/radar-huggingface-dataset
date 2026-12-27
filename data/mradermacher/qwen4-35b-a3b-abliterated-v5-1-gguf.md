# mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-v5.1-GGUF es la publicacion en formato GGUF de las cuantizaciones estaticas del modelo Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1, un modelo de tipo mixture-of-experts (MoE) derivado de la familia Qwen4 y modificado mediante tecnicas de "abliteration" para retirar los mecanismos de rechazo del modelo original. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF en el ecosistema llama.cpp, y el repositorio se publico el 24 de diciembre de 2026 con licencia Apache 2.0.

La relevancia de esta ficha radica en que ofrece una variante sin censura, etiquetada como "uncensored" y "abliterated", de un modelo MoE de gran tamano con soporte declarado de razonamiento, codigo, depuracion, uso de herramientas y agentes. El repositorio incluye 12 cuantizaciones GGUF estaticas (desde Q2_K hasta Q8_0) mas dos ficheros mmproj para modalidad multimodal, lo que permite ejecutar el modelo en hardware de consumo con llama.cpp u Ollama sin necesidad de GPUs de datacenter.

Conviene senalar que la informacion disponible procede casi exclusivamente de los metadatos del Hub y de la model card del cuantizador; no se aportan datos sobre arquitectura interna, numero de tokens de entrenamiento, longitud de contexto efectiva ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), segun etiqueta "moe"; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub, pesos completos) |
| Parametros activos | 3B segun la nomenclatura "35B-A3B"; confirmacion no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y mmproj f16 |
| Idiomas soportados | ingles, chino y multilingue (etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 56,4 mil millones de parametros totales con aproximadamente 3 mil millones de parametros activos por token, segun la convencion de nomenclatura "35B-A3B" y los metadatos del Hub. La model card del cuantizador no detalla la arquitectura mas alla de las etiquetas "moe", "full-thinking", "full-rank", "long-context" y "qwen4", ni especifica numero de expertos, dimensiones de capas o mecanismo de atencion.

Las etiquetas de la model card indican que el modelo base se ha entrenado o ajustado con tecnicas como DR-GRPO, OPSD y "canary-nullspace", y que se ha sometido a un proceso de abliteration para eliminar la tendencia a rechazar peticiones. No se proporciona informacion sobre la composicion del dataset, el volumen de tokens de entrenamiento, el uso de RLHF/DPO ni detalles sobre la metodologia concreta de abliteration. Tampoco se confirma si la etiqueta "full-thinking" implica un modo de razonamiento explicito con etiquetas think.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue declarado.
- Razonamiento y modo "full-thinking", segun las etiquetas de la model card.
- Generacion de codigo y depuracion ("coding", "debugging").
- Razonamiento matematico de competicion, segun la etiqueta "olympiad".
- Uso de herramientas y function calling ("tool-calling").
- Operacion en flujos de agentes y razonamiento multi-paso ("agent").
- Soporte multimodal mediante los ficheros mmproj incluidos en el repositorio.
- Respuestas sin censura por el proceso de abliteration aplicado al modelo base.
- Contexto largo, segun la etiqueta "long-context", sin cifra concreta publicada.

## Casos de uso

- Asistentes de codigo sin filtros: el modelo permite generar y depurar codigo en lenguajes diversos sin rechazos por contenido sensible, util para entornos internos de desarrollo donde se manejan payloads de seguridad o pruebas de penetracion.
- Investigacion en seguridad y red team: la version abliterada facilita la generacion de prompts adversariales y contenido de prueba que los modelos censurados bloquean, lo que resulta util para evaluar defensas.
- Depuracion automatizada en pipelines de CI/CD: con soporte de tool calling, el modelo puede invocarse desde scripts que analizan logs de fallo y proponen parches dentro de un flujo de integracion continua.
- Agentes autonomos multi-paso: la combinacion de tool calling y razonamiento prolongado permite orquestar tareas como consulta a APIs, extraccion de datos y generacion de informes en cadena.
- Generacion de codigo en produccion con restricciones de hardware: al ser MoE con unos 3B parametros activos, las cuantizaciones Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB) pueden ejecutarse en estaciones de trabajo con una unica GPU de gran memoria, manteniendo latencia de un modelo mucho menor.
- Atencion al cliente y soporte tecnico multilingue: el soporte de ingles, chino y multilingue permite gestionar conversaciones multi-turno en mercados internacionales sin necesidad de politicas de rechazo que interrumpan el flujo.
- Razonamiento matematico y tutorizacion: la etiqueta "olympiad" sugiere capacidad para resolver problemas matematicos complejos, aplicable a plataformas educativas o generacion de problemas con solucion verificable.
- Procesamiento multimodal: los ficheros mmproj habilitan el uso del modelo para tareas de vision junto con texto, como descripcion de imagenes o extraccion de informacion de documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos mas overhead de contexto, aproximado):
  - Q2_K: 25,7 GB de pesos; requiere al menos ~30 GB de VRAM o descarga a RAM.
  - Q3_K_M: 29,6 GB; requiere ~34 GB.
  - IQ4_XS: 31,8 GB; requiere ~36 GB.
  - Q4_K_M: 36,7 GB; recomendado para GPUs de 48 GB (A6000, L40, RTX 6000 Ada).
  - Q5_K_M: 41,6 GB; requiere ~46 GB, encaja en una A100 80 GB o dos RTX 4090.
  - Q8_0: 60,4 GB; requiere ~65 GB, encaja en A100/H100 de 80 GB.
- GPUs recomendadas: A100 80 GB, H100 80 GB o L40S para las cuantizaciones altas; RTX 4090 24 GB solo puede ejecutar el modelo con descarga parcial a RAM (offload) o cuantizaciones Q2/Q3 con contexto reducido.
- En GPU de consumo: no cabe completo en una RTX 4090 por el tamano de pesos; si es viable en configuraciones con dos RTX 4090 (48 GB) para Q4_K_M o en Mac con memoria unificada de 48-64 GB mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio cita compatibilidad con "endpoints_compatible". Para safetensors (modelo base), vLLM o TGI.
- Latencia y throughput: no disponibles; aunque al ser MoE con ~3B activos la latencia esperada es sustancialmente menor que un denso de 56B, no hay cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v5.1-GGUF | 56,4B totales / ~3B activos | no disponible (etiqueta long-context) | Apache 2.0 | GGUF | Hugging Face |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1 | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face (modelo base) |
| Modelos Qwen4 originales (no abliterados) | no disponible | no disponible | Apache 2.0 (segun familia Qwen) | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada para establecer diferencias de calidad frente a alternativas abliteradas o al modelo original.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo, lo que aumenta el riesgo de generar contenido danino, ilegal o no alineado con politicas de uso; no es recomendable desplegarlo en cara al publico sin capas de moderacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- No se confirma la longitud de contexto efectiva ni el soporte real de contextos largos pese a la etiqueta "long-context".
- El soporte multilingue se declara en ingles, chino y "multilingual", pero no hay evaluaciones por idioma publicadas; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad del modelo abliterado para aplicaciones en produccion.
- El modelo base y las cuantizaciones se publicaron el 24 de diciembre de 2026, por lo que el ecosistema de herramientas y evaluaciones comunitarias es todavia escaso (el repositorio registra 9616 descargas y 1 "like").
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; para uso profesional se recomienda Q4_K_M o superior.
- La ausencia de datos de benchmarks impide verificar las capacidades declaradas (olympiad, debugging, agentes) de forma cuantitativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-GGUF
- Modelo base: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Abliterated-v5.1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- FAQ y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
