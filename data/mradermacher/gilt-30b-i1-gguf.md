# mradermacher/Gilt-30B-i1-GGUF

## Resumen

Gilt-30B-i1-GGUF es la colección de cuantizaciones GGUF, generadas con el método imatrix (i1), del modelo Gilt-30B de meepen. Se trata de un modelo de lenguaje de aproximadamente 27.850 millones de parámetros (etiquetado como 30B) afinado para roleplay, escritura creativa y prosa, con ajuste DPO y variantes "abliterated"/"uncensored" que eliminan las capas de rechazo del modelo base. La versión cuantizada la publica mradermacher, un autor conocido por producir cuantizaciones GGUF optimizadas para ejecución local con llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~28B parámetros en hardware de consumo mediante cuantizaciones de 10,8 a 16,2 GB, manteniendo la licencia Apache 2.0 del modelo base. Los tags indican soporte multilingüe (inglés, francés, italiano, japonés, coreano y ruso) y compatibilidad con vLLM y endpoints compatibles con la API de OpenAI, aunque no se dispone de información sobre arquitectura interna, contexto máximo ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato de pesos y la librería transformers) |
| Parametros totales | 27.854.794.240 (≈27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): Q2_K, IQ3_XXS, IQ3_M, Q4_K_S, entre otras (la lista completa de quants incluye Q2_K_S, IQ2_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ1_M, IQ1_S, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ4_XS, small-IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K) |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); pesos originales en safetensors en el modelo base meepen/Gilt-30B |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base meepen/Gilt-30B en la documentación proporcionada. Los metadatos indican que se trata de un modelo de aproximadamente 27,85B parámetros, con pesos en formato transformers y etiquetas que apuntan a un transformer denso (no se indica MoE). El modelo ha sido afinado con DPO (Direct Preference Optimization) y sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, según los tags `dpo`, `abliterated`, `uncensored` y `decensored`. También aparecen los tags `muse-glimmer` y `gleam`, que sugieren una relación con el ecosistema de modelos Muse/Glimmer, aunque no se especifica su significado exacto.

La contribución de mradermacher consiste en generar cuantizaciones GGUF con el método imatrix (versión 2 de cuantización), que utiliza una matriz de importancia para reducir la pérdida de calidad en cuantizaciones de baja precisión. Se ofrecen tanto cuantizaciones estáticas (en el repositorio hermano `Gilt-30B-GGUF`) como cuantizaciones i1 (en este repositorio). El modelo se describe como un "vision model" en la model card, lo que sugiere que el modelo base podría incluir capacidades multimodales, aunque no se detallan los componentes de visión ni se proporcionan archivos mmproj en este repositorio (se indica que estarían en el repositorio estático).

## Capacidades

- Generación de texto y prosa creativa, con especial énfasis en roleplay y escritura creativa (tags `roleplay`, `creative-writing`, `prose`).
- Conversación multi-turno (tag `conversational`).
- Capacidades multilingües en inglés, francés, italiano, japonés, coreano y ruso.
- Comportamiento "uncensored"/"decensored": el proceso de abliteration elimina las capas de rechazo, lo que permite generar contenido que el modelo base rechazaría.
- Compatibilidad con vLLM y endpoints compatibles con la API de OpenAI (tags `vllm`, `endpoints_compatible`).
- Posible soporte de visión (la model card indica "This is a vision model"), aunque no se proporcionan archivos mmproj en este repositorio.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está específicamente afinado para roleplay y escritura creativa, por lo que es adecuado para aplicaciones de ficción interactiva, juegos de rol por texto y generación de diálogos de personajes con coherencia a lo largo de conversaciones multi-turno.
- Generación de prosa y contenido creativo: gracias al ajuste DPO y a la orientación a prosa, puede utilizarse para redactar relatos, guiones y descripciones literarias en los seis idiomas soportados, incluyendo japonés y coreano para mercados asiáticos.
- Ejecución local en hardware de consumo: las cuantizaciones Q4_K_S (16,2 GB) e IQ3_M (12,9 GB) permiten desplegar un modelo de ~28B parámetros en GPUs de consumo con 16-24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090) mediante llama.cpp, Ollama o LM Studio.
- Despliegue en servidores con vLLM: el tag `vllm` y `endpoints_compatible` indican que el modelo puede servirse a través de vLLM con una API compatible con OpenAI, integrándose en aplicaciones existentes que ya consumen esa interfaz.
- Investigación sobre modelos "uncensored": útil para estudiar el comportamiento de modelos tras abliteration, comparar respuestas con y sin capas de rechazo, y evaluar sesgos y riesgos en entornos controlados de investigación.
- Generación de contenido multilingüe: para aplicaciones que requieren generación de texto en francés, italiano, japonés, coreano o ruso sin depender de modelos propietarios, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Prototipado de asistentes conversacionales: la combinación de formato GGUF, compatibilidad con llama.cpp y licencia permisiva facilita prototipos rápidos en entornos de desarrollo sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaños de archivo del repositorio):
  - i1-Q2_K: 10,8 GB
  - i1-IQ3_XXS: 11,2 GB
  - i1-IQ3_M: 12,9 GB
  - i1-Q4_K_S: 16,2 GB (óptimo en relación tamaño/velocidad/calidad según la model card)
  - Otras cuantizaciones listadas en los tags (Q4_K_M, Q5_K_M, Q6_K, etc.) no tienen tamaño desglosado en la información proporcionada, pero el repositorio completo ocupa 91,3 GB.
- GPU recomendadas: no se especifican en la documentación. Por el tamaño de las cuantizaciones, las de 16,2 GB (Q4_K_S) requieren GPUs con al menos 16-24 GB de VRAM (RTX 4090, RTX 3090, A100, H100). Las de 10,8-12,9 GB podrían caber en GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti).
- Cabe en consumer GPU: sí, en GPUs de 16 GB o más con cuantizaciones Q4_K_S o inferiores; en GPUs de 12 GB con cuantizaciones IQ3_M o Q2_K (con posible descarga parcial a RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (por el formato GGUF); vLLM (según los tags); endpoints compatibles con OpenAI. No se menciona TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base es meepen/Gilt-30B (mismo tamaño, pesos originales en safetensors), y existe un repositorio hermano de cuantizaciones estáticas (mradermacher/Gilt-30B-GGUF). No se han identificado alternativas de la misma categoría (roleplay/creative writing, ~28-30B, GGUF) en la información disponible.

## Limitaciones y advertencias

- El proceso de abliteration/decensored elimina los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, sesgado o inapropiado sin filtros; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; los modelos orientados a roleplay y prosa creativa suelen priorizar la coherencia narrativa sobre la precisión factual.
- No se dispone de información sobre la longitud de contexto máxima, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- Los idiomas soportados son en, fr, it, ja, ko y ru; no se menciona español, por lo que el rendimiento en castellano no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden conllevar implicaciones éticas y legales que el usuario debe evaluar; la licencia no exime de responsabilidad sobre el contenido generado.
- La model card indica que es un "vision model", pero no se proporcionan archivos mmproj en este repositorio (estarían en el repositorio estático), por lo que las capacidades de visión no están disponibles directamente en esta colección i1.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un modelo muy reciente y sin validación comunitaria extensa.
- No se dispone de información sobre la composición del dataset de entrenamiento, lo que impide evaluar sesgos conocidos con rigor.

## Enlaces

- Hugging Face (repositorio i1-GGUF): https://huggingface.co/mradermacher/Gilt-30B-i1-GGUF
- Modelo base: https://huggingface.co/meepen/Gilt-30B
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Gilt-30B-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Gilt-30B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
