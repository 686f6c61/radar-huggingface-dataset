# mradermacher/Mubit-Llama-3.1-8B-CTI-Rosetta-GGUF

## Resumen

Mubit-Llama-3.1-8B-CTI-Rosetta es un ajuste fino (fine-tune) del modelo Llama 3.1 8B de Meta, especializado en inteligencia de amenazas en ciberseguridad (CTI, Cyber Threat Intelligence). Lo desarrolla MubitLabs y esta disenado para tareas de analisis de amenazas, mapeo a la matriz MITRE ATT&CK y procesamiento de informes tecnicos de seguridad. La version aqui documentada es la cuantizacion GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.1, con 8.030.261.312 parametros totales y una ventana de contexto heredada del modelo base (hasta 128.000 tokens, aunque la model card de esta version no lo explicita). Se ha entrenado sobre el dataset AI4Sec/cti-bench, orientado a evaluar y mejorar capacidades de comprension de inteligencia de amenazas.

La relevancia de esta ficha radica en que combina un modelo especializado de dominio (ciberseguridad) con cuantizaciones GGUF listas para desplegar en entornos locales, algo critico en seguridad, donde a menudo no se pueden enviar datos sensibles a APIs externas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama 3.1: hasta 128.000 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE. El modelo ha sido ajustado por MubitLabs a partir del checkpoint base de Llama 3.1 8B, especializandolo en tareas de ciberseguridad mediante el dataset AI4Sec/cti-bench, que contiene material de inteligencia de amenazas. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version documentada aqui es una cuantizacion estatica (no ponderada/imatrix) generada por mradermacher con la herramienta de cuantizacion de llama.cpp, a partir del modelo original en formato Hugging Face. Se ofrecen doce variantes de cuantizacion, desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Capacidades

- Generacion de texto y razonamiento especializado en dominios de ciberseguridad.
- Analisis de inteligencia de amenazas (CTI): interpretacion de informes, indicadores de compromiso y tacticas de adversarios.
- Mapeo a MITRE ATT&CK, segun las etiquetas del modelo.
- Conversacion multi-turno (formato conversacional).
- Comprension de texto tecnico en ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Analisis de informes de amenazas: el modelo puede resumir y extraer indicadores clave de informes CTI en ingles, aprovechando su ajuste especifico sobre cti-bench para identificar tacticas y tecnicas de adversarios.
- Mapeo a MITRE ATT&CK: util para clasificar observaciones de seguridad en tecnicas concretas de la matriz, agilizando la triage en un SOC.
- Enriquecimiento de alertas: dado un texto de alerta o un extracto de log, el modelo puede generar contexto sobre la amenaza y posibles tecnicas asociadas.
- Asistente interno de seguridad: despliegue local en una red corporativa para responder consultas sobre terminologia de ciberseguridad sin enviar datos a servicios externos, gracias a su licencia Apache 2.0 y su formato GGUF.
- Generacion de documentacion de threat intelligence: redaccion de resumenes y fichas tecnicas a partir de fuentes en ingles.
- Formacion y simulacion: escenarios de entrenamiento para analistas junior donde el modelo explica conceptos de CTI y ATT&CK en un entorno controlado y offline.
- Prototipado en local: gracias a las cuantizaciones Q4_K_M (5,0 GB) o Q5_K_M (5,8 GB), se puede integrar en pipelines de prueba con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para cuantizaciones Q4/Q5, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 o f16, se recomienda RTX 4090 (24 GB), A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q2 a Q6 con GPUs de 8-12 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Mubit-Llama-3.1-8B-CTI-Rosetta (GGUF) | 8,03 B | no disponible (base: hasta 128k) | Ciberseguridad / CTI | Apache 2.0 | GGUF |
| Llama 3.1 8B (base) | 8,03 B | hasta 128k | Generalista | Llama 3.1 Community License | safetensors, GGUF |
| Modelos CTI genericos de 7-8B | ~7-8 B | variable | Generalista | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas especializadas.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado principalmente en ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar tecnicas, indicadores o referencias a ATT&CK inexactas; requiere validacion humana en contextos de seguridad.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base Llama 3.1 y del dataset de entrenamiento.
- Es un modelo especializado y de nicho; fuera del dominio de ciberseguridad su rendimiento puede ser inferior al de un modelo generalista del mismo tamano.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la precision en tareas de razonamiento; se recomienda Q4_K_M o superior para produccion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Llama 3.1 de Meta, ya que el fine-tune deriva de el.
- No se documentan garantias de robustez frente a prompts adversarios en un dominio tan sensible como la ciberseguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mubit-Llama-3.1-8B-CTI-Rosetta-GGUF
- Modelo base (MubitLabs): https://huggingface.co/MubitLabs/Mubit-Llama-3.1-8B-CTI-Rosetta
- Dataset AI4Sec/cti-bench: https://huggingface.co/datasets/AI4Sec/cti-bench
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mubit-Llama-3.1-8B-CTI-Rosetta-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
