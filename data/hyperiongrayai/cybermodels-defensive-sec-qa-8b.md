# HyperionGrayAI/cybermodels-defensive-sec-qa-8b

## Resumen

HyperionGrayAI/cybermodels-defensive-sec-qa-8b (v0.3) es un adaptador LoRA de tipo PEFT que especializa el modelo base Qwen/Qwen3-8B en conocimiento de seguridad defensiva y preguntas y respuestas tecnicas. Lo desarrolla HyperionGrayAI y se publica bajo licencia Apache 2.0 con foco en el idioma ingles. El adaptador se entrena sobre pares de preguntas y respuestas curados de Information Security StackExchange, cubriendo endurecimiento de arquitecturas, defensa en profundidad y criptografia segura.

La relevancia tecnica del proyecto reside menos en el ajuste en si y mas en su metodologia de entrenamiento: se ha usado un esquema denominado GPUless native averaged MeZO combinado con pTPU VNNI, con una adaptacion LoRA de rango 4 sobre `lm_head` de forma dispersa. El autor declara ausencia de fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion retenidos, lo que permite interpretar con mayor rigor las metricas publicadas.

El paquete incluye el adaptador en safetensors, su configuracion, un indice SQLite FTS5 de referencia empaquetado para uso offline, el fichero de puntuaciones de evaluacion y un LoRA en formato GGUF v3 para llama.cpp. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y un tamano de 0.0 GB, lo que sugiere un artefacto de publicacion muy reciente o sin trafico registrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B; rango 4 con adaptacion dispersa en `lm_head` |
| Parametros totales | No disponible (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible; se distribuye adaptador en safetensors y LoRA en GGUF v3 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF v3 (adapter.gguf), SQLite FTS5 (references.sqlite) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 acoplado a Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. La adaptacion se aplica de forma dispersa sobre la cabeza de salida (`lm_head`), lo que reduce el numero de parametros entrenables y el coste de memoria frente a un ajuste completo. El autor denomina al procedimiento "GPUless native averaged MeZO + pTPU VNNI": MeZO es un optimizador zeroth-order que estima gradientes sin retropropagacion completa, y la variante "averaged" promedia estimaciones; pTPU VNNI apunta a ejecucion sobre aceleradores con instrucciones VNNI. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

El corpus de entrenamiento procede de preguntas y respuestas defensivas de Information Security StackExchange. El autor afirma que no existe fuga de pasajes entre los splits de entrenamiento y evaluacion retenida, y publica el fichero `eval/scores.json` junto con `release.json` como trazabilidad de procedencia. Ademas del adaptador, se distribuye un indice SQLite FTS5 empaquetado para recuperacion offline, pensado para el modo RAG evaluado en la model card.

## Capacidades

- Generacion de texto en ingles orientada a conocimiento de seguridad defensiva.
- Respuesta a preguntas tecnicas sobre endurecimiento de arquitecturas, defensa en profundidad y criptografia segura.
- Recuperacion aumentada (RAG) mediante el indice FTS5 incluido, con mejora sustancial de la precision top-1 segun la evaluacion del autor.
- Uso como adaptador PEFT sobre Qwen3-8B, lo que permite cargarlo sobre el modelo base sin duplicar pesos.
- Compatibilidad con llama.cpp mediante el LoRA en GGUF v3 distribuido.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma declarada.

## Casos de uso

- Asistente interno de seguridad defensiva: el adaptador responde consultas de analistas sobre configuracion segura de servicios, segmentacion de red o politicas de defensa en profundidad, apoyandose en el indice FTS5 para citar pasajes de referencia y reducir respuestas sin fundamento.
- Base de conocimiento corporativa con RAG offline: al incluir `references.sqlite`, el sistema puede desplegarse en entornos sin salida a internet, recuperando fragmentos de Information Security StackExchange antes de generar la respuesta.
- Formacion y onboarding de equipos de operaciones: el modelo sirve como tutor de preguntas frecuentes sobre criptografia aplicada y controles de seguridad, con respuestas acotadas al dominio defensivo.
- Revision de configuraciones y checklists: integrado en un pipeline de documentacion, el modelo puede generar explicaciones de por que una opcion de configuracion concreta es segura o insegura, siempre con supervision humana.
- Soporte a mesas de ayuda de seguridad: clasificacion y respuesta preliminar a tickets tecnicos en ingles, derivando los casos que requieran analisis ofensivo o forense a un especialista.
- Evaluacion comparativa de tecnicas defensivas: el modelo puede resumir y contrastar enfoques de defensa en profundidad documentados en el corpus, util para elaborar guias internas.
- Experimentacion en investigacion sobre adaptacion eficiente: el esquema MeZO con LoRA disperso en `lm_head` es un caso de estudio replicable para quienes investigan ajuste con recursos limitados.

## Benchmarks y rendimiento

La model card publica una evaluacion retenida con fuga cero entre entrenamiento y test. Las metricas son de prediccion top-1 y NLL (log-verosimilitud negativa) sobre el conjunto de evaluacion:

| Condicion | Tokens | Base top-1 | LoRA top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1999 | 43.47% | 43.12% | 3.243 | 3.242 |
| Con recuperacion FTS5 (`test-rag`) | 2518 | 94.32% | 94.28% | 0.372 | 0.363 |

La lectura relevante es que el adaptador no mejora la precision top-1 frente al modelo base en ninguna de las dos condiciones (diferencia de -0.35 y -0.04 puntos porcentuales), y la mejora en NLL es marginal (0.001 y 0.009). La ganancia principal proviene de la recuperacion FTS5, que eleva la precision top-1 de ~43% a ~94% tanto en base como en LoRA. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre un modelo base de 8B, el requisito dominante es el del modelo base Qwen3-8B, no el del adaptador.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se describe como "GPUless" mediante MeZO y pTPU VNNI, pero no se detalla el hardware exacto empleado.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp mediante el LoRA en GGUF v3 incluido; PEFT sobre el modelo base en safetensors; el indice FTS5 se consulta localmente con SQLite.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales frente al modelo base y a la ausencia de alternativas documentadas.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-defensive-sec-qa-8b (LoRA sobre Qwen3-8B) | Adaptador rango 4; base 8B | No disponible | Top-1 43.12% closed / 94.28% RAG; NLL 3.242 / 0.363 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Top-1 43.47% closed / 94.32% RAG; NLL 3.243 / 0.372 | Apache 2.0 | Hugging Face |
| Alternativas de seguridad defensiva de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no supera al modelo base en precision top-1 en la evaluacion publicada; la mejora de NLL es marginal, por lo que el valor anadido del LoRA debe validarse en el caso de uso concreto.
- El dominio esta restringido a seguridad defensiva y conocimiento tecnico; no se documenta comportamiento en tareas ofensivas, forenses o de otro ambito.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alusion a contenido no verificado: aunque se incluye un indice FTS5 para fundamentar respuestas, el modelo puede generar afirmaciones incorrectas si se usa sin recuperacion.
- La evaluacion publicada es pequena (1999 y 2518 tokens) y de una unica fuente (Information Security StackExchange), lo que limita la generalizacion de las metricas.
- El recuento de parametros del repositorio figura como no verificado y el tamano del repo es 0.0 GB, lo que puede indicar artefactos no subidos o metadatos incompletos; conviene comprobar la integridad antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios terminos que deben respetarse.
- No se documentan mecanismos de seguridad adicionales (filtros de contenido, limites de uso) ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-defensive-sec-qa-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
