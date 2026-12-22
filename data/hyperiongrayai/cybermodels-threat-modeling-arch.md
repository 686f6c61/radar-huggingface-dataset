# HyperionGrayAI/cybermodels-threat-modeling-arch

## Resumen

HyperionGrayAI/cybermodels-threat-modeling-arch (v0.4) es un adaptador LoRA de tipo PEFT orientado a seguridad defensiva y arquitectura de sistemas, especializado en modelado de amenazas (STRIDE/LINDDUN), verificacion de fronteras de confianza, diseno fail-closed, contencion de radio de impacto y revisiones de arquitectura alineadas con NIST CSF 2.0 y NIST 800-53. Lo desarrolla Hyperion Gray y se publica bajo licencia Apache 2.0.

El adaptador se monta sobre el modelo base Qwen/Qwen3-Coder-Next y se entrena con una tecnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. El repositorio incluye el artefacto `adapter_model.safetensors`, `adapter_config.json`, un indice offline SQLite FTS5 de referencias (`references.sqlite`), puntuaciones de evaluacion held-out (`eval/scores.json`) y metadatos de procedencia (`release.json`).

Su relevancia radica en que es un ejemplo de especializacion ligera (LoRA de bajo rango) sobre un modelo grande de codigo, con evaluacion reproducible y enfoque estricto en conocimiento defensivo. El tamano del repositorio es de 0.0 GB, lo que confirma que solo se distribuyen los pesos del adaptador y no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; rango 8 con adaptacion dispersa en `lm_head` |
| Parametros totales | No disponible (solo se distribuye el adaptador; el modelo base no se incluye) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 entrenado con PEFT sobre Qwen/Qwen3-Coder-Next, un modelo base de generacion de texto orientado a codigo. La adaptacion se aplica de forma dispersa sobre la capa `lm_head`, lo que reduce el numero de parametros entrenables y el coste de almacenamiento del adaptador. El entrenamiento se realizo con una tecnica descrita por el autor como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin memoria de gradiente (MeZO, zeroth-order optimization) ejecutada sin GPU y con instrucciones VNNI sobre pTPU.

El autor declara que el entrenamiento se hizo sin fuga de pasajes entre los splits de entrenamiento y de evaluacion held-out, y publica las puntuaciones exactas de evaluacion en `eval/scores.json`. El repositorio tambien incluye un indice SQLite FTS5 de referencias offline (`references.sqlite`) que se usa en la condicion de evaluacion con recuperacion (RAG). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a conocimiento tecnico de seguridad defensiva.
- Modelado de amenazas sistematico con metodologias STRIDE y LINDDUN.
- Verificacion de fronteras de confianza y revision de diseno fail-closed.
- Analisis de contencion de radio de impacto (blast-radius containment).
- Revisiones de arquitectura alineadas con NIST CSF 2.0 y NIST 800-53.
- Integracion con recuperacion aumentada (RAG) mediante el indice SQLite FTS5 incluido (`references.sqlite`).
- Capacidad de generacion de texto del modelo base Qwen/Qwen3-Coder-Next (no detallada en la informacion disponible).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de arquitectura de sistemas: el adaptador puede generar analisis estructurados de fronteras de confianza y superficies de ataque sobre descripciones de arquitectura, usando el indice FTS5 para fundamentar las recomendaciones en referencias.
- Modelado de amenazas con STRIDE/LINDDUN: util para producir listas de amenazas y contramedidas por componente en fases de diseno, con trazabilidad a marcos como NIST 800-53.
- Auditoria de diseno fail-closed: el modelo puede revisar especificaciones de sistemas y senalar puntos donde el fallo abierto introduce riesgo, proponiendo controles alternativos.
- Analisis de contencion de radio de impacto: aplicable a la evaluacion de segmentacion de red, permisos y aislamiento de componentes en entornos de produccion.
- Asistencia en cumplimiento NIST CSF 2.0: puede mapear controles existentes a funciones y categorias del marco y detectar brechas documentales.
- Apoyo a equipos de seguridad en documentacion tecnica: generacion de informes de evaluacion y fichas de riesgo a partir de descripciones de sistemas, con recuperacion de referencias del indice incluido.
- Integracion en pipelines de revision de codigo o infraestructura: al estar sobre un modelo base de codigo, puede combinarse con analisis de configuraciones y manifiestos de infraestructura para detectar patrones inseguros.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out sin fuga de pasajes entre entrenamiento y test. Los resultados comparan el modelo base con el adaptador LoRA en dos condiciones:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2267 | 39.35% | 39.13% | 3.224 | 3.239 |
| Con recuperacion FTS5 (`test-rag`) | 3045 | 88.14% | 89.52% | 0.606 | 0.551 |

En la condicion sin recuperacion, el adaptador no mejora al modelo base (ligeramente inferior en Top-1 y NLL). En la condicion con recuperacion FTS5, el adaptador mejora al base en 1.38 puntos de Top-1 y reduce la NLL de 0.606 a 0.551. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-Coder-Next y de la cuantizacion elegida.
- GPU recomendadas: no disponible; el adaptador es ligero (repositorio de 0.0 GB) pero requiere cargar el modelo base.
- Si cabe en GPU de consumo: no disponible; depende del modelo base y su cuantizacion.
- Opciones de despliegue: el adaptador es PEFT y se carga con la libreria `peft` sobre el modelo base; no se detallan opciones de servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el entrenamiento se realizo con una tecnica "GPUless" (MeZO + pTPU VNNI), pero la inferencia no se describe como GPUless.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el modelo es un adaptador LoRA de rango 8 sobre Qwen/Qwen3-Coder-Next, por lo que su comparacion natural seria con otros adaptadores LoRA de seguridad defensiva sobre el mismo modelo base o sobre modelos de codigo similares; no se han encontrado datos de esos adaptadores en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-threat-modeling-arch | No disponible (LoRA rango 8) | No disponible | Top-1 89.52% con RAG (held-out propio) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; no se garantiza rendimiento en castellano u otros idiomas.
- El alcance declarado es estrictamente defensivo (seguridad defensiva e ingenieria de sistemas); no debe esperarse soporte para otros dominios.
- En la condicion sin recuperacion (test-closed), el adaptador no supera al modelo base (39.13% frente a 39.35% de Top-1), lo que sugiere que su beneficio depende del uso conjunto con el indice FTS5 incluido.
- El indice de referencias es offline y esta fijado a la version del release; su cobertura y actualizacion no estan detalladas.
- Riesgo de alucinacion: no se han publicado metricas especificas de calibracion o tasas de alucinacion fuera del conjunto held-out propio.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-Coder-Next tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el modelo base completo, por lo que el coste de despliegue en produccion depende de dicho modelo y no del tamano del adaptador.
- El numero de descargas (8) y likes (0) es muy bajo, por lo que no hay evidencia comunitaria extensa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-threat-modeling-arch
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
