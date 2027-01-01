# mradermacher/IteraCoder-27B-v4-i1-GGUF

## Resumen
IteraCoder-27B-v4-i1-GGUF es la versión cuantizada en formato GGUF del modelo IteraCoder-27B-v4, desarrollado por IteraCompute y cuantizado por mradermacher. Se trata de un modelo de 27.000 millones de parámetros etiquetado como qwen3.5, orientado a programación, uso como agente SWE (swe-agent), tool use, function calling y razonamiento adaptativo, con capacidades multimodales (visión) y una variante MTP (multi-token prediction) mencionada en la model card.

La model card indica que el modelo parte de la base IteraCompute/IteraCoder-27B-v4, entrenado con el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO mediante SFT seguido de ORPO y adaptadores LoRA. La versión i1 de mradermacher aplica cuantizaciones ponderadas con fichero imatrix, cubriendo un amplio abanico de niveles de compresión desde IQ1 hasta Q6_K, lo que permite desplegarlo en desde GPUs de gama alta hasta equipos con memoria limitada de forma bastante agresiva.

Su relevancia actual radica en la combinación de licencia Apache 2.0, 27B de parámetros con contexto aún no documentado en la información disponible y fuerte énfasis en tareas de agente y programación, lo que lo sitúa como una alternativa open source de uso comercial para pipelines de código, function calling y agentes multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen 3.5 (según tags de la model card); variante MTP mencionada, no detallada |
| Parametros totales | 27B (según el nombre del modelo); no se detalla desglose |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizaciones GGUF i1 ponderadas con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Inglés y chino (en, zh) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo i1); existe repositorio estático en GGUF con ficheros mmproj para visión |

## Arquitectura y entrenamiento
El modelo base IteraCoder-27B-v4 se apoya en una arquitectura de tipo Qwen 3.5, según las etiquetas de la model card. La información disponible indica que es un modelo multimodal (admite visión mediante ficheros mmproj en el repositorio estático) y que incorpora una variante MTP, aunque los detalles concretos sobre número de capas, cabezas de atención, dimensión oculta o ventana de contexto no aparecen en la información proporcionada.

El proceso de ajuste se describe en el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO: una etapa de SFT seguida de ORPO (Optimized Relative Preference Optimization) con adaptadores LoRA, orientada a agentes de programación, uso de herramientas, function calling y razonamiento adaptativo. No se proporciona información sobre el número total de tokens de entrenamiento, la composición del corpus ni otro tipo de alineamiento adicional (RLHF, DPO puro, etc.). La cuantización i1 de mradermacher utiliza un fichero imatrix propio para minimizar la pérdida de calidad en las cuantizaciones de baja precisión.

## Capacidades
- Generación de texto general en inglés y chino.
- Programación y generación de código (tag "coding").
- Uso como agente SWE: la model card incluye las etiquetas swe-agent, tool-use y function-calling.
- Soporte explícito de tool calling / function calling.
- Razonamiento adaptativo (etiqueta "adaptive-reasoning"): la model card menciona esta capacidad, pero no describe su mecánica ni si usa etiquetas think.
- Capacidades multimodales: el modelo base se describe como modelo con visión y la variante GGUF i1 remite al repositorio estático para los ficheros mmproj.
- Predicción multi-token (MTP) mencionada en las etiquetas, sin más detalle.
- Conversacional (tag "conversational").

