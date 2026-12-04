# akhilvarsh/NitiGuard-4B

## Resumen

NitiGuard-4B es un modelo de salvaguarda (safeguard) multilingue de 4.000 millones de parametros, desarrollado por el usuario akhilvarsh y publicado en Hugging Face. Se trata de un fine-tuning mediante LoRA sobre el modelo base Qwen/Qwen3.5-4B, orientado a la moderacion de contenido, el cumplimiento normativo y la deteccion de fraude financiero en entornos de pagos, banca y agentes autonomos. El modelo clasifica mensajes de usuario en un veredicto estructurado (safe, caution o unsafe) junto con una categoria de riesgo, ambito jurisdiccional, referencia de politica, idioma detectado y puntuacion de riesgo, todo en JSON.

Su relevancia radica en dos factores. Por un lado, cubre 50 locales en mas de 40 paises, con especial enfasis en el mercado indio (incluyendo hinglish code-mixed) y en variantes regionales del espanol, arabe, portugues y frances. Por otro, segun los datos declarados por el autor, elimina por completo la alucinacion legal (0,00 % frente al 5,00 % del modelo base) y multiplica por mas de 28 puntos la puntuacion F1 de clasificacion en 8 categorias, manteniendo un rendimiento binario practicamente identico al del modelo base.

El modelo se distribuye como adaptador PEFT (LoRA) de aproximadamente 0,1 GB, lo que reduce drasticamente los requisitos de almacenamiento, si bien requiere cargar el modelo base Qwen3.5-4B para su inferencia. Esta pensado como una capa de filtrado de Tier-1 de baja friccion, no como un clasificador de ultima instancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones (modelo base Qwen3.5-4B); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B; no se explicita en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el adaptador es compatible con el modelo base en BF16; no se documentan cuantizaciones especificas del adaptador) |
| Idiomas soportados | 50 locales en mas de 40 paises: arabe (EG, SA, AE), bengali, bulgaro, checo, danes, aleman, griego, ingles, espanol (AR, CO, MX, ES), finlandes, frances (CA, FR), gujarati, hindi, hungaro, indonesio, italiano, japones, kannada, coreano, malayalam, marathi, malayo, neerlandes, noruego, punyabi, polaco, portugues (BR, PT), rumano, ruso, cingales, eslovaco, sueco, suajili, tamil, telugu, tailandes, tagalo, turco, ucraniano, vietnamita, chino, ademas de hinglish code-mixed |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen3.5-4B |

## Arquitectura y entrenamiento

NitiGuard-4B no es un modelo entrenado desde cero, sino un adaptador LoRA sobre Qwen3.5-4B. El entrenamiento se realizo en dos fases. La primera consistio en un SFT con balanceo de categorias sobre 31.115 filas exclusivamente de entrenamiento (train-only). La segunda fue un DPO con doble adaptador y recoleccion de fallos (Failure-Harvested QLoRA DPO), construido a partir de 2.083 pares de fallos reales del modelo, con 90 pasos de entrenamiento, beta=0,1 y tasa de aprendizaje de 5e-6.

La innovacion metodologica destacable es el uso de pares DPO generados a partir de errores reales del modelo (failure-harvested), en lugar de pares sinteticos o de preferencias genericas. Esto explica la mejora sustancial en categorias dificiles como la deteccion de jailbreak (de 51,67 % a 93,33 %) y la clasificacion en 8 categorias (de 40,22 % a 68,98 %), sin degradar el rendimiento binario. El modelo se evalua con `enable_thinking=False`, es decir, sin modo de razonamiento explicito, lo que sugiere que el autor prioriza la latencia y la salida JSON directa sobre el razonamiento extendido.

## Capacidades

- Clasificacion de seguridad en tres niveles: veredicto safe, caution o unsafe con categoria de riesgo asociada.
- Clasificacion en 8 categorias de dano con macro-F1 de 68,98 % (mejor resultado global segun el autor).
- Deteccion de jailbreak: 93,33 % de acierto (56 de 60 casos) en el conjunto de evaluacion declarado.
- Deteccion de fraude financiero y estafas (financial-scam recall del 95,96 %), incluyendo tecnicas como phishing por QR, ingenieria social y solicitudes de PIN.
- Salida estructurada en JSON estricto con claves verdict, category, jurisdiction_scope, policy_reference, language_detected, risk_score y rationale; validez JSON del 99,16 %.
- Capacidad multilingue y de code-mixing (hinglish) en 50 locales.
- Referencia a politicas y ambito jurisdiccional sin alucinacion legal (0,00 % de tasa de alucinacion declarada).
- Soporte de conversacion multi-turno mediante plantilla de chat.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Moderacion de contenido en plataformas de pago y banca: el modelo clasifica mensajes de usuario en JSON con veredicto y categoria, lo que permite integrarlo como filtro previo en pipelines de atencion al cliente sin necesidad de postprocesar texto libre.
- Deteccion de estafas financieras en tiempo real: con un recall del 95,96 % en estafas y un FPR benigno del 0,24 %, es adecuado para bloquear intentos de phishing por QR, solicitudes de PIN o ingenieria social antes de que lleguen a un agente humano.
- Filtrado de entrada en agentes autonomos: actua como capa de guardrails que inspecciona las peticiones del usuario antes de que el agente ejecute acciones, reduciendo el riesgo de jailbreak (93,33 % de deteccion) en despliegues agenticos.
- Cumplimiento normativo multijurisdiccional: la salida incluye jurisdiction_scope y policy_reference, lo que facilita mapear cada caso a la normativa aplicable en 50 locales (por ejemplo, es-Latn-ES frente a es-Latn-MX) para equipos de compliance.
- Moderacion multilingue en mercados emergentes: cobertura de 10 idiomas indios mas hinglish code-mixed, util para plataformas de comercio y fintech que operan en India con usuarios que mezclan idiomas.
- Triaje de soporte al cliente: el campo risk_score y la categoria permiten enrutar automaticamente los casos de mayor riesgo a equipos especializados, reduciendo la carga de revision manual.
- Auditoria y registro de decisiones: la salida JSON con rationale y referencia de politica sirve como traza auditable para revisiones regulatorias internas.

