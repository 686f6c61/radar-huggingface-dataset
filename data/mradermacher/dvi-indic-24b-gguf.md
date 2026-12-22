# mradermacher/Dvi-Indic-24B-GGUF

## Resumen

Dvi-Indic-24B-GGUF es la version cuantizada en formato GGUF del modelo Dvi-Indic-24B, desarrollado originalmente por Clobax-Creator y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 23.570 millones de parametros, etiquetado como basado en Mistral, orientado al razonamiento y con soporte multilingue centrado en idiomas indicos (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayo, punyabi, oriya) ademas del ingles. La licencia es Apache 2.0.

Este repositorio no contiene el modelo original, sino las cuantizaciones GGUF estaticas generadas a partir del modelo base Clobax-Creator/Dvi-Indic-24B, distribuido en formato safetensors/bf16. El objetivo de estas cuantizaciones es reducir el peso en disco y la VRAM necesaria para inferencia en GPUs de consumo y servidores, ofreciendo desde Q2_K (9,0 GB) hasta Q8_0 (25,2 GB), lo que permite ejecutar un modelo de ~23,6B en hardware muy diverso.

La relevancia actual de este modelo radica en su combinacion de tamano medio-grande, cobertura de diez idiomas indicos y etiquetado como modelo de "reasoning", ademas de una licencia permisiva (Apache 2.0) que facilita su uso comercial y su despliegue con herramientas como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como Mistral en los tags; detalles de capas/atencion no disponibles) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, or |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo base Clobax-Creator/Dvi-Indic-24B esta etiquetado con el tag "mistral", lo que sugiere una arquitectura de tipo transformer decoder-only derivada o inspirada en la familia Mistral, con aproximadamente 23,57 mil millones de parametros. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea tecnicas como sliding window attention o GQA.

Tampoco se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o SFT. Los tags indican "reasoning" y "multilingual", lo que sugiere que el modelo fue ajustado para tareas de razonamiento y con cobertura de idiomas indicos, pero no se ofrecen detalles tecnicos del proceso. Esta ficha corresponde a la conversion GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin informacion sobre cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles y diez idiomas indicos (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayo, punyabi, oriya).
- Razonamiento y resolucion de problemas, segun el tag "reasoning" del modelo.
- Capacidades multilingues con enfasis en el subcontinente indio.
- Uso conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en servicios de inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el tag "reasoning" sugiere cierta capacidad, pero no hay confirmacion.
- Capacidades de vision o audio: no disponibles.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue en India: el modelo cubre once idiomas, por lo que puede gestionar conversaciones multi-turno con usuarios que alternan entre ingles e idiomas regionales (hindi, tamil, telugu, etc.), algo habitual en mercados como el indio.
- Traduccion y localizacion de contenidos: puede traducir documentacion, interfases o contenidos de marketing entre ingles y los diez idiomas indicos soportados, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y coste.
- Asistentes de codigo y soporte tecnico en ingles: al estar etiquetado como Mistral y soportar ingles, es adecuado para generacion de codigo y explicaciones tecnicas, aunque no hay benchmarks publicados que lo confirmen.
- Chatbots de bajo coste en GPUs de consumo: las cuantizaciones Q4_K_S (13,6 GB) y Q4_K_M (14,4 GB) permiten ejecutar el modelo en GPUs de 16-24 GB VRAM con llama.cpp u Ollama, habilitando prototipos y despliegues locales.
- Procesamiento de documentos en idiomas indicos: extraccion de informacion, resumenes y clasificacion de textos en hindi, bengali, tamil, etc., aprovechando la cobertura linguistica del modelo.
- Razonamiento asistido en entornos educativos o de investigacion: el tag "reasoning" sugiere su uso para resolver problemas paso a paso, aunque la ausencia de benchmarks obliga a validar su rendimiento en el caso concreto.
- Despliegue en servidores con endpoints compatibles: el tag "endpoints_compatible" facilita integrarlo en plataformas de inferencia gestionada o en arquitecturas tipo API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (el peso en disco es una aproximacion razonable del uso de VRAM, mas overhead de contexto):
  - Q2_K: ~9,0 GB de pesos; ~10-12 GB de VRAM con contexto moderado.
  - Q3_K_S: ~10,5 GB; ~11-13 GB de VRAM.
  - Q3_K_M: ~11,6 GB; ~12-14 GB de VRAM.
  - Q3_K_L: ~12,5 GB; ~13-15 GB de VRAM.
  - IQ4_XS: ~13,0 GB; ~14-16 GB de VRAM.
  - Q4_K_S: ~13,6 GB; ~14-16 GB de VRAM.
  - Q4_K_M: ~14,4 GB; ~15-17 GB de VRAM.
  - Q5_K_S: ~16,4 GB; ~17-19 GB de VRAM.
  - Q5_K_M: ~16,9 GB; ~18-20 GB de VRAM.
  - Q6_K: ~19,4 GB; ~20-22 GB de VRAM.
  - Q8_0: ~25,2 GB; ~26-28 GB de VRAM.
- GPUs recomendadas: para cuantizaciones Q4/Q5, GPUs de 24 GB como RTX 3090, RTX 4090, A10G o L4 resultan adecuadas; para Q6_K y Q8_0 se recomienda A100 40GB, H100 o GPUs de 32-48 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con cuantizaciones Q2_K a Q3_K_L (con posible offload a CPU).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (bf16 completo requeriria ~47 GB de pesos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Las cuantizaciones Q4_K_S y Q4_K_M estan marcadas en la model card como "fast, recommended"; Q8_0 como "fast, best quality"; Q6_K como "very good quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Dvi-Indic-24B-GGUF (este) | ~23,6B | no disponible | en + 10 indicos | apache-2.0 | GGUF | Cuantizaciones Q2_K a Q8_0 |
| Modelo base Clobax-Creator/Dvi-Indic-24B | ~23,6B | no disponible | en + 10 indicos | apache-2.0 | safetensors/bf16 | Version sin cuantizar |
| Mistral Small 24B (referencia de familia) | ~24B | no disponible en esta ficha | principalmente europeo/ingles | Apache 2.0 (segun familia Mistral) | safetensors/GGUF | Solo como referencia de tamano; no hay datos de comparacion en la informacion disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables especificos para idiomas indicos en la informacion proporcionada, por lo que la comparativa se limita a senalar el modelo base y la referencia de familia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado sobre datos multilingues, es previsible que presente sesgos culturales y linguisticos, pero no hay evidencia publicada.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no puede evaluarse su fiabilidad en tareas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas. Aunque cubre diez idiomas indicos, no se especifica el nivel de competencia por idioma ni el equilibrio de datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no obstante, la licencia del modelo base debe verificarse en su repositorio original.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; la model card advierte que Q3_K_M es de "lower quality". Se recomienda Q4_K_M o superior para produccion. No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion. El repositorio ocupa 161,4 GB en total por incluir todas las cuantizaciones, por lo que conviene descargar solo el archivo necesario. La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de likes (1) sugieren un modelo poco validado por la comunidad; se recomienda evaluacion propia antes de adoptarlo. El pipeline no esta disponible en los metadatos de Hugging Face.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dvi-Indic-24B-GGUF
- Modelo base: https://huggingface.co/Clobax-Creator/Dvi-Indic-24B
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Dvi-Indic-24B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
