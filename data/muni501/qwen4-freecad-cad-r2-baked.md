# muni501/qwen4-freecad-cad-r2-baked

## Resumen

Qwen4 FreeCAD CAD LoRA (r2, Xenithium baked) es un ajuste fino mediante LoRA del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario muni501, orientado a la generación de código Python para FreeCAD a través de la herramienta `execute_python` del puente MCP de FreeCAD. El modelo convierte instrucciones en lenguaje natural en scripts de FreeCAD que se ejecutan directamente en una sesión activa, lo que permite automatizar la creación de geometría CAD paramétrica. Se trata de la segunda ronda de entrenamiento, centrada exclusivamente en CAD, antes de incorporar adaptadores experimentales de Blender y Hermes.

El modelo base es un transformer de tipo MoE de 35 000 millones de parámetros totales (A3B indica aproximadamente 3000 millones de parámetros activos por token), bajo licencia Apache-2.0. El ajuste se realizó en dos rondas: la primera de 250 pasos con rango 16 y alpha 32, y una segunda de 180 pasos adicionales con tasa de aprendizaje 1e-4, dirigida a corregir errores concretos de la API de FreeCAD observados en la primera ronda.

La distribución es relevante porque no se ofrece como checkpoint estándar de transformers ni como adaptador PEFT, sino como un bake nativo de Xenithium en formato W4A8 (PLE en int8, tronco en BF16) para dos tarjetas Intel Arc Pro B70 con tensor parallelism 2. Esto lo hace inaccesible para los stacks convencionales de inferencia y lo vincula a un runtime específico con oneAPI/oneDNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); ajuste LoRA sobre la pila de texto |
| Parametros totales | 35 000 millones (modelo base) |
| Parametros activos | Aproximadamente 3000 millones (modelo base, MoE A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 nativo de Xenithium (PLE en int8, tronco en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Bake `qwen4_exp` de Xenithium (no compatible con safetensors estándar, GGUF ni PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros totales y aproximadamente 3000 millones activos. El ajuste LoRA se aplicó únicamente a la pila de texto; la torre de visión y la cabeza de borrador DFlash2 no se entrenaron. El adaptador exportado se fusionó en BF16 y posteriormente se convirtió a W4A8 nativo de Xenithium para su despliegue en dos Intel Arc Pro B70 con TP2, sirviendo el borrador DFlash2 en paralelo (decodificación especulativa).

El entrenamiento se estructuró en dos rondas. La ronda 1 empleó 250 pasos con rango 16 y alpha 32, alcanzando una pérdida en validación de 0,1192. La ronda 2 consistió en 180 pasos adicionales sobre el adaptador de la ronda 1, con tasa de aprendizaje 1e-4 y orientada a los errores específicos de la API de FreeCAD detectados, logrando una pérdida en validación de 0,0450 frente a 0,1420 del modelo base. Los datos de entrenamiento se adaptaron de CADFS (VladPyatov et al., CVPR 2026, CC BY 4.0) traduciendo programas FeatureScript a Python de FreeCAD, complementados con plantillas locales de la API de FreeCAD y prompts sintéticos de refuerzo.

## Capacidades

- Generación de código Python para FreeCAD: emite scripts que usan `Part`, `Part.makeBox`, `Part.makeCylinder`, `Part.makeCone`, operaciones booleanas (`fuse`, `cut`), extrusión de bocetos y `makeFillet`.
- Descomposición de ensamblajes: crea múltiples objetos `Part::Feature` con nombres distintos para cada componente lógico.
- Uso correcto de la API de FreeCAD: distingue clases de geometría en `Part` frente a `Sketcher`, aplica `doc.recompute()` antes de extruir y evita tipos de documento inexistentes como `Part::Extrude`.
- Generación de código en bruto: salida sin cercas de Markdown ni prosa, lista para ejecución directa mediante `execute_python`.
- Integración con MCP: diseñado para el puente MCP de FreeCAD y ejecución en una sesión activa.
- No entrena ni expone capacidades de visión (la torre de visión no se ajustó).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling genérico: no documentado; el foco es la herramienta `execute_python`.

## Casos de uso

- Automatización de bocetos paramétricos: el modelo genera scripts que crean bocetos con círculos, líneas y arcos y los extruyen, lo que permite producir piezas simples desde una descripción textual y ejecutarlas en una sesión de FreeCAD abierta.
- Generación de ensamblajes multiobjeto: a partir de una plantilla de ensamblaje complejo, produce scripts con múltiples `Part::Feature` nombrados (por ejemplo, una reductora planetaria con placa base, corona, sol, tres planetas, portasatélites, eje de salida y carcasa), adecuado para prototipado rápido de mecanismos.
- Pruebas de API y validación de scripts: sirve para generar código de FreeCAD que se audita automáticamente (`freecad_audit.py`) verificando que cada objeto sea un sólido válido, útil en pipelines de control de calidad de geometría.
- Asistencia en el diseño de piezas repetitivas: el modelo emplea bucles para características repetidas, lo que reduce el esfuerzo manual en patrones de taladros, nervios o matrices de componentes.
- Formación y documentación técnica: genera ejemplos de código FreeCAD correctos que pueden usarse como material didáctico sobre la API de FreeCAD y el uso de `Part` frente a `Sketcher`.
- Integración en flujos MCP: al emitir código en bruto sin Markdown, se puede encadenar directamente con la herramienta `execute_python` del puente MCP sin postprocesado, lo que facilita agentes que iteran sobre geometría en una sesión CAD viva.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| `cad_qwen4_eval.py` (5 prompts simples) | 5/5 PASS, todos con `finish=stop`, sin tracebacks |
| Rendimiento medio | 76,0 tok/s incluyendo TTFT |
| `complex_qwen4_cad.py` + `freecad_audit.py` (reductora planetaria, 10 objetos) | Todos `valid=True`, 1 sólido por objeto |
| Pérdida en validación (ronda 2) | 0,0450 (base: 0,1420) |
| Pérdida en validación (ronda 1) | 0,1192 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el bake W4A8 con tronco BF16 sobre un modelo de 35 000 millones de parámetros requiere agregar memoria para pesos y estados, pero no se proporciona una cifra concreta.
- GPU recomendadas: dos Intel Arc Pro B70 con tensor parallelism 2 (TP=2), requisito explícito del autor.
- GPU de consumo: no compatible con GPUs de consumo convencionales; el formato Xenithium y el runtime oneAPI/oneDNN están orientados a Arc Pro.
- Opciones de despliegue: servidor Xenithium con runtime oneAPI/oneDNN; no es cargable con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 76,0 tok/s de media incluyendo TTFT en la validación del 2026-12-14.
- Borrador especulativo: requiere servir en paralelo el modelo DFlash2 (`Qwen4-35B-A3B-DFlash2`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4 FreeCAD CAD LoRA (r2, Xenithium baked) | 35B totales, ~3B activos | No disponible | Apache-2.0 | Bake Xenithium W4A8, 2× Arc Pro B70 | Especializado en FreeCAD vía MCP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache-2.0 | Safetensors / transformers, vLLM | Modelo generalista sin ajuste CAD |
| Adaptadores CAD genéricos (p. ej. basados en Llama o Mistral) | Variable | Variable | Variable | PEFT / GGUF | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint estándar ni un adaptador PEFT: requiere el servidor Xenithium, runtime oneAPI/oneDNN y dos Intel Arc Pro B70 con TP=2; no carga con transformers ni vLLM.
- El ajuste enseña uso válido de la API de FreeCAD y descomposición de piezas, pero no aporta criterio de ingeniería, análisis de tolerancias ni verificación de diseños fabricables.
- Es un generador de código, no un experto en ingeniería; los scripts generados deben auditarse antes de su uso en producción.
- La torre de visión y la cabeza DFlash2 no se entrenaron; no se debe esperar capacidad multimodal ajustada.
- Idiomas soportados no documentados; el prompt de sistema está en inglés y no se garantiza un rendimiento equivalente en castellano.
- Riesgo de alucinación en la API de FreeCAD: aunque la ronda 2 corrigió errores concretos, pueden aparecer llamadas inexistentes o parámetros incorrectos en geometrías no vistas.
- Licencia Apache-2.0 para el modelo derivado; los corpus derivados de CADFS permanecen bajo CC BY 4.0 y el código original del repositorio bajo MIT, lo que exige respetar la atribución correspondiente.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; el soporte de la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/muni501/qwen4-freecad-cad-r2-baked
- Repositorio de código, datos y evaluación: https://github.com/munikor/qwen4-freecad-lora
- Procedencia de datos de entrenamiento: https://github.com/munikor/qwen4-freecad-lora/blob/main/training/PROVENANCE.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper CADFS (VladPyatov et al., CVPR 2026): no disponible como enlace directo en la información proporcionada.
