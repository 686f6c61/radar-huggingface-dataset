# mradermacher/Telemach-7B-GGUF

## Resumen

Telemach-7B-GGUF es la coleccion de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base LaertesAI/Telemach-7B, un modelo de lenguaje de 7.615.616.512 parametros orientado a generacion de codigo y uso como agente de programacion en local. El modelo original deriva de la familia Qwen2.5-Coder y ha sido ajustado mediante GRPO y RLVR (reinforcement learning con recompensas verificables) dentro de un arnes de agentes, segun las etiquetas de la model card.

La relevancia de esta publicacion es practica: ofrece 12 variantes de cuantizacion estaticas (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB) que permiten ejecutar un modelo especializado en codigo y agentes en GPU de consumo, con soporte para Ollama, LM Studio, llama.cpp y vLLM. El repo ocupa 68,1 GB y acumula 6.228 descargas en el Hub.

Los idiomas declarados son ingles y aleman, y la licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones significativas. No se dispone de datos de contexto, arquitectura detallada ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5-Coder (no disponible el detalle exacto) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, pero las etiquetas indican que Telemach-7B se construye sobre Qwen2.5-Coder, es decir, un transformer decoder-only de aproximadamente 7,6 B de parametros. El ajuste posterior se realizo con GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards) dentro de un arnes de agentes (agent-harness), una combinacion orientada a mejorar la resolucion de tareas de programacion verificables automaticamente mediante tests.

Las etiquetas tambien mencionan EvalPlus, un benchmark de evaluacion de codigo, lo que sugiere que el entrenamiento o la evaluacion se apoyaron en pruebas de correctitud funcional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de SFT, DPO o RLHF. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en tareas verificables (segun las etiquetas code-generation y coding).
- Razonamiento orientado a agentes: el modelo esta disenado para operar dentro de arneses de agentes de programacion.
- Integracion con herramientas de agentes de codigo: cline, roo-code, continue-dev y opencode aparecen explicitamente en las etiquetas.
- Soporte conversacional (tag conversational) y compatibilidad con endpoints.
- Capacidades multilingues limitadas a ingles y aleman.
- Ejecucion local en entornos de inferencia como Ollama, LM Studio, llama.cpp y vLLM.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse en extensiones como cline, roo-code, continue-dev u opencode para autocompletar, refactorizar y explicar codigo dentro del editor, aprovechando su ajuste especifico para arneses de agentes.
- Agente autonomo de tareas de codigo: al estar entrenado con RLVR y GRPO sobre recompensas verificables, es adecuado para bucles multi-paso donde el agente edita archivos, ejecuta tests y corrige errores hasta que pasan.
- Generacion de tests unitarios: el enfasis en recompensas verificables y EvalPlus lo hace util para producir pruebas automaticas a partir de funciones o especificaciones.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (4,6 y 4,8 GB) permiten ejecutar el modelo en GPU de consumo con Ollama o LM Studio, sin depender de APIs externas, util en entornos con requisitos de privacidad.
- Revision de codigo en pipelines de CI: el modelo puede analizar diffs y sugerir correcciones o detectar patrones problematicos, ejecutandose en un servidor con vLLM y cuantizacion Q8_0.
- Documentacion tecnica bilingue (ingles/aleman): generacion de comentarios, docstrings y documentacion para equipos que trabajan en esos dos idiomas.
- Prototipado rapido de scripts: con la variante Q2_K (3,1 GB) se puede desplegar en portatiles o GPUs con poca VRAM para tareas de generacion de codigo exploratoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K unos 3,1 GB; Q3_K_S 3,6 GB; Q3_K_M 3,9 GB; Q3_K_L 4,2 GB; IQ4_XS 4,4 GB; Q4_K_S 4,6 GB; Q4_K_M 4,8 GB; Q5_K_S 5,4 GB; Q5_K_M 5,5 GB; Q6_K 6,4 GB; Q8_0 8,2 GB; f16 15,3 GB. A estos valores hay que anadir la memoria de la ventana de contexto (KV cache).
- GPU recomendadas: para f16 o Q8_0 conviene una A100, H100 o L40S; para Q4_K_M en adelante es suficiente una RTX 4090 (24 GB) o una RTX 4080 (16 GB); las variantes Q4 y Q5 caben en GPUs de 8-12 GB como RTX 3060 12 GB o RTX 4070.
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas con 8 GB o mas usando Q4_K_S o Q4_K_M; las variantes Q2_K y Q3 permiten incluso GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para las variantes de mayor precision), y el ecosistema transformers para el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telemach-7B-GGUF | ~7,6 B | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face (12 cuants) |
| Qwen2.5-Coder-7B | ~7,6 B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Modelos de codigo de ~7 B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable claramente identificable es Qwen2.5-Coder-7B, dado que Telemach-7B se basa en el segun las etiquetas de la model card. No se dispone de datos suficientes para comparar rendimiento numerico con otras alternativas de la misma categoria (como DeepSeek-Coder o CodeLlama, si se consideraran), por lo que no se incluyen datos que no esten en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; hereda los posibles sesgos del modelo base y de los datos de entrenamiento, no especificados.
- Riesgo de alucinacion: presente como en cualquier modelo de 7 B; la model card no reporta tasas de alucinacion ni evaluaciones de fiabilidad.
- Limitaciones de idioma: solo ingles y aleman, segun las etiquetas; no hay soporte declarado para castellano.
- Limitaciones de contexto: no se especifica la ventana de contexto, lo que impide planificar tareas de contexto largo sin verificar directamente el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones del modelo base LaertesAI/Telemach-7B y de Qwen2.5-Coder.
- Caveat de cuantizacion: las variantes Q2_K, Q3_K_S y Q3_K_M pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como rapidas y recomendadas.
- Caveat de produccion: el repo GGUF es una redistribucion de terceros (mradermacher), no la publicacion oficial del autor del modelo; para producción conviene validar el comportamiento con evaluaciones propias (por ejemplo EvalPlus) sobre la cuantizacion elegida.
- El tamano del repo (68,1 GB) es elevado por incluir todas las cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- [Repositorio Hugging Face de Telemach-7B-GGUF](https://huggingface.co/mradermacher/Telemach-7B-GGUF)
- [Modelo base LaertesAI/Telemach-7B](https://huggingface.co/LaertesAI/Telemach-7B)
- [Cuantizaciones weighted/imatrix (Telemach-7B-i1-GGUF)](https://huggingface.co/mradermacher/Telemach-7B-i1-GGUF)
- [Pagina de resumen de descargas del modelo](https://hf.tst.eu/model#Telemach-7B-GGUF)
- [Guia de uso de GGUF de TheBloke (referenciada en la model card)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Pagina de peticiones de cuantizacion de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Analisis de tipos de cuantizacion por Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Grafica de perplejidad de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [nethype GmbH](https://www.nethype.de/)
