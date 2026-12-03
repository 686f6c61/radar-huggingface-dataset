# mradermacher/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado por Thinking Machines, distribuido en formato GGUF por el usuario mradermacher. Se trata de un modelo con arquitectura Mixture of Experts (MoE) y 26.070.385.152 parámetros totales (aproximadamente 26 mil millones), diseñado para tareas conversacionales y de comprensión conjunta de imagen y texto. La licencia Apache 2.0 facilita su adopción tanto en entornos de investigación como comerciales.

La relevancia de esta ficha radica en que el repositorio GGUF de mradermacher ofrece una amplia gama de cuantizaciones estáticas (desde Q2_K hasta Q8_0), lo que permite desplegar el modelo en hardware de consumo con requisitos de VRAM que van desde unos 11 GB hasta casi 28 GB, además de incluir los ficheros mmproj necesarios para el procesamiento multimodal. El modelo base es thinkingmachines/Inkling-2-Mini, del que no se dispone de model card detallada en la información proporcionada.

Al estar publicado en formato GGUF y ser compatible con transformers y endpoints, Inkling-2-Mini se posiciona como una opción práctica para inferencia local y despliegue en servicios que requieran capacidades multimodales sin depender de APIs propietarias. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | 26.070.385.152 (aprox. 26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts (MoE), según las etiquetas del repositorio y la model card. El modelo tiene 26.070.385.152 parámetros totales, aunque no se especifica el número de parámetros activos por token ni el número de expertos. Es un modelo multimodal image-text-to-text, lo que implica la presencia de un codificador visual o un proyector multimodal, evidenciado por los ficheros mmproj (multi-modal projection) incluidos en el repositorio GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo base es thinkingmachines/Inkling-2-Mini, pero no se ha proporcionado su model card ni documentación adicional en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes y texto combinados (image-text-to-text), gracias al proyector multimodal incluido en los ficheros mmproj.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integración con APIs de inferencia.
- Capacidades multilingües limitadas al inglés según la model card.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar diálogos multi-turno con entrada de imágenes, adecuado para prototipos de atención al cliente que requieran interpretar capturas o documentos escaneados.
- Análisis de imágenes en entornos con requisitos de privacidad: al poder ejecutarse con cuantizaciones Q4_K_S (16,2 GB) en GPUs de consumo, permite procesar imágenes sin enviar datos a servicios externos.
- Generación de descripciones de imágenes y etiquetado automático: útil para enriquecer catálogos, accesibilidad web o moderación de contenido, aprovechando la capacidad image-text-to-text.
- Documentación técnica asistida: el modelo puede responder preguntas sobre diagramas o capturas de pantalla en inglés, integrándose en herramientas de soporte interno.
- Investigación en modelos MoE multimodales: al estar disponible en GGUF con múltiples cuantizaciones, facilita experimentos de eficiencia y comparativas de calidad entre niveles de compresión.
- Despliegue en edge o estaciones de trabajo: con Q2_K (11,0 GB) o Q3_K_S (12,7 GB) puede ejecutarse en GPUs consumer de gama alta, habilitando aplicaciones de visión por computador asistida por lenguaje natural.
- Integración en pipelines de transformers: la etiqueta "endpoints_compatible" y el formato GGUF permiten servir el modelo mediante herramientas como llama.cpp u Ollama para aplicaciones de chat con imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~11,0 GB; Q3_K_S ~12,7 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,3 GB; IQ4_XS ~14,9 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,6 GB; Q5_K_S ~18,7 GB; Q5_K_M ~20,0 GB; Q6_K ~23,6 GB; Q8_0 ~27,9 GB. Añadir ~0,4-0,7 GB para el proyector multimodal mmproj.
- GPU recomendadas: para Q8_0 se requiere una GPU con al menos 28-32 GB de VRAM (A100 40 GB, H100, RTX 6000 Ada). Para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 es suficiente. Para Q2_K, una RTX 4080 (16 GB) o superior.
- Cabe en GPU consumer: sí, en modelos con 16 GB o más para cuantizaciones bajas (Q2_K, Q3_K_S) y en 24 GB para Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente vLLM o TGI si se convierte a safetensors; el formato GGUF es directamente compatible con llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (este) | ~26B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Multimodal image-text-to-text |
| Alternativa A | no disponible | no disponible | no disponible | no disponible | No se dispone de información de modelos comparables en la búsqueda |
| Alternativa B | no disponible | no disponible | no disponible | no disponible | No se dispone de información de modelos comparables en la búsqueda |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. Se recomienda consultar el modelo base thinkingmachines/Inkling-2-Mini para obtener más datos.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés ("en"), por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos conocidos: no se dispone de información sobre sesgos específicos; al ser un modelo entrenado con datos web, es probable que herede sesgos presentes en ellos.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido factualmente incorrecto.
- Limitaciones de contexto: no se especifica la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución, siempre que se incluya el aviso de licencia y se atribuya la autoría.
- Caveats para producción: las cuantizaciones bajas (Q2_K, Q3_K_M) pueden degradar la calidad; se recomienda Q4_K_M o superior para aplicaciones sensibles. La ausencia de benchmarks publicados impide garantizar el rendimiento frente a alternativas.
- El repositorio GGUF es una conversión estática; para cuantizaciones con imatrix (mejor calidad) se indica el repositorio mradermacher/Inkling-2-Mini-i1-GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
