# Chungulus/Qwen4-35B-A3B-Uncensored-Q4_K_S-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q4_K_S-GGUF es una cuantización en formato GGUF realizada por el usuario Chungulus a partir del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4. El nombre comercial indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, aunque los datos reales de safetensors del repositorio registran 20.480.458.752 parámetros, una discrepancia que conviene tener en cuenta. El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora capacidades multimodales de entrada de imagen.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantización Q4_K_S de un modelo multimodal MoE de gran tamaño, con un GGUF dividido en cuatro fragmentos más un archivo separado para los embeddings n-gram y un proyector multimodal en F16. Por otro, sirve como ejemplo de las inconsistencias habituales entre el nombre del modelo, los metadatos del repositorio y los parámetros reales, algo que cualquier equipo de infraestructura debe verificar antes de desplegar.

La cuantización se generó directamente con llama.cpp y el autor declara haber verificado las codificaciones de tensores, la estructura de archivos y los digests SHA-256. La licencia es Apache 2.0 tanto en el origen como en la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según el nombre del modelo; no confirmado en la model card |
| Parametros totales | 20.480.458.752 según safetensors del repositorio; el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | Aproximadamente 3B según el sufijo A3B del nombre; no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S (GGUF); el proyector multimodal se distribuye en F16 y los embeddings n-gram en Q5_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en 4 fragmentos, más archivo separado de embeddings n-gram y mmproj F16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que sugiere el nombre: un transformer con mezcla de expertos de 35.000 millones de parámetros totales y unos 3.000 millones activos. El pipeline image-text-to-text confirma que el modelo base acepta imágenes además de texto, con un proyector multimodal separado (mmproj) que en esta cuantización se mantiene en F16 para preservar la calidad de la alineación visión-lenguaje. El autor menciona además un embedding n-gram propio de Qwen4, almacenado en un archivo independiente para permitir su colocación separada en disco, lo que sugiere algún mecanismo de recuperación o decodificación asistida por n-gramas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El calificativo "Uncensored" indica que el modelo base fue ajustado para eliminar o reducir los rechazos de contenido, pero no se documenta la metodología de ese ajuste. La cuantización Q4_K_S se realizó con llama.cpp sobre una revisión concreta del modelo base.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con la opción de desactivar el razonamiento mediante el flag `--reasoning off` en llama-cli.
- Procesamiento de imágenes junto con texto (image-text-to-text) mediante el proyector mmproj en F16.
- Generación de código y matemáticas: capacidad esperable en la familia Qwen4, aunque no confirmada explícitamente en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think, desactivable por parámetro de ejecución.
- Contenido sin censura: el ajuste del modelo base reduce los rechazos, lo que amplía el rango de respuestas pero incrementa el riesgo de contenido inapropiado.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar cómo se comporta un modelo sin restricciones de rechazo en comparación con su versión alineada, útil para equipos que investigan taxonomías de daño y mecanismos de filtrado.
- Procesamiento de documentos con imágenes en local: con el proyector mmproj se pueden extraer descripciones y respuestas sobre capturas, diagramas o páginas escaneadas sin enviar datos a servicios externos.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_S reduce el peso a unos 35 GB en total, lo que permite ejecutar el modelo en configuraciones de una o dos GPU de gama alta con llama.cpp.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o material narrativo que requiera temáticas que los modelos alineados suelen rechazar, siempre con revisión humana posterior.
- Prototipado de asistentes conversacionales multimodales: el modelo puede servir para validar pipelines de imagen más texto antes de invertir en infraestructura con modelos mayores.
- Evaluación de cuantizaciones: comparar la calidad de Q4_K_S frente a otras cuantizaciones del mismo modelo base para decidir el compromiso entre tamaño y fidelidad en producción.
- Análisis de imágenes técnicas en entornos aislados: inspección de planos, esquemas o fotografías de componentes en entornos sin conexión, gracias al formato GGUF y a la ejecución local con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 35,1 GB, de los cuales los cuatro fragmentos Q4_K_S concentran la mayor parte; se necesita aproximadamente esa cifra de VRAM o memoria unificada para cargar los pesos, más el proyector mmproj F16 y los embeddings n-gram Q5_0.
- GPU recomendadas: A100 80 GB o H100 para ejecución holgada con contexto largo; en el extremo consumer, una RTX 4090 de 24 GB no basta para cargar todo el modelo en VRAM, por lo que requiere offloading parcial a RAM del sistema.
- Cabe en GPU de consumo: solo con offloading parcial o en configuraciones con memoria unificada grande, como Apple Silicon con 64 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es la vía documentada por el autor; Ollama puede importar el GGUF si se construye un Modelfile adecuado; vLLM y TGI no están confirmados para este formato y arquitectura.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con unos 3B de parámetros activos, el throughput por token debería ser superior al de un modelo denso del mismo tamaño total, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (esta cuantizacion) | 20,48B según safetensors; 35B según nombre | ~3B según nombre | No disponible | Apache 2.0 | GGUF Q4_K_S |
| Modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | No disponible | Apache 2.0 | Safetensors presumiblemente |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Apache 2.0 | GGUF en otras precisiones |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B) y los parámetros reales de safetensors (20,48B): verificar antes de dimensionar infraestructura.
- El calificativo "Uncensored" implica ausencia o reducción de filtros de seguridad, con riesgo elevado de generar contenido dañino, ilegal o sexualmente explícito; no apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados no documentados; el rendimiento en castellano es incierto.
- Longitud de contexto no disponible, lo que impide garantizar conversaciones largas o documentos extensos.
- La cuantización Q4_K_S introduce pérdida de calidad respecto al modelo original; el proyector multimodal en F16 mitiga parte del impacto en visión, pero no en texto.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- El autor no documenta el proceso de ajuste "uncensored" del modelo base, por lo que se desconoce qué datos o técnicas se emplearon.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q4_K_S-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión concreta del modelo base usada para la cuantización: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revisión de llama.cpp empleada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
