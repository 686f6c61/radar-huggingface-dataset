# HyperionGrayAI/cybermodels-windows

## Resumen

HyperionGrayAI/cybermodels-windows (v0.4) es un adaptador LoRA de tipo PEFT especializado en seguridad defensiva e ingenieria de sistemas, desarrollado por Hyperion Gray. No es un modelo completo, sino un adaptador de rango 4 sobre `lm_head` que se aplica sobre el modelo base Qwen/Qwen3-Coder-Next, orientado a conocimiento tecnico y seguridad defensiva en ingles.

El adaptador se ha entrenado con una tecnica propietaria denominada GPUless native averaged MeZO combinada con pTPU VNNI, un enfoque de ajuste sin GPU que reduce los requisitos de infraestructura. El autor declara ausencia de fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion retenida.

Su relevancia radica en que demuestra una via de especializacion de bajo coste (adaptador de rango 4 sobre un modelo base grande) para dominios tecnicos concretos, con evaluacion publicada sobre conjuntos retenidos. El repositorio incluye el adaptador, un indice SQLite FTS5 para recuperacion offline y los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; rango 4, adaptacion sparse sobre `lm_head` |
| Parametros totales | no disponible (el adaptador no declara recuento de parametros; el repositorio ocupa 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4 con adaptacion sparse sobre la capa `lm_head`, cargado mediante la libreria PEFT. El modelo base es Qwen/Qwen3-Coder-Next, un modelo orientado a generacion de codigo y texto. La model card no detalla la arquitectura interna del modelo base ni el numero de tokens de entrenamiento.

El entrenamiento se realizo con una tecnica denominada GPUless native averaged MeZO (zeroth-order optimization) junto con pTPU VNNI, lo que permite el ajuste sin GPU dedicada. El autor declara que no existe fuga de pasajes entre los splits de entrenamiento y evaluacion retenida. El repositorio incluye ademas un indice de referencia offline en SQLite FTS5 (`references.sqlite`) para recuperacion de contexto, y metadatos de procedencia en `release.json`.

## Capacidades

- Generacion de texto en ingles con especializacion en seguridad defensiva e ingenieria de sistemas.
- Conocimiento tecnico de ciberseguridad orientado a defensa (no ofensiva), segun el alcance declarado por el autor.
- Integracion con recuperacion aumentada (RAG) mediante el indice SQLite FTS5 incluido en el repositorio.
- Adaptador ligero aplicable sobre Qwen/Qwen3-Coder-Next sin reentrenar el modelo base.
- Capacidades de codigo y razonamiento heredadas del modelo base Qwen3-Coder-Next (no detalladas en la model card).
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en respuesta a incidentes: el adaptador aporta conocimiento defensivo y puede combinarse con el indice FTS5 para recuperar referencias tecnicas concretas durante el analisis de un incidente.
- Documentacion y guias de hardening: generacion de recomendaciones de configuracion segura de sistemas Windows, apoyandose en el conocimiento especializado del adaptador.
- Analisis de configuraciones y politicas de seguridad: el modelo puede revisar ficheros de configuracion y proponer correcciones defensivas, aprovechando su especializacion y el contexto recuperado del indice.
- Formacion y concienciacion: generacion de material tecnico en ingles sobre buenas practicas de seguridad defensiva para equipos de desarrollo y operaciones.
- Base para pipelines RAG de seguridad: el indice SQLite FTS5 incluido permite montar un sistema de consulta offline sin dependencias externas, util en entornos aislados.
- Ajuste de bajo coste como referencia: sirve como ejemplo reproducible de especializacion LoRA entrenada sin GPU (MeZO + pTPU VNNI) para equipos con recursos limitados.
- Evaluacion comparativa de adaptadores: los resultados de evaluacion retenida publicados permiten medir la ganancia del adaptador frente al modelo base en tareas de conocimiento tecnico.

## Benchmarks y rendimiento

Resultados de evaluacion retenida publicados por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 175 | 46.86% | 50.86% | 3.181 | 3.119 |
| Con recuperacion FTS5 (`test-rag`) | 371 | 68.19% | 70.35% | 2.003 | 1.894 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Qwen/Qwen3-Coder-Next, cuyos requisitos no se detallan en la model card.
- El adaptador en si es de rango 4 y ocupa un espacio minimo (el repositorio completo ocupa 0.0 GB), por lo que el coste de memoria adicional es despreciable frente al modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; determinada por el modelo base.
- Opciones de despliegue: carga mediante la libreria PEFT sobre el modelo base; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este adaptador con alternativas equivalentes (adaptadores LoRA de seguridad defensiva sobre modelos base comparables). Los unicos datos comparativos publicados son frente a su propio modelo base:

| Modelo | Base | Top-1 (closed) | Top-1 (RAG) | Licencia |
|---|---|---:|---:|---|
| cybermodels-windows v0.4 (LoRA) | Qwen/Qwen3-Coder-Next | 50.86% | 70.35% | Apache 2.0 |
| Qwen/Qwen3-Coder-Next (base) | - | 46.86% | 68.19% | no disponible en la informacion |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- El alcance declarado es estrictamente seguridad defensiva e ingenieria de sistemas; usos ofensivos quedan fuera del ambito previsto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la evaluacion publicada muestra NLL de 3.119 en modo cerrado, lo que indica incertidumbre considerable sin recuperacion.
- La ganancia del adaptador sobre el modelo base es modesta (4 puntos porcentuales en Top-1 en modo cerrado, 2.16 puntos con RAG), por lo que conviene evaluar su necesidad frente al modelo base.
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-Coder-Next y la libreria PEFT; la licencia efectiva depende tambien de la del modelo base.
- La model card no detalla el dataset de entrenamiento, el numero de tokens ni la composicion, lo que limita la reproducibilidad.
- El repositorio tiene 45 descargas y 0 likes en el momento de la consulta; el ecosistema y el soporte de la comunidad son reducidos.
- No se especifican requisitos de hardware ni opciones de cuantizacion, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
