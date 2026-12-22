# mradermacher/EuroLLM-22B-MeditronFO-GGUF

## Resumen

EuroLLM-22B-MeditronFO es un modelo de lenguaje de 22.637 millones de parametros especializado en dominio medico y clinico, desarrollado por EPFLiGHT como variante del proyecto EuroLLM adaptada al ambito sanitario mediante el dataset fully-open-meditron. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo parte de la arquitectura EuroLLM-22B (transformer denso) y ha sido ajustado sobre datos medicos abiertos, lo que lo orienta a tareas de comprension y generacion de texto clinico en ingles. Su relevancia actual radica en que ofrece una alternativa de codigo abierto (licencia Apache 2.0) para aplicaciones sanitarias que requieren ejecucion local y privacidad de datos, con cuantizaciones que van desde 8,8 GB (Q2_K) hasta 24,2 GB (Q8_0).

La informacion disponible sobre esta ficha proviene principalmente de los metadatos del Hub y de la model card del cuantizador; los detalles de entrenamiento, contexto y benchmarks del modelo base no estan documentados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de EuroLLM-22B; detalles no disponibles) |
| Parametros totales | 22.637.328.384 (22,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el repo base |
| Tamano del repositorio | 155,3 GB |
| Libreria | transformers (compatible con llama.cpp y derivados) |
| Modelo base | EPFLiGHT/EuroLLM-22B-MeditronFO |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo EuroLLM-22B de EPFLiGHT, un transformer denso de 22.637 millones de parametros. Sobre esa base se ha realizado un ajuste especifico de dominio medico utilizando el dataset EPFLiGHT/fully-open-meditron, orientado a contenido clinico y sanitario. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

Esta publicacion concreta es una cuantizacion estatica en GGUF realizada por mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen cuantizaciones estaticas y, en un repositorio separado, cuantizaciones ponderadas con imatrix, que suelen preservar mejor la calidad en rangos bajos de bits. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con enfasis en dominio medico y clinico.
- Comprension y redaccion de contenido sanitario (informes, resumenes, preguntas y respuestas clinicas).
- Conversacion multi-turno (el modelo esta etiquetado como "conversational").
- Ajuste de dominio sobre datos medicos abiertos (fully-open-meditron).
- Ejecucion local mediante GGUF y llama.cpp, con soporte de endpoints compatibles.
- Capacidades de razonamiento general, codigo o matematicas: no documentadas especificamente para esta variante.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento extendido o etiquetas think: no documentado.

## Casos de uso

- Asistente clinico de apoyo a la documentacion: el modelo puede redactar y resumir notas clinicas en ingles, aprovechando su ajuste sobre datos medicos abiertos para mantener terminologia y estructura propias del dominio sanitario.
- Preguntas y respuestas sobre literatura medica: para consultas de comprehension sobre guias clinicas o articulos, ejecutado en local para preservar la confidencialidad de los datos de pacientes.
- Triaje y clasificacion de sintomas en prototipos: generacion de borradores de evaluacion inicial que un profesional revisa despues, con la ventaja de que el modelo corre en infraestructura propia.
- Formacion y simulacion para estudiantes de medicina: generacion de casos clinicos, preguntas de repaso y explicaciones de conceptos medicos en ingles.
- Extraccion estructurada de informacion de informes: combinado con plantillas o post-procesado, para transformar texto clinico en campos estructurados en pipelines internos.
- Investigacion en NLP clinico: uso como modelo base ajustado en dominio para experimentos de evaluacion, fine-tuning adicional o comparativas con otros modelos medicos abiertos.
- Despliegue en entornos con requisitos de privacidad: al disponer de cuantizaciones GGUF de 8,8 a 24,2 GB, puede ejecutarse en servidores on-premise sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): aproximadamente 8,8 GB en Q2_K, 13,1-13,8 GB en Q4_K_S/Q4_K_M, 16,1 GB en Q5_K_M, 18,7 GB en Q6_K y 24,2 GB en Q8_0. Hay que anadir memoria para el contexto (KV cache), que crece con la longitud de secuencia.
- GPU recomendadas: para Q4_K_M o superiores, GPUs con 16-24 GB de VRAM (RTX 4090, RTX 3090, A10, L4). Para Q8_0, A100 40 GB, H100 o RTX 4090 con offload parcial.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizaciones Q4 o inferiores; en tarjetas de 8-12 GB solo con cuantizaciones muy bajas (Q2_K/Q3_K_S) y contexto reducido, o mediante offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (aproximadamente 45 GB en FP16).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| EuroLLM-22B-MeditronFO (GGUF) | 22,6 B | No disponible | Medico (ingles) | Apache 2.0 | GGUF |
| EuroLLM-22B (base) | 22,6 B | No disponible | General multilingue europeo | Apache 2.0 (segun repo base) | Safetensors |
| Meditron (variantes Llama) | 7 B / 70 B | No disponible en esta ficha | Medico | Depende de la variante | Safetensors / GGUF |

La comparativa se limita a modelos de la misma familia o categoria sanitaria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. La principal diferencia de esta publicacion frente al modelo base es el formato GGUF y el ajuste de dominio medico, lo que facilita el despliegue local a costa de posibles perdidas de calidad en cuantizaciones bajas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado principalmente en ingles y sobre datos medicos abiertos, puede reflejar sesgos de esas fuentes.
- Riesgo de alucinacion: relevante en dominio clinico; el modelo puede generar afirmaciones medicas incorrectas y no debe usarse como sustituto de criterio profesional.
- Limitaciones de idioma: solo ingles; no esta soportado el espanol ni otros idiomas europeos en esta variante.
- Longitud de contexto: no disponible; conviene verificar en el repo base antes de disenar aplicaciones con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso en ambito sanitario exige cumplimiento normativo adicional (dispositivos medicos, proteccion de datos) que no cubre la licencia.
- Cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; para produccion se recomienda Q4_K_M o superior, o las versiones imatrix del repo i1-GGUF.
- El repositorio ocupa 155,3 GB por incluir todas las cuantizaciones; la descarga debe hacerse seleccionando el archivo concreto.
- No se documentan capacidades de tool calling ni modo de razonamiento, por lo que no es adecuado para pipelines de agentes sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EuroLLM-22B-MeditronFO-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/EuroLLM-22B-MeditronFO
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/EuroLLM-22B-MeditronFO-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#EuroLLM-22B-MeditronFO-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
