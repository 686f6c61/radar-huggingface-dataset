# mradermacher/Telemach-7B-i1-GGUF

## Resumen

Telemach-7B-i1-GGUF es la version cuantizada en formato GGUF del modelo LaertesAI/Telemach-7B, un modelo de lenguaje de aproximadamente 7.600 millones de parametros orientado a generacion de codigo y uso como agente local. La cuantizacion la ha realizado mradermacher, un autor conocido por publicar versiones GGUF con matrices de importancia (imatrix) de modelos open source.

El modelo base esta entrenado con tecnicas de refuerzo para codigo: las etiquetas de la model card mencionan GRPO y RLVR (reinforcement learning with verifiable rewards), lo que sugiere un ajuste orientado a tareas de programacion verificables, como generacion de codigo evaluada con benchmarks del estilo EvalPlus. Tambien incluye etiquetas de agent-harness, lo que indica soporte disenado para bucles de agente y llamadas a herramientas.

La relevancia de esta publicacion es practica: el repositorio agrupa mas de veinte cuantizaciones (desde 2,0 GB en IQ1_S hasta 6,4 GB en Q6_K) que permiten ejecutar el modelo en hardware de consumo mediante Ollama, LM Studio o llama.cpp, manteniendo la licencia Apache 2.0 del modelo base. Los metadatos declaran soporte para ingles y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferido del formato GGUF y la libreria transformers; detalles de capas, atencion y RoPE no disponibles) |
| Parametros totales | 7.615.616.512 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas del archivo imatrix y quants estaticos en el repositorio hermano |
| Idiomas soportados | Ingles y aleman (segun la model card; los metadatos del Hub no lo especifican) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio y vLLM con backend compatible) |

## Arquitectura y entrenamiento

La model card proporcionada describes unicamente el proceso de cuantizacion, no la arquitectura interna del modelo base. Por el formato (GGUF) y la libreria declarada (transformers) se trata con alta probabilidad de un transformer decoder-only de aproximadamente 7,6 mil millones de parametros, pero no se detalla el numero de capas, dimensiones de atencion, tipo de atencion (con o sin GQA), ni la funcion de activacion.

En cuanto al entrenamiento, las etiquetas del repositorio indican el uso de GRPO (Group Relative Policy Optimization) y RLVR (reinforcement learning with verifiable rewards), metodologias de aprendizaje por refuerzo que optimizan el modelo frente a recompensas verificables, tipicamente pruebas unitarias en tareas de codigo. Las etiquetas tambien mencionan agent-harness y evalplus, lo que apunta a un ajuste especifico para generacion de codigo evaluada en benchmarks verificables y para operar dentro de entornos de agente. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO.

La cuantizacion i1 de mradermacher utiliza matrices de importancia (imatrix) generadas con el propio modelo base para ponderar los tensores durante la cuantizacion, lo que suele producir una perdida de calidad menor que las cuantizaciones estaticas en niveles bajos (IQ1 a IQ4), a costa de producirse en procesos de calculo mas costosos. El repositorio incluye el archivo imatrix para que otros usuarios generen sus propias cuantizaciones.

## Capacidades

- Generacion de codigo en distintos lenguajes, con ajuste especifico mediante GRPO y RLVR, y evaluacion orientada a EvalPlus.
- Razonamiento y resolucion de problemas de programacion paso a paso.
- Soporte de agentes: la etiqueta agent-harness sugiere que el modelo esta preparado para bucles de agente con herramientas y razonamiento en varios pasos.
- Soporte de tool calling / function calling: no esta confirmado explicitamente en la model card, pero las etiquetas de agente implican algun tipo de integracion con herramientas.
- Capacidades multilingues limitadas: ingles y aleman segun la model card.
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con servidores de inferencia (vLLM, Ollama, LM Studio) gracias al formato GGUF.

## Casos de uso

