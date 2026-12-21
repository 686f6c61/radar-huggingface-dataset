# HyperionGrayAI/cybermodels-crypto-tls-8b

## Resumen

HyperionGrayAI/cybermodels-crypto-tls-8b (v0.3) es un adaptador LoRA de especialización en seguridad defensiva, concretamente en criptografía aplicada y endurecimiento de TLS 1.3, desarrollado por Hyperion Gray sobre el modelo base Qwen/Qwen3-8B. El adaptador se centra en disciplinas como la gestión de nonces en cifrados AEAD, el hashing de contraseñas, la verificación en tiempo constante y la configuración y gestión de claves en TLS 1.3. Su alcance declarado es estrictamente defensivo y de ingeniería de sistemas.

El elemento diferencial del proyecto es su método de entrenamiento: el autor indica que se ha utilizado "GPUless native averaged MeZO + pTPU VNNI", con una adaptación rank-4 dispersa sobre `lm_head`, sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. El paquete incluye el adaptador PEFT en safetensors, su configuración, un índice de referencia offline en SQLite FTS5, los resultados exactos de evaluación y un LoRA en formato GGUF v3 para llama.cpp.

La relevancia actual radica en que demuestra un flujo de trabajo de especialización de bajo coste computacional (sin GPU dedicada) sobre un modelo de 8B, con evaluación rigurosa de fuga de datos y artefactos listos para despliegue en entornos con requisitos de seguridad. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño reportado de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptación rank-4 dispersa en `lm_head` |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; el modelo base Qwen3-8B tiene 8B parametros, pero el adaptador en si no declara su numero) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no declarada en la informacion proporcionada; depende de la configuracion del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador en safetensors y LoRA en GGUF v3; no se listan cuantizaciones del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) y GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rank-4, disperso sobre `lm_head`) acoplado al transformer Qwen/Qwen3-8B. No se trata de un modelo entrenado desde cero, sino de una especialización por adaptacion de bajo rango. El autor declara un entrenamiento "GPUless" mediante MeZO nativo promediado (optimizacion zeroth-order sin gradientes) y pTPU VNNI, una combinacion orientada a reducir los requisitos de hardware durante el ajuste. Se menciona explicitamente que no hay fuga de pasajes entre los splits de entrenamiento y de evaluacion held-out.

El alcance tematico es acotado: criptografia defensiva aplicada y endurecimiento de TLS 1.3, incluyendo disciplina de nonces en AEAD, hashing de contraseñas, verificacion en tiempo constante y configuracion y gestion de claves. El paquete incluye un indice de referencia offline en SQLite FTS5 (`references.sqlite`), lo que sugiere un diseno orientado a recuperacion aumentada (RAG) con fuentes fijadas, y artefactos de procedencia (`release.json`) y de evaluacion (`eval/scores.json`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sobre conocimiento tecnico de seguridad defensiva y criptografia aplicada.
- Razonamiento tecnico y respuesta a preguntas sobre TLS 1.3, AEAD, hashing de contraseñas y gestion de claves.
- Integracion con recuperacion mediante indice FTS5 offline (el autor reporta evaluacion en condicion `test-rag`), lo que permite respuestas fundamentadas en fuentes fijadas.
- Adaptacion ligera sobre Qwen3-8B: hereda las capacidades generales de generacion del modelo base, aunque el adaptador esta enfocado en el dominio defensivo.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.

## Casos de uso

- Asistencia a desarrolladores en configuracion de TLS 1.3: el modelo puede orientar sobre cifrados permitidos, curvas, versiones minimas y parametros de endurecimiento en servidores y clientes, apoyandose en el indice de referencia incluido para citar fuentes.
- Revision de codigo criptografico defensivo: ayuda a detectar usos incorrectos de nonces en AEAD, comparaciones no constantes o algoritmos de hashing de contraseñas inadecuados en revisiones de codigo.
- Formacion y concienciacion en seguridad: genera explicaciones tecnicas sobre disciplina de nonces, verificacion en tiempo constante y buenas practicas de gestion de claves para equipos de ingenieria.
- Soporte a auditorias internas: con el indice FTS5 offline, el modelo puede responder consultas fundamentadas sobre requisitos de TLS 1.3 en entornos sin acceso a internet, util en redes aisladas.
- Base para asistentes de documentacion de seguridad: integrado en un pipeline RAG con `references.sqlite`, puede redactar guias internas y checklists de configuracion con trazabilidad de fuentes.
- Experimentacion en ajuste eficiente sin GPU: el flujo MeZO + pTPU VNNI documentado sirve como referencia para equipos que quieran especializar modelos de 8B con recursos limitados.
- Evaluacion comparativa de especializacion: los artefactos `eval/scores.json` y `release.json` permiten reproducir y auditar el efecto del adaptador frente al modelo base en condiciones cerradas y con recuperacion.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out sin fuga de pasajes entre entrenamiento y test, comparando el modelo base con el adaptador LoRA en dos condiciones:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 262 | 49,24% | 51,91% | 5,516 | 5,459 |
| Con recuperacion FTS5 (`test-rag`) | 665 | 76,24% | 76,39% | 2,885 | 2,844 |

La mejora del adaptador es modesta pero consistente en ambas condiciones: +2,67 puntos porcentuales de Top-1 en modo cerrado y +0,15 puntos con recuperacion, con reduccion de NLL en ambos casos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en si; al ser un LoRA rank-4 sobre Qwen3-8B, la inferencia requiere cargar el modelo base Qwen3-8B. Como referencia general, un modelo de 8B en precision completa (bf16) ronda los 16 GB de VRAM, y en cuantizacion de 4 bits aproximadamente 5-6 GB, pero estos valores no estan declarados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion del modelo. El entrenamiento se declara "GPUless", pero no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible de forma explicita; depende de la cuantizacion elegida para el modelo base Qwen3-8B.
- Opciones de despliegue: se incluye un LoRA en GGUF v3 (`adapter.gguf`) para llama.cpp, ademas del adaptador PEFT en safetensors para cargar con librerias compatibles con PEFT (por ejemplo, transformers + peft). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con el propio modelo base y con la categoria de adaptadores LoRA especializados:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-crypto-tls-8b (LoRA sobre Qwen3-8B) | No disponible (base 8B) | No disponible | Top-1 51,91% cerrado / 76,39% con RAG (evaluacion propia) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B (modelo base) | 8B | No disponible en esta ficha | Top-1 49,24% cerrado / 76,24% con RAG (misma evaluacion) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de seguridad defensiva | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance muy acotado: el adaptador esta entrenado exclusivamente para seguridad defensiva y criptografia aplicada/TLS 1.3; fuera de ese dominio su comportamiento depende del modelo base y puede degradarse.
- Solo ingles: la etiqueta de idioma declarada es `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir afirmaciones tecnicas incorrectas; el diseno con indice FTS5 sugiere que las respuestas deben validarse contra fuentes, especialmente en configuraciones de seguridad criticas.
- Evaluacion limitada: los benchmarks publicados cubren solo 262 y 665 tokens en dos condiciones; no hay evaluaciones estandar (MMLU, HumanEval, etc.) ni comparativas con terceros.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, y tamano de repo reportado de 0,0 GB, lo que conviene verificar antes de adoptarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3-8B.
- El recuento de parametros del repositorio no esta verificado por la plataforma; no deben inferirse requisitos de VRAM a partir de el.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas funciones sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-crypto-tls-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
