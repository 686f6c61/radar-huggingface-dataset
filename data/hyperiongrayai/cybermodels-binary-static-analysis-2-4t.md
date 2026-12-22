# HyperionGrayAI/cybermodels-binary-static-analysis-2.4t

## Resumen

HyperionGrayAI/cybermodels-binary-static-analysis-2.4t (v0.4) es un adaptador LoRA de PEFT especializado en análisis estático defensivo de binarios y verificación de mitigaciones de exploits. Lo desarrolla Hyperion Gray y se monta sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, cubriendo inspección estática de ELF/PE, flujos de trabajo con radare2, verificación de hardening (PIE/RELRO/NX/CFI/canaries) y triaje aislado de malware con enfoque defensivo.

El adaptador se entrenó con una técnica denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptación rank-8 dispersa sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. El repositorio incluye el artefacto PEFT (`adapter_model.safetensors`), un índice SQLite FTS5 de referencias offline (`references.sqlite`) y los resultados exactos de evaluación (`eval/scores.json`), lo que permite reproducir el flujo de recuperación aumentada.

Es relevante porque propone un patrón de especialización de bajo coste (LoRA de rango bajo entrenado sin GPU dedicada) sobre un modelo base grande, con evaluación estricta de fuga de datos y un índice de referencias local, orientado a equipos de seguridad defensiva que necesitan asistencia técnica trazable y sin dependencia de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`; adaptación rank-8 dispersa en `lm_head` |
| Parametros totales | No disponible (solo se publica el adaptador; el tamaño del modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT, no un modelo completo: se aplica sobre `hyperiongray/qwennifer-flash-2.4t` y ajusta una adaptación de rango 8 dispersa en la capa `lm_head`. El entrenamiento emplea una combinación descrita por el autor como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimización con MeZO (zeroth-order, sin retropropagación completa) promediada de forma nativa y ejecutada sobre pTPU con instrucciones VNNI, lo que permite el ajuste sin GPU dedicada. La evaluación se realizó con separación estricta de pasajes entre entrenamiento y held-out, sin fuga.

Junto al adaptador se distribuye un índice de referencia SQLite FTS5 fijado offline (`references.sqlite`), pensado para recuperación léxica en tiempo de inferencia (patrón RAG local). El repositorio también incluye `eval/scores.json` con las puntuaciones exactas y `release.json` con la procedencia del release.

## Capacidades

- Generación de texto técnico en inglés sobre seguridad defensiva y ingeniería de sistemas.
- Inspección estática de binarios ELF y PE.
- Flujos de trabajo de análisis con radare2.
- Verificación de mitigaciones de hardening: PIE, RELRO, NX, CFI y canaries.
- Triaje defensivo de malware en entorno aislado.
- Recuperación aumentada mediante índice FTS5 local (`references.sqlite`), con respuestas ancladas a pasajes de referencia.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de hardening en pipelines de build: el adaptador puede responder consultas sobre si un binario ELF o PE cumple PIE, RELRO, NX, CFI y canaries, integrándose como paso de verificación en CI para bloquear releases con mitigaciones ausentes.
- Asistencia en triaje de muestras sospechosas: en un entorno aislado, el modelo guía la inspección estática de un binario con comandos y criterios de radare2, ayudando a clasificar indicadores sin ejecutar la muestra.
- Documentación y formación de analistas: genera explicaciones técnicas sobre técnicas de análisis estático y verificación de mitigaciones, apoyadas en el índice FTS5 para citar referencias concretas.
- Automatización de informes de análisis: a partir de la salida de herramientas estáticas (cabeceras, secciones, símbolos), el modelo redacta resúmenes estructurados de hallazgos y recomendaciones defensivas.
- Búsqueda técnica sobre corpus propio: el índice SQLite FTS5 permite consultas léxicas sobre documentación de seguridad almacenada localmente, útil en entornos sin acceso a internet.
- Revisión de configuraciones de compilación: el modelo puede orientar sobre flags y opciones del toolchain necesarias para habilitar mitigaciones concretas en binarios nuevos.
- Prototipado de especialización de bajo coste: sirve como ejemplo reproducible de ajuste LoRA con MeZO sin GPU, útil para equipos que quieran entrenar especialistas similares sobre el mismo modelo base.

## Benchmarks y rendimiento

Evaluación held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2308 | 44,15 % | 42,85 % | 2,872 | 2,843 |
| Con recuperación FTS5 (`test-rag`) | 2882 | 91,71 % | 92,02 % | 0,577 | 0,468 |

Lectura de los datos: sin recuperación, el adaptador no mejora la precisión Top-1 del modelo base (42,85 % frente a 44,15 %), aunque sí reduce la NLL (2,843 frente a 2,872). Con recuperación FTS5, la precisión sube a 92,02 % y la NLL baja a 0,468 frente a 0,577 del base, lo que indica que el beneficio principal del adaptador aparece combinado con el índice de referencias. No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM para inferencia: no disponible. Al ser un adaptador LoRA, el requisito viene determinado por el modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyas dimensiones no se detallan en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; el autor menciona entrenamiento "GPUless" con pTPU VNNI, pero no se documentan servidores de inferencia concretos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio del adaptador ocupa 0,0 GB según Hugging Face; el índice `references.sqlite` y el modelo base se distribuyen aparte.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `hyperiongray/qwennifer-flash-2.4t` actúa como línea base en la tabla de evaluación anterior (Top-1 de 44,15 % en modo cerrado y 91,71 % con recuperación FTS5), pero no se han publicado comparativas frente a otros especialistas en análisis estático de binarios.

## Limitaciones y advertencias

- Ámbito restringido: el adaptador está entrenado exclusivamente para seguridad defensiva y análisis estático; fuera de ese dominio su comportamiento no está evaluado.
- Sin recuperación, el rendimiento Top-1 es inferior al del modelo base (42,85 % frente a 44,15 %); el uso previsto depende del índice FTS5.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de alucinación en detalles técnicos de binarios concretos: las respuestas deben contrastarse con las herramientas reales (radare2, readelf, checksec, etc.).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- El tamaño real del modelo base y la longitud de contexto no se publican, lo que dificulta planificar el despliegue.
- El índice de referencias es estático y offline: no se actualiza automáticamente con nuevas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-binary-static-analysis-2.4t
- Dataset del equipo y catálogo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset del release v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
