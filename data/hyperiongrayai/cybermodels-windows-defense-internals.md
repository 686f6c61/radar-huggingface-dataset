# HyperionGrayAI/cybermodels-windows-defense-internals

## Resumen

HyperionGrayAI/cybermodels-windows-defense-internals (v0.4) es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3-Coder-Next, especializado en seguridad defensiva y arquitectura interna de Windows. Lo desarrolla Hyperion Gray dentro de su familia de "cybermodels", orientada a conocimiento tecnico de seguridad con trazabilidad de fuentes. El adaptador se centra en el Security Reference Monitor, tokens, ACL y MIC, Credential Guard, VBS/HVCI, WDAC, PPL, ETW-Ti y arquitectura defensiva de drivers y kernel.

El entrenamiento se realizo con una tecnica denominada GPUless native averaged MeZO combinada con pTPU VNNI, con una adaptacion sparse de rango 8 sobre la capa `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El repositorio incluye el adaptador en safetensors, la configuracion PEFT, un indice SQLite FTS5 offline para recuperacion de referencias y los resultados exactos de evaluacion en held-out.

Es relevante porque propone un patron de especializacion de bajo coste (sin GPU dedicada para el entrenamiento, segun el autor) sobre un modelo base grande de codigo, con evaluacion reproducible y un indice de referencias empaquetado que permite medir el efecto combinado del adaptador y la recuperacion (RAG) sobre el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; adaptacion sparse de rango 8 en `lm_head` |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB; solo se distribuye el adaptador, no los pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3-Coder-Next; no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 con adaptacion sparse sobre `lm_head`, aplicado sobre el modelo base Qwen/Qwen3-Coder-Next. El entrenamiento se realizo con una tecnica propia del autor descrita como GPUless native averaged MeZO (zeroth-order optimization sin GPU) combinada con pTPU VNNI. Segun la model card, se garantiza ausencia de fuga de pasajes entre los splits de entrenamiento y de evaluacion held-out.

El repositorio incluye artefactos adicionales para reproducibilidad: un indice de referencia offline en SQLite FTS5 (`references.sqlite`), los resultados exactos de evaluacion (`eval/scores.json`) y un fichero de procedencia (`release.json`). El alcance declarado es estrictamente conocimiento de seguridad defensiva e ingenieria de sistemas, no ofensiva.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva de Windows.
- Conocimiento especifico de Security Reference Monitor, tokens, ACL y MIC.
- Cobertura de Credential Guard, VBS/HVCI, WDAC, PPL y ETW-Ti.
- Conocimiento de arquitectura defensiva de drivers y kernel de Windows.
- Integracion con recuperacion FTS5 offline (`references.sqlite`) para respuestas con referencias.
- Especializacion sobre un modelo base orientado a codigo (Qwen3-Coder-Next), lo que permite combinar conocimiento de seguridad con tareas de codigo del modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Auditoria de configuracion de seguridad en Windows: el modelo puede ayudar a interpretar politicas WDAC, niveles de integridad (MIC) y ACLs en revisiones de configuracion, apoyandose en el indice FTS5 para citar referencias.
- Formacion y soporte a equipos de defensa: respuestas tecnicas sobre Credential Guard, VBS/HVCI y PPL para ingenieros que necesitan explicaciones precisas sin salir del dominio defensivo.
- Analisis de arquitectura de drivers defensivos: consultas sobre diseno seguro de drivers en kernel de Windows, con el modelo base de codigo como apoyo para fragmentos de codigo.
- Asistencia en investigacion de incidentes: interpretacion de eventos ETW-Ti y trazas relacionadas con seguridad del kernel, con recuperacion de referencias para justificar conclusiones.
- Generacion de documentacion tecnica interna: redaccion de guias y runbooks de hardening de Windows a partir de conocimiento estructurado y referencias empaquetadas.
- Evaluacion de riesgo de configuraciones: comparar configuraciones frente a recomendaciones de seguridad (WDAC, PPL, HVCI) usando el modo RAG del indice incluido.
- Base para pipelines de RAG especializados: el indice SQLite FTS5 incluido puede servir como punto de partida para sistemas de recuperacion en entornos sin conectividad.

## Benchmarks y rendimiento

Resultados de evaluacion held-out publicados en la model card (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1478 | 44.18% | 44.59% | 2.991 | 2.972 |
| Con recuperacion FTS5 (`test-rag`) | 2370 | 89.70% | 91.81% | 0.551 | 0.450 |

Observaciones: la mejora del adaptador sobre el base es pequena en modo cerrado (+0.41 puntos de Top-1) y algo mayor con recuperacion (+2.11 puntos de Top-1 y reduccion de NLL de 0.551 a 0.450). El grueso de la mejora en precision proviene de la recuperacion FTS5, no del adaptador. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-Coder-Next y de la cuantizacion empleada, no del adaptador (que ocupa un espacio minimo en disco).
- GPU recomendadas: no disponible. El adaptador es ligero, pero la inferencia requiere cargar el modelo base completo.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con la libreria `peft` sobre el modelo base; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el entrenamiento se describe como "GPUless" (MeZO + pTPU VNNI), pero la inferencia no se documenta como ejecutable sin GPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador pertenece a la familia HyperionGrayAI/cybermodels, pero no se incluyen especificaciones ni resultados de otros miembros de la familia en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-windows-defense-internals (v0.4) | No disponible (adaptador LoRA sobre Qwen/Qwen3-Coder-Next) | No disponible | Top-1 44.59% cerrado / 91.81% con RAG | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un adaptador especializado en un dominio tecnico concreto, el conocimiento fuera de ese dominio depende integramente del modelo base.
- Riesgo de alucinacion: presente, especialmente en modo sin recuperacion (Top-1 de 44.59% en `test-closed`); se recomienda usar el indice FTS5 incluido para reducir errores.
- Limitaciones de idioma: solo ingles (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial; deben respetarse tambien las condiciones de la licencia del modelo base Qwen/Qwen3-Coder-Next.
- Alcance restringido: el autor declara explicitamente que el modelo cubre solo seguridad defensiva e ingenieria de sistemas; no debe usarse como fuente para fines ofensivos.
- Repositorio de 0.0 GB: solo contiene el adaptador y artefactos auxiliares; es imprescindible descargar el modelo base para su uso.
- Entrenamiento sin GPU (MeZO): la mejora del adaptador sobre el base es modesta en modo cerrado; conviene validar en el caso de uso concreto antes de desplegar en produccion.
- No se documentan cuantizaciones, contexto maximo efectivo ni requisitos de hardware especificos; deben verificarse frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-defense-internals
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
