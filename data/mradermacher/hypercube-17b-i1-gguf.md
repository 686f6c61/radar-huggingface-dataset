# mradermacher/HyperCube-17B-i1-GGUF

## Resumen

HyperCube-17B-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base GenueAI/HyperCube-17B, un transformer denso de aproximadamente 16.972 millones de parámetros (unos 17B). El modelo original está afinado sobre el dataset zwhe99/DeepMath-103K, lo que orienta su entrenamiento hacia el razonamiento matemático y la resolución de problemas de varios pasos. Este repositorio no aporta pesos nuevos: su valor está en ofrecer versiones comprimidas con imatrix que permiten ejecutar un modelo de 17B en hardware de consumo.

La relevancia de esta ficha radica en que el repositorio incluye 25 cuantizaciones distintas, desde IQ1_S (4,2 GB) hasta Q6_K (14,0 GB), lo que abarca desde GPUs de gama media con 8 GB de VRAM hasta configuraciones más holgadas. Las cuantizaciones con imatrix (etiquetadas i1) suelen preservar mejor la perplejidad que las estáticas equivalentes en tamaño, especialmente en los rangos bajos. El modelo se distribuye bajo licencia Apache 2.0 y declara únicamente inglés como idioma soportado.

Conviene subrayar que la model card del repositorio es la plantilla estándar de mradermacher para cuantizaciones: no incluye datos sobre arquitectura interna, longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks. Por tanto, buena parte de las especificaciones de esta ficha figuran como "no disponible" y deben contrastarse con la model card del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla la variante en la informacion disponible) |
| Parametros totales | 16.972.182.528 (aproximadamente 17B) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base emplea safetensors |
| Tamano del repositorio | 195,5 GB (incluye todas las cuantizaciones) |
| Dataset de referencia | zwhe99/DeepMath-103K |
| Modelo base | GenueAI/HyperCube-17B |

## Arquitectura y entrenamiento

El repositorio es una cuantizacion, no un entrenamiento. Los pesos provienen de GenueAI/HyperCube-17B, un transformer denso de 17B parámetros; la model card no especifica la variante exacta de atención ni la función de activación. El dato relevante es el dataset declarado, zwhe99/DeepMath-103K, que indica un ajuste orientado a matemáticas y razonamiento. No se documenta en la informacion disponible el número de tokens de preentrenamiento, la composición completa del corpus ni si hubo fases de RLHF o DPO.

