# mradermacher/MechVL-4B-SFT-GGUF

## Resumen
MechVL-4B-SFT-GGUF es la version cuantizada en formato GGUF del modelo multimodal MechVL-4B-SFT, desarrollado por el usuario XiaofengAlg y cuantizado por mradermacher. Se trata de un modelo vision-language de 4.022 millones de parametros (aproximadamente 4B) especializado en la comprension de dibujos mecanicos y planos de ingenieria, con soporte para tareas de VQA (visual question answering) sobre documentacion tecnica. La arquitectura se basa en Qwen3-VL, segun las etiquetas del repositorio, y fue ajustado mediante supervised fine-tuning sobre el dataset MechVQA.

La relevancia de este modelo radica en su especializacion vertical: frente a modelos generalistas, MechVL-4B-SFT esta orientado a interpretar planos tecnicos, simbolos de ingenieria y anotaciones mecanicas, un nicho con poca cobertura en modelos open source. El paquete GGUF incluye el proyector multimodal (mmproj) necesario para el procesamiento de imagenes, lo que facilita su despliegue en entornos locales con llama.cpp y herramientas compatibles.

La ficha se centra en la version GGUF publicada por mradermacher, que ofrece cuantizaciones desde Q2_K hasta f16, con licencia Apache 2.0 y soporte para chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3-VL (transformer multimodal con proyector visual) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) y safetensors en el modelo base |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura vision-language basada en Qwen3-VL, compuesta por un encoder visual y un modelo de lenguaje con un proyector multimodal que alinea las representaciones de imagen con el espacio de tokens del LLM. El modelo base fue sometido a supervised fine-tuning (SFT) sobre el dataset MechVQA, orientado a tareas de comprension de dibujos mecanicos y planos de ingenieria. Las etiquetas del repositorio indican que el trabajo esta asociado a una publicacion con identificador arXiv:2605.30794 y a ICML 2026.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de fases de RLHF o DPO. La cuantizacion GGUF fue realizada por mradermacher en version estatica (quantize_version 2, output_tensor_quantised 1), e incluye archivos separados para el proyector multimodal (mmproj), necesarios para el procesamiento de imagenes en llama.cpp. No se ofrecen cuantizaciones con imatrix en el momento de la publicacion.

## Capacidades
- Comprension de imagenes de dibujos mecanicos y planos de ingenieria (vision-language).
- Visual question answering (VQA) especializado en dominio mecanico (MechVQA).
- Generacion de texto en chino e ingles.
- Razonamiento sobre documentacion tecnica y simbolos de ingenieria.
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Interpretacion de planos mecanicos en entornos de fabricacion: el modelo puede responder preguntas sobre cotas, tolerancias y simbolos presentes en un plano escaneado, facilitando la revision por parte de operarios sin formacion avanzada en lectura de planos.
- Asistencia en documentacion tecnica: integrado en un visor de PDF o imagenes, permite consultar especificaciones de piezas y conjuntos mecanicos mediante preguntas en lenguaje natural en chino o ingles.
- Control de calidad visual en linea de produccion: el modelo puede comparar imagenes de piezas con planos de referencia y responder si ciertos elementos clave estan presentes, como apoyo a inspecciones manuales.
- Formacion tecnica interactiva: como tutor que responde preguntas sobre diagramas de ingenieria, ayudando a estudiantes a identificar componentes y anotaciones en planos.
- Extraccion estructurada de informacion de planos: en pipelines de digitalizacion, el modelo puede generar descripciones textuales de vistas, secciones y simbolos para indexar documentacion heredada.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de 4B en GGUF, puede ejecutarse en estaciones de trabajo sin conexion a internet, procesando planos confidenciales sin enviar datos a la nube.
- Integracion en asistentes de ingenieria: como componente de un chatbot interno que responde dudas sobre planos y especificaciones almacenados en un repositorio documental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 2,5 GB (Q4_K_S) y 4,4 GB (Q8_0) para los pesos del LLM, mas 0,6-0,9 GB del proyector multimodal (mmproj). La cuantizacion f16 requiere aproximadamente 8,2 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con el proyector incluido; para Q8_0 se recomienda al menos 8 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8-16 GB), RTX 4070 o superiores. En GPUs con 6 GB puede funcionar con cuantizaciones Q3 o Q4 y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, llama-cpp-python y servidores compatibles con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de la version sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MechVL-4B-SFT-GGUF | 4B | No disponible | Dibujos mecanicos / VQA tecnica | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-VL (base) | Variable (segun variante) | No disponible | Vision-language generalista | Segun variante | Hugging Face |
| Modelos VQA genericos de 4B | 3-4B | Variable | VQA generalista | Variable | Hugging Face |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. La principal diferencia de MechVL-4B-SFT frente a modelos VQA generalistas es su ajuste especifico sobre MechVQA para el dominio de dibujos mecanicos.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre un dataset de dominio tecnico, puede presentar sesgos hacia terminologia y convenciones de ingenieria de la region de origen del dataset.
- Riesgo de alucinacion: como modelo de 4B, puede generar descripciones incorrectas de simbolos o cotas en planos complejos; se recomienda validacion humana en aplicaciones criticas.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; no hay informacion sobre la longitud de contexto soportada, lo que limita el procesamiento de planos con muchas anotaciones o conversaciones largas.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero el dataset MechVQA asociado incluye un campo de acceso restringido (extra_gated_fields con Company/Organization y Country) y una clausula de uso que prohibe experimentos que causen dano a sujetos humanos; conviene revisar los terminos del dataset antes de usos derivados.
- Caveats para produccion: las cuantizaciones Q2_K y Q3 pueden degradar significativamente la precision en tareas de lectura de planos; se recomienda Q4_K_M o superior. La ausencia de cuantizaciones imatrix limita las opciones de calidad intermedia. No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/MechVL-4B-SFT-GGUF
- Modelo base: https://huggingface.co/XiaofengAlg/MechVL-4B-SFT
- Dataset MechVQA: https://huggingface.co/datasets/XiaofengAlg/MechVQA
- Pagina de conveniencia del autor: https://hf.tst.eu/model#MechVL-4B-SFT-GGUF
- Articulo referenciado: arXiv:2605.30794
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
