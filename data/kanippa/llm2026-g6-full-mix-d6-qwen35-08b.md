# kanippa/llm2026-g6-full-mix-d6-qwen35-08b

## Resumen

mix_D6 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-0.8B orientado a generacion de respuestas en tareas de RAG (retrieval-augmented generation) en japones. Lo desarrolla el usuario kanippa y su proposito concreto es responder preguntas a partir de seis pasajes ordenados de evidencia, aplicando lo que el autor denomina "regla de seleccion D6". No es un modelo de proposito general, sino un generador especializado dentro de un pipeline de recuperacion y respuesta.

El modelo parte de un checkpoint base de 0,8 mil millones de parametros (852.985.920 parametros reales segun los safetensors) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su linaje de entrenamiento pasa por varias etapas: un ajuste "full" original, una etapa intermedia denominada ctrl_legacy, una mezcla en la ejecucion full_mix_d_width y, finalmente, una etapa LoRA especifica para esta anchura. Todo el entrenamiento se realiza sobre fuentes de QA japonesas.

Es relevante para quien necesite un modelo pequeno y ligero capaz de correr en hardware modesto y especializado en responder preguntas sobre contexto documental en japones, con un formato de entrada muy definido (seis pasajes ordenados). Su tamano reducido lo hace atractivo para despliegues con requisitos de latencia y coste bajos, aunque su especializacion limita su uso fuera de ese escenario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,85 mil millones de parametros. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, tipo de atencion ni si incorpora innovaciones como atencion lineal), por lo que esos datos deben consultarse en la ficha del modelo original.

El entrenamiento se organiza en un linaje por etapas: un ajuste completo original, una etapa ctrl_legacy, una mezcla dentro de la ejecucion full_mix_d_width y, por ultimo, una etapa LoRA separada para esta anchura concreta. La etapa final utilizo 448 ejemplos distribuidos en 112 de tres saltos (three-hop), 112 de dos saltos (two-hop), 130 de JSQuAD, 45 de JaQuAD, 15 de NIILC y 34 de JEMHopQA, con 28 actualizaciones del optimizador. Las fuentes de QA incluyen auto-wiki-qa, JaQuAD, JSQuAD, JEMHopQA y NIILC, y los pasajes de evidencia provienen del denominado course corpus. No se documentan en la informacion disponible detalles sobre volumen total de tokens, composicion completa del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de respuestas a preguntas en japones a partir de seis pasajes de evidencia ordenados, siguiendo la regla de seleccion D6.
- Razonamiento multi-salto sobre contexto documental (los ejemplos de entrenamiento incluyen casos de dos y tres saltos).
- Generacion de texto conversacional en japones.
- Procesamiento de entrada multimodal imagen-texto segun las etiquetas del repositorio (image-text-to-text), aunque la model card no detalla esta capacidad.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible; el multi-salto se refiere a la evidencia, no a agentes.
- Capacidades multilingues: limitadas al japones segun la model card.

## Casos de uso

- Atencion al cliente en japones sobre base documental: el modelo puede recibir seis fragmentos recuperados de una base de conocimiento y generar una respuesta fundamentada, reduciendo el riesgo de respuestas sin respaldo documental.
- Sistemas de preguntas y respuestas sobre documentacion interna: integrado en un pipeline RAG, responde consultas de empleados a partir de manuales y politicas, en japones.
- Busqueda aumentada en portales de soporte tecnico: dado un conjunto de pasajes ordenados por relevancia, genera la respuesta final al usuario con trazabilidad hacia las fuentes.
- Asistencia en investigacion documental: para preguntas que requieren combinar informacion de varias fuentes (casos de dos y tres saltos), el modelo esta entrenado especificamente para ese escenario.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parametros, puede ejecutarse en una unica GPU de consumo o incluso en CPU para cargas moderadas, lo que facilita prototipos y pruebas.
- Evaluacion de pipelines de recuperacion: al estar especializado en responder a partir de seis pasajes, sirve como componente fijo para medir la calidad de distintos recuperadores en japones.
- Generacion de respuestas en asistentes conversacionales japoneses de dominio acotado, donde el contexto se inyecta como evidencia estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en precision de 16 bits (coincide con el tamano del repositorio); en cuantizacion de 8 bits rondaria 0,9 GB y en 4 bits unos 0,5 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con endpoints; vLLM, llama.cpp u Ollama no estan confirmados por falta de pesos GGUF, aunque podrian generarse conversiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kanippa/llm2026-g6-full-mix-d6-qwen35-08b | 852.985.920 | no disponible | ja | Apache 2.0 | Especializado en RAG japones con regla D6 |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | multilingue (segun modelo base) | Apache 2.0 | Proposito general; el ajuste lo especializa en QA japones |
| Otros ajustes de Qwen3.5-0.8B | ~0,8B | no disponible | variable | variable | No disponible informacion concreta de alternativas comparables |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento esta orientado a responder a partir de seis pasajes ordenados en japones; su rendimiento fuera de ese formato o dominio no esta garantizado.
- Idioma limitado al japones; no se documenta soporte fiable en castellano u otros idiomas.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir respuestas no respaldadas por los pasajes, especialmente si la evidencia es ambigua o insuficiente.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse con fuentes de QA japonesas concretas, puede heredar sesgos de esas fuentes.
- Volumen de entrenamiento reducido en la etapa final (448 ejemplos, 28 actualizaciones), lo que puede limitar la robustez ante distribuciones distintas.
- Longitud de contexto no documentada; conviene verificar en el modelo base antes de usarlo con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-0.8B y de los datasets de entrenamiento.
- No se distribuyen pesos cuantizados oficiales; habria que generarlos para despliegues con llama.cpp u Ollama.
- La model card incluye etiquetas de modalidad imagen-texto, pero no se detalla ni se valida esa capacidad en la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanippa/llm2026-g6-full-mix-d6-qwen35-08b
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD
- Dataset JSQuAD (JGLUE): https://huggingface.co/datasets/yahoojapan/JGLUE
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset NIILC: https://github.com/mynlp/niilc-qa
- Corpus de evidencia (course corpus): https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
