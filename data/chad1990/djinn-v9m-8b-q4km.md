# Chad1990/djinn-v9m-8B-q4km

## Resumen

djinn-v9m-8B-Q4_K_M (tambien conocido como 灯灵 v9m-8B) es un modelo de lenguaje de 8.190.735.360 parametros publicado por el usuario Chad1990, derivado de la arquitectura Qwen3 Dense y distribuido unicamente como archivo GGUF cuantizado en Q4_K_M. Su proposito declarado no es competir en leaderboards academicos, sino ofrecer estabilidad y usabilidad en dialogos multi-turno en chino, con soporte secundario de ingles, ejecutable en GPU de consumo o incluso CPU mediante el ecosistema llama.cpp.

El modelo se presenta como una alternativa practica para despliegues locales de asistencia conversacional en chino: mantiene capacidades generales cercanas a modelos 8B de referencia (MMLU 73,14; GSM8K 89,69; C-Eval 82,76; CMMLU 81,80 segun la model card) mientras prioriza la coherencia en conversaciones sostenidas. La ventana de contexto nativa es de 32K tokens, aunque el autor recomienda mantenerse por debajo de 6K para resultados estables.

Su relevancia actual radica en la combinacion de licencia MIT, formato GGUF listo para llama.cpp/Ollama y una API compatible con OpenAI via llama-server, lo que reduce la friccion de integracion en entornos de desarrollo con hardware modesto. No obstante, el repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que se trata de un modelo muy poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (Dense) |
| Parametros totales | 8.190.735.360 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K nativo; el autor recomienda <=6K para estabilidad |
| Tipos de cuantizacion | GGUF Q4_K_M (el autor lo describe como "8-bit mixed precision") |
| Idiomas soportados | Chino (principal) e ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (unico formato publicado; ~4,7 GB de pesos, 5,0 GB de repo) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa heredada de Qwen3, con 8.190.735.360 parametros totales y sin componentes de mezcla de expertos. Se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M, lo que reduce el peso en disco a aproximadamente 4,7 GB. La model card referencia el informe tecnico de Qwen3 (arXiv:2505.09388) como origen de la arquitectura base y de los datos de comparacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La unica indicacion metodologica es que el modelo utiliza la plantilla de chat de Qwen3 y que sus resultados de evaluacion se obtuvieron mediante extraccion generativa, en contraste con el scoring few-shot de los modelos de referencia, lo que impide una comparacion directa.

## Capacidades

- Generacion de texto y dialogo multi-turno en chino, con soporte secundario de ingles.
- Razonamiento de sentido comun y respuesta a preguntas de dominio abierto.
- Resolucion de problemas matematicos (GSM8K reportado en 89,69).
- Conocimiento general y academico en chino (C-Eval 82,76; CMMLU 81,80) y en ingles (MMLU 73,14).
- Compatibilidad con la plantilla de chat de Qwen3 para estructurar conversaciones.
- Exposicion como API compatible con OpenAI mediante llama-server.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional en chino para atencion al cliente: el modelo puede gestionar dialogos multi-turno con hasta 6K tokens de contexto recomendado, suficiente para sesiones de soporte tipicas, y su formato GGUF permite desplegarlo en servidores modestos con llama-server exponiendo una API compatible con OpenAI.
- Chatbot local en equipos de consumo: al ocupar ~4,7 GB en Q4_K_M, cabe en GPUs de 8 GB de VRAM o incluso en CPU, lo que lo hace adecuado para prototipos y demos sin infraestructura cloud.
- Resolucion de problemas matematicos de nivel escolar: con un GSM8K de 89,69, puede emplearse en tutoria o generacion de ejercicios resueltos en chino, siempre con supervision humana dado el riesgo de alucinacion.
- Evaluacion de conocimiento en chino: sus resultados en C-Eval y CMMLU lo hacen util como base para tareas de QA academico en chino dentro de pipelines internos, con validacion posterior.
- Integracion en aplicaciones via API OpenAI-compatible: llama-server permite sustituir llamadas a APIs comerciales por inferencia local sin cambiar el codigo cliente, util para entornos con requisitos de privacidad o coste.
- Generacion de respuestas en ingles como idioma secundario: aunque el foco es el chino, el soporte de ingles permite tareas ligeras de generacion de texto y QA en ese idioma, con expectativas de calidad inferiores a las de modelos especializados.
- Prototipado rapido con Ollama: el autor documenta un Modelfile para crear el modelo en Ollama, lo que facilita pruebas locales en flujos de desarrollo.

