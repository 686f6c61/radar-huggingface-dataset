# HyperionGrayAI/cybermodels-iam-pki-ad-defense-2.4t

## Resumen

HyperionGrayAI/cybermodels-iam-pki-ad-defense-2.4t (v0.4) es un adaptador LoRA de especialidad en seguridad defensiva, centrado en gestion de identidades empresariales (IAM), infraestructura de clave publica X.509 (PKI) y defensa de Active Directory. Lo desarrolla HyperionGrayAI sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, y se distribuye como adaptador PEFT con pesos en `safetensors` bajo licencia Apache 2.0.

El adaptador cubre temas concretos como aislamiento de Tier-0 en Active Directory, endurecimiento de plantillas ADCS, gMSA, Protected Users, CT/OCSP para X.509, SAML/OIDC y FIDO2. Su interes principal es metodologico: se ha entrenado con una tecnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 sobre `lm_head`, y el autor declara ausencia de fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion.

El modelo se publica junto a un indice de referencia SQLite FTS5 offline, lo que permite un modo de recuperacion (RAG) local. En evaluacion held-out, el modo con recuperacion alcanza un 91,51 % de Top-1 frente al 91,09 % del modelo base, mientras que sin recuperacion el adaptador queda ligeramente por debajo del base (45,70 % frente a 46,40 %), lo que sugiere que el valor anadido del LoRA se concentra en el flujo con recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer `hyperiongray/qwennifer-flash-2.4t`; rango 8, adaptacion dispersa en `lm_head` |
| Parametros totales | No disponible (solo se publica el adaptador; el tamano del base no se detalla) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (PEFT `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, con adaptacion dispersa aplicada a la capa `lm_head`. El entrenamiento se realizo con una tecnica descrita por el autor como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin memoria de gradientes (MeZO, zeroth-order) combinada con instrucciones VNNI sobre pTPU, orientada a reducir requisitos de hardware durante el ajuste. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El autor afirma que no existe fuga de pasajes entre los splits de entrenamiento y de evaluacion held-out. El paquete incluye un indice SQLite FTS5 de referencia offline (`references.sqlite`), `eval/scores.json` con las puntuaciones exactas de evaluacion y `release.json` con la procedencia. El alcance declarado es estrictamente conocimiento de seguridad defensiva e ingenieria de sistemas.

## Capacidades

- Generacion de texto tecnico en ingles sobre IAM empresarial, PKI X.509 y Active Directory.
- Conocimiento especifico de endurecimiento de Active Directory: aislamiento Tier-0, plantillas ADCS, gMSA y Protected Users.
- Conocimiento de PKI: Certificate Transparency, OCSP y validacion de cadenas X.509.
- Conocimiento de protocolos de identidad: SAML, OIDC y FIDO2.
- Modo de recuperacion aumentada (RAG) con indice FTS5 local, que mejora notablemente la precision Top-1 (91,51 % frente a 45,70 % sin recuperacion).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Auditoria de configuracion de Active Directory: el modelo puede responder consultas sobre aislamiento Tier-0, uso de gMSA y proteccion de cuentas privilegiadas, apoyandose en el indice FTS5 para citar referencias internas.
- Revision de plantillas ADCS: util para identificar configuraciones debiles en plantillas de certificados y proponer endurecimiento, un escenario donde el conocimiento especifico del adaptador aporta valor frente a un modelo generalista.
- Asistencia en operacion de PKI: consultas sobre OCSP, Certificate Transparency y validacion de cadenas X.509 en flujos de emision y revocacion de certificados.
- Diseno de federacion de identidad: orientacion sobre integracion SAML/OIDC y despliegue de FIDO2 en entornos empresariales.
- Base de conocimiento interna offline: al incluir `references.sqlite`, puede desplegarse en entornos sin acceso a internet para consultas de seguridad defensiva con trazabilidad documental.
- Formacion y soporte a equipos de seguridad: generacion de explicaciones tecnicas en ingles para analistas que necesitan referencias rapidas sobre controles de identidad.
- Evaluacion comparativa de configuraciones: el modo RAG permite plantear preguntas cerradas sobre politicas y obtener respuestas ancladas en el indice local.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2418 | 46,40 % | 45,70 % | 2,721 | 2,678 |
| Con recuperacion FTS5 (`test-rag`) | 3155 | 91,09 % | 91,51 % | 0,600 | 0,489 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `qwennifer-flash-2.4t`, cuyas dimensiones no se detallan. El adaptador LoRA en si ocupa un espacio minimo (repo de 0,0 GB segun la metadata de Hugging Face).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo de generacion de texto, es compatible con el ecosistema PEFT/Transformers; no se documentan integraciones concretas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota: el entrenamiento se realizo en modo "GPUless" con MeZO y pTPU VNNI, pero esto describe el proceso de ajuste, no los requisitos de inferencia.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el adaptador se compara en la propia evaluacion con su modelo base `hyperiongray/qwennifer-flash-2.4t`:

| Modelo | Top-1 (closed) | Top-1 (RAG) | NLL (RAG) | Licencia |
|---|---:|---:|---:|---|
| Base `qwennifer-flash-2.4t` | 46,40 % | 91,09 % | 0,600 | no disponible |
| LoRA `cybermodels-iam-pki-ad-defense-2.4t` | 45,70 % | 91,51 % | 0,489 | Apache 2.0 |

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en modo cerrado (45,70 % frente a 46,40 % de Top-1); su ventaja aparece solo con recuperacion FTS5.
- El alcance es estrictamente defensivo y en ingles; no se garantiza calidad en otros idiomas ni en dominios fuera de IAM, PKI y Active Directory.
- Riesgo de alucinacion en consultas tecnicas fuera del corpus de entrenamiento; se recomienda usar siempre el indice `references.sqlite` para anclar respuestas.
- No se documentan sesgos conocidos, pero el corpus es especializado y puede reflejar sesgos de las fuentes utilizadas.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base puede tener condiciones propias no detalladas en esta ficha; conviene verificar la licencia de `hyperiongray/qwennifer-flash-2.4t` antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- No se especifican longitud de contexto, cuantizaciones ni requisitos de hardware, lo que dificulta planificar un despliegue en produccion.
- El uso declarado es defensivo; no debe emplearse para actividades ofensivas.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-iam-pki-ad-defense-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
