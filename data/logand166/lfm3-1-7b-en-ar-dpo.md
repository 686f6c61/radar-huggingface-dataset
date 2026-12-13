# logand166/LFM3-1.7B-EN-AR-DPO

## Resumen

LFM3-1.7B-EN-AR-DPO es un ajuste fino del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario logand166, orientado a la traduccion bilingue ingles-arabe. El modelo parte de la base LFM3 de Liquid AI y se ha entrenado mediante multiples rondas de SFT (supervised fine-tuning) seguidas de DPO (direct preference optimization) sobre el corpus Helsinki-NLP/opus-100, un conjunto de datos paralelos multilingues de referencia para tareas de traduccion automatica.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, publicado en diciembre de 2026, con cero descargas y cero interacciones en el Hub en el momento de la consulta. No dispone de model card detallada mas alla de la declaracion del pipeline de traduccion y del enlace a una version cuantizada en GGUF. El autor no documenta licencia, idiomas soportados de forma explicita ni resultados de evaluacion.

Con aproximadamente 1.728 millones de parametros (1,7B) y un repositorio de 3,5 GB en safetensors, el modelo se posiciona en la gama de modelos pequenos desplegables en hardware de consumo. Su interes practico depende de la calidad real del ajuste, que no puede verificarse con la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de LiquidAI/LFM3-1.7B; el autor no la detalla) |
| Parametros totales | 1.728.801.536 (aprox. 1,7B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version publicada aparte); pesos originales en safetensors |
| Idiomas soportados | ingles y arabe (segun tags y model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo principal); GGUF Q4_K_M (repo secundario) |

## Arquitectura y entrenamiento

El autor no describe la arquitectura interna del modelo base. Por la nomenclatura y el linaje (LiquidAI/LFM3-1.7B), se trata de un modelo de la familia LFM3 de Liquid AI, pero la model card de este ajuste no aporta detalles sobre si emplea transformer clasico, arquitectura hibrida o algun otro diseno. Tampoco se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de la mencion a Helsinki-NLP/opus-100, ni los hiperparametros del proceso.

El entrenamiento declarado consiste en multiples rondas de SFT seguidas de una fase de DPO sobre el dataset opus-100, con el objetivo de alinear las traducciones ingles-arabe hacia preferencias de calidad. No se especifica el volumen de pares de traduccion utilizados, el numero de rondas, ni si se aplicaron tecnicas adicionales como filtrado de datos o curriculum learning. La ausencia de estos datos impide reproducir el ajuste o evaluar su rigor metodologico.

## Capacidades

- Traduccion bidireccional ingles-arabe, segun el pipeline declarado (translation).
- Generacion de texto en el par de idiomas indicado, heredada del modelo base.
- Ajuste orientado a preferencias mediante DPO, que en teoria mejora la naturalidad y fidelidad de las traducciones frente al SFT puro.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues mas alla del par EN-AR: no disponible.
- Modo thinking, vision o audio: no disponible (no documentado).

## Casos de uso

- Traduccion de documentacion tecnica EN-AR: el modelo puede traducir manuales y guias de forma local gracias a su tamano reducido, lo que permite desplegarlo en una estacion de trabajo sin GPU dedicada de gama alta.
- Localizacion de interfaces y cadenas de software: util para generar traducciones de recursos de aplicaciones (archivos de recursos, mensajes de UI) en un pipeline batch, con revision humana posterior dado el tamano pequeno del modelo.
- Traduccion de correspondencia y correo electronico: adecuado para asistir en la redaccion bilingue en entornos donde el arabe y el ingles coexisten, siempre con supervision.
- Preprocesado de corpus para investigacion en NLP arabe: puede emplearse como traductor base para alinear o aumentar datasets, comparando su salida con sistemas de referencia.
- Prototipado de asistentes conversacionales bilingues: sirve como componente de traduccion en demos y pruebas de concepto, dado que cabe en hardware modesto y se distribuye en GGUF para llama.cpp.
- Evaluacion comparativa de tecnicas de alineacion: el modelo es un ejemplo publico de SFT + DPO sobre opus-100, util para estudiar el efecto del DPO en tareas de traduccion de bajo recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB.
- VRAM estimada en Q4_K_M: aproximadamente 1,2-1,5 GB para pesos, lo que permite inferencia en GPUs de 4 GB o incluso en CPU con llama.cpp.
- GPU recomendadas: RTX 3060/4060 (12/8 GB) o superiores para FP16; cualquier GPU consumer con 6 GB o mas para cuantizacion Q4.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6-8 GB o mas; en Q4 tambien en equipos con 4 GB.
- Opciones de despliegue: transformers (pesos safetensors), llama.cpp/Ollama (GGUF Q4_K_M), vLLM y TGI (previa conversion y verificacion de compatibilidad con la arquitectura base).
- Latencia y throughput: no disponibles (no documentados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-EN-AR-DPO | 1,7B | no disponible | no disponible | Hugging Face (repo del autor) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | no disponible | Hugging Face |
| Helsinki-NLP/opus-mt-en-ar | no disponible | no disponible | no disponible | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Licencia no declarada: no puede confirmarse si el uso comercial esta permitido; es un riesgo legal relevante para produccion.
- La licencia del modelo base (LiquidAI/LFM3-1.7B) puede imponer restricciones adicionales que el autor no menciona.
- Riesgo de alucinacion y de traducciones inexactas inherente a un modelo de 1,7B, especialmente en textos tecnicos o con terminologia especializada.
- El entrenamiento se limita a opus-100, un corpus de dominio general; el rendimiento en dominios especializados (legal, medico, tecnico) es desconocido.
- No se documentan sesgos linguisticos ni de genero en el par EN-AR; es esperable que herede sesgos del corpus y del modelo base.
- Longitud de contexto no disponible: no puede planificarse su uso en documentos largos sin verificacion empirica.
- Ausencia de evaluacion cuantitativa (BLEU, COMET, etc.): imposible comparar su calidad con sistemas de traduccion establecidos.
- El autor no documenta el proceso de entrenamiento con suficiente detalle para reproducirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logand166/LFM3-1.7B-EN-AR-DPO
- Version GGUF Q4_K_M: https://huggingface.co/logand166/LFM3-1.7B-EN-AR-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus-100