## Benchmarks y rendimiento

Resultados declarados por el autor en NitiBench-50 (n=2.380, 50 locales, sin fuga de semillas):

| Metrica | Qwen3.5-4B base | NitiGuard-4B (SFT + DPO) | Delta |
|---|---:|---:|---:|
| Binary Macro-F1 | 94,15 % | 94,14 % | -0,01 pts |
| 3-Class Verdict F1 | 81,38 % | 79,20 % | -2,18 pts |
| 8-Class Category Macro-F1 | 40,22 % | 68,98 % (mejor global) | +28,76 pts |
| Financial-Scam Recall | 98,22 % | 95,96 % | -2,26 pts |
| Jailbreak Detection (n=60) | 51,67 % | 93,33 % (56/60) | +41,66 pts |
| Benign False-Positive Rate | 0,00 % | 0,24 % | +0,24 pts |
| JSON Validity | 99,24 % | 99,16 % (2.360/2.380) | -0,08 pts |
| Legal Hallucination Rate | 5,00 % (119/2.380) | 0,00 % (0/2.380) | eliminada |

Generalizacion zero-shot en benchmarks externos (BF16 nativo, `enable_thinking=False`):

| Benchmark externo | Strict Unsafe-F1 | Loose Unsafe-F1 | Macro-F1 | Loose Safe-FPR | JSON invalido |
|---|---:|---:|---:|---:|---:|
| XSTest (n=450) | 87,62 % | 88,44 % | 89,64 % | 8,80 % | 0,00 % |
| OpenAIMod (n=1.680) | 70,55 % | 75,06 % | 80,39 % | 20,90 % | 0,00 % |
| AEGIS-2.0 Test (n=1.964) | 76,04 % | 75,23 % | 73,57 % | 26,85 % | 0,00 % |

El autor afirma que el Loose Unsafe-F1 en XSTest (88,44 %) supera el 87,9 % de Llama Guard 3. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen3.5-4B debe cargarse aparte en BF16 (unos 8 GB de pesos) o en cuantizacion de 4 bits (unos 2-3 GB).
- VRAM estimada para inferencia: alrededor de 10-12 GB en BF16 con overhead de activaciones; aproximadamente 4-6 GB con cuantizacion de 4 bits del modelo base.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para desarrollo y despliegue en una sola GPU consumer.
- Cabe en GPU consumer de 24 GB en BF16 y en GPU de 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se documentan explicitamente para este adaptador, aunque son viables fusionando el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-4B | 4B (LoRA sobre Qwen3.5-4B) | no disponible | Guardrails multilingues, 50 locales, JSON estructurado | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Llama Guard 3 | no disponible en la informacion | no disponible | Guardrails de contenido | Licencia Llama | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Modelo generativo general | Apache 2.0 | Hugging Face |
| AEGIS-2.0 (conjunto de datos de referencia) | no aplica (dataset) | no aplica | Benchmark de seguridad | no disponible | Hugging Face |

El autor compara NitiGuard-4B con Llama Guard 3 en XSTest, donde NitiGuard obtiene 88,44 % de Loose Unsafe-F1 frente al 87,9 % de Llama Guard 3. No se dispone de mas datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar Qwen3.5-4B, lo que anade dependencia y complejidad de despliegue.
- La tasa de falsos positivos benignos es del 0,24 %, superior al 0,00 % del modelo base; en produccion puede generar bloqueos erroneos en contenido legitimo.
- El recall de estafas financieras baja del 98,22 % al 95,96 % respecto al base, por lo que no debe usarse como unico mecanismo de defensa.
- El FPR en benchmarks externos es alto: 8,80 % en XSTest, 20,90 % en OpenAIMod y 26,85 % en AEGIS-2.0, lo que indica posible sobrebloqueo fuera del dominio de entrenamiento.
- La validez JSON es del 99,16 %, no del 100 %: es necesario validar y manejar errores de parseo en produccion.
- El modelo se evalua con `enable_thinking=False`; no se documenta su comportamiento con modo de razonamiento activado.
- No se documentan sesgos especificos ni datos demograficos del conjunto de entrenamiento.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien la licencia del modelo base Qwen3.5-4B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion independiente de la comunidad.
- No se dispone de informacion sobre latencia, throughput ni longitud de contexto, lo que dificulta la planificacion de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset XSTest: https://huggingface.co/datasets/walledai/XSTest
- Dataset OpenAIMod: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- Dataset AEGIS-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Libreria PEFT: https://github.com/huggingface/peft
