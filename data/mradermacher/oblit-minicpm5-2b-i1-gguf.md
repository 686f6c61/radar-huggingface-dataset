# mradermacher/Oblit-MiniCPM5-2B-i1-GGUF

## Resumen

Oblit-MiniCPM5-2B-i1-GGUF es un repositorio de cuantizaciones GGUF, generadas por mradermacher mediante el método imatrix, del modelo oblitai/Oblit-MiniCPM5-2B. El modelo base es una variante "abliterated" y sin censura (también etiquetada como decensored y heretic) derivada de la familia MiniCPM5-2B, un transformer de 2.000 millones de parámetros orientado a despliegues ligeros y en inglés. Los metadatos del Hub indican 1.552.110 parámetros de pesos completos, lo que sitúa al modelo en el rango de 1,5-2B, apto para GPU de consumo.

La relevancia de este repositorio es práctica: mradermacher publica un conjunto amplio de cuantizaciones IQ y K (desde IQ1_S hasta Q6_K, además de Q4_0 y Q4_1) con calibración imatrix, lo que permite ejecutar el modelo en llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF con requisitos de memoria mínimos. El repositorio se publicó el 1 de enero de 2027 y no registra descargas ni valoraciones en el momento de la consulta.

La licencia declarada es Apache 2.0. No obstante, conviene revisar la licencia y las condiciones del modelo base (oblitai/Oblit-MiniCPM5-2B) y de la familia original MiniCPM5-2B antes de un uso comercial, dado que el proceso de "abliteration" puede implicar modificaciones que no estén cubiertas por las garantías de la licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5-2B; el autor etiqueta como llama/minicpm) |
| Parametros totales | 1.552.110 (metadatos del Hub; rango ~2B) |
| Parametros activos | No observable (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, small-IQ4_NL (imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (declarada; enlace a la licencia del MiniCPM5-2B original) |
| Formato de pesos | GGUF (imatrix); tambien existe version de cuantizacion estatica en un repositorio separado |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo oblitai/Oblit-MiniCPM5-2B, que a su vez es una versión "abliterated" de MiniCPM5-2B. La arquitectura corresponde a la familia MiniCPM5-2B (transformer decoder-only, etiquetada como llama/minicpm en las etiquetas del repo). No hay información en la model card sobre el número de capas, dimensiones de atención, tipo de atención (MHA/GQA), ni sobre el contexto nativo.

Respecto al entrenamiento, la card no documenta tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. Lo único que se describe es el método de abliteration aplicado al modelo base para suprimir direcciones de rechazo y reducir el filtrado de respuesta, lo que produce el comportamiento "uncensored"/"decensored". La cuantización imatrix de mradermacher se ha generado con un fichero imatrix adicional y una de las variantes "small" (small-IQ4_NL), siguiendo la práctica habitual del autor para cuantizaciones "i1". La card indocumenta explícitamente los tipos de cuantización (Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S) y aclara que los IQ suelen preferirse frente a cuantizaciones no-IQ de tamaño similar.

## Capacidades

- Generación de texto en inglés con el modelo base MiniCPM5-2B, en el orden de 1,5-2B parámetros.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones que los modelos alineados estándar (según las etiquetas uncensored/decensored/heretic).
- Capacidad de razonamiento y generación de código no documentada de forma explícita en la card; hay que remitirse al modelo base para confirmar.
- Soporte multilingüe limitado al inglés según los metadatos del Hub; no se declara soporte de otros idiomas.
- No se declara soporte de tool calling, function calling, agentes ni capacidades multimodales (visión, audio) en la información disponible.
- No hay declaración de modo de razonamiento ni etiquetas think en la card.
- Despliegue en motores compatibles con GGUF (llama.cpp, Ollama, LM Studio y otros), gracias al formato i1 imatrix.

## Casos de uso

- Ejecución local en portátiles y equipos de sobremesa: las cuantizaciones desde IQ1_S hasta Q4_K_M permiten cargar el modelo completo en CPU o en GPU de gama media-consumo, útil para prototipado offline sin conexión y para entornos con requisitos de privacidad.
- Investigación sobre filtración y alineación: el modelo sirve para estudiar cómo la abliteration modifica la tasa de rechazo y los sesgos frente al modelo MiniCPM5-2B original, con cuantizaciones que reducen el coste de experimentación.
- Generación de contenido sin filtros en entornos controlados: para casos donde el filtrado estándar del modelo base obstaculiza tareas legítimas (literatura, guiones, redacción técnica sensible), el modelo reduce rechazos, siempre bajo revisión humana.
- Evaluación de calidad de cuantizaciones: con la matriz imatrix y la lista de tipos de cuantización disponibles, los equipos pueden medir la degradación de perplejidad y de tareas de generación entre IQ1/IQ2/IQ3/IQ4/Q5/Q6.
- Backends embebidos y aplicaciones de bajo consumo: modelos de 2B en GGUF Q4_K_S o Q4_0 encajan en dispositivos con poca memoria (móviles, mini-PC, Raspberry Pi con memoria suficiente), útiles para resúmenes y chat local.
- Integración en pipelines de transformación de texto en inglés: uso como generador auxiliar en tareas de reescritura, clasificación o regeneración, con coste computacional bajo y capacidad de ejecutarse junto a modelos mayores en la misma GPU.
- Pruebas de regresión de sistemas de moderación: al ser un modelo sin censura, permite estresar y calibrar clasificadores de contenido antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card del repositorio no incluye mediciones de MMLU, HumanEval, GSM8K ni perplejidad; tampoco hay dato de contexto en los metadatos. Cualquier cifra sobre rendimiento del modelo base MiniCPM5-2B habría que consultarla en la documentación de oblitai/Oblit-MiniCPM5-2B o del MiniCPM5-2B original.

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~1,55B-2B parámetros. Con cuantización Q4_K_M se estima en torno a 1-1,5 GB de pesos más overhead; con IQ2/IQ1 se sitúa por debajo de 1 GB; Q6_K ronda los 1,5-2 GB. Estos valores son estimaciones generales; la card no publica cifras exactas.
- GPU recomendadas: cualquier GPU con >2 GB de VRAM libre (GTX 1650, RTX 3060, RTX 4060, RTX 4090, A10, L4, A100, H100). También es viable en CPU con llama.cpp.
- Cabe en GPU de consumo: sí; el modelo completo, aun en Q6_K, cabe en la mayoría de GPU con 4 GB o más. En integradas (iGPU con memoria compartida) conviene usar Q4_K_S o inferior.
- Opciones de despliegue: llama.cpp (binario principal dado el formato GGUF), Ollama, LM Studio, Text Generation WebUI, KoboldCpp; vLLM y TGI requieren convertir o disponer del formato Hugging Face del modelo base, no del GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. En modelos de ~2B en GGUF Q4 y GPU consumer se esperan decenas de tokens por segundo, pero no hay medición oficial que lo confirme.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Oblit-MiniCPM5-2B-i1-GGUF (este) | ~1,55B (metadatos) | no disponible | Apache 2.0 | GGUF imatrix | Repo HF de mradermacher | Variante abliterated, sin censura |
| Oblit-MiniCPM5-2B (base) | ~1,55B | no disponible | Apache 2.0 | Safetensors/HF | oblitai/Oblit-MiniCPM5-2B | Modelo base sin cuantizar |
| Oblit-MiniCPM5-2B-GGUF | ~1,55B | no disponible | Apache 2.0 | GGUF estatico | mradermacher/Oblit-MiniCPM5-2B-GGUF | Cuantizaciones estaticas (no imatrix) |
| MiniCPM5-2B (familia original) | ~2B | no disponible | Apache 2.0 (declarada) | HF | openbmb (familia MiniCPM) | Modelo original alineado, no abliterated |

La comparativa con modelos de otros autores (Llama 3.2 1B/3B, Qwen2.5 1.5B) no está soportada por los datos proporcionados; no se dispone de benchmarks ni de licencias verificadas en la búsqueda web.

## Limitaciones y advertencias

- Sesgos: la abliteration puede amplificar estereotipos y respuestas ofensivas al eliminar las direcciones de rechazo; no se han publicado evaluaciones independientes de sesgo.
- Riesgo de alucinación: al ser un modelo de ~2B, la tasa de alucinación es probablemente superior a la de modelos de 7B+; no hay benchmarks que lo cuantifiquen.
- Idioma: solo inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: la licencia declarada (Apache 2.0) enlaza a la del MiniCPM5-2B original; conviene revisar la licencia de oblitai/Oblit-MiniCPM5-2B por si impone restricciones adicionales, y ser cauteloso con el uso comercial de una variante abliterated.
- Ausencia de datos: no se publican contexto, arquitectura detallada ni benchmarks; el uso en producción exige evaluación propia.
- Cuantizaciones agresivas (IQ1/IQ2) degradan la calidad de forma significativa; para uso productivo conviene Q4_K_M o superior.
- El repo figura con 0 descargas y tamaño de 0,0 GB, lo que puede indicar publicación reciente o falta de subida de los ficheros; verificar la disponibilidad real antes de integrarlo.
- Contenido sin censura: el modelo puede generar contenido sensible; úsese con moderación a nivel de aplicación y con revisión humana, y evítese su exposición directa a usuarios sin salvaguardas.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Oblit-MiniCPM5-2B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Oblit-MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B
- Pagina de conveniencia de cuantizaciones (autor): https://hf.tst.eu/model#Oblit-MiniCPM5-2B-i1-GGUF
- Licencia de referencia MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
