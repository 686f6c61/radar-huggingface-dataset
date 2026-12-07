# mradermacher/flint-v1.1-i1-GGUF

## Resumen

flint-v1.1-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base RecursiveSI/flint-v1.1, un transformer denso de aproximadamente 39.785 millones de parámetros (unos 39,8B). Este repositorio no contiene un modelo original, sino versiones comprimidas en formato GGUF con cuantización ponderada mediante fichero imatrix, pensadas para su uso con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp, etc.). La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de este repositorio es práctica: permite ejecutar un modelo de ~40B en hardware de consumo mediante cuantizaciones que van desde los 8,3 GB del IQ1_S hasta los 32,8 GB del Q6_K, ofreciendo un abanico de compromisos entre tamaño, velocidad y calidad. El uso de imatrix (matriz de importancia) mejora la fidelidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estáticas equivalentes, especialmente en los rangos IQ2 e IQ3.

La información disponible sobre el modelo base es muy limitada: la model card del repositorio cuantizado no detalla arquitectura interna, datos de entrenamiento, longitud de contexto ni capacidades específicas más allá de la etiqueta "conversational" y el idioma inglés. Los datos que se ofrecen a continuación se limitan a lo verificable en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer denso, inferido por el recuento de parámetros; no confirmado en la información) |
| Parametros totales | 39.785.287.456 (~39,8B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | inglés (etiqueta "en" en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base RecursiveSI/flint-v1.1 en la documentación proporcionada. El recuento de parámetros (39.785.287.456) corresponde a un modelo denso de aproximadamente 39,8B, pero no se confirma el tipo de transformer, el número de capas, la dimensión oculta ni la estrategia de atención. Tampoco se detallan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí está documentado es el proceso de cuantización: mradermacher ha generado cuantizaciones ponderadas mediante imatrix (matriz de importancia calculada con un corpus de calibración), lo que según el autor mejora la calidad de las cuantizaciones IQ frente a las estáticas equivalentes. El repositorio incluye además el fichero imatrix (`flint-v1.1.imatrix.gguf`, 0,6 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Existe también un repositorio paralelo con cuantizaciones estáticas (flint-v1.1-GGUF).

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" de la model card sugiere un ajuste orientado a diálogo multi-turno, aunque no se detallan capacidades específicas.
- Idioma: la model card declara únicamente inglés ("en"); no hay evidencia de soporte multilingüe.
- Razonamiento, código, matemáticas, visión, audio, tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada.
- No se documentan capacidades especiales (visión, audio, decodificación especulativa, etc.).

## Casos de uso

- Despliegue local de un modelo de ~40B en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones IQ3/IQ4 (17-24 GB), el modelo puede ejecutarse en una RTX 4090 (24 GB) o en configuraciones multi-GPU con llama.cpp, algo inviable con los pesos en precisión completa.
- Experimentación e investigación en entornos sin acceso a infraestructura cloud: las cuantizaciones IQ2 (10-13 GB) permiten probar el modelo en GPUs de 12-16 GB, con la consiguiente pérdida de calidad, para tareas de evaluación cualitativa.
- Asistentes conversacionales autoalojados: la orientación "conversational" del modelo base y el soporte de llama.cpp/Ollama facilitan integrarlo en aplicaciones de chat privadas donde la latencia y la privacidad importan más que la calidad absoluta.
- Generación de texto por lotes en CPU o GPU modestas: las cuantizaciones Q4_K_S/Q4_K_M (22-24 GB) ofrecen un equilibrio razonable para pipelines de generación de contenido sin requisitos de tiempo real.
- Prototipado de aplicaciones sobre llama.cpp: el repositorio sirve como banco de pruebas para comparar el impacto de distintas cuantizaciones (IQ vs. Q_K) en la calidad de salida antes de comprometerse con una configuración de producción.
- Fine-tuning o destilación posteriores: aunque el repositorio es de inferencia, el modelo base en safetensors (RecursiveSI/flint-v1.1) puede servir como punto de partida para ajuste, y las cuantizaciones permiten validar rápidamente el comportamiento del modelo ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, con overhead adicional de contexto y KV cache):
  - IQ1_S: ~8,3 GB; IQ2_M: ~13,2 GB; IQ3_M: ~17,6 GB; IQ4_XS: ~21,4 GB; Q4_K_M: ~24,3 GB; Q5_K_M: ~28,4 GB; Q6_K: ~32,8 GB.
- GPU recomendadas:
  - RTX 4090 (24 GB): IQ4_XS o Q4_K_S/Q4_K_M con contexto moderado; IQ3 para contexto largo.
  - RTX 3090 (24 GB): mismas opciones que la 4090.
  - RTX 4080 / 4070 Ti (16 GB): IQ2_M o IQ3_XXS con contexto reducido.
  - RTX 4060 Ti 16 GB / RTX 4070 (12 GB): IQ2_XS o IQ2_S, con calidad degradada.
  - A100 40/80 GB, H100: Q6_K o Q5_K_M con contexto amplio y mayor throughput.
- Cabe en GPU de consumo: sí, desde 12 GB con cuantizaciones IQ2; 24 GB es el punto dulce para IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui (loader llama.cpp), y servidores compatibles con la API de OpenAI vía llama.cpp server (la etiqueta "endpoints_compatible" lo sugiere).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y el modelo base (RecursiveSI/flint-v1.1) no cuenta con benchmarks publicados en esta documentación. Como referencia estructural, un modelo denso de ~40B en GGUF Q4_K_M ocupa ~24 GB, similar a otros modelos de la misma escala, pero no se dispone de datos para establecer comparaciones de calidad.

## Limitaciones y advertencias

- La model card del repositorio cuantizado no documenta sesgos, riesgos de alucinación ni limitaciones del modelo base; se desconoce su comportamiento en dominios sensibles.
- El modelo base solo declara inglés; no hay evidencia de soporte para castellano u otros idiomas.
- Las cuantizaciones IQ1 e IQ2 (8-13 GB) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "mostly desperate". No son aptas para producción.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene verificar la licencia y condiciones del modelo base original (RecursiveSI/flint-v1.1) antes de desplegarlo.
- El repositorio ocupa 421,4 GB en total por incluir todas las cuantizaciones; la descarga debe hacerse selectivamente del fichero GGUF concreto.
- No se dispone de información sobre la longitud de contexto real del modelo base, lo que impide planificar cargas de contexto largo con garantías.
- Al ser una cuantización, los pesos no son idénticos a los originales; para fine-tuning o evaluación rigurosa debe usarse el modelo base en safetensors.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/flint-v1.1-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Página de descargas del autor: https://hf.tst.eu/model#flint-v1.1-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
