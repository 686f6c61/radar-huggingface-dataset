# mradermacher/ThoxPhi-3.8B-i1-GGUF

## Resumen

ThoxPhi-3.8B-i1-GGUF es la version cuantizada en formato GGUF del modelo ThoxPhi-3.8B, un modelo de lenguaje de 3.836 millones de parametros (~3,8B) desarrollado por Thox-ai y cuantizado por mradermacher. El modelo base es un ajuste fino (SFT) de la familia Phi de Microsoft, entrenado sobre el dataset Thox-ai/thox-factory-sft-v5 y orientado explicitamente a casos de uso "edge-ai" y "local-first", segun las etiquetas de la model card.

Esta publicacion concreta ofrece cuantizaciones con metodo imatrix (etiqueta i1), lo que permite ejecutar el modelo en hardware de consumo con requisitos de memoria muy reducidos, desde aproximadamente 1,3 GB en cuantizaciones IQ1 hasta 3,3 GB en Q6_K. Es relevante para desarrolladores que necesitan desplegar un asistente conversacional en local, sin GPU de datacenter, usando llama.cpp, Ollama u otros runners compatibles con GGUF.

El modelo tiene licencia MIT, lo que facilita su uso comercial, y su tamano lo situa en la categoria de modelos pequenos de proposito general. No obstante, la informacion publicada sobre arquitectura interna, contexto y rendimiento es muy limitada: la model card es la plantilla estandar de mradermacher para cuantizaciones y no incluye detalles tecnicos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Phi; detalles no publicados en la informacion disponible) |
| Parametros totales | 3.836.021.856 (~3,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien existe version estatica en mradermacher/ThoxPhi-3.8B-GGUF |
| Idiomas soportados | ingles (segun metadatos de la model card: `language: en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); el modelo base Thox-ai/ThoxPhi-3.8B se distribuye en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre y las etiquetas (`phi`, `base_model: Thox-ai/ThoxPhi-3.8B`), se trata de un modelo derivado de la familia Phi de Microsoft con 3.836.021.856 parametros. No se especifica si emplea atencion estandar, atencion lineal u otra variante, ni el numero de capas, dimensiones o cabezas de atencion.

En cuanto al entrenamiento, la model card indica que el modelo base fue sometido a un ajuste fino supervisado (SFT, tag `sft`) sobre el dataset `Thox-ai/thox-factory-sft-v5`, y que el resultado es un modelo "merged" (tag `merged`). No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion i1 de mradermacher utiliza un fichero imatrix (`ThoxPhi-3.8B.imatrix.gguf`, 0,1 GB) generado a partir del modelo base para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Ajuste fino orientado a instrucciones (SFT) sobre un dataset propio de Thox-ai.
- Ejecucion local y en dispositivos de borde (etiquetas `edge-ai`, `local-first`).
- Compatibilidad con endpoints y runners que consumen GGUF (etiqueta `endpoints_compatible`, `ollama`).
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes, modo de razonamiento ni etiquetas think en la informacion disponible.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de otros idiomas.

## Casos de uso

- Asistente conversacional local en portatil o mini-PC: con la cuantizacion Q4_K_M (2,6 GB) el modelo cabe en memoria RAM/VRAM de un equipo modesto y permite mantener conversaciones en ingles sin conexion a servicios en la nube.
- Prototipado rapido de chatbots: al estar disponible en GGUF y con licencia MIT, se puede integrar en Ollama o llama.cpp en minutos para validar flujos conversacionales antes de invertir en modelos mayores.
- Despliegue en dispositivos de borde (edge-ai): las cuantizaciones IQ2/IQ3 (1,4-2,1 GB) permiten ejecutar el modelo en Raspberry Pi, mini-PC o moviles con memoria limitada, aunque con perdida de calidad.
- Generacion de texto en pipelines offline: clasificacion de mensajes, resumenes cortos o respuestas plantilla en entornos sin acceso a internet, donde la licencia MIT elimina friccion legal.
- Educacion e investigacion: modelo pequeno y reproducible para experimentar con cuantizacion imatrix, comparar curvas de perplejidad entre tipos de cuantizacion y estudiar el impacto de la precision en tareas conversacionales.
- Evaluacion de calidad de cuantizaciones: el fichero imatrix y la amplia matriz de cuantizaciones publicadas permiten a investigadores medir el compromiso tamano/calidad en un modelo de 3,8B, usando la grafica de ikawrakow y el analisis de Artefact2 enlazados en la model card.
- Integracion en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse completamente en local, es apto para procesar texto sensible sin enviar datos a terceros, siempre que el caso de uso se limite a ingles y tareas conversacionales generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun tamano de cuantizacion): ~1,3 GB (IQ1_S/IQ1_M), ~1,4-1,8 GB (IQ2_*/Q2_K*), ~1,8-2,4 GB (IQ3_*/Q3_K*), ~2,3-2,6 GB (IQ4_*/Q4_K*), ~2,8-2,9 GB (Q5_K*), ~3,3 GB (Q6_K). A estos valores hay que sumar el overhead del contexto y del runner (tipicamente 0,5-1 GB adicionales).
- GPU recomendadas: no hay datos especificos publicados. Por tamano, el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o superiores; las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama`), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). La model card enlaza a las instrucciones de TheBloke para el uso de ficheros GGUF multiparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxPhi-3.8B-i1-GGUF (este) | ~3,8B | no disponible | MIT | GGUF (imatrix y estatico) | SFT sobre thox-factory-sft-v5, solo ingles |
| Phi-3-mini-4k-instruct (Microsoft) | ~3,8B | 4K | MIT | HF/transformers, GGUF de terceros | Modelo de referencia de la familia Phi; contexto y benchmarks publicados |
| Phi-3-mini-128k-instruct (Microsoft) | ~3,8B | 128K | MIT | HF/transformers, GGUF de terceros | Variante de contexto largo de la misma familia |
| Llama-3.2-3B-Instruct (Meta) | ~3,2B | 128K | Llama 3.2 Community License | HF/transformers, GGUF | Alternativa popular de tamano similar, multilingue |

La comparativa se basa en el conocimiento general de la familia Phi y de modelos de tamano similar; la informacion disponible no incluye datos de rendimiento del modelo ThoxPhi-3.8B que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues, por lo que no es adecuado para produccion en castellano sin evaluacion previa.
- No se publican datos de arquitectura, contexto, entrenamiento ni benchmarks: el riesgo de comportamiento impredecible en tareas fuera del dominio conversacional es alto.
- Riesgo de alucinacion: al ser un modelo pequeno (3,8B) ajustado por SFT sin datos de RLHF/DPO documentados, es esperable una tasa de alucinacion significativa en tareas de conocimiento factual.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate", "mostly desperate" o "very low quality". Para produccion se recomienda Q4_K_M o superior.
- La model card es la plantilla generica de mradermacher; no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Licencia MIT: permisiva para uso comercial, pero el usuario debe verificar que el modelo base Thox-ai/ThoxPhi-3.8B y los datos de entrenamiento no imponen restricciones adicionales.
- El repositorio ocupa 48,2 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario para evitar consumo innecesario de disco y ancho de banda.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/ThoxPhi-3.8B-i1-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxPhi-3.8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ThoxPhi-3.8B-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#ThoxPhi-3.8B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
