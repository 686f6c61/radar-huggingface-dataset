# joshuaswarren/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF es una cuantización en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B-Heretic, publicada por el usuario joshuaswarren en Hugging Face. Se trata de una variante cuantizada a Q4_K mediante una matriz de importancia (`cascade.imatrix`) generada con `llama-imatrix` y `llama-quantize` de llama.cpp, pensada para ejecutarse en entornos con llama.cpp (`llama-cli` o `llama-server`).

Los metadatos del Hub indican 31.577.940.288 parámetros totales y un tamaño de repositorio de 24,6 GB. El nombre del modelo sugiere una arquitectura MoE con 30B de parámetros totales y aproximadamente 3B activos (patrón "30B-A3B"), aunque la model card no detalla la arquitectura ni el proceso de entrenamiento. El repositorio acumula 195 descargas y 0 likes desde su creación el 21 de diciembre de 2026.

La relevancia de esta ficha radica en que permite evaluar rápidamente una cuantización lista para producción local con llama.cpp, verificable mediante el archivo `SHA256SUMS` incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, no confirmado en la model card) |
| Parametros totales | 31.577.940.288 (según metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica "A3B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K con matriz de importancia (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura subyacente del modelo original: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida. El identificador "30B-A3B" sugiere un modelo Mixture-of-Experts con 30 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, pero este dato no está confirmado en la documentación disponible.

Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. La única información técnica explícita es el proceso de cuantización: se generó una matriz de importancia (`cascade.imatrix`) con `llama-imatrix` y se aplicó `llama-quantize` para producir el archivo Q4_K, un método que reduce el error de cuantización priorizando los pesos más relevantes para la perplejidad.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como "conversational" y "endpoints_compatible".
- Ejecución local mediante llama.cpp: compatible con `llama-cli` y `llama-server`.
- Integración con endpoints compatibles con la API de OpenAI (según el tag `endpoints_compatible`).
- Verificación de integridad: el repositorio incluye `SHA256SUMS` para comprobar los archivos descargados.
- Tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo: cargar el GGUF Q4_K con `llama-server` para servir un modelo de 30B en una máquina con GPU consumer o con descarga parcial a RAM, aprovechando la cuantización de 4 bits para reducir el footprint frente a pesos en FP16.
- Prototipado de asistentes conversacionales: el tag "conversational" y la compatibilidad con endpoints permiten integrar el modelo en aplicaciones de chat mediante una API local compatible con OpenAI.
- Evaluación comparativa de cuantizaciones: al incluir la imatrix y los digests SHA-256, el repositorio sirve para reproducir y auditar la calidad de la cuantización Q4_K frente a otras variantes del mismo modelo base.
- Inferencia en entornos sin acceso a la nube: al ser un GGUF ejecutable con llama.cpp, el modelo puede correr en máquinas aisladas o con requisitos de privacidad, siempre que el hardware soporte el tamaño de 24,6 GB del repositorio.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: `llama-cli` permite ejecutar prompts de validación de forma determinista en scripts automatizados.
- Investigación sobre cuantización con imatrix: el archivo `cascade.imatrix` y el método documentado permiten estudiar el impacto de la matriz de importancia en la perplejidad del modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 24,6 GB en Q4_K; se necesita al menos esa cantidad de VRAM para carga completa en GPU, o menos VRAM con descarga parcial a RAM del sistema.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encajaría en GPUs con 24 GB o más (por ejemplo, RTX 4090, A6000, A100 40GB/80GB, H100), aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) con carga ajustada, o mediante offload parcial a RAM; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`); el tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints estilo OpenAI. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los términos de uso comercial, por lo que es imprescindible revisar el texto completo de la licencia antes de desplegar en producción.
- La model card no documenta la arquitectura, el contexto máximo, los idiomas soportados ni los datos de entrenamiento, lo que dificulta evaluar sesgos y riesgos de alucinación.
- El modelo es una cuantización Q4_K: la pérdida de precisión respecto al modelo original en FP16 puede afectar a tareas sensibles a la exactitud numérica o de razonamiento.
- El repositorio tiene 0 likes y 195 descargas, sin señales de validación comunitaria extensa.
- No hay benchmarks publicados que permitan verificar el rendimiento real del modelo cuantizado.
- El tag `endpoints_compatible` no garantiza compatibilidad completa con todas las APIs; conviene probar el endpoint antes de integrarlo.
- El nombre incluye "Heretic", pero la model card no explica el significado de esa variante ni sus implicaciones.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
