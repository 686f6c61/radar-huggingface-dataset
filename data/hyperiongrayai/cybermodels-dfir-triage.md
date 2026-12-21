# HyperionGrayAI/cybermodels-dfir-triage

## Resumen

HyperionGrayAI/cybermodels-dfir-triage (v0.3) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray para tareas de respuesta ante incidentes, forense digital y triaje defensivo. No es un modelo completo, sino un ajuste fino de rango 4 sobre la cabeza `lm_head` que especializa al modelo base en conocimiento tecnico de seguridad defensiva: contencion de incidentes segun NIST SP 800-61, preservacion de evidencia volatil, correlacion de logs, triaje de persistencia y recuperacion.

El adaptador se entrena con una tecnica denominada GPUless native averaged MeZO + pTPU VNNI, orientada a reducir requisitos de computo y memoria durante el ajuste. El repositorio incluye el adaptador en safetensors, su configuracion, un indice SQLite FTS5 offline de referencias y los resultados exactos de evaluacion sobre un conjunto de test sin fuga de pasajes entre entrenamiento y evaluacion.

Su relevancia radica en que demuestra un patron de especializacion de bajo coste (LoRA rango 4) sobre un modelo de codigo grande, con evaluacion reproducible y trazabilidad de procedencia (release.json), lo que resulta util para equipos de seguridad que quieren un asistente de triaje con conocimiento acotado y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; rango 4 con adaptacion dispersa en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-Coder-Next no especifica cifra en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 sobre Qwen/Qwen3-Coder-Next, con adaptacion dispersa aplicada a la cabeza `lm_head`. El entrenamiento utiliza la tecnica GPUless native averaged MeZO (Zero-Order optimization) combinada con pTPU VNNI, un enfoque de ajuste sin GPU que reduce el coste computacional y de memoria. El alcance del ajuste se restringe estrictamente a seguridad defensiva e ingenieria de sistemas, especificamente respuesta ante incidentes, forense y triaje.

La evaluacion se realizo sobre un conjunto de test con cero fuga de pasajes entre entrenamiento y particiones retenidas. El repositorio incluye un indice SQLite FTS5 offline de referencias (references.sqlite) que permite recuperacion aumentada durante la inferencia, ademas de los resultados exactos de evaluacion en eval/scores.json y metadatos de procedencia en release.json.

## Capacidades

- Generacion de texto especializada en seguridad defensiva, respuesta ante incidentes y forense digital.
- Conocimiento de contencion de incidentes segun NIST SP 800-61.
- Preservacion de evidencia volatil y correlacion de logs.
- Triaje de mecanismos de persistencia y procedimientos de recuperacion.
- Recuperacion aumentada mediante indice FTS5 offline (referencias SQLite) para respuestas fundamentadas en fuentes.
- Generacion de texto en ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Triaje de incidentes en un SOC: el adaptador puede clasificar y priorizar alertas de seguridad siguiendo el marco NIST SP 800-61, integrandose en flujos de respuesta donde el analista necesita orientacion estructurada sobre contencion y recuperacion.
- Guia de preservacion de evidencia volatil: el modelo puede asistir en la identificacion de artefactos volatiles criticos (memoria, conexiones de red, procesos) antes de que se pierdan durante una respuesta ante incidentes.
- Correlacion de logs para forense: con el indice FTS5 de referencias, el modelo puede apoyar la interpretacion de eventos de log y la reconstruccion de cadenas de ataque en investigaciones post-incidente.
- Analisis de persistencia: el adaptador puede orientar sobre mecanismos de persistencia comunes y procedimientos de triaje para detectarlos y eliminarlos en sistemas comprometidos.
- Documentacion de runbooks defensivos: generacion de procedimientos de respuesta y recuperacion alineados con buenas practicas de seguridad defensiva.
- Asistente de conocimiento para equipos de ingenieria de sistemas: consulta de referencia sobre configuracion segura y recuperacion de sistemas tras incidentes, con respuestas fundamentadas en el indice de referencias incluido.

## Benchmarks y rendimiento

Resultados de evaluacion sobre conjunto retenido (sin fuga de pasajes entre entrenamiento y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 240 | 34,17 % | 36,25 % | 4,724 | 4,588 |
| Con recuperacion FTS5 (`test-rag`) | 673 | 68,65 % | 69,39 % | 2,376 | 2,319 |

El adaptador mejora ligeramente al modelo base tanto en Top-1 como en NLL en ambas condiciones. La recuperacion FTS5 aporta la mayor ganancia (de ~36 % a ~69 % en Top-1), lo que indica que el rendimiento depende en gran medida del indice de referencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un adaptador LoRA sobre Qwen3-Coder-Next, los requisitos de memoria vienen determinados por el modelo base, cuyo tamano no se especifica en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; no se documentan opciones especificas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo es un adaptador LoRA especializado en seguridad defensiva sobre Qwen3-Coder-Next; no se dispone de cifras de parametros, contexto ni rendimiento de alternativas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El adaptador esta restringido a seguridad defensiva e ingenieria de sistemas; su uso fuera de ese dominio no esta validado.
- Solo soporta ingles; no se documenta cobertura multilingue.
- Riesgo de alucinacion inherente a modelos generativos; la evaluacion muestra un Top-1 de ~36 % sin recuperacion, por lo que las respuestas sin el indice FTS5 deben tratarse con cautela.
- El rendimiento depende significativamente del indice de referencias FTS5 incluido; sin el, la precision cae drasticamente.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribucion.
- No se documentan sesgos conocidos ni restricciones adicionales de uso.
- El modelo base Qwen3-Coder-Next no esta descrito en detalle en la informacion proporcionada, por lo que sus limitaciones heredadas no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-dfir-triage
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