## Benchmarks y rendimiento

| Benchmark | djinn-v9m-8B | Qwen3-8B-Base | Llama-3-8B-Base | Llama-3.1-8B-Base | Nemotron-3.5-Decision-8B |
|---|---:|---:|---:|---:|---:|
| GSM8K | 89,69 | 89,84 | 55,30 | — | 79,68 ※ |
| C-Eval | 82,76 | — | — | — | — |
| MMLU | 73,14 | 76,89 | 66,60 | 66,7 | 81,14 ※ |
| CMMLU | 81,80 | — | — | — | — |

Notas del autor: los valores de Qwen3 y Llama proceden del informe tecnico de Qwen3 (arXiv:2505.09388, tabla 6) y de las model cards oficiales; el modelo usa extraccion generativa frente al scoring few-shot oficial, por lo que los valores no son directamente comparables. La columna de Nemotron proviene de la model card de NVIDIA y corresponde a un modelo especializado en decision (arquitectura Ministral-3, atencion bidireccional, pasada unica), con formatos de evaluacion distintos (GSM8K de 4/10 opciones y MMLU en modo decision-throughput), tampoco comparable directamente. Modelos como DeepSeek-R1-Distill-Llama-8B solo reportan benchmarks de razonamiento (AIME / MATH-500) y no se incluyen en la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5-6 GB en Q4_K_M (pesos de ~4,7 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con >=8 GB de VRAM (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090); en entornos profesionales, A100 o H100 con holgura sobrada, aunque el modelo no los aprovecha especialmente por su tamano.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en Q4_K_M; en CPU tambien es viable mediante llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (via Modelfile), y cualquier runtime compatible con GGUF; llama-server expone API compatible con OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| djinn-v9m-8B-Q4_K_M | 8B (denso) | 32K (6K recomendado) | 73,14 | 89,69 | MIT | GGUF en HF |
| Qwen3-8B-Base | 8B (denso) | no disponible en la ficha | 76,89 | 89,84 | no disponible en la ficha | HF oficial |
| Llama-3-8B-Base | 8B (denso) | no disponible en la ficha | 66,60 | 55,30 | no disponible en la ficha | HF oficial |
| Llama-3.1-8B-Base | 8B (denso) | no disponible en la ficha | 66,7 | — | no disponible en la ficha | HF oficial |
| Nemotron-3.5-Decision-8B | 8B | no disponible en la ficha | 81,14 ※ | 79,68 ※ | no disponible en la ficha | model card NVIDIA |

Las cifras de los modelos comparados provienen de sus respectivas model cards o del informe tecnico de Qwen3 y no son directamente comparables con las de djinn-v9m por diferencias en el metodo de evaluacion (ver notas en la seccion de benchmarks). djinn-v9m se situa por debajo de Qwen3-8B-Base en MMLU y practicamente empatado en GSM8K, por encima de Llama-3-8B-Base en ambas metricas, y no ofrece datos frente a Nemotron en condiciones equivalentes.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede producir informacion inexacta o desactualizada; no debe usarse como unica base para decisiones medicas, legales o financieras.
- En contextos muy largos o con instrucciones muy repetitivas, la salida puede repetirse o truncarse; se recomienda fijar un limite razonable de longitud de salida.
- Aunque la ventana nativa es de 32K, el autor recomienda <=6K tokens para resultados estables, lo que limita el uso en conversaciones o documentos extensos.
- El soporte de ingles es secundario; la calidad esperada en ingles es inferior a la de modelos especializados en ese idioma.
- La licencia MIT se aplica a los pesos publicados, pero el autor indica que los usuarios deben cumplir los terminos del modelo base subyacente (Qwen3), cuyos detalles de licencia no se especifican en la ficha.
- No hay informacion sobre sesgos conocidos, datos de entrenamiento ni procesos de alineamiento, lo que dificulta evaluar riesgos de sesgo o toxicidad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de un modelo sin validacion comunitaria significativa, por lo que su uso en produccion deberia ir precedido de evaluacion propia.
- Los resultados de benchmarks no son directamente comparables con los de los modelos de referencia por diferencias en el metodo de evaluacion (extraccion generativa frente a scoring few-shot).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking; no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/Chad1990/djinn-v9m-8B-q4km
- Informe tecnico de Qwen3 (referenciado en la model card): arXiv:2505.09388
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Repositorio Ollama: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
