# enricocaliolo/tcc-verificacao-ncm-qwen3-8b-completo

## Resumen

El modelo `tcc-verificacao-ncm-qwen3-8b-completo` es un adaptador LoRA (entrenado mediante SFT con TRL y PEFT) sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario enricocaliolo en Hugging Face. Se trata de un ajuste fino orientado a una tarea concreta —por el nombre, vinculada a la verificacion de la Nueva Clasificacion de Mercancias (NCM) en el ambito aduanero y fiscal— y distribuido como repositorio de pesos en formato safetensors compatible con la libreria PEFT.

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B, un modelo de aproximadamente 8 mil millones de parametros desarrollado por el equipo Qwen (Alibaba). Al ser un adaptador LoRA, no constituye un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3-8B junto con los pesos del adaptador para su uso. El repositorio ocupa 0,8 GB, coherente con el tamano tipico de un adaptador de bajo rango.

La relevancia del modelo es acotada y de nicho: se trata de un ajuste fino comunitario sin datos publicados de evaluacion, sin licencia declarada de forma explicita y sin documentacion sobre el dataset de entrenamiento. Resulta util como ejemplo de especializacion mediante LoRA sobre Qwen3-8B en un dominio vertical (clasificacion arancelaria), pero no dispone de informacion suficiente para recomendarlo en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Qwen/Qwen3-8B) |
| Parametros totales | no disponible (modelo base Qwen3-8B: ~8 mil millones; adaptador LoRA de bajo rango) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin especificar) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre Qwen/Qwen3-8B, un transformer decoder-only de aproximadamente 8 mil millones de parametros. El entrenamiento se realizo mediante Supervised Fine-Tuning (SFT) usando la libreria TRL (version 1.9.2) junto con PEFT (0.20.0), Transformers (5.14.1), PyTorch (2.5.1), Datasets (5.0.1) y Tokenizers (0.22.2). El nombre interno del modelo en la model card es `qwen3-8b-v3unif-qlora`, lo que sugiere un entrenamiento con cuantizacion QLoRA (adaptadores de bajo rango sobre pesos cuantizados del modelo base).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni sobre hiperparametros del ajuste (rango del LoRA, alpha, dropout). Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio ajuste fino supervisado. La model card es una plantilla autogenerada por TRL, sin secciones de datos, evaluacion ni limitaciones.

## Capacidades

- Generacion de texto conversacional en formato de chat (la model card muestra un ejemplo con estructura de mensajes `role`/`content`).
- Razonamiento y respuesta a preguntas, heredados del modelo base Qwen3-8B.
- Especializacion presunta en verificacion de codigos NCM (clasificacion arancelaria), segun el nombre del repositorio; no confirmada por documentacion.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles; el nombre del modelo sugiere uso en portugues (terminologia "verificacao"), pero no se confirma.
- Capacidades especiales (modo thinking, vision, audio): no documentadas para este adaptador.

## Casos de uso

- Verificacion de codigos NCM en tramites aduaneros: el adaptador se habria ajustado para asistir en la comprobacion de la clasificacion arancelaria de mercancias, aunque su eficacia no esta documentada y requeriria validacion con datos propios.
- Prototipado de asistentes especializados en normativa aduanera: util como base para experimentar con ajuste fino LoRA sobre Qwen3-8B en un dominio vertical, cargando el adaptador junto al modelo base con PEFT.
- Generacion de respuestas conversacionales sobre clasificacion de productos: el formato de chat permite integrarlo en un pipeline de `transformers` para preguntas y respuestas sobre mercancias.
- Investigacion sobre especializacion de modelos mediante QLoRA: sirve como caso de estudio de un ajuste fino SFT con TRL sobre un modelo de 8B, con versiones de framework documentadas.
- Evaluacion comparativa de adaptadores LoRA: puede emplearse como referencia para medir el impacto de un ajuste de dominio frente al modelo base Qwen3-8B en tareas de clasificacion.
- Integracion en herramientas internas de consulta: dado su tamano (adaptador de 0,8 GB), puede desplegarse junto al modelo base en infraestructura propia para consultas de nicho, siempre con supervision humana por la ausencia de evaluacion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-8B. En precision FP16, aproximadamente 16 GB; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB. El adaptador LoRA anade una sobrecarga minima (repo de 0,8 GB).
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits; GPUs con 8 GB o mas para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y modelos con 8-16 GB segun cuantizacion del modelo base.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), TGI y llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tcc-verificacao-ncm-qwen3-8b-completo | ~8B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador de nicho sin evaluacion publicada |
| Qwen/Qwen3-8B | ~8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base oficial) | Modelo generalista sobre el que se entrena el adaptador |
| Adaptadores LoRA comunitarios sobre Qwen3-8B | ~8B (base) + LoRA | variable | variable | Hugging Face | Comparables en enfoque; rendimiento no comparable sin benchmarks |

## Limitaciones y advertencias

- Ausencia total de datos de evaluacion: no hay benchmarks, metricas ni ejemplos de salida que permitan estimar la calidad del ajuste.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el volumen y la procedencia de los datos, lo que impide evaluar sesgos y cobertura.
- Licencia no especificada: el campo `licence: license` no concreta terminos; el uso comercial queda sin garantias hasta confirmar la licencia del modelo base y del adaptador.
- Riesgo de alucinacion: al ser un ajuste de dominio sobre un modelo generalista, puede generar codigos NCM o normativa incorrectos; requiere verificacion humana en contextos aduaneros o fiscales.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; hay que cargar Qwen/Qwen3-8B y respetar su licencia y limitaciones.
- Idiomas no declarados: no se confirma el soporte multilingue ni la calidad en castellano.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Fechas de creacion y actualizacion inusuales (2026) en los metadatos, lo que sugiere posible inconsistencia en el registro del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-qwen3-8b-completo
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
