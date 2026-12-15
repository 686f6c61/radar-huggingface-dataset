# mradermacher/LiveDeck-27B-SFT-i1-GGUF

## Resumen

LiveDeck-27B-SFT-i1-GGUF es una colección de cuantizaciones GGUF (generadas con imatrix) del modelo LiveDeck-27B-SFT, un modelo de lenguaje de 27.320.697.856 parámetros (~27,3B) orientado a agentes, uso de herramientas y generación de presentaciones. El modelo original lo desarrolla NJURuizeMa y las cuantizaciones las publica mradermacher, un autor habitual en el ecosistema de cuantización GGUF para llama.cpp. El repositorio se publicó el 12 de diciembre de 2026 y acumula 4194 descargas.

El modelo está etiquetado como `qwen3_5`, lo que sugiere que deriva de la familia Qwen 3.5, y ha pasado por un ajuste supervisado (SFT) sobre el modelo base. La model card indica que es un modelo de visión, por lo que los archivos mmproj (proyección multimodal) se distribuyen en el repositorio estático complementario. Su licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

Es relevante porque ofrece una alternativa cuantizada, ejecutable localmente con llama.cpp y compatible con endpoints, para tareas de agentes con tool calling y creación de presentaciones, con un abanico muy amplio de niveles de cuantización (desde IQ1_S de 8,3 GB hasta Q6_K de 22,7 GB) que permiten ajustar el compromiso entre calidad y recursos de hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5; detalles específicos no disponibles) |
| Parámetros totales | 27.320.697.856 (~27,3B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix i1); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia `qwen3_5` y que ha recibido un ajuste supervisado (SFT) sobre el modelo base NJURuizeMa/LiveDeck-27B-SFT. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

Las cuantizaciones publicadas son de tipo imatrix (i1), generadas con matrices de importancia para mejorar la calidad respecto a cuantizaciones estáticas equivalentes. El repositorio incluye el archivo `.imatrix.gguf` (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Al tratarse de un modelo de visión, los archivos mmproj necesarios para el procesamiento multimodal se encuentran en el repositorio estático `mradermacher/LiveDeck-27B-SFT-GGUF`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Soporte de agentes y flujos multi-paso (etiquetas `agent` y `tool-use` en la model card).
- Uso de herramientas / function calling, orientado a la automatización de tareas.
- Generación de presentaciones (etiqueta `presentations`), presumiblemente con estructura de diapositivas y contenido.
- Capacidades de visión: el modelo se declara como modelo de visión y requiere archivos mmproj para el procesamiento de imágenes.
- Modo conversacional (`conversational` en los tags).
- Compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Generación automatizada de presentaciones: el modelo puede producir el contenido estructurado de diapositivas a partir de una descripción o de un documento de entrada, aprovechando su especialización declarada en `presentations`.
- Agentes de automatización con tool calling: puede integrarse en flujos donde el modelo decide qué herramienta invocar (búsqueda, cálculo, APIs internas), gracias a su entrenamiento en `tool-use` y `agent`.
- Asistentes conversacionales multilingües (inglés/chino): adecuado para atención al cliente o soporte interno en organizaciones que operan en ambos idiomas.
- Análisis de documentos con imágenes: al ser un modelo de visión, puede extraer información de capturas, diagramas o documentos escaneados para resumirlos o convertirlos en contenido estructurado.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,3 GB) o Q5_K_M (19,9 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en servidores modestos con llama.cpp.
- Prototipado de pipelines de agentes en entornos sin acceso a la nube: la licencia Apache 2.0 y el formato GGUF facilitan el despliegue on-premise para pruebas y desarrollo.
- Generación de borradores de contenido estructurado: creación de esquemas, guiones o material de formación a partir de instrucciones en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del archivo GGUF, más overhead de contexto y KV cache):
  - IQ1_S: ~8,3 GB
  - IQ2_M: ~11,0 GB
  - IQ3_M: ~13,1 GB
  - Q4_K_S: ~16,0 GB
  - Q4_K_M: ~17,3 GB (recomendada por el autor)
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~22,7 GB
- GPU recomendadas: no disponible de forma explícita; por tamaño, las cuantizaciones Q4_K_M y superiores encajan en GPUs de 24 GB (RTX 4090, A10, L4), mientras que las cuantizaciones bajas (IQ2/IQ3) caben en GPUs de 12-16 GB.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ2 a Q4 en GPUs de 12-24 GB; las cuantizaciones Q5/Q6 requieren 24 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiveDeck-27B-SFT-i1-GGUF | ~27,3B | No disponible | Apache 2.0 | GGUF (imatrix) | Especializado en agentes, tool-use y presentaciones; visión |
| Modelo base NJURuizeMa/LiveDeck-27B-SFT | ~27,3B | No disponible | Apache 2.0 | transformers/safetensors | Versión sin cuantizar del mismo modelo |
| mradermacher/LiveDeck-27B-SFT-GGUF | ~27,3B | No disponible | Apache 2.0 | GGUF (estático) | Cuantizaciones estáticas del mismo modelo; incluye mmproj |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta; como todo modelo de lenguaje, existe riesgo en tareas factuales, especialmente en contextos de visión o tool calling.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; no hay datos sobre el español ni sobre la longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original (NJURuizeMa/LiveDeck-27B-SFT) por si añade restricciones adicionales.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, Q2_K_S) tienen calidad degradada según las notas del propio autor; para producción se recomienda Q4_K_M o superior.
- Al ser un modelo de visión, el uso multimodal requiere descargar los archivos mmproj del repositorio estático complementario; sin ellos, solo funcionará la parte de texto.
- El tamaño total del repositorio (316,2 GB) refleja la suma de todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/LiveDeck-27B-SFT-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/LiveDeck-27B-SFT-GGUF
- Modelo base: https://huggingface.co/NJURuizeMa/LiveDeck-27B-SFT
- Página de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#LiveDeck-27B-SFT-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
