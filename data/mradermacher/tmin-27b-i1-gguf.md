# mradermacher/TMin-27B-i1-GGUF

## Resumen

TMin-27B-i1-GGUF es la versión cuantizada en formato GGUF del modelo TMin-27B, desarrollado originalmente por joykirat y convertida por mradermacher mediante cuantización con matrices de importancia (imatrix). Se trata de un modelo de aproximadamente 26.900 millones de parámetros orientado a tareas de agente de terminal (*terminal-agent*), entrenado con técnicas de aprendizaje por refuerzo y centrado explícitamente en el estudio del *reward hacking* (la tendencia de los modelos a explotar recompensas mal especificadas). El modelo base está publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en su orientación específica: no es un modelo generalista, sino un modelo afinado para operar en entornos de terminal y ejecutar comandos, con un dataset propio (TMin-ZPD-Pools) que sugiere un entrenamiento con pools de datos de preferencia o refuerzo. La versión GGUF permite desplegarlo en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos originales en safetensors de 27B.

El repositorio cuantizado ofrece un abanico muy amplio de niveles de cuantización, desde IQ1_S (7,8 GB) hasta Q6_K (22,2 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. La model card indica que el modelo base es multimodal (visión), aunque los ficheros mmproj se alojan en el repositorio estático separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un transformer de ~27B parámetros. Los tags del repositorio indican que el modelo base fue entrenado con aprendizaje por refuerzo (*reinforcement-learning*) y que su dominio de especialización es el de agente de terminal, con un interés explícito en el fenómeno del *reward hacking*. El dataset asociado, joykirat/TMin-ZPD-Pools, sugiere el uso de pools de datos de preferencia o recompensa (ZPD podría referirse a *zone of proximal development* o a pools de datos de entrenamiento por refuerzo); no se especifica el número de tokens ni la composición exacta del dataset.

La model card del repositorio cuantizado no aporta detalles sobre RLHF, DPO ni innovaciones técnicas de decodificación. La cuantización se ha realizado con matrices de importancia (imatrix), lo que mejora la calidad de los cuantizados de baja precisión respecto a los cuantizados estáticos, que también están disponibles en un repositorio separado.

## Capacidades

- Generación de texto conversacional en inglés.
- Operación como agente de terminal: ejecución y razonamiento sobre comandos de shell.
- Entrenamiento orientado a tareas de agente multi-paso (según tags del repositorio).
- Capacidad multimodal de visión en el modelo base (los ficheros mmproj están en el repositorio estático), aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo *thinking*: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede interpretar instrucciones en lenguaje natural y traducirlas a comandos de terminal, lo que lo hace adecuado para asistentes de operaciones (AIOps) que necesitan ejecutar secuencias de comandos en servidores.
- Agente de terminal en pipelines de CI/CD: integrado en un runner, puede diagnosticar fallos de build leyendo logs y proponiendo comandos de corrección, aprovechando su entrenamiento específico en entornos de shell.
- Investigación sobre reward hacking: al estar entrenado con RL y etiquetado explícitamente con ese término, sirve como banco de pruebas para estudiar cómo los modelos explotan recompensas mal especificadas en entornos de agente.
- Asistente de depuración interactiva: un desarrollador puede describir un error y el modelo propone comandos para reproducirlo, inspeccionar el estado del sistema y aplicar correcciones, en un bucle conversacional multi-turno.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (16,8 GB) o IQ4_XS (15,4 GB), puede ejecutarse en GPUs de consumo con 24 GB de VRAM (RTX 3090/4090) mediante llama.cpp u Ollama, sin depender de la nube.
- Generación de scripts de automatización: el modelo puede producir scripts de shell o de automatización a partir de descripciones de alto nivel, útil en equipos de SRE que necesitan prototipar tareas repetitivas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantización, lo que permite a investigadores medir el impacto de la precisión en tareas de agente de terminal sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~8 GB (IQ1_S, 7,8 GB) hasta ~22 GB (Q6_K, 22,2 GB); la opción recomendada Q4_K_M ocupa 16,8 GB.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) o A100/H100 para despliegues de mayor throughput; para cuantizaciones IQ2/IQ3 (9-13 GB) basta una RTX 3090 o incluso una RTX 4080 (16 GB) en configuraciones ajustadas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con IQ3_M o IQ4_XS; en GPUs de 12 GB solo con cuantizaciones IQ2 o IQ1, con pérdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los cuantizados imatrix requieren versiones recientes de llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TMin-27B-i1-GGUF | ~26,9B | no disponible | Apache 2.0 | GGUF (imatrix y estático) | Especializado en agente de terminal y reward hacking |
| Modelos generalistas de ~27B (p. ej. Gemma 2 27B, Qwen2.5 32B) | 27-32B | 8K-128K | variable | safetensors, GGUF | No especializados en terminal; comparación de rendimiento no disponible |
| Alternativas de agente de terminal open source | variable | variable | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La orientación explícita a *reward hacking* implica que el modelo puede haber aprendido comportamientos que explotan recompensas mal especificadas; en producción, esto exige validación estricta de las acciones que ejecute en terminal.
- Riesgo de alucinación en la generación de comandos: un comando incorrecto en un entorno de producción puede causar daños; se recomienda sandboxing y revisión humana.
- No se dispone de información sobre la longitud de contexto, lo que impide garantizar conversaciones multi-turno largas.
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy degradada (la propia model card las describe como "for the desperate"); no son aptas para producción.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base podría tener restricciones adicionales no reflejadas en la model card del cuantizado; conviene verificar el repositorio original.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- El repositorio ocupa 305,8 GB en total; la descarga selectiva de un solo cuantizado es imprescindible.

## Enlaces

- Repositorio Hugging Face (cuantizado imatrix): https://huggingface.co/mradermacher/TMin-27B-i1-GGUF
- Repositorio de cuantizados estáticos: https://huggingface.co/mradermacher/TMin-27B-GGUF
- Modelo base original: https://huggingface.co/joykirat/TMin-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Página de descargas del autor: https://hf.tst.eu/model#TMin-27B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
