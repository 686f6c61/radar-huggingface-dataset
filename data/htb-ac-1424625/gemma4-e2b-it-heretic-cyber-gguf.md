# htb-ac-1424625/gemma4-e2b-it-heretic-cyber-GGUF

## Resumen

`gemma4-e2b-it-heretic-cyber-GGUF` es una cuantizacion en formato GGUF publicada por el usuario `htb-ac-1424625`, derivada de `mradermacher/gemma-4-E2B-it-heretic-ara-GGUF` (variante Q8_0). Se trata de un modelo de la familia Gemma 4 (variante E2B, instruction-tuned) que ha sido sometido a un proceso de "abliteration" o decensurado, con una capa adicional de personalizacion mediante un Modelfile para Ollama orientado a tareas de ciberseguridad.

El modelo cuenta con aproximadamente 4.647 millones de parametros totales y un tamano de repositorio de 5.0 GB. Se distribuye bajo licencia Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) y esta etiquetado como modelo conversacional en ingles, con soporte para transformers y GGUF.

Su relevancia radica en ser un ejemplo de la practica comunitaria de "abliteration" (eliminacion de mecanismos de rechazo) aplicada a modelos de Google, empaquetada para su uso directo en entornos de investigacion en seguridad ofensiva y defensiva. No obstante, la ausencia de benchmarks publicados y el caracter experimental del proceso de decensurado limitan su idoneidad para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B instruction-tuned) |
| Parametros totales | 4.647.450.147 (~4.65B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (variante GGUF empaquetada via Ollama) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (enlace a Gemma 4 license) |
| Formato de pesos | GGUF (tambien transformers segun libreria declarada) |

## Arquitectura y entrenamiento

El modelo base es `gemma-4-E2B-it`, un modelo de la familia Gemma 4 de Google en su variante E2B instruction-tuned. La arquitectura subyacente es de tipo transformer, aunque la informacion disponible no detalla si incorpora innovaciones especificas de la familia Gemma 4 (como atencion lineal, decodificacion especulativa o arquitecturas hibridas) en esta variante concreta.

El modelo ha pasado por dos transformaciones comunitarias: en primer lugar, un proceso de "abliteration" o decensurado (etiquetado como `heretic`, `uncensored`, `decensored`, `abliterated`) que elimina o reduce los mecanismos de rechazo del modelo original; en segundo lugar, un empaquetado mediante Modelfile para Ollama con un system prompt orientado a ciberseguridad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (variante instruction-tuned).
- Capacidades de ciberseguridad potenciadas mediante system prompt personalizado en el Modelfile.
- Comportamiento sin mecanismos de rechazo (decensurado/abliterated), lo que permite respuestas sobre temas que el modelo original rechazaria.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en seguridad ofensiva: el modelo puede emplearse en entornos controlados (laboratorios, CTFs, rangos de entrenamiento como HTB AI Range) para generar explicaciones tecnicas sobre tecnicas de pentesting sin las restricciones habituales de los modelos alineados.
- Analisis de vulnerabilidades en laboratorio: con su system prompt orientado a ciberseguridad, puede asistir en la redaccion de informes tecnicos sobre hallazgos en entornos de prueba aislados.
- Formacion y concienciacion en seguridad: util para generar escenarios de phishing simulado o explicaciones de tecnicas de ataque en contextos educativos con supervision.
- Desarrollo de herramientas de red team: integrable via Ollama en scripts que requieran generacion de texto tecnico sobre configuraciones, comandos o procedimientos de prueba.
- Experimentacion con modelos decensurados: sirve como caso de estudio para investigadores que analizan el impacto del proceso de abliteration en el comportamiento y la calidad del modelo.
- Despliegue local en entornos air-gapped: al ser GGUF y compatible con Ollama, puede ejecutarse en maquinas sin conexion a internet para tareas de analisis de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion Q8_0 (4.65B parametros a 8 bits, mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q8_0; RTX 3060 12GB, RTX 4070, RTX 4090, A100 o H100 son opciones validas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16GB).
- Opciones de despliegue: Ollama (metodo principal documentado, con Modelfile incluido), llama.cpp (formato GGUF), y potencialmente vLLM o TGI si se dispone de los pesos en formato transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma4-e2b-it-heretic-cyber-GGUF | ~4.65B | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| mradermacher/gemma-4-E2B-it-heretic-ara-GGUF | ~4.65B | no disponible | apache-2.0 | Hugging Face (modelo base) |
| Gemma 4 E2B-it (original de Google) | ~4.65B | no disponible | Gemma 4 license | Hugging Face / Google |

La comparativa se limita a las variantes derivadas del mismo modelo base, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros autores. El modelo aqui descrito se diferencia de su base por el empaquetado Ollama con system prompt de ciberseguridad, no por cambios en los pesos respecto a la variante Q8_0 de mradermacher.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas incoherentes o alucinaciones en temas no relacionados con seguridad.
- Al estar decensurado, el modelo puede generar contenido danino o inapropiado; su uso debe restringirse a entornos controlados y con supervision.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- La licencia Apache 2.0 declarada en el repositorio remite a la licencia de Gemma 4 de Google, lo que puede introducir restricciones adicionales de uso comercial no detalladas en la informacion disponible.
- Modelo con 0 descargas y 0 likes: no hay evidencia comunitaria de su calidad ni de su estabilidad en produccion.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- El system prompt incluido en el Modelfile fuerza un sesgo hacia tematicas de ciberseguridad, lo que puede afectar a respuestas en dominios ajenos.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/htb-ac-1424625/gemma4-e2b-it-heretic-cyber-GGUF
- Modelo base: https://huggingface.co/mradermacher/gemma-4-E2B-it-heretic-ara-GGUF
- Modelfile incluido: https://huggingface.co/htb-ac-1424625/gemma4-e2b-it-heretic-cyber-GGUF/blob/main/Modelfile
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Hack The Box: https://www.hackthebox.com/
- Hack The Box (plataforma): https://app.hackthebox.com/login
