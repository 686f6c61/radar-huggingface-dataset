# HyperionGrayAI/cybermodels-iam-pki-ad-defense

## Resumen

HyperionGrayAI/cybermodels-iam-pki-ad-defense (v0.4) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, especializado en seguridad defensiva y conocimiento tecnico de IAM empresarial, PKI X.509 y Active Directory. Lo desarrolla HyperionGrayAI dentro de su familia Cybermodels, y su alcance declarado es estrictamente defensivo: aislamiento Tier-0, endurecimiento de plantillas ADCS, gMSA, Protected Users, CT/OCSP, SAML/OIDC y FIDO2.

El adaptador se entrena con una tecnica denominada GPUless native averaged MeZO + pTPU VNNI, con adaptacion dispersa de rango 8 sobre `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluacion. El repositorio incluye el adaptador safetensors, la configuracion PEFT, un indice SQLite FTS5 de referencias offline y los resultados exactos de evaluacion held-out.

Su relevancia practica reside en que demuestra un flujo de especializacion de bajo coste (sin GPU dedicada) sobre un modelo de codigo grande, con evaluacion reproducible y verificable. No obstante, los resultados publicados muestran que la mejora solo aparece cuando se combina con recuperacion FTS5: en modo cerrado el LoRA no supera al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; rango 8, adaptacion dispersa en `lm_head` |
| Parametros totales | No disponible (corresponden al modelo base Qwen/Qwen3-Coder-Next; el adaptador es de rango 8) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; indice SQLite FTS5 (references.sqlite) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3-Coder-Next, con adaptacion dispersa limitada a la capa `lm_head`. El entrenamiento se realizo con una tecnica propietaria descrita como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin memoria de gradiente (MeZO, zeroth-order) ejecutada sobre CPU con instrucciones VNNI, sin requerir GPU dedicada. La model card indica que se garantiza ausencia de fuga de pasajes entre los conjuntos de entrenamiento y held-out.

El repositorio incluye un indice de referencias offline en SQLite FTS5 (`references.sqlite`) pensado para recuperacion en tiempo de inferencia, junto con `eval/scores.json` y `release.json` de procedencia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva: IAM empresarial, PKI X.509, Active Directory.
- Conocimiento especifico de endurecimiento de Active Directory: aislamiento Tier-0, plantillas ADCS, gMSA, Protected Users.
- Conocimiento de PKI y confianza: Certificate Transparency, OCSP, cadenas de confianza X.509.
- Conocimiento de federacion de identidad: SAML, OIDC y autenticacion sin contrasena con FIDO2.
- Integracion con recuperacion aumentada mediante indice FTS5 offline incluido en el repositorio.
- Capacidad de codigo heredada del modelo base Qwen/Qwen3-Coder-Next (no evaluada de forma especifica en la informacion disponible).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente de endurecimiento de Active Directory: el adaptador responde consultas sobre aislamiento Tier-0, configuracion de Protected Users y uso de gMSA, apoyandose en el indice FTS5 incluido para citar referencias concretas.
- Revision de plantillas ADCS: ayuda a identificar configuraciones inseguras en plantillas de Certificate Services y a proponer cambios de endurecimiento, un escenario donde el conocimiento especifico del dominio reduce las alucinaciones frente a un modelo generico.
- Guia operativa de PKI y confianza: soporte para disenar y auditar cadenas X.509, politicas de OCSP y despliegue de Certificate Transparency en entornos corporativos.
- Integracion de autenticacion federada: asistencia en la configuracion de SAML y OIDC, y en la migracion a FIDO2, con respuestas apoyadas en recuperacion documental.
- Base para un asistente RAG interno de seguridad: el repositorio ya incluye un indice SQLite FTS5 y resultados de evaluacion en modo RAG, lo que facilita montar un pipeline de consulta sobre documentacion propia.
- Evaluacion de pipelines de especializacion de bajo coste: el adaptador sirve como referencia reproducible para equipos que quieran entrenar LoRA sin GPU usando MeZO y medir el efecto de la recuperacion frente al modelo base.
- Formacion y concienciacion: generacion de explicaciones tecnicas sobre conceptos de identidad y PKI para equipos de operaciones, siempre en ingles.

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2383 | 43,56 % | 43,39 % | 3,001 | 3,011 |
| Con recuperacion FTS5 (`test-rag`) | 3120 | 86,35 % | 87,34 % | 0,704 | 0,661 |

Lectura de los datos: en modo cerrado el adaptador no mejora al modelo base (Top-1 ligeramente inferior y NLL ligeramente superior). La mejora aparece con recuperacion FTS5, donde el LoRA pasa de 86,35 % a 87,34 % de Top-1 y reduce la NLL de 0,704 a 0,661. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-Coder-Next y de la cuantizacion elegida.
- GPU recomendadas: no disponible. El entrenamiento se declara "GPUless" (MeZO sobre CPU con VNNI), pero la inferencia del modelo base requiere recursos no especificados.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT sobre safetensors, por lo que es compatible con el ecosistema Hugging Face Transformers y PEFT; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este adaptador con alternativas de la misma categoria (LoRA de seguridad defensiva sobre modelos de codigo). La informacion proporcionada no incluye modelos comparables ni sus metricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-iam-pki-ad-defense | Adaptador LoRA rango 8 sobre Qwen/Qwen3-Coder-Next | No disponible | Top-1 87,34 % con FTS5 (held-out propio) | Apache 2.0 | Hugging Face (6 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en modo cerrado (Top-1 43,39 % frente a 43,56 %); su utilidad practica depende de usar recuperacion FTS5.
- Solo soporta ingles; no hay evaluacion multilingue.
- El alcance declarado es estrictamente defensivo; no se documentan salvaguardas frente a usos ofensivos.
- La evaluacion se limita a un conjunto held-out propio (2383 y 3120 tokens), sin benchmarks estandar publicados, por lo que la generalizacion fuera de ese dominio no esta verificada.
- El repositorio tiene 0,0 GB y 6 descargas: el ecosistema y el soporte de la comunidad son minimos.
- La tecnica de entrenamiento (MeZO + pTPU VNNI) y el indice FTS5 son especificos del autor; no se documenta compatibilidad con herramientas estandar de despliegue.
- Riesgo de alucinacion en detalles de configuracion de seguridad: conviene verificar cualquier recomendacion operativa contra documentacion oficial antes de aplicarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-Coder-Next tiene sus propias condiciones que deben revisarse por separado.
- No se especifican sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-iam-pki-ad-defense
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
