# mradermacher/Experiment26Yamshadow_Ognoexperiment27M7-GGUF

## Resumen

`mradermacher/Experiment26Yamshadow_Ognoexperiment27M7-GGUF` es un repositorio de cuantizaciones GGUF estáticas del modelo `MaziyarPanahi/Experiment26Yamshadow_Ognoexperiment27M7`, un modelo de lenguaje de tipo merge publicado por MaziyarPanahi. El repositorio lo mantiene mradermacher, conocido en el ecosistema por producir y distribuir versiones cuantizadas de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base tiene 7.241.732.096 parámetros (aproximadamente 7,2 mil millones) y está orientado a generación de texto en inglés. Al tratarse de un merge experimental sin model card detallada del autor original, no se dispone de información sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni benchmarks publicados.

Su relevancia práctica reside en la disponibilidad de 12 cuantizaciones GGUF (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con 4-8 GB de VRAM hasta estaciones de trabajo. La licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de documentación técnica del modelo base limita su idoneidad para entornos de producción críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo merge, etiquetado como `merge` en el Hub) |
| Parametros totales | 7.241.732.096 (~7,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base `MaziyarPanahi/Experiment26Yamshadow_Ognoexperiment27M7`. Las etiquetas del Hub indican que es un modelo de tipo `merge`, es decir, resultado de la combinación de pesos de otros modelos, pero no se especifica qué arquitectura subyacente utiliza (probablemente un transformer decoder-only dado el tamaño de 7,2 B y el pipeline de generación de texto, aunque esto no está confirmado en la documentación disponible).

Tampoco hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El repositorio cuantizado es una conversión estática del modelo base realizada por mradermacher; la model card indica que no hay cuantizaciones con imatrix o ponderadas disponibles en el momento de la publicación, y que el autor no tiene previsto generarlas salvo petición mediante discusión comunitaria.

## Capacidades

- Generación de texto en inglés, según la etiqueta de idioma del Hub.
- Compatibilidad con `text-generation-inference` y con el ecosistema `transformers`, según las etiquetas del repositorio.
- Uso con llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Prototipado local de generación de texto: el modelo puede cargarse en llama.cpp u Ollama con cuantizaciones Q4_K_M (4,5 GB) para experimentar con generación de texto en inglés en una estación de trabajo o portátil con GPU de consumo.
- Evaluación de merges comunitarios: investigadores interesados en el efecto de técnicas de model merging pueden usar este repositorio para comparar el comportamiento del merge frente a sus modelos progenitores, aunque no se documentan cuáles son.
- Integración en pipelines de `text-generation-inference`: la etiqueta `endpoints_compatible` sugiere compatibilidad con despliegues tipo TGI, útil para servir el modelo vía API HTTP en entornos de prueba.
- Generación de texto offline en entornos con recursos limitados: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en GPUs con 4 GB de VRAM o incluso en CPU, para tareas de generación de texto no críticas.
- Experimentación educativa: el rango completo de cuantizaciones (de Q2_K a f16) permite estudiar el impacto de la cuantización en la calidad de la generación de texto.
- Benchmarking de infraestructura: útil para medir throughput y latencia de llama.cpp con un modelo de ~7 B en distintos tipos de cuantización y hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, solo pesos):
  - Q2_K (2,8 GB): ~3-4 GB de VRAM con overhead de contexto.
  - Q3_K_S / Q3_K_M / Q3_K_L (3,3-3,9 GB): ~4-5 GB de VRAM.
  - IQ4_XS / Q4_K_S / Q4_K_M (4,0-4,5 GB): ~5-6 GB de VRAM.
  - Q5_K_S / Q5_K_M (5,1-5,2 GB): ~6-7 GB de VRAM.
  - Q6_K (6,0 GB): ~7-8 GB de VRAM.
  - Q8_0 (7,8 GB): ~9-10 GB de VRAM.
  - f16 (14,6 GB): ~16 GB de VRAM.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, las cuantizaciones Q4_K_M caben en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100. Las cuantizaciones Q2_K-Q3_K pueden caber en GPUs de 4-6 GB como GTX 1650 o RTX 3050.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más usando cuantizaciones Q4 o inferiores; en GPUs de 8-12 GB con Q5-Q8.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en Safetensors), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre el modelo base ni de benchmarks que permitan una comparativa rigurosa. Como referencia estructural (mismo orden de parámetros, ~7 B, licencia permisiva y disponibilidad en GGUF), se podrían considerar modelos como Mistral-7B, Llama-3-8B o Qwen2-7B, pero no hay datos del modelo evaluado que permitan comparar rendimiento, contexto o calidad. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Ausencia de model card técnica del modelo base: no se conocen arquitectura exacta, datos de entrenamiento ni longitud de contexto, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de alucinación: al no haber benchmarks ni documentación de alineación, no se puede estimar la fiabilidad de las respuestas.
- Solo inglés: la etiqueta de idioma indica únicamente `en`; no hay evidencia de soporte multilingüe.
- Modelo de tipo merge experimental: el nombre (`Experiment26...Experiment27...`) sugiere un experimento sin validación pública; no se recomienda su uso en aplicaciones críticas sin evaluación previa.
- Cuantizaciones estáticas sin imatrix: la model card indica que no hay cuantizaciones ponderadas/imatrix disponibles, lo que puede implicar mayor pérdida de calidad en cuantizaciones bajas (Q2_K, Q3_K) frente a alternativas con imatrix.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base y los modelos progenitores del merge respeten también condiciones compatibles, dato no disponible.
- Sin datos de seguridad: no hay información sobre filtros, sesgos conocidos ni evaluación de contenido dañino.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment26Yamshadow_Ognoexperiment27M7-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment26Yamshadow_Ognoexperiment27M7
- Página de descarga del cuantizador: https://hf.tst.eu/model#Experiment26Yamshadow_Ognoexperiment27M7-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
