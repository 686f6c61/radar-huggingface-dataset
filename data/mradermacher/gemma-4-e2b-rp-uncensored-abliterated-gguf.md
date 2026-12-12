# mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, publicada por el usuario mradermacher. Se trata de una variante del modelo Gemma 4 E2B de Google, orientada a roleplay y escritura creativa, a la que se ha aplicado una tecnica de "abliteration" para eliminar los mecanismos de rechazo (zero-refusal) y, por tanto, las restricciones de contenido. El modelo base declara capacidades multimodales (texto, vision y audio) bajo una etiqueta "omni", lo que sugiere una arquitectura capaz de procesar varias modalidades.

El repositorio contiene unicamente pesos cuantizados en GGUF, pensados para inferencia local con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp), no para entrenamiento. El modelo original cuenta con 4.628.569.635 parametros (aproximadamente 4,6 mil millones) segun los safetensors del modelo base, y se distribuye bajo licencia Apache 2.0. Los idiomas declarados son ingles y chino.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion de un modelo "abliterated" para uso en entornos de escritura creativa y roleplay sin filtros, un nicho con demanda creciente en comunidades como SillyTavern. No obstante, la informacion disponible sobre arquitectura detallada, contexto y entrenamiento es muy limitada: la model card del cuantizador solo describe el proceso de cuantizacion, no el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como "omni" multimodal: texto, vision y audio) |
| Parametros totales | 4.628.569.635 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, mas mmproj-Q8_0 y mmproj-f16 para la parte multimodal |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Las etiquetas de la model card indican que se trata de un modelo "gemma-4", "gemma-4-e2b" y "omni", con capacidades multimodales de vision y audio, lo que apunta a una arquitectura transformer con codificadores o proyecciones para modalidades adicionales. El sufijo "E2B" sugiere una variante de eficiencia o "edge" dentro de la familia Gemma 4, coherente con la etiqueta "edge-ai".

El modelo base ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos orientada a eliminar la direccion de rechazo aprendida durante el alineamiento (RLHF/DPO), de modo que el modelo deja de negarse a responder ante ciertos prompts. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineamiento original de Gemma 4. El cuantizador, mradermacher, solo documenta el proceso de conversion a GGUF y las cuantizaciones generadas (version de cuantizacion 2, conversion tipo hf, tensor de salida cuantizado).

## Capacidades

- Generacion de texto conversacional orientada a roleplay y escritura creativa.
- Modo "zero-refusal" o sin rechazo, resultado de la abliteration, que elimina las negativas del modelo ante contenido sensible.
- Capacidades multimodales declaradas: vision y audio (etiquetas "omni", "multimodal", "vision", "audio"), con ficheros mmproj especificos para el procesamiento multimodal en llama.cpp.
- Soporte multilingue limitado a ingles y chino segun la model card.
- Integracion con frontends de roleplay como SillyTavern (etiqueta "sillytavern").
- Formato conversacional (etiqueta "conversational") compatible con endpoints.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener dialogos de personaje multi-turno en aplicaciones como SillyTavern, ejecutandose en hardware de consumo gracias a sus cuantizaciones de 3 a 5 GB.
- Escritura creativa sin filtros: util para autores que necesitan generar ficcion con tematicas adultas o violentas sin las negativas del modelo alineado, gracias a la abliteration.
- Narracion interactiva y juegos de texto: su orientacion a roleplay y su tamano reducido permiten desplegarlo en local con baja latencia para motores de aventuras conversacionales.
- Prototipado de asistentes de personaje en edge: al estar etiquetado como "edge-ai" y disponible en Q2_K (3,1 GB), puede ejecutarse en dispositivos con recursos limitados.
- Experimentacion con modelos multimodales en local: los ficheros mmproj permiten probar entrada de imagen y audio en llama.cpp sin depender de APIs externas.
- Investigacion sobre alineamiento y abliteration: sirve como caso de estudio para analizar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo en tareas de escritura y conversacion.
- Generacion de contenido bilingue ingles-chino en contextos creativos, limitado a esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB (Q2_K), 3,5 GB (Q4_K_M), 3,9 GB (Q6_K) y 5,0 GB (Q8_0); el f16 completo ocupa 9,4 GB. Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,1 GB (f16) si se usa la parte multimodal.
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) puede ejecutar las cuantizaciones Q4 y Q5; para Q8_0 o f16 se recomienda 8-12 GB (RTX 4070, RTX 3080). En entornos profesionales, A100 o H100 no son necesarias por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6 GB o mas, e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; el modelo base en safetensors puede cargarse con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (4,6 mil millones de parametros) se espera un throughput alto en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated (este) | 4,6 B | no disponible | Apache 2.0 | GGUF, safetensors | Roleplay sin filtros, multimodal |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B (MoE, 3 B activos) | no disponible | no disponible | GGUF | Alternativa abliterated de mayor tamano; requiere mas VRAM |
| Qwen3.8-9B-Distill-uncensored-heretic (via mradermacher) | 9 B | no disponible | no disponible | GGUF | Variante uncensored de mayor tamano, sin multimodal documentado |

La comparativa se limita a variantes uncensored y abliterated distribuidas por el mismo cuantizador, ya que no se dispone de datos de rendimiento para comparar con modelos de referencia. No hay benchmarks publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido ofensivo, violento, sexual o ilegal sin advertencia; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por el proceso de modificacion de pesos y por la ausencia de benchmarks publicados.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado y el uso de un modelo sin filtros pueden incumplir normativas locales o las politicas de las plataformas de despliegue.
- La model card del cuantizador no documenta la longitud de contexto, la arquitectura ni el entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La parte multimodal depende de ficheros mmproj separados y su soporte real en llama.cpp puede variar segun la version.
- No se documenta soporte de tool calling ni de agentes, por lo que no es recomendable para pipelines automatizados que dependan de esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub de mradermacher: https://github.com/mradermacher
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
