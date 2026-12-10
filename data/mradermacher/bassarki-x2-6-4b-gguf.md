# mradermacher/Bassarki-X2.6-4B-GGUF

## Resumen

Bassarki-X2.6-4B-GGUF es la version cuantizada en formato GGUF del modelo nassimjp/Bassarki-X2.6-4B, un modelo de lenguaje de 4.112 millones de parametros (aproximadamente 4,1B) orientado principalmente al pashto y al ingles. La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF en Hugging Face, que distribuye el modelo en 11 variantes de cuantizacion distintas (desde Q2_K hasta f16) para facilitar su despliegue en hardware de gama baja y media mediante llama.cpp y herramientas compatibles.

El modelo base emplea la arquitectura Spark2_5 (segun los tags de la model card) y esta etiquetado como un modelo conversacional especializado en pashto (pashto_llm, pashto_ai). Con 4,1B de parametros, se situa en la categoria de modelos pequenos, lo que permite ejecucion en GPU de consumo con cuantizaciones agresivas. La licencia Apache 2.0 facilita su uso comercial sin restricciones significativas.

La relevancia actual de esta ficha radica en que cubre un nicho poco atendido: los modelos de calidad para pashto, un idioma con recursos limitados. La disponibilidad de cuantizaciones GGUF optimizadas permite a desarrolladores desplegar capacidades de generacion de texto en pashto en entornos con recursos modestos, algo poco habitual en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5 (segun tags de la model card) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | pashto (ps), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible sobre la arquitectura interna del modelo base es limitada. Los tags de la model card indican que se trata de una arquitectura denominada Spark2_5, aunque no se detalla si es un transformer denso convencional, una variante con atencion lineal o un hibrido. El numero de parametros (4,1B) y la etiqueta "unsloth" en los tags sugieren que el modelo base pudo haber sido entrenado o ajustado utilizando las herramientas de Unsloth, orientadas a fine-tuning eficiente en memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base (nassimjp/Bassarki-X2.6-4B) no ha sido incluida en la informacion proporcionada, por lo que estos datos deben considerarse no disponibles. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2), con cuantizacion de tensores de salida (output_tensor_quantised: 1) y conversion desde formato Hugging Face (convert_type: hf). No se han generado cuantizaciones ponderadas ni con imatrix para este modelo.

## Capacidades

- Generacion de texto conversacional en pashto e ingles, segun los idiomas declarados en la model card.
- Especializacion en pashto: el modelo esta etiquetado explicitamente como pashto_llm y pashto_ai, lo que indica un enfoque en este idioma de bajos recursos.
- Capacidad conversacional multi-turno (tag "conversational").
- Compatibilidad con text-generation-inference y transformers, segun los tags de la libreria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en pashto: el modelo puede gestionar conversaciones multi-turno en pashto, un idioma con escasa cobertura en modelos comerciales, adecuado para empresas que operan en Afganistan o con comunidades diaspora. Su tamano de 4,1B permite desplegarlo en infraestructura modesta.
- Traduccion pashto-ingles: dado que el modelo declara ambos idiomas, puede emplearse en tareas de traduccion asistida o generacion de contenido bilingue, con la ventaja de ejecutarse en local con cuantizaciones Q4_K_M de 2,7 GB.
- Generacion de contenido editorial en pashto: redaccion de articulos, resumenes o respuestas en pashto para medios digitales o instituciones educativas que necesitan producir contenido en este idioma sin depender de APIs propietarias.
- Despliegue en dispositivos de borde: con cuantizaciones Q2_K (1,9 GB) o Q3_K_S (2,0 GB), el modelo puede ejecutarse en GPUs de consumo con 4-6 GB de VRAM o incluso en CPU mediante llama.cpp, habilitando asistentes locales en entornos con conectividad limitada.
- Prototipado rapido de aplicaciones NLP en pashto: investigadores y desarrolladores pueden usar la version Q8_0 (4,5 GB) para evaluar rapidamente la calidad del modelo en tareas de generacion antes de invertir en infraestructura mayor.
- Fine-tuning posterior sobre dominio especifico: al estar disponible la licencia Apache 2.0 y el modelo base en safetensors, es posible realizar ajuste fino adicional sobre el modelo original y luego cuantizar de nuevo para despliegue.
- Educacion y preservacion linguistica: el modelo puede emplearse en herramientas de aprendizaje de pashto o en la generacion de material didactico, aprovechando su especializacion en este idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (1,9 GB): aproximadamente 2,5-3 GB de VRAM incluyendo overhead.
  - Q3_K_S (2,0 GB): aproximadamente 2,5-3 GB.
  - Q4_K_M (2,7 GB): aproximadamente 3,5-4 GB, recomendado para equilibrio calidad/rendimiento.
  - Q5_K_M (3,1 GB): aproximadamente 4-4,5 GB.
  - Q6_K (3,5 GB): aproximadamente 4,5-5 GB.
  - Q8_0 (4,5 GB): aproximadamente 5,5-6 GB.
  - f16 (8,3 GB): aproximadamente 9-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; GPUs con 6-8 GB (RTX 3050, RTX 2060) para cuantizaciones Q2-Q4.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas para cuantizaciones Q4 y superiores; las cuantizaciones Q2/Q3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Tambien compatible con text-generation-inference segun los tags, aunque TGI suele preferir safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B en Q4_K_M sobre una RTX 4090, cabria esperar decenas de tokens por segundo, pero no se han publicado mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bassarki-X2.6-4B-GGUF | 4,1B | no disponible | ps, en | Apache 2.0 | GGUF |
| Qwen2.5-3B | 3,1B | 32K | multilingue (incluye en, no ps) | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B | 3,2B | 128K | multilingue (no ps) | Llama 3.2 Community | safetensors, GGUF |
| Gemma-2-2B | 2,6B | 8K | multilingue (no ps) | Gemma Terms | safetensors, GGUF |

La comparativa con modelos de proposito general resulta limitada porque ninguno de los alternativos declara soporte para pashto. La principal ventaja competitiva de Bassarki-X2.6-4B es su especializacion en pashto, un nicho que los modelos generalistas no cubren. En cuanto a rendimiento bruto en tareas generales, no hay datos de benchmarks que permitan comparar objetivamente. La licencia Apache 2.0 es mas permisiva que la de Llama 3.2 o Gemma 2 para uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. Al ser un modelo entrenado probablemente con datos de pashto, puede reflejar sesgos culturales o regionales del corpus utilizado.
- Riesgo de alucinacion: inherente a los modelos de 4B de parametros; la capacidad reducida aumenta la probabilidad de generar informacion incorrecta, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a pashto e ingles, sin cobertura declarada de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda verificar la licencia del modelo base (nassimjp/Bassarki-X2.6-4B) por si hubiera condiciones adicionales no reflejadas en la informacion disponible.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas ni imatrix disponibles para este modelo, lo que puede suponer una ligera perdida de calidad frente a cuantizaciones optimizadas.
- Ausencia de datos de benchmarks: no es posible validar el rendimiento real del modelo en tareas estandar, lo que incrementa el riesgo de adoptarlo en produccion sin evaluacion previa.
- Modelo base con poca documentacion: la model card del modelo original no esta incluida, por lo que se desconoce el proceso de entrenamiento, los datos utilizados y las limitaciones declaradas por el autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bassarki-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/nassimjp/Bassarki-X2.6-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Bassarki-X2.6-4B-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
