# HyperionGrayAI/cybermodels-crypto-tls-2.4t

## Resumen

HyperionGrayAI/cybermodels-crypto-tls-2.4t (v0.4) es un adaptador LoRA de tipo PEFT especializado en criptografía defensiva aplicada y endurecimiento de TLS 1.3, desarrollado por Hyperion Gray. Se construye sobre el modelo base `hyperiongray/qwennifer-flash-2.4t` y cubre temáticas concretas como disciplina de nonces en AEAD, hashing de contraseñas, verificación en tiempo constante y gestión de claves y configuración de TLS 1.3.

El adaptador se entrenó con un método denominado GPUless native averaged MeZO combinado con pTPU VNNI, con una adaptación sparse de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluación. El repositorio incluye artefactos de trazabilidad: pesos del adaptador, configuración PEFT, un índice SQLite FTS5 de referencias offline y resultados exactos de evaluación.

Su relevancia radica en ser un ejemplo de especialización vertical de bajo coste computacional sobre un modelo grande, orientada a conocimiento técnico de seguridad defensiva, con evaluación reproducible y licencia permisiva Apache 2.0. El tamaño del repositorio es de 0.0 GB, lo que es coherente con un adaptador LoRA de rango bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`; rango 8 con adaptación sparse en `lm_head` |
| Parametros totales | No disponible (los del adaptador no se detallan; el modelo base se denomina "2.4t" pero no se especifica su número de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, con adaptación sparse sobre la capa `lm_head`. La librería declarada es PEFT y el pipeline es `text-generation`. No se detalla la arquitectura interna del modelo base (transformer, MoE u otra), por lo que no es posible confirmarla con la información disponible.

El entrenamiento se realizó con una técnica descrita por el autor como GPUless native averaged MeZO combinado con pTPU VNNI, orientada a reducir los requisitos de hardware durante el ajuste. El autor declara ausencia de fuga de pasajes entre los splits de entrenamiento y evaluación. El dominio de entrenamiento es conocimiento técnico de seguridad defensiva y criptografía aplicada: disciplina de nonces en AEAD, hashing de contraseñas, verificación en tiempo constante y configuración y gestión de claves de TLS 1.3. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a conocimiento técnico de criptografía defensiva y TLS 1.3.
- Respuesta a preguntas técnicas sobre AEAD, nonces, hashing de contraseñas, verificación en tiempo constante y gestión de claves.
- Integración con recuperación aumentada (RAG) mediante un índice SQLite FTS5 de referencias incluido en el repositorio, con evaluación específica en condición `test-rag`.
- Especialización en seguridad defensiva y ingeniería de sistemas; el autor declara un alcance estrictamente defensivo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Soporte multilingüe limitado al inglés según la metadata del modelo.

## Casos de uso

- Asistencia técnica en configuración de TLS 1.3: el adaptador puede responder consultas sobre parámetros de cifrado, suites y gestión de claves, apoyándose en el índice FTS5 incluido para fundamentar las respuestas en referencias.
- Revisión de disciplina de nonces en implementaciones AEAD: útil como apoyo en revisiones de código o documentación donde se verifique el uso correcto de nonces y la prevención de reutilización.
- Guía sobre hashing de contraseñas: puede orientar sobre algoritmos y parámetros recomendados en contextos defensivos, con recuperación de referencias offline.
- Formación interna en seguridad: sirve como base para un asistente de consulta técnica en equipos de desarrollo que necesiten respuestas acotadas al dominio criptográfico.
- Apoyo a la verificación en tiempo constante: puede explicar patrones y riesgos de comparaciones no constantes en código sensible.
- Evaluación reproducible de especialización LoRA: el repositorio incluye `eval/scores.json` y `release.json`, lo que permite reproducir y auditar el rendimiento del adaptador en tareas del dominio.
- Integración en pipelines de documentación técnica: al estar en formato PEFT y con licencia Apache 2.0, puede cargarse sobre el modelo base en flujos de generación de documentación de seguridad.

## Benchmarks y rendimiento

El autor publica una evaluación held-out sin fuga de pasajes entre entrenamiento y test:

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 262 | 47.71% | 48.85% | 3.352 | 3.188 |
| Con recuperación FTS5 (`test-rag`) | 665 | 76.24% | 76.69% | 1.522 | 1.440 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un adaptador LoRA sobre un modelo base no especificado, no puede estimarse sin conocer el tamaño y la precisión del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyos requisitos no se detallan.
- Opciones de despliegue: el repositorio usa la librería PEFT, por lo que el adaptador se carga sobre el modelo base mediante PEFT. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el entrenamiento se describe como "GPUless" (sin GPU), pero no se aportan datos sobre requisitos de inferencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (adaptadores LoRA especializados en criptografía defensiva o seguridad) en la información disponible.

## Limitaciones y advertencias

- Alcance restringido: el autor declara un dominio estrictamente defensivo y de criptografía aplicada; fuera de ese ámbito el adaptador puede degradar el rendimiento respecto al modelo base.
- Idioma: solo se declara inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones incorrectas sobre detalles técnicos de criptografía; la evaluación con recuperación FTS5 muestra mejores resultados que sin ella, lo que sugiere que conviene usar el índice incluido.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar `hyperiongray/qwennifer-flash-2.4t`, cuyas características y licencia propias no se detallan en la información disponible.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base.
- Métricas limitadas: la evaluación publicada se basa en un conjunto pequeño (262 y 665 tokens) y en una métrica de Top-1 y NLL; no hay benchmarks estándar ni evaluación de robustez o sesgos.
- Sin datos de sesgos conocidos, longitud de contexto ni cuantización disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-crypto-tls-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset cybermodels v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
