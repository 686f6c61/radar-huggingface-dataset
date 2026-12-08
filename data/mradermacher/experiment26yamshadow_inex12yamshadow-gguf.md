# mradermacher/Experiment26Yamshadow_Inex12Yamshadow-GGUF

## Resumen

Experiment26Yamshadow_Inex12Yamshadow es un modelo de lenguaje de 7.241.732.096 parametros (aproximadamente 7,24 mil millones) publicado por MaziyarPanahi y cuantizado en formato GGUF por mradermacher. Se trata de un merge de modelos, es decir, una combinacion de pesos de otros modelos preentrenados, orientado a generacion de texto en ingles y distribuido bajo licencia Apache 2.0. El repositorio original esta alojado en Hugging Face bajo el identificador MaziyarPanahi/Experiment26Yamshadow_Inex12Yamshadow, y esta version GGUF facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de ejecutar un LLM de tamano medio en hardware de consumo, ofreciendo cuantizaciones que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). Al estar basado en la arquitectura transformer estandar y mantener compatibilidad con transformers y text-generation-inference, puede integrarse tanto en pipelines de produccion como en prototipos locales.

La relevancia actual radica en su licencia permisiva (Apache 2.0), su tamano manejable y la disponibilidad de multiples niveles de cuantizacion, lo que lo hace adecuado para experimentacion y despliegues en GPU de gama media. No obstante, la informacion publica sobre su entrenamiento, arquitectura interna y rendimiento es muy limitada, lo que exige cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos, segun tags del repositorio) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); Safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un merge de modelos, una tecnica que combina los pesos de dos o mas modelos preentrenados para fusionar capacidades sin necesidad de un entrenamiento adicional desde cero. El modelo base es MaziyarPanahi/Experiment26Yamshadow_Inex12Yamshadow, del que no se detallan la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

No se dispone de informacion sobre innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o arquitecturas hibridas. El repositorio GGUF es una conversion estatica (convert_type: hf, quantize_version: 2) sin cuantizaciones ponderadas o imatrix, segun indica el propio autor de la cuantizacion. La ausencia de datos sobre el proceso de merge y de entrenamiento limita la evaluacion tecnica del modelo.

## Capacidades

- Generacion de texto en ingles: el modelo esta orientado a tareas de generacion de lenguaje natural, aunque no se detallan capacidades especificas de razonamiento, codigo o matematicas.
- Compatibilidad con text-generation-inference: el tag indica soporte para TGI, lo que facilita su despliegue en entornos de produccion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language del repositorio.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de aplicaciones de generacion de texto: gracias a las cuantizaciones ligeras (Q4_K_S de 4,2 GB), el modelo puede ejecutarse en portatiles con GPU de 6-8 GB de VRAM para validar ideas antes de escalar a modelos mayores.
- Generacion de contenido en ingles para blogs o documentacion tecnica: el modelo puede producir texto coherente en ingles, adecuado para borradores que luego se revisan manualmente.
- Chatbots de proposito general en ingles: su tamano permite desplegarlo en servidores modestos con llama.cpp o Ollama, gestionando conversaciones de dominio general sin requisitos de contexto extremadamente largos.
- Experimentacion academica con tecnicas de merge: investigadores pueden estudiar el comportamiento de modelos fusionados comparando las distintas cuantizaciones y analizando la degradacion de calidad entre Q2_K y f16.
- Despliegue en entornos con restricciones de licencia: al ser Apache 2.0, puede integrarse en productos comerciales sin obligacion de liberar el codigo propietario, siempre que se respeten las condiciones de la licencia.
- Fine-tuning ligero sobre la version Safetensors: el modelo base en formato Safetensors permite aplicar LoRA o QLoRA para adaptarlo a dominios especificos antes de cuantizar de nuevo a GGUF.
- Evaluacion comparativa de cuantizaciones: el amplio rango de cuantizaciones (de 2,8 GB a 14,6 GB) permite medir el impacto de la compresion en la perplejidad y la calidad de generacion en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 3 GB; Q4_K_M aproximadamente 5 GB; Q8_0 aproximadamente 8 GB; f16 aproximadamente 15 GB (mas overhead de contexto).
- GPU recomendadas: para cuantizaciones ligeras (Q4_K_S, Q4_K_M), una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 o f16, se recomienda RTX 4090 (24 GB) o GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 Ti, RTX 4070 y superiores, usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Experiment26Yamshadow_Inex12Yamshadow (este) | 7,24 mil millones | no disponible | Apache 2.0 | GGUF, Safetensors | Hugging Face |
| Mistral 7B | 7,24 mil millones | 32k (v0.2/v0.3) | Apache 2.0 | Safetensors, GGUF | Hugging Face |
| Llama 3.1 8B | 8,03 mil millones | 128k | Llama 3.1 Community License | Safetensors, GGUF | Hugging Face |
| Qwen2.5 7B | 7,62 mil millones | 128k | Apache 2.0 (mayoria de variantes) | Safetensors, GGUF | Hugging Face |

La comparacion se basa en el tamano y la licencia, ya que no hay datos de rendimiento publicados para este modelo. Mistral 7B y Qwen2.5 7B son alternativas con licencia permisiva y contextos documentados; Llama 3.1 8B ofrece mayor contexto pero con licencia mas restrictiva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un merge sin documentacion de datos de entrenamiento, no se pueden evaluar sesgos especificos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; la falta de benchmarks impide cuantificar su fiabilidad.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos originales fusionados en el merge, ya que podrian imponer condiciones adicionales.
- Caveat para produccion: la ausencia de benchmarks, de documentacion sobre el entrenamiento y de cuantizaciones imatrix (que suelen ofrecer mejor calidad por bit) hace recomendable una evaluacion propia antes de desplegarlo en entornos criticos.
- El repositorio GGUF tiene 0 likes y 281 descargas, lo que sugiere una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment26Yamshadow_Inex12Yamshadow-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment26Yamshadow_Inex12Yamshadow
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Experiment26Yamshadow_Inex12Yamshadow-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
