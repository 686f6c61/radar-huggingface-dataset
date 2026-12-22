# HyperionGrayAI/cybermodels-soc-detection-siem

## Resumen

HyperionGrayAI/cybermodels-soc-detection-siem (v0.4) es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3-Coder-Next, orientado a conocimiento tecnico de seguridad defensiva: ingenieria de deteccion en SOC, SIEM, reglas Sigma y YARA, y pipelines de telemetria (Sysmon, ETW, auditd, Zeek). Lo desarrolla HyperionGrayAI y se publica bajo licencia Apache 2.0, en ingles y con pipeline de generacion de texto.

El adaptador se entrena con una tecnica denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. El repositorio incluye el adaptador (`adapter_model.safetensors`), su configuracion, un indice SQLite FTS5 de referencia offline, las puntuaciones de evaluacion y metadatos de procedencia.

Su relevancia radica en que demuestra un flujo de especializacion de bajo coste (entrenamiento sin GPU, adaptador de rango minimo) para dominios tecnicos muy concretos, con evaluacion honesta de fuga de datos y con recuperacion aumentada (RAG) sobre un indice local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; rango 8 disperso sobre `lm_head` |
| Parametros totales | No disponible (el repo ocupa 0.0 GB; solo se distribuye el adaptador, no los pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de PEFT acoplado al modelo base Qwen/Qwen3-Coder-Next. La adaptacion se aplica con rango 8 de forma dispersa sobre la capa `lm_head`, lo que reduce el numero de parametros entrenables y el coste de almacenamiento del adaptador. El autor indica que el entrenamiento se realizo con "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin gradientes (MeZO, zeroth-order) con promediado nativo y aceleracion VNNI sobre pTPU, sin GPU dedicada.

El dominio de entrenamiento es estrictamente seguridad defensiva e ingenieria de sistemas: autoria de reglas Sigma y YARA, pipelines de telemetria Sysmon, ETW, auditd y Zeek, correlacion en SIEM y reduccion de fatiga de alertas. El autor afirma que no existe fuga de pasajes entre los splits de entrenamiento y de evaluacion retenidos. El repositorio incluye ademas un indice de referencia SQLite FTS5 fijado para recuperacion offline, junto con `eval/scores.json` y `release.json` de procedencia.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva.
- Autoria y ajuste de reglas Sigma y YARA.
- Diseno y depuracion de pipelines de telemetria: Sysmon, ETW, auditd y Zeek.
- Razonamiento sobre correlacion en SIEM y reduccion de fatiga de alertas.
- Uso con recuperacion aumentada (RAG) sobre un indice FTS5 local incluido en el repositorio.
- Especializacion de dominio obtenida mediante adaptador LoRA de bajo rango, sin necesidad de reentrenar el modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autoria asistida de reglas Sigma: el modelo propone y revisa reglas de deteccion a partir de descripciones de eventos, y el analista las valida antes de desplegarlas en el SIEM. Es adecuado porque el adaptador esta entrenado especificamente en sintaxis Sigma y en logica de correlacion.
- Creacion de reglas YARA para analisis de malware: el modelo genera reglas a partir de indicadores descritos por el analista, apoyandose en el indice FTS5 para recuperar referencias tecnicas del dominio.
- Ingenieria de pipelines de telemetria: ayuda a configurar y depurar ingestas de Sysmon, ETW, auditd o Zeek, explicando campos, eventos y normalizacion de logs.
- Reduccion de fatiga de alertas: el modelo puede proponer criterios de agrupacion, supresion y priorizacion de alertas en un SIEM a partir de descripciones de falsos positivos recurrentes.
- Asistente de documentacion para equipos SOC: genera runbooks y notas tecnicas de deteccion en ingles, con recuperacion de referencias del indice local para mantener trazabilidad.
- Evaluacion de consultas de busqueda en SIEM: el modelo ayuda a traducir una hipotesis de deteccion a consultas concretas y a revisar su cobertura sobre los eventos disponibles.
- Base para especializaciones adicionales: al ser un adaptador PEFT de rango 8, puede combinarse o sustituirse en flujos de despliegue con el modelo base sin redistribuir pesos completos.

## Benchmarks y rendimiento

El autor publica una evaluacion retenida sin fuga de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2236 | 39.04% | 39.45% | 3.171 | 3.167 |
| Con recuperacion FTS5 (`test-rag`) | 2957 | 88.47% | 89.45% | 0.601 | 0.567 |

La mejora del adaptador es marginal en ambos escenarios (menos de un punto porcentual en Top-1), mientras que el salto principal proviene de la recuperacion FTS5, que eleva el Top-1 de aproximadamente 39% a cerca del 89%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Qwen/Qwen3-Coder-Next, cuyos pesos no se distribuyen en este repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el autor promociona el entrenamiento "gpuless", pero no detalla requisitos de inferencia.
- Opciones de despliegue: carga del adaptador mediante la libreria PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de seguridad defensiva sobre modelos de codigo) ni datos de rendimiento de terceros.

## Limitaciones y advertencias

- El adaptador solo aporta mejoras marginales frente al modelo base (39.04% a 39.45% en `test-closed`; 88.47% a 89.45% en `test-rag`); el rendimiento practico depende en gran medida de la recuperacion FTS5.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El ambito es estrictamente defensivo; no se documenta comportamiento en tareas ofensivas ni garantias al respecto.
- El repositorio no incluye los pesos del modelo base; es necesario descargar Qwen/Qwen3-Coder-Next por separado, con sus propios requisitos de licencia y hardware.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni requisitos de VRAM.
- Riesgo de alucinacion en reglas Sigma/YARA y en consultas SIEM: toda salida debe validarse antes de desplegarla en produccion.
- El numero de descargas (7) y de likes (0) es muy bajo, por lo que no existe validacion comunitaria significativa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-Coder-Next.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-soc-detection-siem
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
