# HyperionGrayAI/cybermodels-soc-detection-siem-2.4t

## Resumen

HyperionGrayAI/cybermodels-soc-detection-siem-2.4t es un adaptador LoRA (PEFT) de seguridad defensiva orientado a deteccion en SOC, SIEM, reglas Sigma/YARA y pipelines de telemetria. Lo desarrolla HyperionGrayAI sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, y se publica bajo licencia Apache 2.0 con artefactos que incluyen el adaptador en safetensors, un indice SQLite FTS5 de referencia offline y resultados de evaluacion held-out.

El adaptador se entrena con una tecnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", con adaptacion rank-8 dispersa sobre `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluacion. Su ambito declarado es estrictamente conocimiento de seguridad defensiva e ingenieria de sistemas: autoria de reglas Sigma y YARA, pipelines de telemetria Sysmon/ETW/auditd/Zeek, correlacion en SIEM y reduccion de fatiga de alertas.

Es relevante porque propone un flujo de especializacion de bajo coste (entrenamiento sin GPU, adaptador pequeno y recuperacion aumentada mediante FTS5) para dominios tecnicos muy especificos, con evaluacion explicita de fuga train/test. La informacion disponible no detalla el tamano del modelo base ni su contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `hyperiongray/qwennifer-flash-2.4t`; adaptacion rank-8 dispersa en `lm_head` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 8 con adaptacion dispersa sobre la capa `lm_head`, distribuido como repo PEFT y pensado para cargarse sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. El entrenamiento emplea lo que el autor llama "GPUless native averaged MeZO + pTPU VNNI": optimizacion sin GPU basada en MeZO (zeroth-order) con promediado y aceleracion pTPU con instrucciones VNNI. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El paquete incluye un indice de referencia SQLite FTS5 fijado para recuperacion offline, resultados exactos de evaluacion held-out (`eval/scores.json`) y metadatos de procedencia (`release.json`). El autor declara ausencia de fuga de pasajes entre los splits de entrenamiento y evaluacion, lo que permite interpretar la evaluacion como una medida limpia de generalizacion del adaptador.

## Capacidades

- Generacion de texto en ingles especializada en seguridad defensiva.
- Autoria y revision de reglas Sigma y YARA.
- Diseno de pipelines de telemetria: Sysmon, ETW, auditd y Zeek.
- Correlacion de eventos en SIEM y reduccion de fatiga de alertas.
- Integracion con recuperacion aumentada mediante el indice FTS5 incluido (modo RAG).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible en la informacion.

## Casos de uso

- Ingenieria de deteccion en SOC: generar y refinar reglas Sigma a partir de descripciones de tecnicas adversarias, usando el indice FTS5 para anclar las respuestas en documentacion de referencia y reducir alucinaciones.
- Creacion de firmas YARA: redactar reglas YARA para muestras o familias de malware descritas por el analista, con el adaptador aportando vocabulario y patrones del dominio.
- Diseno de pipelines de telemetria: proponer configuraciones de Sysmon, ETW, auditd o Zeek para cubrir una tecnica MITRE ATT&CK concreta y justificar los campos necesarios.
- Correlacion en SIEM: redactar consultas y logicas de correlacion entre fuentes heterogeneas para detectar cadenas de ataque, apoyandose en la recuperacion documental offline.
- Reduccion de fatiga de alertas: analizar reglas existentes y proponer condiciones de filtrado, agrupacion o enriquecimiento que disminuyan falsos positivos.
- Asistente interno de documentacion defensiva: desplegar un chatbot de consulta sobre runbooks y guias de seguridad con recuperacion FTS5 local, sin depender de servicios externos.
- Formacion de analistas junior: servir como apoyo para explicar conceptos de deteccion y telemetria con respuestas ancladas en el corpus de referencia.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2260 | 43,36 % | 41,99 % | 2,995 | 2,959 |
| Con recuperacion FTS5 (`test-rag`) | 2981 | 91,45 % | 92,05 % | 0,585 | 0,472 |

Lectura: sin recuperacion, el adaptador no mejora el Top-1 del base (41,99 % frente a 43,36 %), aunque reduce ligeramente la NLL (2,959 frente a 2,995). Con recuperacion FTS5, el adaptador mejora tanto el Top-1 (92,05 % frente a 91,45 %) como la NLL (0,472 frente a 0,585). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `qwennifer-flash-2.4t`, cuyos parametros no se detallan. El adaptador LoRA en si es de tamano reducido (repo de 0,0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el entrenamiento se declara "GPUless", pero no se especifica el requisito de inferencia.
- Opciones de despliegue: carga mediante la libreria PEFT sobre el modelo base; el resto de servidores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros adaptadores LoRA de dominio publicados en Hugging Face, pero no hay cifras verificables para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-soc-detection-siem-2.4t | no disponible | no disponible | Top-1 92,05 % con RAG (held-out propio) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ambito restringido: el autor declara que el adaptador cubre estrictamente seguridad defensiva e ingenieria de sistemas; fuera de ese dominio su utilidad no esta evaluada.
- Solo ingles: no hay soporte multilingue declarado.
- Sin recuperacion, el adaptador no supera al base en Top-1 (41,99 % frente a 43,36 %); el modo RAG con FTS5 es practicamente necesario para obtener el rendimiento reportado.
- Riesgo de alucinacion en reglas Sigma/YARA y consultas SIEM: cualquier salida debe revisarse antes de desplegarse en produccion.
- Evaluacion limitada: los resultados provienen de un conjunto held-out propio de 2260-2981 tokens, no de benchmarks estandar ni de evaluaciones independientes.
- Repo sin traccion publica (0 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia externa de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base `qwennifer-flash-2.4t` antes de desplegar.
- El indice FTS5 es offline y fijado; su cobertura determina la calidad de las respuestas en modo RAG.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-soc-detection-siem-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: `hyperiongray/qwennifer-flash-2.4t` (referenciado en la model card; no se proporciona URL directa)
