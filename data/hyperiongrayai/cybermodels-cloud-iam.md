# HyperionGrayAI/cybermodels-cloud-iam

## Resumen

HyperionGrayAI/cybermodels-cloud-iam es un adaptador LoRA de PEFT publicado por Hyperion Gray (HyperionGrayAI) sobre el modelo base Qwen/Qwen3-Coder-Next, orientado a seguridad defensiva y conocimiento tecnico de Cloud IAM, higiene de credenciales y defensa de infraestructura. El adaptador se entrena con una tecnica denominada GPUless native averaged MeZO + pTPU VNNI, con adaptacion rank-4 dispersa en `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluacion.

El modelo cubre un nicho muy concreto: politicas IAM de minimo privilegio, federacion OIDC/STS, IMDSv2, prevencion de confused-deputy y guardrails de almacenamiento. Se distribuye como adaptador PEFT (`adapter_model.safetensors` y `adapter_config.json`) junto con un indice offline SQLite FTS5 de referencias (`references.sqlite`), resultados de evaluacion held-out (`eval/scores.json`) y metadatos de procedencia (`release.json`).

Es relevante porque muestra un flujo de especializacion de bajo coste computacional (entrenamiento sin GPU mediante MeZO y pTPU VNNI) aplicado a un dominio de seguridad, con evaluacion reproducible y sin contaminacion entre train y test, algo poco habitual en adaptadores de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptacion rank-4 dispersa en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el tamano del repo figura como 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4 con adaptacion dispersa sobre la capa `lm_head`, montado sobre el modelo base Qwen/Qwen3-Coder-Next. El entrenamiento se realizo con una combinacion de MeZO (optimizacion zeroth-order con proyeccion aleatoria, sin gradientes completos) y pTPU VNNI, en un esquema que el autor describe como GPUless. El rango bajo y la dispersion en la cabeza de salida reducen el numero de parametros entrenables y el coste de memoria.

La model card indica que no existe fuga de pasajes entre los splits de entrenamiento y held-out, y que la evaluacion se realizo en dos condiciones: sin recuperacion (`test-closed`, solo pregunta) y con recuperacion FTS5 (`test-rag`). El paquete incluye el indice SQLite FTS5 de referencias usado para la condicion RAG, lo que permite reproducir la evaluacion de forma offline.

## Capacidades

- Generacion de texto especializada en seguridad defensiva y conocimiento tecnico de Cloud IAM.
- Redaccion y revision de politicas IAM de minimo privilegio.
- Configuracion y explicacion de federacion OIDC/STS.
- Recomendaciones sobre IMDSv2 y proteccion de metadatos de instancia.
- Prevencion de ataques confused-deputy.
- Guardrails de almacenamiento (storage guardrails).
- Higiene de credenciales y defensa de infraestructura.
- Integracion con recuperacion documental mediante el indice FTS5 incluido (SQLite).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Revision de politicas IAM: el modelo puede generar y auditar politicas de minimo privilegio a partir de descripciones de roles y recursos, usando el indice FTS5 incluido para fundamentar las recomendaciones en referencias.
- Hardening de instancias cloud: asistente para migrar configuraciones de metadatos a IMDSv2 y detectar exposiciones de credenciales en scripts de arranque.
- Federacion de identidades: generacion de configuraciones OIDC/STS y comprobacion de condiciones de confianza entre cuentas.
- Prevencion de confused-deputy: analisis de roles y trust policies para identificar combinaciones de permisos que permitan suplantacion entre servicios.
- Guardrails de almacenamiento: propuesta de politicas de bucket y controles de acceso basados en clasificacion de datos.
- Base de conocimiento interna de seguridad: despliegue junto al indice FTS5 como asistente offline para equipos de defensa, sin dependencia de servicios externos.
- Formacion y documentacion: generacion de guias tecnicas y checklists de higiene de credenciales a partir de las referencias indexadas.

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 265 | 31.70% | 36.23% | 4.326 | 4.159 |
| Con recuperacion FTS5 (`test-rag`) | 613 | 63.78% | 65.58% | 2.374 | 2.276 |

El adaptador mejora al base en ambas condiciones: +4.53 puntos de Top-1 en `test-closed` y +1.80 puntos en `test-rag`, con reduccion de NLL en ambos casos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un adaptador LoRA sobre Qwen/Qwen3-Coder-Next, los requisitos vienen determinados por el modelo base y la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el artefacto es un adaptador PEFT en safetensors, por lo que se carga con la libreria `peft` sobre el modelo base; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Nota: el entrenamiento se realizo en modo GPUless (MeZO + pTPU VNNI), pero la inferencia no se describe en la model card.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica comparacion publicada es frente al modelo base Qwen/Qwen3-Coder-Next en la tabla de evaluacion held-out anterior.

## Limitaciones y advertencias

- Alcance estrictamente defensivo: el adaptador esta entrenado solo para seguridad defensiva y conocimiento de sistemas; su comportamiento fuera de ese dominio no esta evaluado.
- Idioma: solo ingles (`en`); el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no se han publicado metricas de calibracion ni de tasa de alucinacion fuera del conjunto held-out.
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen/Qwen3-Coder-Next.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo.
- El tamano del repo figura como 0.0 GB y las descargas y likes son 0, lo que sugiere un artefacto recien publicado y sin validacion externa.
- Longitud de contexto y cuantizaciones soportadas no estan documentadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-cloud-iam
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
