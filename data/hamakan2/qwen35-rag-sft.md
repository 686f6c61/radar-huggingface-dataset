# hamakan2/qwen35-rag-sft

## Resumen

Qwen3.5-0.8B RAG-SFT es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario hamakan2 en el contexto del curso "LLM講座2 2026" (trabajo final). El modelo parte de la arquitectura original de Qwen3.5 sin modificaciones estructurales y ha sido entrenado mediante QLoRA con rango 16, fusionando posteriormente los adaptadores en los pesos base. Su propósito es el ajuste al dominio de respuesta de preguntas sobre contexto recuperado (RAG) en japonés.

El modelo cuenta con 752.393.024 parámetros totales según los pesos en safetensors y un repositorio de 1,5 GB. El entrenamiento se apoya en un conjunto de datos en japonés compuesto por JaQuAD, JSQuAD/JGLUE y NIILC QA dev, filtrados mecánicamente por longitud de respuesta y coincidencia con el corpus, además de un corpus de fragmentos de Wikipedia japonesa distribuida empleado para el filtrado y la selección de contextos negativos.

Se trata de un modelo de nicho, orientado a experimentación académica y a tareas de question answering extractivo sobre documentos en japonés. No dispone de descargas ni valoraciones en el momento de la consulta, y la información publicada sobre licencia, idiomas y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo qwen3_5_text); sin cambios estructurales respecto al base |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ajuste se realizo con QLoRA, lo que implica cuantizacion durante el entrenamiento, no necesariamente para inferencia) |
| Idiomas soportados | no disponible de forma explicita; los datos de entrenamiento son en japones |
| Licencia | no disponible en la ficha de Hugging Face; el modelo base es Apache-2.0 y los datasets de entrenamiento son CC BY-SA 3.0 / CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3.5-0.8B original: un transformer decoder-only de la familia qwen3_5_text, con los adaptadores QLoRA fusionados en los pesos base, de modo que la arquitectura no cambia respecto al modelo de partida. El ajuste se realizo con QLoRA de rango 16 (r=16) sobre el checkpoint base Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17, licencia Apache-2.0).

Los datos de entrenamiento son exclusivamente en japones: JaQuAD (CC BY-SA 3.0), JSQuAD/JGLUE (CC BY-SA 4.0) y NIILC QA dev (CC BY-SA 4.0), todos filtrados mecanicamente por longitud de respuesta y coincidencia con el corpus. Ademas se empleo un corpus de fragmentos de Wikipedia japonesa distribuida (CC BY-SA 4.0, bumbuboon/llm-course-final-2026) para el filtrado por coincidencia con el corpus y la seleccion de contextos como muestras negativas. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre contexto recuperado (RAG) en japones, que es el objetivo declarado del ajuste.
- Question answering extractivo sobre pasajes de Wikipedia y documentos, derivado de los datasets JaQuAD, JSQuAD y NIILC QA.
- Manejo de contextos con muestras negativas, ya que el entrenamiento incluyo seleccion de contextos no relevantes.
- Capacidades heredadas del base Qwen3.5-0.8B, no documentadas de forma especifica para este ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el entrenamiento es en japones.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Question answering sobre documentacion interna en japones: el modelo puede recibir un contexto recuperado y extraer la respuesta, aprovechando el ajuste sobre JaQuAD y JSQuAD para tareas extractivas.
- Sistemas RAG de bajo coste: con 752 millones de parametros, puede desplegarse en hardware modesto como componente generador de un pipeline de recuperacion aumentada.
- Filtrado de contextos irrelevantes: el entrenamiento con muestras negativas permite usarlo para descartar pasajes que no contienen la respuesta antes de la generacion final.
- Prototipado academico y experimentacion: adecuado para cursos y trabajos de investigacion que necesiten un modelo pequeno ajustado a QA en japones.
- Extraccion de respuestas en corpus de Wikipedia japonesa: el modelo se entreno con fragmentos de Wikipedia, por lo que es util para tareas de lectura comprensiva sobre ese dominio.
- Evaluacion comparativa de tecnicas QLoRA: sirve como referencia reproducible de un ajuste SFT con rango 16 y fusion de adaptadores.
- Asistencia a la anotacion de datos QA: puede preetiquetar pares pregunta-respuesta sobre documentos japoneses para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752 millones de parametros, en fp16 se requieren aproximadamente 1,5 GB solo para los pesos; en cuantizacion de 8 bits alrededor de 0,8 GB y en 4 bits alrededor de 0,4 GB, mas el overhead de contexto y runtime (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para cuantizaciones bajas; A100, H100 o RTX 4090 sobran para este tamano y permiten fp16 con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, incluso en fp16.
- Opciones de despliegue: al publicarse en safetensors, es compatible con vLLM, TGI y Transformers; para llama.cpp u Ollama seria necesaria una conversion a GGUF no publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B RAG-SFT (este) | 752 M | no disponible | no disponible (base Apache-2.0) | safetensors en HF | Ajuste QLoRA r=16 para QA en japones |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | HF | Modelo generalista sin ajuste a QA japones |
| Modelos QA japoneses de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste esta especializado en japones y en tareas de QA sobre contexto; su rendimiento fuera de ese dominio o en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: como todo modelo generativo de 0,8 B, puede producir respuestas no respaldadas por el contexto, especialmente con pasajes ambiguos.
- Sesgos conocidos: no documentados; los datos de entrenamiento (Wikipedia, JaQuAD, JSQuAD, NIILC) pueden introducir sesgos propios de esas fuentes.
- Licencia: la ficha de Hugging Face no indica licencia. El modelo base es Apache-2.0, pero los datasets de entrenamiento son CC BY-SA 3.0 y CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir igual si el modelo se considera obra derivada. Conviene verificar antes de uso comercial.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin comprobacion.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad ni de reproducibilidad de los resultados.
- El filtrado de datos fue mecanico, no humano, lo que puede dejar ruido en el conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamakan2/qwen35-rag-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JaQuAD: https://creativecommons.org/licenses/by-sa/3.0/
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Corpus de curso (Wikipedia japonesa distribuida): https://huggingface.co/bumbuboon/llm-course-final-2026
