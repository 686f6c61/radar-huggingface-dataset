# mradermacher/RedSage-Qwen3-8B-DPO-i1-GGUF

## Resumen

RedSage-Qwen3-8B-DPO-i1-GGUF es la version cuantizada en formato GGUF del modelo RedSage-Qwen3-8B-DPO, desarrollado por RISys-Lab y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 8.190.735.360 parametros (aproximadamente 8,19 mil millones) afinado mediante DPO (Direct Preference Optimization) sobre una base Qwen3-8B y especializado en ciberseguridad y generacion de texto conversacional en ingles.

El modelo parte de Qwen3-8B y ha sido ajustado con el dataset allenai/llama-3.1-tulu-3-8b-preference-mixture, lo que le confiere capacidades de chat y alineacion por preferencias. Su relevancia actual radica en que ofrece una alternativa especializada en ciberseguridad con licencia Apache 2.0, cuantizada en una amplia gama de niveles (desde IQ1_S de 2,2 GB hasta Q6_K de 6,8 GB) que permiten ejecutarlo en hardware de consumo.

La cuantizacion i1 utiliza pesos ponderados con matriz de importancia (imatrix), lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes en tamano. El repositorio ocupa 96,4 GB e incluye 27 variantes de cuantizacion mas el fichero imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B, no disponible el detalle exacto de capas/cabezas) |
| Parametros totales | 8.190.735.360 (aproximadamente 8,19 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parametros. Sobre esta base, RISys-Lab aplico un ajuste mediante DPO (Direct Preference Optimization) utilizando el dataset allenai/llama-3.1-tulu-3-8b-preference-mixture, un conjunto de datos de preferencias orientado a alinear el comportamiento conversacional del modelo. El resultado es un modelo etiquetado como especializado en ciberseguridad y orientado a chat.

La cuantizacion realizada por mradermacher emplea el metodo i1 (imatrix), que calcula una matriz de importancia a partir de datos de calibracion para ponderar los pesos durante la cuantizacion. Esto permite que las cuantizaciones de baja precision (como IQ2 o IQ3) conserven mejor la calidad que las cuantizaciones estaticas del mismo tamano. El autor indica que las cuantizaciones IQ suelen ser preferibles frente a cuantizaciones no-IQ de tamano similar, y que Q4_K_M es la opcion recomendada por equilibrio entre velocidad y calidad, mientras que Q4_K_S es la optima en relacion tamano/velocidad/calidad.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y respuesta a preguntas, heredado de la base Qwen3-8B.
- Generacion de codigo y contenido tecnico, con especial enfasis declarado en ciberseguridad.
- Capacidades de chat alineadas mediante DPO (preferencias).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se confirma explicitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidad especial: etiqueta de dominio "cybersecurity" y "dpo" en los tags del modelo.

## Casos de uso

- Asistente de analisis de seguridad: el modelo puede responder consultas tecnicas sobre vulnerabilidades, configuracion segura y buenas practicas, aprovechando su ajuste en el dominio de ciberseguridad y su base Qwen3-8B de 8,19 B de parametros.
- Generacion de informes tecnicos en ingles: al estar alineado para chat y especializado en seguridad, resulta adecuado para redactar resumenes de hallazgos, notas de incidentes o documentacion de controles.
- Revision de codigo orientada a seguridad: puede analizar fragmentos de codigo y sugerir mejoras defensivas, integrándose en flujos de revision locales con llama.cpp u Ollama.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (2,6-4,0 GB) permiten ejecutar el modelo en portatiles o equipos sin GPU dedicada, manteniendo calidad aceptable gracias al metodo imatrix.
- Chatbot tecnico autoalojado: con licencia Apache 2.0 y formato GGUF, puede desplegarse en infraestructura propia sin dependencia de APIs externas, usando Q4_K_M (5,1 GB) como compromiso recomendado.
- Prototipado de pipelines de seguridad asistidos por IA: el modelo puede servir como componente de generacion en herramientas de triaje de alertas o explicacion de reglas, ejecutandose en local con llama.cpp.
- Educacion y formacion en ciberseguridad: como asistente conversacional en ingles para explicar conceptos, con la advertencia de verificar siempre las respuestas tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 2,2 GB (IQ1_S) hasta 6,8 GB (Q6_K) solo para pesos; anadir margen para contexto KV cache (depende de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizaciones Q4/Q5/Q6 (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090); A100/H100 solo si se requiere alto throughput o contexto muy largo.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizaciones IQ3/IQ4; en 4 GB solo con cuantizaciones IQ1/IQ2 de menor calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) es compatible con transformers y, presumiblemente, vLLM/TGI (no confirmado en la informacion).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RedSage-Qwen3-8B-DPO-i1-GGUF (este) | 8,19 B | No disponible | Apache 2.0 | GGUF (i1) | Especializado en ciberseguridad, solo ingles |
| Qwen3-8B (base) | 8 B aprox. | No disponible | Apache 2.0 (segun Qwen3) | safetensors/GGUF | Modelo generalista multilingue, sin ajuste DPO de seguridad |
| Llama-3.1-8B-Instruct | 8 B | 128K (segun documentacion publica) | Llama 3.1 Community License | safetensors/GGUF | Generalista, multilingue, licencia con restricciones |
| Mistral-7B-Instruct | 7,3 B | 32K (segun documentacion publica) | Apache 2.0 | safetensors/GGUF | Generalista, ligero, ampliamente cuantizado |

Nota: los datos de contexto y licencia de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; verificar antes de usar en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en ingles, puede presentar sesgos culturales anglosajones.
- Riesgo de alucinacion: presente como en cualquier LLM de 8 B; en dominio de ciberseguridad, las respuestas tecnicas deben verificarse antes de aplicarse.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, el modelo base Qwen3 y el dataset de preferencias pueden tener sus propias condiciones que conviene revisar.
- Caveats para produccion: las cuantizaciones por debajo de IQ3/Q4 degradan notablemente la calidad (el propio autor marca IQ1 como "for the desperate" y Q2_K_S como "very low quality"); usar Q4_K_M o superior para produccion. El modelo esta especializado en ciberseguridad, por lo que su comportamiento fuera de dominio puede ser inferior al de un modelo generalista del mismo tamano.
- El repositorio ocupa 96,4 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/RedSage-Qwen3-8B-DPO-i1-GGUF
- Modelo base: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/RedSage-Qwen3-8B-DPO-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#RedSage-Qwen3-8B-DPO-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
