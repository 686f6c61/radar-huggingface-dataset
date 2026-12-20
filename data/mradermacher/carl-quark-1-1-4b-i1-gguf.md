# mradermacher/Carl-Quark-1.1-4B-i1-GGUF

## Resumen

Carl-Quark-1.1-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Carl-Quark-1.1-4B, desarrollado por ergodic-corp y cuantizado por mradermacher mediante el metodo imatrix (i1). Se trata de un modelo de lenguaje de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) orientado a tareas de programacion, razonamiento, diseno de sistemas, llamada a funciones y razonamiento en cadena, segun las etiquetas declaradas por el autor.

El modelo base esta publicado en Hugging Face bajo el identificador ergodic-corp/Carl-Quark-1.1-4B y esta disenado para conversacion y generacion de texto en ingles. La version cuantizada que nos ocupa ofrece un amplio abanico de niveles de cuantizacion (desde IQ1_S de 1,3 GB hasta Q6_K de 3,5 GB), lo que permite desplegarlo en hardware muy modesto, incluidas GPU de consumo, manteniendo un equilibrio ajustable entre calidad y huella de memoria.

Su relevancia actual radica en que combina un tamano compacto (4B) con capacidades declaradas de razonamiento, codigo y tool calling, y se distribuye en GGUF con cuantizaciones ponderadas por imatrix, lo que facilita su ejecucion local con llama.cpp, Ollama y otros motores compatibles con GGUF. Los metadatos no incluyen informacion sobre licencia, contexto maximo ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el ecosistema transformers; no se detalla en la informacion) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en variante i1 con imatrix) |
| Idiomas soportados | ingles (segun campo language: en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en formato Hugging Face/transformers |
| Tamano del repositorio | 50,4 GB (incluye todas las cuantizaciones) |
| Modelo base | ergodic-corp/Carl-Quark-1.1-4B |
| Fecha de creacion | 2026-12-17 |
| Descargas | 1873 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Carl-Quark-1.1-4B. Los metadatos indican que se distribuye a traves de la libreria transformers y que el modelo cuantizado conserva la estructura del modelo original convertido a GGUF. El recuento de parametros (4.112.079.360) y la nomenclatura "4B" confirman un modelo denso de aproximadamente 4,1 mil millones de parametros; no hay indicios de que sea un modelo de mezcla de expertos (MoE).

En cuanto al entrenamiento, no se proporcionan datos sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas del modelo (coding, reasoning, system-design, function-calling, chain-of-thought, thinking, long-context) sugieren un entrenamiento orientado a tareas de razonamiento y programacion, pero no se aportan detalles verificables. La cuantizacion se realizo con el metodo imatrix (i1) de mradermacher, que utiliza una matriz de importancia (imatrix) para ponderar los tensores durante la cuantizacion y mejorar la calidad respecto a cuantizaciones estaticas equivalentes; se incluye el archivo imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta "conversational").
- Programacion y generacion de codigo (etiqueta "coding").
- Razonamiento y razonamiento en cadena (etiquetas "reasoning" y "chain-of-thought").
- Modo de pensamiento o "thinking" (etiqueta "thinking"; la model card no explicita las etiquetas think, por lo que no se detalla su formato).
- Llamada a funciones y herramientas (etiqueta "function-calling").
- Diseno de sistemas (etiqueta "system-design").
- Contexto largo (etiqueta "long-context", sin cifra concreta de tokens).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingues: limitadas al ingles segun el campo language: en.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y completar codigo en un IDE o en un entorno offline gracias a su tamano de 4B y a las cuantizaciones de 2,5-3,5 GB, que caben en GPU de consumo; su etiqueta "coding" lo hace adecuado para autocompletado y explicacion de fragmentos.
- Agente con llamada a funciones: al soportar function-calling, puede integrarse en pipelines que invocan APIs o herramientas externas, por ejemplo para consultar bases de datos o ejecutar comandos, dentro de un bucle de razonamiento multi-paso.
- Razonamiento en cadena para resolucion de problemas tecnicos: la etiqueta chain-of-thought permite usarlo en tareas de diagnostico, analisis de errores o descomposicion de problemas en pasos, con la salvedad de que no hay benchmarks que cuantifiquen su precision.
- Diseno de sistemas y documentacion tecnica: puede asistir en la redaccion de especificaciones, diagramas en texto o arquitecturas de software, aprovechando la etiqueta "system-design".
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (1,5-2,3 GB) permiten ejecutar el modelo en CPU o en GPU con 4-6 GB de VRAM, util para prototipos, pruebas o entornos embebidos.
- Chatbot de proposito general en ingles: con la etiqueta "conversational" y el soporte de contexto largo, puede gestionar conversaciones con historial extenso en aplicaciones de atencion al usuario o asistencia interna, siempre que el caso de uso se limite al ingles.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de revision o generacion de tests mediante llama.cpp o vLLM, aunque la ausencia de licencia explicita obliga a verificar los terminos antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos mas overhead de contexto): IQ1_S (1,3 GB) requiere aproximadamente 2-3 GB; IQ2_M (1,7 GB) unos 2,5-3,5 GB; IQ3_M (2,1 GB) unos 3-4 GB; Q4_K_M (2,7 GB) unos 4-5 GB; Q5_K_M (3,1 GB) unos 4,5-5,5 GB; Q6_K (3,5 GB) unos 5-6 GB. Estas cifras son estimaciones basadas en el tamano de los archivos, no datos publicados.
- GPU recomendadas: el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) con cualquier cuantizacion; en GPU profesionales como A100 o H100 sobra capacidad y se puede usar el modelo base en precision completa (aproximadamente 8-9 GB en fp16).
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones IQ2-IQ4, y en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros motores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano similar (4B) disponibles en GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Carl-Quark-1.1-4B (i1-GGUF) | 4,1B | no disponible (etiqueta long-context) | no disponible | GGUF (i1, imatrix) | Enfoque en codigo, razonamiento y function-calling; solo ingles |
| Qwen2.5-Coder-3B / 7B | 3B / 7B | 32K (segun documentacion publica del modelo) | Apache 2.0 (segun documentacion publica) | GGUF, safetensors | Referencia en generacion de codigo, multilingue |
| Llama-3.2-3B-Instruct | 3,2B | 128K (segun documentacion publica) | Llama 3.2 Community License | GGUF, safetensors | Modelo generalista con contexto muy largo |
| Phi-3.5-mini-instruct | 3,8B | 128K (segun documentacion publica) | MIT (segun documentacion publica) | GGUF, safetensors | Buen rendimiento en razonamiento y codigo |

