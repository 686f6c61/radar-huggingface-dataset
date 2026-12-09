# mradermacher/Tenet-8B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-8B-Qwen3-Unslop-v2-GGUF es la distribucion en formato GGUF del modelo Tenet-8B-Qwen3-Unslop-v2, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de 8.190.735.360 parametros construido sobre la arquitectura Qwen3, orientado a razonamiento con modo thinking, uso de herramientas (tool-use), generacion de codigo y flujos agenticos. El prefijo "Unslop" y las etiquetas "lancet", "tenet-v2" y "grpo" sugieren un proceso de ajuste fino orientado a reducir respuestas genericas y mejorar la utilidad practica mediante aprendizaje por refuerzo con GRPO.

El modelo resulta relevante porque combina un tamano de 8B, que cabe en GPU de consumo con cuantizaciones de 4 y 5 bits, con capacidades que normalmente se asocian a modelos mayores: razonamiento multi-paso, function calling y entrenamiento sobre datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) que apuntan a tareas de contraste, evaluacion tipo arena y generacion de SQL en incidentes. La licencia Apache 2.0 facilita su adopcion comercial.

Esta ficha describe la version cuantizada GGUF, que ofrece un abanico de cuantizaciones estaticas desde Q2_K (3,4 GB) hasta f16 (16,5 GB), ademas de una variante con quants ponderados e imatrix publicada aparte. El modelo base esta disponible en safetensors y esta pensado para su uso con transformers, vLLM y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (derivado de Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |
| Tamano del repo | 73,4 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8B derivado de la familia Qwen3, con atencion estandar y modo de razonamiento thinking (etiquetas think). Las etiquetas del repositorio indican el uso de GRPO (Group Relative Policy Optimization) para el ajuste, una tecnica de aprendizaje por refuerzo que optimiza la politica frente a un grupo de respuestas de referencia. Tambien aparecen referencias a fp8 y vllm, lo que sugiere que el modelo base se publico con pesos en fp8 para inferencia eficiente.

Los datasets de entrenamiento declarados son Tenet-Contrast-TriAnchor (probablemente pares o tripletas de contraste para afinar la distincion de respuestas), Tenet-Unslop-Arena-Bench (evaluacion tipo arena para eliminar respuestas genericas o "slop") y Tenet-Incident-SQL-RLVR (generacion de SQL en escenarios de incidentes con verificacion por refuerzo). No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de fases DPO o RLHF adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) para problemas de varios pasos.
- Generacion y depuracion de codigo, con enfasis en SQL (dataset Incident-SQL-RLVR).
- Tool calling y function calling, segun las etiquetas agentic y tool-use.
- Flujos agenticos multi-paso.
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Ajuste orientado a reducir respuestas genericas ("unslop") y mejorar la precision.
- Compatible con endpoints (tag endpoints_compatible) y despliegue en vLLM y OpenRouter.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede completar y revisar codigo con modo thinking activado para tareas de refactorizacion, aprovechando su entrenamiento en SQL y su soporte de tool calling para consultar documentacion o ejecutar tests.
- Generacion de SQL para analitica e incidentes: el dataset Incident-SQL-RLVR sugiere un ajuste especifico para traducir preguntas de negocio o diagnosticos de incidentes a consultas SQL verificables, lo que lo hace adecuado para copilotos de bases de datos.
- Agentes autonomos con herramientas: gracias a las etiquetas agentic y tool-use, puede integrarse en pipelines que requieran llamadas a APIs, lectura de ficheros o ejecucion de comandos en varios pasos.
- Atencion al cliente tecnica: con 8B de parametros y cuantizacion Q4_K_M (5,1 GB), puede desplegarse en una sola GPU de consumo para gestionar conversaciones multi-turno con contexto moderado.
- Razonamiento asistido en investigacion: el modo thinking permite generar cadenas de razonamiento para problemas matematicos o logicos, util en entornos de analisis donde se requiere justificar conclusiones.
- Despliegue en local con Ollama o llama.cpp: las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el cuantizador, lo que facilita prototipos en portatiles con GPU de 8-12 GB de VRAM.
- Evaluacion comparativa interna: el dataset Tenet-Unslop-Arena-Bench indica que el modelo fue entrenado para escenarios de comparacion tipo arena, util para generar respuestas candidatas en sistemas de evaluacion por pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con Q3_K_M o IQ4_XS, 5-6 GB con Q4_K_M, 6-7 GB con Q5_K_M, 7-9 GB con Q6_K/Q8_0 y 16-17 GB con f16 (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100 o H100 para f16 y despliegues con mucho contexto o alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores; Q2_K y Q3_K_S permiten incluso GPUs de 4-6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors/fp8), TGI y endpoints compatibles con OpenAI.
- Latencia y throughput: no disponibles. Como referencia cualitativa, las cuantizaciones Q4_K_S y Q4_K_M estan etiquetadas como "fast, recommended" por el cuantizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2 (este) | 8,19B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste GRPO, thinking, tool-use, SQL |
| Qwen3-8B (base de referencia) | ~8B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original de Qwen; el Tenet deriva de el |
| Llama 3.1 8B | 8,03B | 128K (segun su model card) | Llama 3.1 Community License | safetensors, GGUF | Alternativa generalista con contexto largo |
| Mistral 7B / Nemo 12B | 7-12B | variable | Apache 2.0 | safetensors, GGUF | Alternativas europeas de tamano similar |

La comparacion cuantitativa de rendimiento no esta disponible en la informacion proporcionada; los datos de contexto y benchmarks de los modelos alternativos deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Idiomas: la model card declara solo ingles, chino y ruso; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: como todo modelo generativo de 8B, puede producir respuestas plausibles pero incorrectas, especialmente en SQL y codigo sin verificacion.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento con datasets propios puede introducir sesgos de dominio no medidos.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene verificarla en la ficha del modelo base antes de usarlo en produccion con ventanas largas.
- Cuantizaciones agresivas: Q2_K y Q3_K_S degradan la calidad; el propio cuantizador marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para uso general.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento por si hubiera restricciones adicionales.
- Produccion: al ser una cuantizacion de un modelo de nicho con pocas descargas (2368) y cero likes, la validacion en el dominio propio es imprescindible antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-8B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
