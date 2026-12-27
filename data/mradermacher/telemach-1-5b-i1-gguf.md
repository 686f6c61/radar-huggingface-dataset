# mradermacher/Telemach-1.5B-i1-GGUF

## Resumen

Telemach-1.5B-i1-GGUF es la version cuantizada en formato GGUF con calibracion imatrix del modelo LaertesAI/Telemach-1.5B, un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros orientado a generacion de codigo y flujos agente. La cuantizacion la realiza mradermacher, que publica tanto variantes estaticas (Telemach-1.5B-GGUF) como las variantes i1 con imatrix que nos ocupa.

El modelo base esta entrenado con tecnicas de refuerzo (grpo y rlvr, segun las etiquetas del repositorio) y esta disenado para ejecutarse en local mediante ollama, lm-studio, vllm y llama.cpp. Su tamano compacto permite desplegarlo en hardware de consumo, lo que resulta relevante para entornos de desarrollo con restricciones de VRAM o para pipelines de integracion continua que necesitan un generador de codigo barato y rapido.

Los idiomas declarados son ingles y aleman, y la licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales. El repositorio pesa 19,1 GB en total porque agrupa todas las variantes de cuantizacion, desde IQ1_S (0,5 GB) hasta Q6_K (1,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia no detallada en la informacion disponible) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1 imatrix) |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (i1 imatrix); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que funciona bajo la libreria transformers y que los parametros totales son 1.543.714.304. Las etiquetas del repositorio indican entrenamiento con grpo (Group Relative Policy Optimization) y rlvr (Reinforcement Learning with Verifiable Rewards), lo que sugiere un ajuste por refuerzo orientado a tareas verificables como generacion de codigo y uso de herramientas en entornos de agente. Tambien aparecen las etiquetas agent-harness y evalplus, coherentes con un entrenamiento orientado a la evaluacion de codigo y a la ejecucion de agentes.

Esta version concreta es una cuantizacion con imatrix (i1) generada por mradermacher a partir de LaertesAI/Telemach-1.5B. Las cuantizaciones i1 utilizan una matriz de importancia (imatrix) para ponderar los tensores durante la cuantizacion, lo que en la practica ofrece mejor perplejidad que las cuantizaciones estaticas equivalentes. El repositorio incluye asimismo el fichero imatrix.gguf (0,1 GB) para quien quiera generar sus propias cuantizaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo en ingles y aleman, con etiquetas especificas de code-generation y coding.
- Entrenamiento orientado a agentes (agent-harness) y a evaluacion verificable de codigo (evalplus, rlvr).
- Soporte de conversacion multi-turno (etiqueta conversational).
- Compatibilidad con endpoints compatibles (endpoints_compatible) y despliegue local via ollama, lm-studio, vllm y llama.cpp.
- Capacidades multilingues limitadas a ingles y aleman.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse con llama.cpp u ollama en un portatil o estacion de trabajo para autocompletar, generar funciones y sugerir correcciones sin enviar codigo a la nube.
- Integracion en pipelines de CI/CD: al ser un modelo de 1,5B y licencia Apache 2.0, puede invocarse desde scripts de integracion continua para generar tests, documentacion o parches sobre cambios de codigo.
- Entrenamiento y evaluacion de agentes: las etiquetas agent-harness y evalplus indican que el modelo esta pensado para ejecutarse dentro de arneses de evaluacion de agentes, por ejemplo para resolver tareas de programacion verificables.
- Prototipado de aplicaciones conversacionales: con la etiqueta conversational y soporte de endpoints compatibles, sirve como base para chatbots de desarrollo internos.
- Generacion de codigo en entornos con GPU de consumo: las variantes Q4_K_M (1,1 GB) y Q5_K_M (1,2 GB) permiten inferencia en tarjetas de 4-8 GB de VRAM con buena calidad.
- Uso educativo e investigacion en RL: al estar entrenado con GRPO y RLVR, puede servir como referencia para estudiar tecnicas de ajuste por refuerzo en modelos pequenos.
- Despliegue en entornos con memoria muy restringida: las variantes IQ2/IQ3 (0,6-0,9 GB) permiten ejecutar el modelo en dispositivos con poca RAM, aceptando la perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (IQ1_S) y 1,4 GB (Q6_K) solo para los pesos; sumar overhead de contexto KV y runtime. Para uso practico, entre 2 y 4 GB de memoria total.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4060, RTX 4090); en servidor, A100, H100 o L4 son sobredimensionadas para un modelo de 1,5B pero validas para lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, ollama, lm-studio, vllm y servidores compatibles con endpoints OpenAI (etiqueta endpoints_compatible). El modelo base en transformers tambien puede servirse con TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En la practica, un modelo de 1,5B cuantizado a Q4_K_M suele generar decenas de tokens por segundo en GPU de consumo y unos pocos tokens por segundo en CPU, pero son estimaciones generales no verificadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Telemach-1.5B-i1-GGUF | 1,54B | No disponible | Apache 2.0 | GGUF (i1 imatrix) | Orientado a codigo y agentes; en/de |
| Telemach-1.5B (base) | 1,54B | No disponible | Apache 2.0 | Transformers | Version sin cuantizar del mismo modelo |
| Telemach-1.5B-GGUF (estaticas) | 1,54B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas equivalentes de mradermacher |
| Qwen2.5-Coder-1.5B | 1,54B | 32K | Apache 2.0 | Transformers, GGUF | Alternativa conocida para codigo; contexto y benchmarks documentados publicamente |

La comparativa con modelos de terceros se limita a Qwen2.5-Coder-1.5B por ser el referente mas cercano en tamano y proposito; no se dispone de datos de benchmarks de Telemach-1.5B para una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse principalmente en ingles y aleman, el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de 1,5B; las variantes IQ1 e IQ2 degradan notablemente la calidad (el propio autor las etiqueta como "for the desperate" o "very low quality").
- Limitaciones de contexto o idioma: solo ingles y aleman; la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones adicionales conocidas.
- Caveats para produccion: el modelo base y sus cuantizaciones estan publicados por autores distintos (LaertesAI y mradermacher); las cuantizaciones de muy baja precision (IQ1, IQ2) no son recomendables para produccion. La ausencia de benchmarks publicados obliga a evaluar el modelo en la propia tarea antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Telemach-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/LaertesAI/Telemach-1.5B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Telemach-1.5B-GGUF
- Indice de cuantizaciones: https://hf.tst.eu/model#Telemach-1.5B-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
