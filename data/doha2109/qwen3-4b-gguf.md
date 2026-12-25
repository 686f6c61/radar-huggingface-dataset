# Doha2109/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es la distribucion en formato GGUF del modelo Qwen3-4B, desarrollado por Alibaba Cloud (equipo Qwen), y publicada en este repositorio por el usuario Doha2109. Se trata de un modelo de lenguaje causal denso de 4.000 millones de parametros (3.600 millones excluyendo embeddings) orientado a generacion de texto, razonamiento, generacion de codigo y conversacion multi-turno, empaquetado en cuantizaciones de llama.cpp para su ejecucion local en hardware de consumo.

Su relevancia actual reside en dos factores. Por un lado, la serie Qwen3 introduce un mecanismo de conmutacion entre modo de razonamiento (thinking mode) y modo directo (non-thinking mode) dentro de un mismo modelo, controlable turno a turno mediante instrucciones en el prompt. Por otro, la licencia Apache 2.0 y la disponibilidad de pesos en GGUF facilitan el despliegue en entornos locales sin GPU de datacenter, lo que resulta util para prototipado, desarrollo de agentes y aplicaciones con requisitos de privacidad.

La arquitectura es un transformer causal denso con 36 capas y atencion con query grouped attention (GQA, 32 cabezas de query y 8 de key/value). El contexto nativo es de 32.768 tokens, ampliable hasta 131.072 mediante escalado RoPE con YaRN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA |
| Parametros totales | 4.022 millones (4,0B); 3,6B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun la model card); lista exacta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Capas | 36 |
| Cabezas de atencion | 32 cabezas Q y 8 cabezas KV (GQA) |
| Peso del repositorio | 15,8 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

Qwen3-4B es un transformer causal denso de 36 capas con atencion GQA, que reduce el coste de memoria de la cache KV frente a la atencion multi-cabeza tradicional (8 cabezas KV frente a 32 de query). El entrenamiento se divide en dos fases, preentrenamiento y postentrenamiento, segun la model card; no se detallan el numero de tokens vistos, la composicion del dataset ni los metodos concretos de alineacion (RLHF, DPO) en la informacion proporcionada.

La innovacion tecnica principal de la serie es la compatibilidad de un unico modelo con dos modos de funcionamiento: thinking mode, con trazas de razonamiento intermedio, y non-thinking mode, con respuesta directa. La conmutacion se realiza mediante las instrucciones `/think` y `/no_think` en el mensaje de usuario o de sistema, y el modelo respeta la ultima instruccion recibida en conversaciones multi-turno. Para textos largos, el modelo usa RoPE con escalado YaRN, validado hasta 131.072 tokens. La model card advierte de que la mayoria de los frameworks open source implementan YaRN estatico, lo que puede degradar el rendimiento en textos cortos si se activa de forma permanente; recomienda activarlo solo cuando se necesite y ajustar el factor (por ejemplo, 2.0 para contextos tipicos de 65.536 tokens).

## Capacidades

