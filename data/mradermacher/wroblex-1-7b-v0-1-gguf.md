# mradermacher/Wroblex-1.7B-v0.1-GGUF

## Resumen

Wroblex-1.7B-v0.1-GGUF es un repositorio de cuantizaciones GGUF del modelo Wroblex-1.7B-v0.1, publicado por el usuario mradermacher el 20 de diciembre de 2026. El modelo base, desarrollado por FabrykaAI, es un modelo de lenguaje conversacional de 1.728.801.600 parametros orientado al dominio legal y con especial enfasis en polaco e ingles. La ficha corresponde al paquete de pesos cuantizados, no al modelo original.

El modelo base presenta etiquetas que lo vinculan a la familia tecnica "liquid" y "lfm3" (arquitectura Liquid Foundation Model), junto con las etiquetas "sft" (fine-tuning supervisado) y "custom_code", lo que indica que requiere codigo personalizado para su ejecucion. Su proposito es el procesamiento de lenguaje natural en ambito juridico, tareas conversacionales y generacion de texto en polaco e ingles.

La relevancia de este repositorio radica en que ofrece 12 variantes de cuantizacion GGUF desde Q2_K (0,9 GB) hasta f16 (3,6 GB), lo que permite ejecutar un modelo de 1,7B parametros en hardware de consumo y en entornos sin GPU dedicada mediante llama.cpp, Ollama u otros motores compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid LFM3 (etiquetas "liquid" y "lfm3"), requiere custom_code |
| Parametros totales | 1.728.801.600 (aprox. 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | lfm1.0 (etiquetada como "other" con license_name: lfm1.0) |
| Formato de pesos | GGUF (cuantizaciones de los pesos base en formato transformers/HF) |

## Arquitectura y entrenamiento

El modelo se etiqueta como "liquid" y "lfm3", lo que apunta a la familia de arquitecturas Liquid Foundation Models. La presencia de la etiqueta "custom_code" indica que la inferencia requiere codigo personalizado no integrado en transformers estandar. El repositorio es una cuantizacion estatica del modelo original FabrykaAI/Wroblex-1.7B-v0.1, con tamano de pesos de 1.728.801.600 parametros.

La etiqueta "sft" sugiere que el modelo ha pasado por una fase de fine-tuning supervisado sobre el modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La orientacion "legal" y "polish" en las etiquetas indica un enfoque en el dominio juridico polaco, aunque no se detalla el corpus utilizado. Los cuantizadores de mradermacher procesaron los tensores del modelo original en formato Hugging Face, sin generar cuantizaciones ponderadas ni imatrix segun indica la propia model card.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Procesamiento de lenguaje asociado al dominio legal (etiqueta "legal").
- Conversacion multi-turno (etiqueta "conversational").
- Inferencia local sobre hardware limitado gracias a las cuantizaciones GGUF de 0,9 a 3,6 GB.
- No se especifica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo vision en la informacion disponible.
- No se documenta capacidad de matematicas ni generacion de codigo.
- No se confirma compatibilidad con endpoints (la etiqueta "endpoints_compatible" aparece en los metadatos del Hub).

## Casos de uso

- Asistencia legal documental en polaco: el modelo puede redactar borradores de documentos o responder consultas sobre normativa polaca, dado su entrenamiento orientado al dominio legal y su enfoque en polaco.
- Atencion al cliente en polaco e ingles: gracias a su naturaleza conversacional, puede gestionar intercambios multi-turno en servicios de soporte, aunque el contexto disponible no se especifica.
- Despliegue en local para desarrollo: las cuantizaciones Q4_K_M (1,2 GB) permiten ejecutar el modelo en portatiles sin GPU mediante llama.cpp u Ollama para pruebas de prototipos.
- Generacion de contenido bilingue polaco-ingles: redaccion de textos, traduccion asistida o resumenes en ambos idiomas.
- Sistemas de preguntas y respuestas sobre corpus juridicos: si el dataset de SFT incluye textos legales, el modelo puede servir como base para sistemas de consulta documental.
- Integracion en pipelines de extraccion de informacion en polaco: procesamiento de formularios o textos legales en entornos con restricciones de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~0,9 GB, Q4_K_M ~1,2 GB, Q8_0 ~1,9 GB, f16 ~3,6 GB (tamanos de archivo; el consumo real depende del contexto y del motor).
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y en CPU con cuantizaciones Q2_K a Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF (formato del repositorio); el modelo base requiere custom_code para transformers.
- No se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | License | Disponibilidad |
|---|---|---|---|---|
| Wroblex-1.7B-v0.1 (GGUF) | 1,7B | no disponible | lfm1.0 | Hugging Face, 12 cuantizaciones GGUF |
| Modelos 1B-2B genericos (p. ej. Qwen2.5-1.5B) | ~1,5B | no disponible en esta ficha | Apache 2.0 (segun conocimiento general, no verificado aqui) | Hugging Face |
| Modelos polacos 1B-2B (p. ej. mT5 o Bielik mini) | variable | no disponible | variable | Hugging Face |

No hay datos de benchmarks ni comparativas proporcionadas por el autor en la informacion disponible.

## Limitaciones y advertencias

- Licencia lfm1.0 (etiquetada como "other"): deben revisarse los terminos del archivo LICENSE antes de uso comercial.
- Modelo cuantizado: las versiones Q2_K, Q3_K_* e IQ4_XS pueden degradar la calidad; la model card recomienda Q4_K_S/Q4_K_M como rapidas y Q8_0 como mejor calidad.
- No se han publicado cuantizaciones con imatrix, lo que puede afectar la calidad frente a cuantizaciones ponderadas.
- Riesgo de alucinacion inherente a modelos de 1,7B parametros, especialmente en el dominio legal donde los errores tienen consecuencias graves; se recomienda supervision humana.
- Cobertura linguistica limitada a polaco e ingles; sin informacion sobre otros idiomas.
- Contexto maximo no documentado, lo que dificulta planificar el uso en tareas de contexto largo.
- El modelo base requiere custom_code: no es compatible con transformers estandar sin codigo adicional, aunque las cuantizaciones GGUF pueden usarse en motores compatibles.
- Los benchmark no estan publicados, por lo que no hay evaluacion objetiva de rendimiento frente a alternativas.
- Datos de sesgo no disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wroblex-1.7B-v0.1-GGUF
- Modelo base: https://huggingface.co/FabrykaAI/Wroblex-1.7B-v0.1
- Pagina auxiliar de cuantizaciones: https://hf.tst.eu/model#Wroblex-1.7B-v0.1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora: https://www.nethype.de/