La innovación técnica de este repositorio reside en el proceso de cuantizacion con imatrix. mradermacher genera un fichero de importancia (imatrix) a partir de datos de calibración y lo usa para ponderar la cuantizacion de cada tensor, de modo que las capas más sensibles conservan mayor precisión. Las variantes i1 se producen con la versión 2 del pipeline de cuantizacion y tensores de salida cuantizados (output_tensor_quantised: 1), y el autor indica que las IQ suelen superar a las K de tamaño similar. El repositorio también incluye cuantizaciones estáticas en un repositorio hermano (HyperCube-17B-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Razonamiento matematico y resolucion de problemas de varios pasos, derivado del ajuste sobre DeepMath-103K.
- Razonamiento de tipo cadena de pensamiento, presumiblemente mediante etiquetas think (no confirmado en la informacion disponible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso con herramientas externas.
- Capacidades multilingues limitadas al ingles declarado.
- No se documenta vision, audio ni otras modalidades.
- Compatible con endpoints (etiqueta endpoints_compatible) para despliegue en infraestructura de Hugging Face.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, calculo y demostraciones paso a paso, aprovechando su ajuste sobre DeepMath-103K. Adecuado para tutoria automatica o generacion de soluciones explicadas.
- Generacion de ejercicios y soluciones: util para plataformas educativas que necesiten producir problemas matematicos con su desarrollo, dado el sesgo del entrenamiento hacia ese dominio.
- Evaluacion de cadenas de razonamiento: sirve como modelo de referencia para comparar la calidad de soluciones generadas por otros modelos en tareas de matemáticas.
- Prototipado en local con llama.cpp u Ollama: las cuantizaciones Q4_K_M (10,4 GB) e IQ4_XS (9,4 GB) permiten ejecutar un 17B en una GPU de consumo de 12-16 GB, lo que facilita experimentacion sin infraestructura cloud.
- Analisis de textos tecnicos en ingles: con contexto suficiente (no documentado), puede resumir o explicar documentacion tecnica en ingles.
- Despliegue en entornos con VRAM limitada: las variantes IQ2 e IQ3 (5-8 GB) permiten servir el modelo en GPUs de gama media cuando la calidad no es crítica, por ejemplo en pruebas internas o demos.
- Fine-tuning posterior sobre dominio especifico: al estar bajo Apache 2.0, los pesos cuantizados pueden servir de base para experimentos de adaptacion, aunque para reentrenar conviene partir de los safetensors originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizacion no incluye MMLU, GSM8K, HumanEval ni métricas de perplejidad por cuantizacion. El autor enlaza una gráfica externa de comparación de perplejidad entre tipos de cuantizacion, pero no aporta valores numéricos propios del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (con overhead de contexto incluido, aproximada):
  - i1-IQ1_S (4,2 GB): unos 5-6 GB de VRAM.
  - i1-IQ2_M (6,2 GB): unos 7-8 GB.
  - i1-IQ3_M (8,0 GB): unos 9-10 GB.
  - i1-IQ4_XS (9,4 GB) y i1-Q4_K_M (10,4 GB): unos 11-13 GB.
  - i1-Q5_K_M (12,2 GB): unos 13-15 GB.
  - i1-Q6_K (14,0 GB): unos 15-17 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para IQ4_XS/Q4_K_M; RTX 4090 24 GB para Q5_K_M y Q6_K con contexto amplio; A100 40/80 GB o H100 para despliegue concurrente con vLLM o TGI (aunque vLLM requiere pesos safetensors o AWQ, no GGUF).
- Cabe en GPU de consumo: sí, desde IQ1_S en GPUs de 8 GB hasta Q6_K en GPUs de 16-24 GB. Para 8 GB conviene IQ2/IQ3; para 12 GB, IQ4_XS o Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI sobre GGUF. Para los safetensors originales, transformers, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, las variantes Q4_0 y Q4_K_M se marcan como rápidas en la model card, mientras que IQ1 e IQ2 sacrifican calidad por tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HyperCube-17B-i1-GGUF (este) | 17B | no disponible | Apache 2.0 | GGUF | Ajustado a matematicas (DeepMath-103K), solo ingles |
| HyperCube-17B-GGUF (estatico) | 17B | no disponible | Apache 2.0 | GGUF | Mismo modelo base, cuantizaciones estaticas sin imatrix |
| GenueAI/HyperCube-17B (base) | 17B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar, mayor calidad y VRAM |
| Alternativas de 17B en GGUF | 13-20B | variable | variable | GGUF | No se dispone de datos comparativos de rendimiento en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de HyperCube-17B con alternativas de su categoría.

## Limitaciones y advertencias

- La model card del repositorio no documenta sesgos conocidos; al estar entrenado principalmente con datos matematicos en ingles, es probable que su rendimiento fuera de ese dominio sea inferior.
- Riesgo de alucinacion en tareas abiertas y en la generacion de pasos intermedios de razonamiento; conviene verificar las soluciones matematicas producidas.
- Solo declara soporte de ingles; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto no está especificada, lo que impide planificar cargas con documentos largos.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" y "very low quality". No se recomiendan en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base por si añade restricciones adicionales no reflejadas en el repositorio de cuantizacion.
- El repositorio pesa 195,5 GB en total; descargar solo el fichero de la cuantizacion deseada, no el repositorio completo.
- Los ficheros GGUF de gran tamaño pueden estar divididos en varias partes; es necesario concatenarlas antes de usarlos con llama.cpp.
- Al ser una cuantizacion de terceros, no existe garantía del autor original sobre el comportamiento de los pesos comprimidos.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/HyperCube-17B-i1-GGUF
- Modelo base: https://huggingface.co/GenueAI/HyperCube-17B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/HyperCube-17B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#HyperCube-17B-i1-GGUF
- Dataset de referencia: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
