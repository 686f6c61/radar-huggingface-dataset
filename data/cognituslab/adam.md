# CognitusLab/Adam

## Resumen

Adam es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por CognitusLab y publicado en Hugging Face bajo el identificador `CognitusLab/Adam`. Se presenta como un modelo base afinado a partir de `CognitusLab/Chiike`, con arquitectura MoE (mezcla de expertos) y un conjunto de innovaciones propietarias etiquetadas como `axim-turbo`, `attention-equals-memory`, `rcr-superposition`, `obi-runge-rk4` y `cognitive-gates`. El repositorio ocupa 8,0 GB y la librería declarada es `axim-os`, lo que indica que requiere código personalizado (`custom_code`) para su carga.

El modelo cubre diez idiomas (ingles, frances, espanol, aleman, chino, japones, coreano, arabe, hindi y portugues) y esta publicado bajo licencia Apache 2.0, aunque el acceso esta restringido (gated) y exige aceptar condiciones en Hugging Face. Su relevancia actual es limitada: no registra descargas ni likes, los resultados de benchmarks declarados son moderados y no verificados, y la documentacion tecnica disponible es escasa, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con innovaciones propietarias (`attention-equals-memory`, `rcr-superposition`, `obi-runge-rk4`, `cognitive-gates`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (segun tags del repositorio) |
| Idiomas soportados | en, fr, es, de, zh, ja, ko, ar, hi, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria `axim-os`, requiere `custom_code`) |

## Arquitectura y entrenamiento

Adam se describe como un modelo MoE multimodal con modulos propietarios de CognitusLab. Los tags del repositorio mencionan tecnicas como `attention-equals-memory`, `rcr-superposition`, `obi-runge-rk4` (un integrador numerico Runge-Kutta de cuarto orden, probablemente aplicado a la dinamica interna del modelo) y `cognitive-gates`. No se dispone de informacion publica sobre el numero de parametros totales o activos, la composicion del dataset de entrenamiento, el volumen de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

El modelo es un fine-tuning de `CognitusLab/Chiike`, segun el campo `base_model:finetune`. No hay detalles disponibles sobre el proceso de afinado, la congelacion de capas, el uso de datos multimodales o el pipeline de alineacion. La ausencia de un paper o blog tecnico asociado impide verificar las afirmaciones arquitectonicas.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto-a-texto (pipeline declarado `image-text-to-text`).
- Razonamiento multimodal y textual, evaluado en MMMU-Pro, HLE, GPQA Diamond y MMLU-Pro.
- Seguimiento de instrucciones, evaluado en IFEval.
- Soporte multilingue en diez idiomas: ingles, frances, espanol, aleman, chino, japones, coreano, arabe, hindi y portugues.
- Cuantizacion int4 declarada en los tags, orientada a reducir huella de memoria.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido (thinking mode).

## Casos de uso

- Analisis de imagenes con descripcion textual: el pipeline `image-text-to-text` permite alimentar imagenes y obtener respuestas en texto; util para prototipos de accesibilidad o etiquetado asistido, aunque los resultados de MMMU-Pro (34,74 %) sugieren un rendimiento limitado en razonamiento visual complejo.
- Clasificacion y resumen de documentos escaneados en varios idiomas: el soporte de diez idiomas permite procesar formularios o articulos en espanol, frances, aleman o arabe con un unico modelo.
- Experimentacion academica con arquitecturas MoE propietarias: investigadores interesados en `obi-runge-rk4` o `cognitive-gates` pueden inspeccionar el codigo `axim-os` para estudiar estas tecnicas, siempre que acepten las condiciones de acceso.
- Generacion de respuestas multilingues en entornos de bajo presupuesto: la cuantizacion int4 y el tamano de repositorio de 8,0 GB facilitan el despliegue en GPUs de gama media, aunque la falta de datos de contexto y parametros impide garantizar latencias.
- Evaluacion comparativa de modelos multimodales pequenos: los benchmarks declarados (MMLU-Pro 39,74 %, GPQA Diamond 38,38 %) sirven como referencia para contrastar con otros modelos de la misma categoria.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y ser un fine-tune de `Chiike`, puede servir como punto de partida para ajustes especificos en dominios concretos, siempre que se respete la naturaleza gated del acceso.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| MMMU-Pro (10-Choice Multimodal), test | Accuracy | 34,74 |
| Humanity's Last Exam (Full Multimodal), test | Accuracy | 5,48 |
| GPQA Diamond, train | Accuracy | 38,38 |
| MMLU-Pro (10-Choice), test | Accuracy | 39,74 |
| IFEval, train | Instruction-Strict Accuracy | 50,72 |
| IFEval, train | Prompt-Strict Accuracy | 38,82 |

No se han publicado resultados adicionales en la informacion disponible. Todos los valores figuran como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 8,0 GB y se declara cuantizacion int4, pero no se especifican parametros totales ni activos, por lo que no puede calcularse con rigor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de 8,0 GB sugiere que podria caber en GPUs con 12-16 GB de VRAM en int4, pero es una estimacion no verificada.
- Opciones de despliegue: la libreria `axim-os` y el flag `custom_code` implican que no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptaciones. No se documentan integraciones con estos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria. El modelo declara arquitectura MoE multimodal y cuantizacion int4, pero al no publicarse numero de parametros, contexto ni resultados verificados, cualquier comparacion con modelos como Qwen2-VL, InternVL o LLaVA seria especulativa. Se indica "no disponible".

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Resultados de benchmarks no verificados (`verified: false`) y con valores bajos en tareas de razonamiento avanzado (HLE 5,48 %, MMMU-Pro 34,74 %).
- Ausencia de documentacion tecnica publica: no hay paper, blog ni model card detallada sobre entrenamiento, datos o arquitectura.
- Dependencia de codigo personalizado (`axim-os`, `custom_code`), lo que limita la portabilidad y el soporte en motores de inferencia estandar.
- Riesgo de alucinacion no cuantificado; sin datos de alineacion (RLHF/DPO) no puede evaluarse la robustez frente a prompts adversarios.
- Sesgos desconocidos: no se documenta composicion del dataset ni evaluaciones de sesgo.
- Sin informacion sobre longitud de contexto, lo que impide planificar casos de uso con conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones adicionales del acceso gated deben revisarse antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CognitusLab/Adam
- Modelo base: https://huggingface.co/CognitusLab/Chiike
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