- Asistente de programacion local: usar la cuantizacion i1-Q4_K_M (4,8 GB) en una GPU de consumo para autocompletar funciones y generar tests en un editor como VS Code con extensiones de modelo local o en un LLM de linea de comandos.
- Entorno de agente en contenedor: integrar el modelo mediante Ollama o llama.cpp en un bucle de agente que ejecute linters, tests y compilaciones, aprovechando el ajuste con RLVR y agent-harness para iterar sobre errores.
- Generacion de tests unitarios en CI: dado que las etiquetas mencionan EvalPlus, el modelo puede usarse para proponer tests adicionales que se ejecutan automaticamente en pipelines de integracion continua.
- Automatizacion de tareas de refactorizacion: procesar archivos de codigo con una ventana de contexto moderada y proponer cambios estructurados, verificados con los tests existentes del proyecto.
- Prototipado rapido de scripts en equipos sin acceso a APIs externas: al ser un modelo local con licencia Apache 2.0, permite generar scripts en entornos aislados o con requisitos de privacidad.
- Educacion en programacion: desplegar el modelo con la cuantizacion i1-IQ3_M (3,7 GB) en portatiles o PCs sin GPU dedicada para explicar conceptos y corregir ejercicios en ingles o aleman.
- Recepcion judicial o burocratica en aleman: usar la capacidad multilingue (ingles/aleman) para resumir documentacion tecnica y proponer correcciones de codigo en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,2 GB con i1-IQ1_S, 4,5-5,0 GB con i1-IQ4_K_S / i1-Q4_K_M, y 6,4-7,0 GB con i1-Q6_K, incluyendo margen para el contexto KV cache (que depende de la longitud de contexto, no disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para las cuantizaciones Q4-Q6 con contexto amplio; A10G, L4, A100 o H100 para despliegues con vLLM o multiples usuarios concurrentes.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ1_S (~2 GB) en GPUs de 4-6 GB hasta Q6_K (~6,4 GB) en RTX 3060 12 GB o 4070 Ti. En GPUs de 8 GB, las cuantizaciones Q4 o IQ4 son adecuadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF) y cualquier runtime compatible con GGUF; tambien se puede servir el modelo base en formato safetensors con transformers o TGI.
- Latencia y throughput estimados: no disponibles. Dependen enormemente de la GPU, del tamano de la cuantizacion y del contexto; no hay mediciones oficiales en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telemach-7B-i1-GGUF (este) | 7,6 B | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF en 20+ cuantizaciones |
| Qwen2.5-Coder-7B / Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 tokens (segun el modelo original) | Solido en HumanEval y LiveCodeBench (segun benchmarks publicados del modelo original) | Apache 2.0 | Hugging Face, GGUF multiples |
| DeepSeek-Coder-6.7B-Instruct | 6,7 B | 16.384 tokens (segun el modelo original) | Buen rendimiento en HumanEval y MBPP | DeepSeek License | Hugging Face, GGUF multiples |
| Codestral-22B | 22 B | 32.000 tokens (segun el modelo original) | Superior en lenguajes de programacion | MIT (con restricciones de uso) | Hugging Face, GGUF multiples |

La comparativa cuantitativa no puede realizarse sin datos de benchmarks del modelo Telemach-7B, que no se han publicado en la informacion disponible. Los modelos citados son alternativas de la misma categoria funcional (generacion de codigo de entre 6 y 22 mil millones de parametros con versiones GGUF), pero no se dispone de mediciones comparativas directas.

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad real frente a Qwen2.5-Coder-7B o DeepSeek-Coder-6.7B es desconocida.
- La model card no describe el modelo base: se desconocen detalles de arquitectura, datos de entrenamiento y longitud de contexto, lo cual complica su evaluacion en produccion.
- Las cuantizaciones muy bajas (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) tienen una perdida de calidad severa segun las propias notas de mradermacher ("for the desperate", "very low quality"); no se recomiendan para tareas de codigo en produccion.
- Idiomas limitados a ingles y aleman: el soporte de espanol no esta declarado y probablemente sea deficiente.
- Riesgo de alucinacion en APIs y librerias: al ser un modelo de 7,6 B sin datos de benchmarks, puede inventar nombres de funciones o paquetes; es imprescindible validar con compilacion y tests.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las restricciones habitualmente incluidas en licencias de modelos de codigo de terceros; en este caso la model card no menciona restricciones adicionales.
- El tamano del repositorio (89 GB) incluye todas las cuantizaciones; desplegar una sola cuantizacion requiere descargar unicamente el archivo correspondiente.
- No se dispone de informacion sobre sesgos demograficos, seguridad o filtros de contenido del modelo base.

## Enlaces

- Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Telemach-7B-i1-GGUF
- Hugging Face (cuantizaciones estaticas): https://huggingface.co/mradermacher/Telemach-7B-GGUF
- Modelo base: https://huggingface.co/LaertesAI/Telemach-7B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Telemach-7B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Pagina de peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
