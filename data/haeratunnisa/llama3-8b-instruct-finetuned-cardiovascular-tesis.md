# haeratunnisa/llama3-8b-Instruct-finetuned-cardiovascular-tesis

## Resumen

`llama3-8b-Instruct-finetuned-cardiovascular-tesis` es un ajuste fino (fine-tuning) del modelo base `unsloth/llama-3-8b-Instruct-bnb-4bit`, publicado por el usuario haeratunnisa. Se trata de un modelo derivado de la familia Llama 3 de Meta, entrenado presumiblemente para tareas relacionadas con el dominio cardiovascular, segun indica el nombre del repositorio, aunque la model card no documenta explicitamente el dataset, el procedimiento de entrenamiento ni el proposito concreto del ajuste.

El modelo mantiene la arquitectura y el tamano del original: un transformer decoder-only con 8.030.261.248 parametros (aproximadamente 8.030 millones) en formato safetensors, con licencia apache-2.0 y etiquetado para generacion de texto en ingles. El ajuste fino se realizo con la libreria Unsloth y TRL de Hugging Face, segun la propia model card.

Su relevancia es limitada pero informativa: sirve como ejemplo de fine-tuning ligero sobre Llama 3 8B Instruct orientado a un dominio medico especifico y distribuido en abierto, aunque con documentacion tecnica muy escasa. No debe confundirse con un modelo clinico validado: no hay datos de benchmarks, licencia medica, ni validacion publicada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), derivada de `unsloth/llama-3-8b-Instruct-bnb-4bit` |
| Parametros totales | 8.030.261.248 (aproximadamente 8.030 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta hasta 8.192 tokens, pero no se documenta en esta ficha) |
| Tipos de cuantizacion | No disponible (el peso publicado esta en safetensors; el base de partida esta cuantizado en 4 bits BNB, pero la cuantizacion final del repo no se documenta) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; peso total 16,1 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/llama-3-8b-Instruct-bnb-4bit`, una version del Llama 3 8B Instruct de Meta cuantizada en 4 bits mediante bitsandbytes y preparada para entrenamiento eficiente con Unsloth. La arquitectura subyacente es un transformer decoder-only con atencion tradicional (no MoE ni SSM), con 8.030 millones de parametros totales.

El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face. La model card indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth, pero no se especifica el dataset utilizado, el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo fases de RLHF, DPO o SFT adicionales. El nombre del repositorio sugiere que el fine-tuning se orienta a contenido cardiovascular y que proviene de un trabajo de tesis, pero no hay documentacion tecnica que lo confirme en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del base Llama 3 8B Instruct.
- Razonamiento general y respuesta a preguntas de dominio, presumiblemente orientada a tematica cardiovascular segun el nombre del modelo, aunque no documentada.
- Soporte de tool calling y function calling inherente al base Llama 3 8B Instruct (no se documenta si se preserva tras el ajuste).
- Capacidades de agente y razonamiento multi-paso de partida en el base, no verificadas en este ajuste.
- Capacidad multilingue limitada al ingles segun los metadatos.
- No se documentan capacidades especiales (modo thinking, vision, audio) en la informacion proporcionada.

## Casos de uso

- Experimentacion academica en fine-tuning de dominio: el repositorio sirve como ejemplo reproducible de ajuste fino ligero sobre Llama 3 8B Instruct con Unsloth y TRL, util para tesis o proyectos de investigacion que quieran replicar el pipeline sin partir de cero.
- Creacion de asistentes conversacionales de tematica cardiovascular: el modelo puede usarse como punto de partida para dialogos informativos sobre salud cardiovascular en ingles, siempre con supervision humana y advertencias medicas.
- Generacion de texto educativo en cardiologia: utiles para borradores de material divulgativo o apoyo a estudiantes de medicina, dado el presumible enfoque cardiovascular del fine-tuning.
- Base para nuevos ajustes especificos: al estar liberado en abierto con licencia Apache 2.0 y pesos safetensors, se puede reentrenar sobre datos clinicos anonimizados o corpus adicionales con herramientas como PEFT o Unsloth.
- Prototipos de investigacion en NLP clinico: puede servir como baseline en experimentos comparativos de modelos ajustados en dominios medicos frente al base sin ajustar.
- Despliegue de demos interactivas: al ser compatible con `text-generation-inference` y `transformers`, puede subirse a endpoints de Hugging Face o entornos locales para pruebas de concepto de chatbots informativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones clinicas o cardiologicas especificas que permitan comparar el rendimiento del modelo ajustado frente a su base o frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 16 GB de VRAM para los pesos de 8.030 M de parametros, mas overhead de KV cache.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-10 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M o equivalente): aproximadamente 5-6 GB, aunque la model card no confirma que se hayan publicado ficheros GGUF especificos de este repo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en servidor; RTX 4090, RTX 3090 o A6000 para inferencia en bf16.
- GPUs de consumo: cabe en GPUs consumer con 12-16 GB (RTX 4080, RTX 4070 Ti Super) en cuantizacion 4 bits o 8 bits.
- Opciones de despliegue: transformers, Hugging Face Text Generation Inference (tags `text-generation-inference` y `endpoints_compatible`), Unsloth para reentrenamiento, y potencialmente vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles. No se especifican en la model card ni en los metadatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de documentacion |
|---|---|---|---|---|
| `haeratunnisa/llama3-8b-Instruct-finetuned-cardiovascular-tesis` | 8.030 M | No disponible | Apache 2.0 | Minimal: sin dataset, sin benchmarks, sin evaluacion clinica |
| `unsloth/llama-3-8b-Instruct-bnb-4bit` (base) | 8.030 M | 8.192 tokens (segun documentacion de Llama 3 8B Instruct) | Apache 2.0 | Buena: documentado por Unsloth y Meta |
| `meta-llama/Meta-Llama-3-8B-Instruct` (original) | 8.030 M | 8.192 tokens | Llama 3 Community License | Completa: benchmarks publicados por Meta |
| Fine-tunes medicos comparables | No disponible | No disponible | No disponible | No se han identificado comparables verificables en la informacion proporcionada |

No se dispone de datos cuantitativos que permitan comparar el rendimiento de este ajuste con alternativas equivalentes en dominio cardiovascular; la comparativa se limita a parametros, licencia y documentacion.

## Limitaciones y advertencias

- Ausencia total de datos de entrenamiento publicados: se desconoce el dataset, su tamano, su sesgo geografico o linguistico y su calidad.
- Riesgo alto de alucinacion: como cualquier modelo de 8.000 M en ingles, puede inventar referencias medicas, dosis, diagnosticos o estudios cientificos. No debe usarse como fuente clinica.
- No es un dispositivo medico ni ha sido validado por autoridades sanitarias (FDA, EMA, AEMPS): su uso en contexto clinico real exigiria validacion adicional, trazabilidad y supervision profesional.
- Limitacion de idioma: los metadatos indican solo `en`; no hay garantia de calidad en castellano.
- Restricciones de licencia: la ficha declara Apache 2.0, pero el modelo base parte de Llama 3 8B Instruct de Meta, cuya licencia original impone restricciones adicionales de uso (incluida la politica de uso aceptable de Llama). Conviene verificar la compatibilidad licencia del base frente a la declaracion del ajuste, ya que la model card no aclara como se reconcilian.
- Documentacion minima: no hay benchmarks, no se especifica el contexto, no se documentan cuantizaciones adicionales y no se aclara si el fine-tuning preserva las capacidades conversacionales, de tool calling y de razonamiento del base.
- Repositorio con 0 descargas y 0 likes y creado el 26 de diciembre de 2026: no hay evidencia de uso comunitario ni de validacion externa.
- Como todo modelo entrenado sobre 4 bits de base, puede heredar degradaciones derivadas de la cuantizacion del modelo de partida.

## Enlaces

- Hugging Face: https://huggingface.co/haeratunnisa/llama3-8b-Instruct-finetuned-cardiovascular-tesis
- Modelo base en Hugging Face: https://huggingface.co/unsloth/llama-3-8b-Instruct-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://huggingface.co/docs/trl
