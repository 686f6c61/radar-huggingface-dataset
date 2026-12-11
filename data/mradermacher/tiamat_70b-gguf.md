# mradermacher/Tiamat_70B-GGUF

## Resumen

Tiamat_70B-GGUF es la version cuantizada en formato GGUF del modelo Tiamat_70B, un fine-tune de 70.553.706.560 parametros desarrollado por SicariusSicariiStuff y publicado originalmente en bfloat16. Esta version concreta la ha generado mradermacher, un conocido cuantizador de la comunidad de Hugging Face, para permitir la ejecucion del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo esta disenado especificamente para escritura creativa, ficcion, roleplay y generacion de personajes, con un enfoque explicitamente sin censura (uncensored).

El modelo parte de una base Llama 3.3 (la licencia declarada es llama3.3), lo que situa la arquitectura en la familia transformer decoder-only de Meta con aproximadamente 70.000 millones de parametros. El fine-tune se ha orientado a casos de uso narrativos y conversacionales: aventuras, interpretacion de personajes, generacion de historias y escritura de ficcion. La model card no detalla el dataset de entrenamiento ni el proceso de alineamiento, por lo que la informacion tecnica sobre el entrenamiento es limitada.

La relevancia de esta publicacion radica en que ofrece el modelo en once niveles de cuantizacion distintos (desde Q2_K de 26,5 GB hasta Q8_0 de 75,1 GB), lo que permite desplegarlo en configuraciones de VRAM muy diversas, desde estaciones de trabajo con una sola GPU de 48 GB hasta sistemas multi-GPU. La fecha de creacion indicada (diciembre de 2026) y el reducido numero de descargas (4599) y likes (1) sugieren una publicacion reciente y de nicho dentro de la comunidad de roleplay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.3) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (original en bfloat16/safetensors) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 3.3, un transformer decoder-only denso de aproximadamente 70.000 millones de parametros. El modelo original se distribuye en bfloat16 y esta version es una conversion estatica a GGUF realizada por mradermacher, sin informacion publica sobre el proceso de cuantizacion mas alla de los tipos disponibles. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; unicamente se indica que es un fine-tune del modelo base SicariusSicariiStuff/Tiamat_70B orientado a escritura creativa y roleplay sin censura.

No se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.) en la informacion disponible. El autor de la cuantizacion menciona que existen versiones con imatrix (weighted/imatrix quants) en un repositorio separado, lo que suele mejorar la calidad de las cuantizaciones de baja precision, pero no se aportan metricas de perplejidad propias mas alla de un grafico generico de comparacion de tipos de cuantizacion.

## Capacidades

- Generacion de texto narrativo y de ficcion: escritura de relatos, novelas y dialogos.
- Roleplay e interpretacion de personajes (persona, character): mantiene voces y personalidades consistentes en conversaciones multi-turno.
- Escritura creativa en general: poesia, guiones, descripciones y worldbuilding.
- Generacion de aventuras y tramas (adventure, story generation).
- Modo conversacional sin censura (uncensored): el modelo no aplica los filtros habituales de los modelos alineados, lo que permite contenido adulto o sensible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo se declara ingles (en); no hay evidencia de soporte de otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Escritura de ficcion asistida: el modelo puede generar capitulos completos, mantener arcos narrativos y adaptar el tono segun las instrucciones del autor, gracias a su especializacion en ficcion y story generation.
- Roleplay conversacional: adecuado para chatbots de personajes y plataformas de rol interactivo, donde la ausencia de censura y la consistencia de persona son requisitos clave.
- Creacion de contenido para videojuegos narrativos: generacion de dialogos ramificados, descripciones de escenarios y trasfondo de personajes para RPGs y aventuras conversacionales.
- Prototipado de guiones y narrativa interactiva: util para guionistas que necesitan explorar variantes de trama rapidamente sin restricciones tematicas.
- Generacion de contenido creativo para comunidades de fanfic: el modelo permite continuar historias existentes y explorar estilos, con la ventaja de ejecutarse localmente en cuantizaciones Q4 o Q5.
- Investigacion sobre alineamiento y contenido sin censura: sirve como referencia para estudiar el comportamiento de modelos no filtrados frente a modelos alineados, comparando respuestas en dominios sensibles.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local con llama.cpp u Ollama, permite generar contenido creativo sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~26,5 GB; Q3_K_S ~31 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50 GB; Q6_K ~58 GB; Q8_0 ~75,1 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: para Q4_K_M o superiores se recomienda una A100 80 GB, H100 80 GB o dos GPU de 48 GB (por ejemplo, dos RTX A6000 o dos L40S). Para cuantizaciones Q2_K o Q3_K_S puede bastar una unica GPU de 48 GB.
- Cabe en GPU de consumo: no en una sola. Las cuantizaciones Q2_K y Q3_K_S podrian caber en configuraciones multi-GPU de consumo (por ejemplo, dos RTX 4090 de 24 GB) o mediante offloading parcial a RAM del sistema con llama.cpp, a costa de una latencia mucho mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y cualquier runtime compatible con GGUF. Para el modelo original en bfloat16 seria necesario vLLM o TGI con hardware de 80 GB o multi-GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Tiamat_70B-GGUF | 70,5 B | no disponible | llama3.3 | GGUF | Roleplay y ficcion sin censura |
| Llama 3.3 70B Instruct | 70 B | 128 K (segun documentacion de Meta) | llama3.3 | safetensors, GGUF | Instrucciones generales, alineado |
| Midnight Rose 70B (variantes de la comunidad) | 70 B | no disponible | llama3.3 | GGUF | Roleplay y escritura creativa |
| Euryale 70B (variantes de la comunidad) | 70 B | no disponible | llama3.3 | GGUF | Roleplay y narrativa |

La comparativa con modelos de la misma categoria (fine-tunes de Llama 3.3 para roleplay) se basa en caracteristicas generales, ya que no se dispone de benchmarks publicados para Tiamat_70B en la informacion proporcionada. La principal diferencia frente a Llama 3.3 Instruct es el enfoque sin censura y la especializacion en ficcion, a costa de perder alineamiento general y capacidades de instruccion fuera del dominio creativo.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones de calidad narrativa, por lo que el rendimiento real no esta cuantificado.
- Modelo sin censura: puede generar contenido adulto, violento u ofensivo; no es adecuado para aplicaciones orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, especialmente fuera del dominio narrativo; no debe usarse como fuente de informacion factual.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar conversaciones largas con garantias.
- Licencia llama3.3: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.3 de Meta, que incluyen restricciones y obligaciones de atribucion; conviene revisarla antes de desplegar en produccion.
- Requisitos de hardware elevados: incluso en Q4_K_M necesita mas de 40 GB solo para los pesos, lo que excluye GPUs de consumo individuales.
- Fine-tune de nicho: su especializacion en roleplay y ficcion puede degradar el rendimiento en tareas de codigo, matematicas o razonamiento logico.
- Fecha de publicacion inusual: la model card indica creacion en diciembre de 2026, lo que puede indicar metadatos inconsistentes; conviene verificar la procedencia del modelo base.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Tiamat_70B-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Tiamat_70B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Tiamat_70B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tiamat_70B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