- Generacion de texto general y conversacion multi-turno.
- Razonamiento logico, matematico y de sentido comun, potenciado en thinking mode.
- Generacion de codigo en thinking mode, segun la model card.
- Conmutacion entre thinking mode y non-thinking mode turno a turno con las instrucciones `/think` y `/no_think` (etiquetas think en la salida cuando el modo de razonamiento esta activo).
- Soporte de function calling y uso de herramientas externas en ambos modos, orientado a tareas de agente.
- Capacidades de agente y razonamiento multi-paso; la model card afirma rendimiento lider entre modelos open source en tareas complejas de agente, sin cifras disponibles.
- Instrucciones multilingues y traduccion en mas de 100 idiomas y dialectos.
- Alineacion de preferencias orientada a escritura creativa, role-playing y seguimiento de instrucciones.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial amplio y usar non-thinking mode para respuestas rapidas y economicas en latencia.
- Generacion de codigo asistida de forma local: el modo de razonamiento y el soporte de function calling permiten integrarlo en asistentes de IDE o pipelines de revision de codigo con privacidad de datos, sin enviar codigo a la nube.
- Agentes con herramientas en desarrollo: el soporte de function calling en ambos modos permite construir agentes que decidan cuando llamar a APIs externas; el tamano de 4B lo hace viable en una estacion de desarrollo con GPU de consumo.
- Asistente de analisis de documentos largos: con YaRN activado y factor ajustado, puede procesar documentos de hasta 131.072 tokens, por ejemplo informes o expedientes, para extraer resumenes y responder preguntas sobre el texto.
- Traduccion y atencion multilingue: la cobertura de mas de 100 idiomas y dialectos lo hace adecuado para prototipos de traduccion en aplicaciones con usuarios de distintos idiomas.
- Chatbot de role-playing y escritura creativa: la model card destaca la alineacion de preferencias en escritura creativa y dialogos, con parametros de muestreo especificos para cada modo.
- Entornos con requisitos de soberania de datos o sin conectividad: al ejecutarse en llama.cpp u Ollama sobre hardware local, encaja en despliegues offline de prototipado, formacion o laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog y a la documentacion de Qwen3 para las evaluaciones, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otras) en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion y longitud de contexto: no disponible en la informacion proporcionada; la model card no incluye tabla de requisitos. Depende del tamano de la cuantizacion elegida (q4_K_M a q8_0) y de la cache KV, que crece con el contexto usado.
- El modelo tiene 4,0B de parametros y ofrece cuantizaciones de 4 a 8 bits, lo que en la practica lo hace apto para GPU de consumo, aunque no se aportan cifras de VRAM por cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue documentadas: llama.cpp y Ollama. La model card incluye comandos de ejemplo para ambos, por ejemplo `./llama-cli -hf Qwen/Qwen3-4B-GGUF:Q8_0 --jinja --color -ngl 99 -fa -sm row` y `ollama run hf.co/Qwen/Qwen3-4B-GGUF:Q8_0`. El repositorio figura como compatible con endpoints (tag `endpoints_compatible`).
- Parametros de generacion recomendados: en thinking mode, Temperature=0.6, TopP=0.95, TopK=20, MinP=0 y PresencePenalty=1.5, sin decodificacion greedy; en non-thinking mode, Temperature=0.7, TopP=0.8, TopK=20, MinP=0 y PresencePenalty=1.5. Para modelos cuantizados se recomienda PresencePenalty=1.5 para suprimir repeticiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF (este repositorio) | 4,0B densos | 32.768 nativos; 131.072 con YaRN | Apache 2.0 | GGUF en Hugging Face; llama.cpp y Ollama | Sin cifras publicadas en la informacion disponible |
| Qwen/Qwen3-4B-GGUF (original) | 4,0B densos | 32.768 nativos; 131.072 con YaRN | Apache 2.0 | GGUF oficial en Hugging Face | Sin cifras publicadas en la informacion disponible |
| Qwen2.5-3B/7B Instruct | no disponible | no disponible | no disponible | no disponible | La model card solo indica que Qwen3 lo supera en matemáticas, código y razonamiento lógico en non-thinking mode, sin cifras |

La unica comparativa que ofrece la informacion proporcionada es frente a generaciones anteriores de la propia familia: la model card afirma que Qwen3 supera a QwQ en thinking mode y a Qwen2.5 Instruct en non-thinking mode en matematicas, generacion de codigo y razonamiento logico de sentido comun. No hay datos cuantitativos ni comparativas con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de lenguaje generativo, puede producir afirmaciones incorrectas; la model card no aporta tasas de alucinacion ni evaluaciones de fiabilidad.
- Decodificacion greedy desaconsejada: en thinking mode la model card advierte explicitamente de que puede causar degradacion de rendimiento y repeticiones infinitas.
- Repeticiones en cuantizaciones: se recomienda PresencePenalty=1.5 en modelos cuantizados, y valores mas altos pueden provocar mezcla de idiomas y ligera perdida de rendimiento.
- YaRN estatico: activar el escalado RoPE de forma permanente puede degradar el rendimiento en textos cortos; debe activarse solo cuando se necesiten contextos largos y ajustando el factor.
- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada; al tratarse de un modelo entrenado con datos web y multilingues, son esperables sesgos genericos.
- Idiomas: se declaran mas de 100 idiomas, pero no se aporta lista ni niveles de calidad por idioma.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (atribucion y conservacion del aviso); no se identifican restricciones adicionales en la informacion proporcionada.
- Repositorio de terceros: la cuantizacion esta publicada por el usuario Doha2109, no por el equipo Qwen; conviene verificar la integridad de los archivos y, si es necesario, recurrir al repositorio oficial Qwen/Qwen3-4B-GGUF.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, lo que reduce la validacion de la comunidad sobre esta copia concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Doha2109/Qwen3-4B-GGUF
- Repositorio oficial GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/Qwen/Qwen3-4B-GGUF/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Guia de llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Guia de Ollama: https://qwen.readthedocs.io/en/latest/run_locally/ollama.html
- Qwen Chat: https://chat.qwen.ai/
- Paper de YaRN: https://arxiv.org/abs/2309.00071
- Paper de referencia 2505.09388 (listado en tags): https://arxiv.org/abs/2505.09388
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
