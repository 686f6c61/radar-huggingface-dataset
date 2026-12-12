# mradermacher/Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con aproximadamente 26.070 millones de parametros totales, derivado de la familia Inkling-2-Mini y sometido a un proceso de "abliteration" que elimina las capas de rechazo del modelo original, dando como resultado una variante sin censura (uncensored/decensored). El modelo base incorpora ademas capacidades multimodales, segun indican las etiquetas de la model card.

El repositorio es un trabajo de cuantizacion, no un modelo original: mradermacher aplica cuantizaciones ponderadas con imatrix sobre los pesos en formato Hugging Face del modelo base y los publica en formato GGUF para su uso con llama.cpp y herramientas compatibles. La model card menciona tecnicas de decodificacion especulativa, multi-token prediction, entrenamiento con GRPO/async-GRPO y adaptadores LoRA orientados a agentes (harness-adapter, harbor, pi). La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que ofrece un punto de acceso practico a un modelo MoE de ~26B en multiples niveles de cuantizacion (desde IQ1_S de 8,7 GB hasta Q6_K y superiores), lo que permite desplegarlo en hardware de consumo con perdida controlada de calidad. No obstante, la informacion publica disponible sobre arquitectura detallada, contexto y benchmarks es muy limitada, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL (small), entre otras; cuantizaciones ponderadas con imatrix |
| Idiomas soportados | ingles (segun campo language de la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 311,6 GB |
| Modelo base | prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated |
| Dataset de entrenamiento (base) | harness-hub/UltraTerminal |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, segun las etiquetas "moe" y "multi-token-prediction" de la model card. La informacion disponible no detalla el numero de expertos, el numero de parametros activos por token, la dimension oculta ni el mecanismo de atencion (no se confirma si emplea attention lineal, sliding window u otra variante). Tampoco se especifica la longitud de contexto nativa ni el volumen de tokens de entrenamiento.

Las etiquetas indican que el modelo base fue entrenado o ajustado con TRL, GRPO y async-GRPO, lo que sugiere un pipeline de reinforcement learning con preferencias (estilo GRPO) ademas de posibles fases de supervised fine-tuning. Se mencionan adaptadores LoRA y un componente denominado "harness-adapter" orientado a agentes. El dataset declarado es harness-hub/UltraTerminal. La variante "abliterated" implica que se han ablacionado direcciones de activacion asociadas al rechazo, eliminando el comportamiento de negativa del modelo original. El proceso de cuantizacion de mradermacher emplea imatrix (matriz de importancia) para ponderar la cuantizacion por capas, lo que mejora la calidad en cuantizaciones agresivas.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Capacidades multimodales: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Razonamiento y generacion de codigo: inferido del entrenamiento con GRPO y del dataset UltraTerminal, orientado a tareas de terminal y agentes.
- Soporte de tool calling / function calling: no confirmado explicitamente, aunque las etiquetas "agents" y "harness-adapter" apuntan a integracion en entornos de agentes.
- Multi-step reasoning y uso como agente: etiquetas "agents", "harbor" y "pi" sugieren un diseno orientado a tareas agenticas.
- Decodificacion especulativa y multi-token prediction: mencionadas como caracteristicas del modelo.
- Modo sin censura (abliterated/uncensored): el modelo no aplica rechazos ante contenido que el original bloquearia.
- Idiomas: ingles declarado; capacidades multilingues adicionales no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin capas de rechazo, comparandolo con el original para analizar sesgos y mecanismos de negativa en entornos controlados.
- Agentes autonomos de terminal: dado el dataset UltraTerminal y las etiquetas de agentes, el modelo puede integrarse en pipelines que ejecutan comandos, interpretan salidas y planifican pasos multi-turno, con la ventaja de un MoE de ~26B que puede servirse en hardware moderado mediante cuantizacion IQ4.
- Asistente de codigo en local: con cuantizaciones Q4_K_M (~17,6 GB) puede desplegarse en una GPU de 24 GB o en configuraciones multi-GPU de consumo, ofreciendo generacion de codigo sin dependencia de la nube.
- Procesamiento de imagenes y texto combinados: si se dispone de los ficheros mmproj del repositorio estatico, el modelo puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas visuales.
- Generacion de contenido creativo sin restricciones: util para escritura de ficcion, guiones o contenido que otros modelos rechazan, con la advertencia de que requiere revision humana por el riesgo de contenido inapropiado.
- Prototipado rapido con llama.cpp: gracias al amplio abanico de cuantizaciones (desde IQ1_S de 8,7 GB), permite experimentar en portatiles o equipos sin GPU dedicada, ajustando el equilibrio tamano/calidad.
- Fine-tuning posterior: al estar bajo Apache 2.0, puede servir como base para ajustes con LoRA en dominios especificos, aunque el formato GGUF no es el ideal para reentrenar (seria necesario partir del modelo base en safetensors).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - i1-IQ1_S (8,7 GB): ~10-12 GB con contexto moderado.
  - i1-IQ2_M (10,8 GB): ~12-14 GB.
  - i1-IQ3_S (12,7 GB): ~14-16 GB.
  - i1-IQ4_XS (14,5 GB): ~16-18 GB.
  - i1-Q4_K_M (17,6 GB): ~19-21 GB.
  - i1-Q5_K_M y superiores: ~22-30 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con contexto ajustado; A100 40/80 GB o H100 para cuantizaciones altas y contexto largo; RTX 3090/4080 (16-24 GB) para IQ3/IQ4.
- Cabe en GPU de consumo: si, en RTX 3090, 4080, 4090 y en GPUs de 16 GB con cuantizaciones IQ2/IQ3; las cuantizaciones IQ1 permiten incluso GPUs de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-inference (con soporte GGUF limitado), y servidores compatibles con la API de OpenAI mediante llama.cpp server.
- Latencia y throughput: no disponibles. Al ser un MoE, el throughput depende del numero de parametros activos, dato no publicado; en la practica se espera mayor velocidad que un denso de 26B equivalente, pero no puede cuantificarse sin esa cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF (este) | ~26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Variante abliterated, multimodal, orientada a agentes |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30 B (MoE, ~3 B activos) | no disponible en la busqueda | Apache 2.0 (heredada de Qwen3) | GGUF | Alternativa MoE abliterated de tamano similar, mas documentada |
| Modelo base prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated | ~26,07 B (MoE) | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |

La comparacion con Qwen3-30B-A3B es la mas directa por categoria (MoE abliterated cuantizado por el mismo autor), pero no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni otras metricas, por lo que el rendimiento real es desconocido y debe evaluarse empiricamente antes de usarlo en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la falta de datos de entrenamiento y evaluacion agrava la incertidumbre.
- Modelo abliterated: la eliminacion de capas de rechazo puede degradar la coherencia en tareas que requieren matices de seguridad y aumenta el riesgo de generar contenido danino, sesgado o inapropiado; requiere filtros externos en produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Parametros activos no disponibles: imposible estimar con precision el coste computacional real por token.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K_S): la propia model card advierte de calidad reducida ("for the desperate", "very low quality"); no recomendadas para produccion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario es responsable del cumplimiento normativo y de las implicaciones del contenido sin censura.
- Repositorio de gran tamano (311,6 GB): la descarga completa es costosa; conviene seleccionar solo la cuantizacion necesaria.
- Ficheros mmproj para vision: pueden no estar presentes en este repositorio i1; la model card remite al repositorio estatico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Inkling-2-Mini-pi-adapted-abliterated-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF
- Perfil de mradermacher en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de README de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset declarado: https://huggingface.co/datasets/harness-hub/UltraTerminal
