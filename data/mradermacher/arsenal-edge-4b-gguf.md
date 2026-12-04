# mradermacher/Arsenal-edge-4B-GGUF

## Resumen

Arsenal-edge-4B-GGUF es la distribucion en formato GGUF del modelo Arsenal-edge-4B, un modelo de lenguaje de 4.022 millones de parametros (aproximadamente 4B) publicado por el usuario dframes44 bajo el paraguas de "ghost-labs". El modelo esta orientado a tareas de ciberseguridad y ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos que elimina las capas de rechazo entrenadas mediante alineamiento, lo que permite al modelo responder a peticiones que un modelo convencional rechazaria. Esta version concreta ha sido cuantizada por mradermacher, un conocido distribuidor de cuantizaciones GGUF para la comunidad de inferencia local.

La relevancia de esta ficha radica en su formato: al estar disponible en GGUF con cuantizaciones que van desde Q2_K (1,8 GB) hasta f16 (8,2 GB), el modelo puede ejecutarse en hardware de consumo mediante llama.cpp, Ollama o interfaces compatibles. El repositorio ocupa 36,4 GB en total porque incluye todas las variantes de cuantizacion. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque las implicaciones eticas y de seguridad de un modelo "abliterated" orientado a ciberseguridad merecen una advertencia explicita.

No se dispone de informacion sobre la longitud de contexto, la composicion del dataset de entrenamiento ni los resultados de benchmarks, ya que la model card del cuantizador se limita a describir el proceso de cuantizacion y no incluye detalles tecnicos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base dframes44/Arsenal-edge-4B. Por el numero de parametros (4.022 millones) y la nomenclatura "4B", se trata de un transformer decoder-only de escala 4B, probablemente derivado de una familia existente y afinado para tareas de ciberseguridad. El tag "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones, un procedimiento que modifica los pesos para eliminar el comportamiento de negativa ante ciertas peticiones.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del cuantizador no incluye estos datos y se limita a documentar el proceso de cuantizacion estatica (quantize_version 2, convert_type hf). No se han generado cuantizaciones con imatrix o ponderadas segun el autor de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag "conversational" y el pipeline declarado.
- Orientacion a tareas de ciberseguridad, indicada por el tag "cybersecurity" y el nombre "Arsenal".
- Comportamiento "abliterated": ausencia de rechazo ante peticiones que un modelo alineado convencional declinaria.
- No se ha confirmado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha confirmado soporte multilingue mas alla del ingles.
- No se ha confirmado modo thinking, vision ni audio.
- Compatible con endpoints (tag "endpoints_compatible") para despliegue en infraestructura de inferencia.

## Casos de uso

- Analisis de vulnerabilidades en entornos controlados: el modelo puede emplearse para generar hipotesis de ataque y revisar configuraciones en laboratorios de seguridad, aprovechando su orientacion a ciberseguridad y su ausencia de rechazo ante peticiones tecnicas.
- Formacion y concienciacion en seguridad: en entornos de entrenamiento cerrados, sirve para simular escenarios de ingenieria social y explicar tecnicas de ataque con fines defensivos.
- Investigacion sobre alineamiento y seguridad de modelos: el caracter abliterated lo convierte en un objeto de estudio para analizar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo y a su utilidad en tareas sensibles.
- Generacion de reglas de deteccion: puede redactar firmas y reglas para sistemas IDS/IPS (Snort, Suricata) a partir de descripciones de trafico o comportamiento anomalo.
- Automatizacion de tareas de pentesting en pipelines internos: integrado via llama.cpp u Ollama, puede generar comandos y scripts de reconocimiento en entornos de prueba aislados.
- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M (2,6 GB) permiten ejecutar el modelo en portatiles con GPU modesta o incluso en CPU, lo que facilita prototipado rapido sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (2,6 GB de pesos mas overhead de contexto); aproximadamente 4,5-5 GB con Q8_0 (4,4 GB); aproximadamente 8-9 GB con f16 (8,2 GB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 2070). Para Q8_0 se recomienda 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4070). Para f16, 10 GB o mas (RTX 3080, RTX 4080).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas para cuantizaciones Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, interfaces compatibles con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles. En una RTX 4090 con Q4_K_M se puede esperar un throughput alto por el reducido tamano del modelo, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arsenal-edge-4B-GGUF | 4,02B | no disponible | Apache 2.0 | GGUF | Orientado a ciberseguridad, abliterated |
| Modelos 4B genericos (p. ej. Qwen2.5-3B, Phi-3-mini) | 3-4B | 4K-32K (segun modelo) | varía | GGUF, safetensors | Alineados, con rechazo ante peticiones sensibles |
| Modelos de ciberseguridad especializados | varía | varía | varía | varía | No se dispone de comparativas publicadas con este modelo concreto |

No se dispone de datos de rendimiento comparativo entre Arsenal-edge-4B y alternativas de la misma categoria, por lo que la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminacion de las capas de rechazo implica que puede generar contenido danino, instrucciones de ataque o material sensible sin filtros. Su uso en produccion requiere supervision humana y controles de seguridad adicionales.
- Orientado a ciberseguridad: el uso ofensivo sin autorizacion explicita puede ser ilegal en muchas jurisdicciones. Debe emplearse unicamente en entornos controlados y con permiso.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Riesgo de alucinacion: como todo modelo de 4B, la precision factua en dominios especializados puede ser limitada; no se han publicado evaluaciones.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no ofrece garantias sobre el cumplimiento normativo en aplicaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No hay cuantizaciones con imatrix disponibles, lo que puede reducir la calidad en cuantizaciones bajas (Q2_K, Q3_K_S) en comparacion con alternativas ponderadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Arsenal-edge-4B-GGUF
- Modelo base: https://huggingface.co/dframes44/Arsenal-edge-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Arsenal-edge-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
