# Chungulus/Qwen4-35B-A3B-Uncensored-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado sin censura de la familia Qwen4. El trabajo lo publica el usuario Chungulus, que convierte el checkpoint original en BF16 a cuantización Q4_K_M mediante las reglas y los mapeos de tensores de llama.cpp. El resultado es un fichero pensado para inferencia local con llama.cpp y con el proyector de visión en F16, lo que permite entrada multimodal de imagen y texto.

El modelo base declara una arquitectura con 35B de parámetros totales y aproximadamente 3B activos por token (variante MoE, según el sufijo A3B), aunque el repositorio de safetensors reporta 55.518.065.792 parámetros reales, una discrepancia que conviene tener presente. La relevancia de esta ficha está en su carácter práctico: ofrece un artefacto listo para desplegar en entornos con recursos limitados, con licencia Apache 2.0 y compatibilidad con endpoints, aunque con un historial de uso prácticamente nulo (0 descargas y 0 likes en el momento de la consulta).

Se trata, por tanto, de una pieza de infraestructura más que de un modelo nuevo: no aporta arquitectura propia ni entrenamiento adicional, sino una conversión de pesos verificada por checksum y validada con pruebas cortas de generación de texto e imagen. Su interés depende enteramente de la calidad del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (según nomenclatura A3B del modelo base); detalles no disponibles |
| Parametros totales | 55.518.065.792 (safetensors); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | Aproximadamente 3B (según sufijo A3B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (weight-only); proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj F16 para visión) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna del modelo base; solo indica que los pesos de lenguaje, incluido el embedding n-gram por capa, se convirtieron directamente desde el checkpoint BF16 de origen usando los mapeos de tensores de Qwen4 y las reglas de cuantización Q4_K_M de llama.cpp. El proyector de visión en F16 proviene de la misma revisión del modelo fuente. La cuantización es de solo pesos, sin cambios en la topología de la red.

No hay información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El único detalle arquitectónico mencionado es la existencia de un embedding n-gram por capa, un componente poco habitual que sugiere alguna forma de atención o memoria basada en n-gramas, pero su función exacta no se detalla.

## Capacidades

- Generación de texto conversacional en formato multi-turno, según la etiqueta "conversational".
- Entrada multimodal imagen-texto: el repositorio incluye un proyector de visión F16 y el pipeline declarado es image-text-to-text.
- Descripción y análisis de imágenes mediante el binario llama-cli con el flag `--mmproj`.
- Modo de razonamiento conmutable: la model card muestra el flag `--reasoning off`, lo que implica que el modelo base soporta un modo de razonamiento activable.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el artefacto puede servirse mediante infraestructura de inferencia estándar.
- Variante sin censura: el nombre del modelo base indica que se han relajado los filtros de rechazo, aunque no se especifica el método.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo: el fichero GGUF Q4_K_M permite ejecutar un modelo de gran tamaño en hardware de consumo mediante llama.cpp, sin necesidad de GPU de centro de datos.
- Procesamiento de documentos con imágenes: usando el proyector de visión, se pueden extraer descripciones de capturas, diagramas o fotografías dentro de un pipeline de digitalización.
- Asistentes conversacionales autoalojados: la etiqueta conversational y el formato GGUF lo hacen adecuado para chatbots en local con control total de los datos.
- Prototipado de agentes multimodales: la compatibilidad con endpoints permite integrarlo en frameworks de agentes que envían imágenes y texto en la misma petición.
- Investigación sobre alineación y censura: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos con filtros relajados en entornos controlados.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad de Q4_K_M frente al checkpoint BF16 original en tareas de texto y visión.
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 facilita el uso comercial sin las cláusulas adicionales de otras familias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona validaciones cortas de generación de texto y de visión (detección de color rojo y azul), sin métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 36,4 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) para cargar los pesos completos en Q4_K_M; con el proyector F16 hay que sumar unos pocos cientos de MB adicionales.
- GPU recomendadas: A100 40 GB, H100, RTX A6000 48 GB o RTX 4090 24 GB en configuración con offload parcial a CPU.
- GPU de consumo: una RTX 4090 de 24 GB no puede alojar el modelo completo; es viable con descarga parcial de capas a RAM del sistema, a costa de latencia. Una RTX 3090 o 4080 requeriría un offload más agresivo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible apunta a servidores de inferencia estándar.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored Q4_K_M (este) | 55,5B reportados / ~35B nominales, ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantización de terceros, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | mismo modelo base | no disponible | Apache 2.0 | BF16 | Checkpoint original sin cuantizar |
| Otras cuantizaciones GGUF de la familia Qwen4 | variable | no disponible | Apache 2.0 | GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros desarrolladores (por ejemplo, variantes MoE de otras familias) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Discrepancia de parámetros: el nombre indica 35B pero los safetensors reportan 55,5B; conviene verificar el conteo real antes de dimensionar el hardware.
- Modelo sin censura: los filtros de rechazo están relajados, lo que aumenta el riesgo de generar contenido inapropiado, dañino o ilegal; no es apto para producción orientada al público sin una capa de moderación adicional.
- Riesgo de alucinación: no hay datos de evaluación que cuantifiquen la fiabilidad; al ser una cuantización Q4_K_M, cabe esperar una degradación adicional respecto al BF16.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento en castellano es incierto.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar casos de uso con documentos largos.
- Madurez: 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación independiente.
- Atribución: la licencia Apache 2.0 obliga a conservar los avisos de copyright y el fichero LICENSE del modelo fuente.
- Visión: solo se validó con pruebas triviales de color; la calidad del proyector F16 en tareas complejas no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión del modelo fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Revisión de llama.cpp usada para la conversión: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