Nota: los datos de los modelos comparativos provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen solo como referencia orientativa. No hay benchmarks del modelo evaluado que permitan comparar rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo base ni de la cuantizacion, lo que impide confirmar si el uso comercial esta permitido; es imprescindible consultar la model card del modelo base (ergodic-corp/Carl-Quark-1.1-4B) antes de cualquier despliegue en produccion.
- Idiomas: el modelo declara unicamente ingles; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Contexto: la etiqueta "long-context" no viene acompanada de una cifra concreta de tokens, por lo que no se puede planificar el uso con ventanas largas sin verificacion empirica.
- Riesgo de alucinacion: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la fiabilidad del modelo; como cualquier modelo de 4B, es propenso a inventar hechos y a fallar en tareas de razonamiento complejo.
- Cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K): el propio autor advierte de que las variantes IQ1_S e IQ1_M son "for the desperate" y "mostly desperate", y que Q2_K_S es de "very low quality"; estas cuantizaciones degradan notablemente la calidad y no deberian usarse en produccion.
- Sesgos: no se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Modo thinking: la etiqueta "thinking" sugiere soporte de razonamiento explicito, pero no se documenta el formato ni las etiquetas concretas, lo que puede complicar la integracion con frameworks de agentes.
- Modelo cuantizado por tercero: la cuantizacion la realiza mradermacher a partir del modelo de ergodic-corp; la calidad final depende tanto del modelo base como del proceso de cuantizacion.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/Carl-Quark-1.1-4B-i1-GGUF
- Modelo base: https://huggingface.co/ergodic-corp/Carl-Quark-1.1-4B
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Carl-Quark-1.1-4B-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Carl-Quark-1.1-4B-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de nicoboss (colaborador): https://huggingface.co/nicoboss
- Web de nethype GmbH (agradecimiento): https://www.nethype.de/