## Casos de uso
- Agent coding en pipelines de CI/CD: integrado vía llama.cpp o vLLM como paso de generación y reparación de parches, aprovechando su soporte de tool calling y function calling para invocar comandos de test y analizar errores.
- Asistente de programación en IDE autoalojado: desplegado con el quant Q4_K_M (17,1 GB) en una GPU de 24 GB, ofreciendo autocompletado y explicación de código en inglés y chino sin depender de servicios en la nube y con licencia Apache 2.0 para uso comercial.
- Automatización de revisión de código: modelo cuantizado en Q5_K_M (19,8 GB) que consume diffs y produce comentarios estructurados invocando herramientas para consultar el repositorio.
- Agentes autónomos con uso de herramientas: gracias a las etiquetas swe-agent y tool-use, puede emplearse como planificador que decide qué función invocar en flujos multi-paso en entornos controlados.
- Análisis de capturas de pantalla o diagramas técnicos: usando los ficheros mmproj del repositorio estático de mradermacher para tareas que combinen visión y generación de código (por ejemplo, convertir una captura de una GUI en un snippet).
- Despliegue en local con hardware limitado: para equipos con 12-16 GB de VRAM, las variantes IQ3_M (13,1 GB) o Q3_K_M (13,8 GB) permiten ejecutar un modelo de 27B con calidad razonable para prototipado y tareas conversacionales no críticas.
- Chat multilingüe inglés-chino con razonamiento: útil en equipos con usuarios en ambos idiomas para documentación técnica y explicación de código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (los pesos solos): aproximadamente 10-11 GB con IQ2_M (10,7 GB) o Q2_K (11,4 GB); 13-16 GB con IQ3_M (13,1 GB), Q3_K_M (13,8 GB) o IQ4_XS (15,7 GB); 17-18 GB con Q4_K_M (17,1 GB) o Q4_1 (17,5 GB); 19-20 GB con Q5_K_M (19,8 GB); 22-23 GB con Q6_K (22,6 GB). Añadir espacio adicional para la caché KV según la longitud de contexto, dato no disponible.
- GPUs recomendadas: para cuantizaciones Q4_K_M o superiores, GPUs de 24 GB o más (RTX 4090, RTX 3090, A6000, L40); para Q6_K o pesos sin cuantizar, A100 40/80 GB, H100 o 2× RTX 4090.
- Cabe en consumer GPU: sí, en RTX 4090/3090 (24 GB) con cuantizaciones hasta Q5_K_M o Q6_K; en GPUs de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB con cuantizaciones IQ3/IQ4_XS al límite de memoria; en GPUs de 12 GB solo con cuantizaciones IQ1/IQ2 o Q2_K/IQ3_S.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, vLLM (soporte GGUF experimental), y conversión a otros formatos mediante herramientas estándar; la model card hace referencia al repositorio estático con mmproj para el componente visual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v4 (este GGUF i1) | 27B (según nombre) | No disponible | Sin benchmarks publicados en la información disponible | Apache 2.0 | GGUF i1 y GGUF estático en Hugging Face |
| IteraCompute/IteraCoder-27B-v4 (base) | 27B (según nombre) | No disponible | Sin benchmarks publicados en la información disponible | Apache 2.0 | Pesos base en Hugging Face |
| mradermacher/IteraCoder-27B-v4-GGUF (estático) | 27B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF estático, incluye mmproj |
| Otros modelos Qwen 3.5 de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: no se han encontrado en la información proporcionada alternativas concretas con datos verificables para una comparativa cuantitativa.

## Limitaciones y advertencias
- La información sobre arquitectura, contexto y entrenamiento es escasa: no se detalla número de tokens de entrenamiento, longitud de contexto ni características exactas del bloque multimodal.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; aplican los riesgos habituales de modelos de 27B usados como agentes, especialmente en generación de código y llamadas a funciones.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está respaldado por la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de los datasets empleados (IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO) en sus respectivas páginas.
- Cuantizaciones muy agresivas como IQ1_S, IQ1_M o Q2_K_S están etiquetadas por el propio cuantizador como "for the desperate" o "very low quality": no se recomiendan en producción.
- El tamaño del repo (311,1 GB) implica un coste de descarga considerable si se quieren conservar todas las variantes; conviene descargar solo la cuantización requerida.
- La model card menciona MTP y razonamiento adaptativo, pero no describe cómo activar o desactivar estas funciones: hay que consultar la documentación del modelo base antes de usarlas en producción.
- El número de parámetros se deduce del nombre del modelo; la metadata de Hugging Face indica que el recuento de parámetros no está verificado.

## Enlaces
- Repositorio GGUF i1 (este modelo): https://huggingface.co/mradermacher/IteraCoder-27B-v4-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/IteraCoder-27B-v4-GGUF
- Página de descarga de mradermacher: https://hf.tst.eu/model#IteraCoder-27B-v4-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafo de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUFs (TheBloke, referencia genérica de la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
