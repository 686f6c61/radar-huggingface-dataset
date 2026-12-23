# mradermacher/RedSage-K-SFT-GRPO-GGUF

## Resumen

RedSage-K-SFT-GRPO-GGUF es la version cuantizada en formato GGUF del modelo RedSage-K-SFT-GRPO, desarrollado por RISys-Lab y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 8.190 millones de parametros basado en la familia Qwen3, especializado en ciberseguridad, uso de herramientas y traduccion de lenguaje natural a comandos de Kali Linux. El modelo ha sido entrenado mediante un pipeline de SFT (supervised fine-tuning), GRPO (group relative policy optimization) y RLVR (reinforcement learning with verifiable rewards) sobre el dataset KaliBench.

Su relevancia actual radica en que cubre un nicho muy concreto: asistentes de seguridad ofensiva y automatizacion de linea de comandos en entornos Linux. Al estar disponible en multiples cuantizaciones GGUF (desde Q2_K hasta f16), puede desplegarse en hardware de consumo con llama.cpp u Ollama, lo que facilita su uso en laboratorios de pentesting y flujos de trabajo de ciberseguridad sin depender de APIs externas.

La licencia Apache 2.0 permite uso comercial, y el modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3, un transformer decoder-only de aproximadamente 8,19 mil millones de parametros. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas o mecanismos de atencion especificos en la informacion proporcionada.

El entrenamiento combina varias etapas: primero un ajuste supervisado (SFT), seguido de optimizacion de politica con GRPO y aprendizaje por refuerzo con recompensas verificables (RLVR). El dataset utilizado es RISys-Lab/KaliBench, orientado a tareas de ciberseguridad y generacion de comandos. Esta combinacion de RLVR y GRPO sugiere que el modelo fue optimizado para tareas con respuestas verificables objetivamente, como la generacion de comandos correctos o la resolucion de problemas tecnicos. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento tecnico en el dominio de ciberseguridad.
- Traduccion de lenguaje natural a comandos de shell, especificamente orientado a Kali Linux.
- Uso de herramientas (tool calling / function calling) en el contexto de tareas de seguridad.
- Capacidades de agente y razonamiento multi-paso orientadas a flujos de pentesting.
- Generacion de codigo y scripts relacionados con seguridad informatica.
- Soporte conversacional multi-turno (etiqueta `conversational` en los metadatos).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente de pentesting en laboratorio: el modelo traduce instrucciones en lenguaje natural a comandos de Kali Linux, acelerando la ejecucion de tareas recon, escaneo y explotacion en entornos controlados.
- Automatizacion de scripts de seguridad: puede generar comandos y scripts encadenados para tareas repetitivas de auditoria, integrAndose en pipelines de CI/CD de seguridad.
- Formacion y concienciacion en ciberseguridad: sirve como tutor interactivo que explica comandos y su sintaxis en un entorno controlado, con la ventaja de ejecutarse localmente sin exponer datos.
- Agente de soporte en entornos air-gapped: al poder desplegarse en GGUF con llama.cpp u Ollama, funciona sin conexion a internet, algo critico en entornos de seguridad aislados.
- Analisis y explicacion de comandos: el modelo puede interpretar comandos existentes y explicar su proposito, util para revisiones de scripts en auditorias.
- Generacion de comandos en pipelines de automatizacion: con soporte de tool calling, puede integrarse en flujos donde un orquestador solicita comandos concretos y verifica su ejecucion.
- Asistente de documentacion tecnica: ayuda a redactar guias y procedimientos de seguridad basados en comandos de Kali Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,4 GB; Q3_K_S ~3,9 GB; Q3_K_M ~4,2 GB; Q3_K_L ~4,5 GB; IQ4_XS ~4,7 GB; Q4_K_S ~4,9 GB; Q4_K_M ~5,1 GB; Q5_K_S ~5,8 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 3060/4060 de 8 GB o superior es suficiente; para Q8_0, se recomienda 12 GB o mas (RTX 4070, RTX 3090); para f16, se recomienda A100, H100 o GPUs con 24 GB o mas.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M con GPUs de 6-8 GB; Q6_K y Q8_0 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RedSage-K-SFT-GRPO-GGUF | ~8,19 B | no disponible | Apache 2.0 | GGUF en HF (mradermacher) |
| Qwen3-8B (base) | ~8 B | no disponible | Apache 2.0 | safetensors y GGUF en HF |
| Llama 3.1 8B Instruct | ~8 B | 128K | Llama 3.1 Community | safetensors y GGUF en HF |
| Mistral 7B Instruct | ~7,3 B | 32K | Apache 2.0 | safetensors y GGUF en HF |

RedSage-K-SFT-GRPO-GGUF se diferencia de los modelos generalistas por su especializacion en ciberseguridad y Kali Linux, pero carece de datos publicos de benchmarks que permitan comparar su rendimiento cuantitativo frente a ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado sobre un dataset especifico de ciberseguridad (KaliBench), puede presentar sesgo hacia comandos y tecnicas de ese dominio.
- Riesgo de alucinacion: presente, como en cualquier modelo de ~8 B; los comandos generados deben verificarse antes de ejecutarse en produccion.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no debe emplearse para actividades ilegales; su orientacion a ciberseguridad ofensiva exige controles de uso responsable.
- Caveat para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para uso en produccion se recomienda Q4_K_M o superior. Los comandos generados por el modelo deben validarse en entornos controlados antes de ejecutarse.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/RedSage-K-SFT-GRPO-GGUF
- Modelo base en Hugging Face: https://huggingface.co/RISys-Lab/RedSage-K-SFT-GRPO
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/RedSage-K-SFT-GRPO-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#RedSage-K-SFT-GRPO-GGUF
- Dataset KaliBench: https://huggingface.co/datasets/RISys-Lab/KaliBench
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
