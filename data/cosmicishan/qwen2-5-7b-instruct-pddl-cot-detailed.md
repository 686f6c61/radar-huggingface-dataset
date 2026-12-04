# cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-Detailed

## Resumen

Qwen2.5-7B-Instruct-PDDL-CoT-Detailed es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario cosmicishan, orientado a la generacion de planes en formato PDDL (Planning Domain Definition Language) con cadenas de razonamiento detalladas. El modelo parte de un ajuste intermedio (Qwen2.5-7B-Instruct-PDDL-CoT-SFT) y anade una capa adicional de entrenamiento para producir explicaciones paso a paso antes de emitir el plan final, una tecnica conocida como chain-of-thought aplicada al dominio de la planificacion automatica.

Se trata de un modelo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), construido sobre la arquitectura transformer densa de Qwen2.5, con licencia Apache 2.0 y pesos en formato safetensors. Su relevancia radica en que aborda una tarea de nicho —la traduccion de descripciones en lenguaje natural a planes PDDL ejecutables— donde los modelos generalistas suelen fallar por falta de adherencia a la sintaxis formal del dominio.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo no registra descargas ni likes en el momento de redactar esta ficha, lo que sugiere un lanzamiento muy reciente o un uso interno/experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct, hasta 32.768 tokens segun la familia base; no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El ajuste fino se realizo en dos etapas encadenadas: primero un SFT (supervised fine-tuning) sobre el modelo instructivo base para adaptarlo al dominio PDDL, y despues un segundo entrenamiento sobre ese checkpoint para generar cadenas de razonamiento detalladas antes de la salida del plan. Esta segunda etapa es la que diferencia al modelo "Detailed" de su predecesor "SFT".

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas adicionales mas alla del enfoque de chain-of-thought aplicado a la generacion de planes. El nombre del modelo y sus etiquetas confirman la orientacion a planning y PDDL, pero la model card no aporta detalles sobre la metodologia de entrenamiento.

## Capacidades

- Generacion de texto en formato PDDL: produce dominios y problemas, asi como planes de accion secuenciados.
- Razonamiento paso a paso (chain-of-thought): emite explicaciones detalladas antes del plan final, lo que facilita la depuracion y la verificacion.
- Traduccion de lenguaje natural a representaciones formales de planificacion.
- Hereda las capacidades generales de Qwen2.5-7B-Instruct: generacion de texto, codigo, matematicas basicas y comprension multilingue (aunque no se confirman idiomas especificos para este ajuste).
- Soporte de tool calling y function calling: presumiblemente heredado del modelo base, aunque no se documenta explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: el enfoque CoT sugiere soporte para descomposicion de tareas, si bien no hay evaluacion publicada.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Planificacion automatica en robotica: el modelo traduce una descripcion de tarea y un estado inicial a un plan PDDL ejecutable, adecuado para pipelines de planificadores clasicos como Fast Downward.
- Generacion de dominios PDDL: a partir de una especificacion informal, el modelo produce el dominio formal con predicados, acciones y precondiciones, reduciendo el trabajo manual de modelado.
- Educacion en IA y planificacion: las cadenas de razonamiento detalladas permiten usar el modelo como tutor que explica por que cada accion es aplicable.
- Prototipado rapido de entornos de planificacion: util para investigadores que necesitan generar problemas PDDL de prueba en benchmarks como IPC.
- Integracion en asistentes de desarrollo: el modelo puede incorporarse en un IDE o notebook para validar y corregir planes escritos a mano.
- Investigacion en neuro-simbolico: sirve como componente de traduccion lenguaje natural a logica formal dentro de arquitecturas que combinan LLM y planificadores simbolicos.
- Depuracion de planes fallidos: gracias a la salida CoT, el modelo puede explicar donde falla un plan y proponer correcciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV (entorno a 16-18 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: alrededor de 8 GB.
- VRAM estimada en cuantizacion 4 bits: alrededor de 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para FP16 sin restricciones; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16, y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (libreria nativa del repo), vLLM, TGI (etiqueta text-generation-inference), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-PDDL-CoT-Detailed | ~7,6 B | no disponible | PDDL + CoT detallado | Apache 2.0 | Gated en HF |
| Qwen2.5-7B-Instruct (base) | ~7,6 B | 32.768 tokens (familia) | Instrucciones generales | Apache 2.0 | Publico en HF |
| cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-SFT | ~7,6 B | no disponible | PDDL + CoT (etapa previa) | Apache 2.0 | HF (verificar acceso) |
| Modelos especializados en planning (p. ej. variantes LLM+PDDL de la comunidad) | variable | variable | Traduccion NL a PDDL | variable | variable |

La comparativa se limita a la familia Qwen2.5 por falta de datos publicos de benchmarks y de modelos directamente equivalentes en el nicho PDDL. No se dispone de metricas comparativas de rendimiento.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anonima.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas PDDL ni en tareas generales.
- Riesgo de alucinacion en la sintaxis PDDL: el modelo puede generar predicados o acciones inexistentes en el dominio; se recomienda validacion con un parser o planificador.
- Idiomas no documentados: se desconoce el soporte multilingue real del ajuste.
- Sesgos: no documentados; al heredar de Qwen2.5, pueden persistir sesgos del corpus original.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentacion dificultan la evaluacion previa.
- Contexto maximo no confirmado para este checkpoint concreto; asumir el de la familia base puede ser arriesgado en produccion.
- Modelo de nicho con cero descargas y cero likes: sin validacion de la comunidad, lo que incrementa el riesgo de comportamiento inesperado.
- No se han publicado cuantizaciones oficiales; el despliegue en hardware limitado requiere generarlas manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-Detailed
- Modelo base intermedio: https://huggingface.co/cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-SFT
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
