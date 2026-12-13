# mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo de lenguaje multimodal (VLM) basado en la arquitectura Qwen4 con mezcla de expertos (MoE), orientado a la generacion y optimizacion de prompts para modelos de imagen, aunque con capacidades generales de conversacion. La variante "uncensored" indica que ha sido sometido a un proceso de abliteration, eliminando los mecanismos de rechazo para permitir respuestas sin filtros de contenido.

El modelo parte de una base Qwen4 de 35B parametros con aproximadamente 3B parametros activos (segun la nomenclatura A3B), y el checkpoint real en safetensors declara 55.518.065.792 parametros totales. Se distribuye bajo licencia Apache 2.0 y soporta los idiomas ingles y chino. Su interes principal reside en la combinacion de capacidades multimodales, modo dual de respuesta y ausencia de rechazos, lo que lo hace atractivo para investigacion sobre alineacion y para aplicaciones donde los filtros estandar resultan limitantes.

La version GGUF que nos ocupa ofrece un amplio abanico de cuantizaciones estaticas (desde Q2_K hasta Q8_0) mas el proyector multimodal (mmproj) en dos precisiones, lo que permite desplegar el modelo en hardware de consumo con llama.cpp u otros motores compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basada en Qwen4 |
| Parametros totales | 55.518.065.792 (segun safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros en la nomenclatura comercial y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La variante Prompt-Omni esta especializada en ingenieria de prompts para generacion de imagenes, e incorpora un proyector multimodal (mmproj) que le permite procesar entradas visuales junto con texto. El checkpoint real declara 55.518.065.792 parametros, cifra superior a la nomenclatura comercial, probablemente por incluir el proyector y otros componentes.

El modelo ha sido sometido a un proceso de abliteration que elimina las direcciones de rechazo en el espacio de activaciones, dando lugar a un comportamiento "zero-refusal" o "dual-mode-uncensored". La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor de la cuantizacion indica que se trata de cuantizaciones estaticas y que existen versiones con imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multi-turno.
- Ingenieria y generacion de prompts para modelos de imagen (pipeline text-to-image declarado).
- Procesamiento multimodal: el proyector mmproj permite entrada de imagenes junto con texto (VLM).
- Modo dual de respuesta sin rechazos (zero-refusal), orientado a contenido que los modelos alineados convencionalmente rechazan.
- Capacidades generales de razonamiento y codigo heredadas del modelo base Qwen4, aunque no documentadas explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de prompts para modelos de difusion: el modelo puede transformar descripciones vagas en prompts detallados y estructurados para generadores de imagen, aprovechando su especializacion declarada en image-prompt.
- Investigacion sobre alineacion y abliteration: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando respuestas con la version alineada del mismo modelo base.
- Analisis de imagenes con descripcion textual: gracias al proyector multimodal, puede recibir una imagen y generar descripciones, etiquetas o prompts inversos para recrearla.
- Prototipado de asistentes conversacionales sin filtros: util para entornos controlados de investigacion donde se necesita estudiar respuestas sin censura sobre temas sensibles.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (34,8 GB) y Q4_K_M (36,1 GB) permiten ejecutar el modelo en estaciones de trabajo con suficiente VRAM o RAM, usando llama.cpp u Ollama.
- Generacion de contenido creativo multilingue: redaccion de ficcion, guiones o descripciones en ingles y chino sin las restricciones tipicas de los modelos alineados.
- Evaluacion comparativa de cuantizaciones: el amplio rango de quants (desde Q2_K de 25,3 GB hasta Q8_0 de 59,5 GB) permite medir el impacto de la cuantizacion en calidad y velocidad para un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin margen para contexto):
  - Q2_K: 25,3 GB
  - Q3_K_M: 29,1 GB
  - IQ4_XS: 31,3 GB
  - Q4_K_S: 34,8 GB
  - Q4_K_M: 36,1 GB
  - Q5_K_M: 40,9 GB
  - Q6_K: 51,1 GB
  - Q8_0: 59,5 GB
  - Proyector multimodal: 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0) con contexto amplio; RTX 4090 (24 GB) no es suficiente para ninguna cuantizacion completa, salvo con offloading parcial a RAM.
- Cabe en GPU de consumo: no de forma completa; las cuantizaciones Q2_K y Q3 requieren al menos 25-30 GB de VRAM. Es posible con offloading CPU/GPU en sistemas con 32-64 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF (koboldcpp, LM Studio). El modelo base en safetensors puede servirse con vLLM o TGI, pero esta version GGUF esta pensada para llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (este) | ~55,5B totales, ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | VLM MoE sin filtros, especializado en prompts |
| Qwen2.5-VL-32B | 32B densos | 128K (tipico) | Apache 2.0 | safetensors, GGUF | VLM alineado, sin variante uncensored oficial |
| Qwen2.5-32B-Instruct | 32B densos | 128K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo de texto alineado, sin vision |
| Llama 3.3 70B Instruct | 70B densos | 128K | Llama 3.3 Community | safetensors, GGUF | Mayor tamano, sin vision ni variante uncensored oficial |

La comparacion con modelos de la familia Qwen es aproximada, ya que la model card no proporciona datos de contexto ni benchmarks que permitan una comparacion rigurosa. La principal diferencia de este modelo es su naturaleza abliterated y su especializacion en generacion de prompts, frente a los modelos alineados convencionales.

## Limitaciones y advertencias

- Al ser un modelo abliterated, carece de mecanismos de rechazo: puede generar contenido danino, ilegal o eticamente problematico sin advertencia. No es apto para produccion orientada al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificar su tasa de errores.
- La model card no documenta la longitud de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el usuario asume la responsabilidad legal.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, codigo) respecto al modelo base; no hay datos que lo confirmen o descarten.
- La nomenclatura "35B-A3B" no coincide con los 55,5B parametros declarados en safetensors, lo que sugiere que la cifra comercial puede referirse solo al tronco del modelo sin el proyector u otros componentes; conviene verificar antes de dimensionar hardware.
- El repositorio ocupa 406,9 GB, lo que implica descargas largas y espacio en disco considerable si se quieren varias cuantizaciones.
- No hay informacion sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
