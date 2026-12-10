# mradermacher/tiny-extract-0.8b-GGUF

## Resumen

tiny-extract-0.8b es un modelo de lenguaje de 752.393.024 parametros (aproximadamente 0,75 mil millones) desarrollado por ScriptBoyDK7 y cuantizado en formato GGUF por mradermacher. El nombre del modelo sugiere una orientacion hacia tareas de extraccion de informacion estructurada a partir de texto, aunque la model card original no detalla explicitamente el proposito ni el proceso de entrenamiento. Esta ficha documenta la version cuantizada publicada por mradermacher, que facilita el despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF.

El modelo base se distribuye bajo la libreria transformers y esta etiquetado para el idioma ingles. La cuantizacion incluye un rango amplio de tipos (desde Q2_K hasta f16, pasando por IQ4_XS y Q8_0), lo que permite ajustar el equilibrio entre tamano y calidad segun los recursos disponibles. El repositorio incluye ademas ficheros mmproj (multi-modal supplement), lo que indica que el modelo base podria tener capacidades multimodales, aunque no se especifica que modalidad adicional soporta.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo pequeno y cuantizado para tareas de extraccion o procesamiento de texto en entornos con recursos limitados. No obstante, la ausencia de informacion sobre licencia, contexto, datos de entrenamiento y benchmarks obliga a tratar muchos apartados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformers; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 752.393.024 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base ScriptBoyDK7/tiny-extract-0.8b. Por el nombre, la libreria declarada (transformers) y el tamano (0,75 mil millones de parametros), es plausible que se trate de un transformer decoder-only de pequena escala, pero la model card no confirma ni la familia arquitectonica ni si incorpora innovaciones como atencion lineal, decodificacion especulativa o mezcla de expertos. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La informacion disponible se limita al proceso de cuantizacion realizado por mradermacher: cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la generacion de ficheros mmproj, que en el ecosistema llama.cpp se asocian a modelos multimodales (tipicamente vision-lenguaje). No se especifica que modalidad adicional cubre el mmproj ni como se entreno esa parte. Los quants ponderados o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Extraccion de informacion: el nombre del modelo sugiere especializacion en tareas de extraccion estructurada, aunque no se documenta formalmente.
- Posible soporte multimodal: la presencia de ficheros mmproj indica que el modelo base podria procesar entradas adicionales (probablemente imagenes), sin confirmacion en la model card.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integracion con infraestructura de inferencia tipo Hugging Face Endpoints o APIs compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: no confirmado; solo se intuye una posible componente multimodal por los ficheros mmproj.

## Casos de uso

- Extraccion de campos estructurados de documentos: dado el nombre y el tamano reducido, el modelo podria emplearse para convertir texto no estructurado (correos, facturas, formularios) en JSON con campos predefinidos, desplegado en CPU o GPU de gama baja.
- Clasificacion y etiquetado de texto a gran escala: con 0,75 mil millones de parametros y cuantizacion Q4_K_M (0,6 GB), es viable procesar lotes grandes en una sola GPU de consumo o incluso en CPU, lo que abarata el etiquetado masivo.
- Prototipado rapido de pipelines de NLP: al ser un GGUF pequeno, permite validar ideas en llama.cpp u Ollama antes de invertir en modelos mayores, reduciendo el coste de iteracion.
- Despliegue en dispositivos con recursos limitados: portatiles sin GPU dedicada, Raspberry Pi de gama alta o entornos edge donde un modelo de 0,6-0,9 GB cabe en RAM.
- Asistente conversacional ligero en ingles: la etiqueta "conversational" sugiere uso en chatbots de dominio acotado donde la latencia y el coste importan mas que la profundidad de razonamiento.
- Preprocesamiento en pipelines multimodales: si el mmproj confirma capacidades de vision, podria usarse para extraer texto o descripciones de imagenes antes de pasarlas a un modelo mayor.
- Filtrado y enrutamiento en sistemas RAG: un modelo pequeno puede decidir que fragmentos son relevantes o extraer metadatos antes de invocar un modelo de mayor tamano, reduciendo costes de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB con Q4_K_M o Q4_K_S; 0,9 GB con Q8_0; 1,6 GB con f16. Los ficheros mmproj anaden 0,2-0,3 GB si se usa la componente multimodal.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060) es suficiente para los quants pequenos; en entornos profesionales, A100 o H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de llama.cpp. Para el modelo base en safetensors, transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera una latencia muy baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tiny-extract-0.8b (este) | 752 M | no disponible | no disponible | GGUF, safetensors | Cuantizado por mradermacher; posible multimodal por mmproj |
| Qwen2.5-0.5B | 494 M | 32 K (segun version) | Apache 2.0 (tipico) | safetensors, GGUF | Alternativa pequena con licencia permisiva y contexto documentado |
| Llama 3.2 1B | 1,24 B | 128 K | Llama 3.2 Community License | safetensors, GGUF | Mayor tamano y contexto amplio, con restricciones de licencia |
| SmolLM2-360M | 362 M | 8 K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo pequeno orientado a eficiencia en edge |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado para contrastar con las alternativas, y las cifras de contexto y licencia de los modelos comparables deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor del modelo base antes de usarlo en produccion.
- Ausencia de benchmarks: no hay evidencia publicada sobre calidad en tareas de extraccion, razonamiento o generacion, por lo que su rendimiento real es incierto.
- Idioma limitado al ingles: no se declara soporte de castellano ni de otros idiomas, lo que restringe su uso en entornos hispanohablantes.
- Contexto desconocido: se desconoce la ventana de contexto, lo que impide planificar tareas con documentos largos.
- Riesgo de alucinacion: como cualquier modelo generativo de pequeno tamano, es propenso a inventar informacion, especialmente en tareas de extraccion donde la precision es critica.
- Posible multimodalidad no documentada: los ficheros mmproj sugieren vision, pero no se especifica que modalidad ni con que calidad; no debe asumirse su funcionamiento sin pruebas.
- Cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni casos de uso reportados.
- Fecha de creacion atipica (2026-12-10) en los metadatos: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/tiny-extract-0.8b-GGUF
- Modelo base: https://huggingface.co/ScriptBoyDK7/tiny-extract-0.8b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#tiny-extract-0.8b-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de calidad de quants (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
