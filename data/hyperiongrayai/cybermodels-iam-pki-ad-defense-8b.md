# HyperionGrayAI/cybermodels-iam-pki-ad-defense-8b

## Resumen

HyperionGrayAI/cybermodels-iam-pki-ad-defense-8b (v0.4) es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3-8B, especializado en seguridad defensiva aplicada a identidad empresarial, PKI X.509 y Active Directory. Lo desarrolla Hyperion Gray (HyperionGrayAI) como parte de su familia Cybermodels, y su alcance declarado es estrictamente conocimiento defensivo y de ingenieria de sistemas.

El adaptador se entrena con una metodologia que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 en `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. El paquete incluye no solo los pesos del adaptador (`adapter_model.safetensors`), sino tambien un indice de referencia SQLite FTS5 fijado offline (`references.sqlite`) y un LoRA en formato GGUF v3 para `llama.cpp`.

Su relevancia practica esta en el enfoque hibrido: el adaptador por si solo no mejora de forma apreciable al modelo base en preguntas cerradas (42,55% frente a 42,64% de top-1), pero combinado con recuperacion FTS5 alcanza un 88,08% de top-1 frente al 87,34% del base, con una NLL de 0,863 frente a 0,901. Es decir, el valor anadido esta en el corpus de referencia y en el ajuste fino ligero, no en una mejora aislada del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-8B) con adaptador LoRA de rango 8 sobre `lm_head` (PEFT) |
| Parametros totales | 8B (heredados del modelo base; el adaptador LoRA anade un numero reducido de parametros adicionales, no cuantificado en la informacion disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (se distribuye adaptador en safetensors y LoRA GGUF v3; no se detallan cuantizaciones del base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT `adapter_model.safetensors`), GGUF v3 (`adapter.gguf` para llama.cpp), `adapter_config.json`, indice SQLite FTS5 (`references.sqlite`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) de rango 8 con adaptacion dispersa en la capa `lm_head`, montado sobre Qwen/Qwen3-8B. El autor indica que el entrenamiento se realizo con "GPUless native averaged MeZO + pTPU VNNI", una variante de optimizacion sin gradientes (MeZO, zeroth-order optimization) promediada y ejecutada sobre pTPU con instrucciones VNNI. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

El aspecto tecnico mas destacable es el diseno anti-fuga: el autor afirma que no hay leakage de pasajes entre los splits de entrenamiento y de evaluacion ("zero passage leakage between train and held-out splits"). El paquete incluye tambien un indice offline SQLite FTS5 (`references.sqlite`) que actua como base de conocimiento recuperable, de modo que el sistema completo funciona como un pipeline RAG con recuperacion por FTS5 sobre corpus fijado, y el LoRA ajusta la generacion sobre ese contexto recuperado.

## Capacidades

- Generacion de texto en ingles sobre dominios de seguridad defensiva: IAM empresarial, PKI X.509, Active Directory.
- Conocimiento especifico de hardening: aislamiento Tier-0 en Active Directory, hardening de plantillas ADCS, gMSA, Protected Users.
- Conocimiento de PKI y confianza: Certificate Transparency, OCSP, X.509.
- Conocimiento de federacion de identidad: SAML, OIDC, FIDO2.
- Integracion con recuperacion aumentada: el adaptador esta disenado para usarse junto al indice FTS5 incluido (`references.sqlite`), no como modelo aislado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente interno de hardening de Active Directory: desplegado con el indice FTS5 incluido, responde consultas sobre aislamiento Tier-0, configuracion de Protected Users y uso de gMSA, citando la referencia recuperada. El salto de 42,55% a 88,08% en top-1 con recuperacion justifica usar siempre el pipeline RAG.
- Revision de plantillas ADCS: el modelo puede orientar sobre plantillas de Certificate Services y riesgos de escalado de privilegios en entornos Windows, apoyandose en el corpus de referencia fijado.
- Soporte a equipos de PKI: consultas sobre Certificate Transparency, OCSP y validacion de cadenas X.509 en tareas de operacion y auditoria.
- Guias de federacion de identidad: asistencia sobre configuracion de SAML, OIDC y FIDO2 para equipos de identidad, con respuestas acotadas al corpus incluido.
- Formacion y onboarding de analistas SOC: generacion de explicaciones tecnicas sobre conceptos de identidad y PKI a partir de preguntas cerradas, usando el modo sin recuperacion cuando no se requiere cita.
- Integracion en pipelines de documentacion de seguridad: generacion de borradores de runbooks y checklists de hardening a partir de consultas al indice FTS5, con trazabilidad al pasaje recuperado.
- Evaluacion comparativa de configuraciones: el paquete incluye `eval/scores.json` y `release.json` de procedencia, lo que permite reproducir la evaluacion held-out y auditar el comportamiento del adaptador frente al base.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2383 | 42,64% | 42,55% | 3,440 | 3,437 |
| Con recuperacion FTS5 (`test-rag`) | 3120 | 87,34% | 88,08% | 0,901 | 0,863 |

Lectura: el adaptador no mejora al base en modo cerrado (diferencia de -0,09 puntos porcentuales en top-1, dentro del ruido) y aporta una mejora modesta pero consistente en modo RAG (+0,74 puntos en top-1 y -0,038 en NLL). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un adaptador LoRA sobre un modelo base de 8B, los requisitos son los del base Qwen3-8B mas el adaptador; el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado en la informacion disponible; depende del modelo base Qwen3-8B y de la cuantizacion elegida, no del adaptador.
- Opciones de despliegue: PEFT (via `adapter_config.json` y `adapter_model.safetensors`) y `llama.cpp` mediante el LoRA GGUF v3 (`adapter.gguf`). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de entrenamiento: el autor indica que el entrenamiento se realizo sin GPU ("GPUless", MeZO + pTPU VNNI), lo que afecta al coste de reentrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-iam-pki-ad-defense-8b | 8B (base) + LoRA rango 8 | no disponible | Seguridad defensiva IAM/PKI/AD con RAG FTS5 | apache-2.0 | Hugging Face (40 descargas) |
| Qwen/Qwen3-8B (modelo base) | 8B | no disponible en esta ficha | Generico, multilingue | no disponible en esta ficha | Hugging Face |
| Alternativas de seguridad defensiva de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es contra el propio Qwen/Qwen3-8B: el adaptador no supera al base en modo cerrado y solo aporta ventaja cuando se usa con el indice FTS5 incluido. No se dispone de datos de otros modelos comparables de seguridad defensiva en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en preguntas cerradas: 42,55% frente a 42,64% de top-1. Usarlo sin el indice FTS5 no aporta ventaja medible.
- El rendimiento depende criticamente del pipeline RAG y del indice `references.sqlite` incluido; fuera de ese corpus el comportamiento no esta caracterizado.
- Alcance declarado estrictamente defensivo: el autor lo restringe a seguridad defensiva e ingenieria de sistemas; no hay evaluacion de usos ofensivos ni garantias al respecto.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad factual mas alla de top-1 y NLL en el conjunto held-out; en dominios de seguridad, una respuesta incorrecta sobre configuracion de PKI o AD puede tener impacto operativo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-8B, que no se detallan en esta ficha.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Repositorio de 0,0 GB y solo 40 descargas: ecosistema muy pequeno, sin validacion externa conocida.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-iam-pki-ad-defense-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
