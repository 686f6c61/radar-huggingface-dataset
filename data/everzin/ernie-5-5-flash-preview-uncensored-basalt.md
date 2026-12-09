# everzin/ERNIE-5.5-Flash-Preview-UNCENSORED-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-UNCENSORED-Basalt es un paquete de pesos listo para ejecutar en el motor de inferencia Basalt v2, derivado del modelo base `baidu/ERNIE-5.5-Flash-Preview` de Baidu. La modificación principal (eliminación de alineamiento o "uncensoring") proviene de DealignAI, que publicó una variante en formato MXFP4, y este repositorio de everzin la reempaqueta en el formato `.basalt` junto con un drafter DSpark para decodificación especulativa.

El modelo es de tipo Mixture-of-Experts (MoE) con expertos enrutados cuantizados en MXFP4 (133,88 GiB) y un drafter DSpark de 10,28 GiB. El paquete completo ocupa 155,27 GiB, lo que lo sitúa en el rango de modelos de gran escala que requieren infraestructura multi-GPU. La ventana de contexto declarada en el ejemplo de uso alcanza 262.144 tokens con caché KV en FP8.

Su relevancia es doble: por un lado, demuestra el ecosistema emergente de motores de inferencia alternativos (Basalt) que empaquetan modelos con verificaciones SHA-256 por sección; por otro, ilustra la práctica de las variantes "abliterated" o sin censura, que eliminan las capas de rechazo del modelo original. No hay descargas ni likes registrados, y la información pública sobre arquitectura, entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) heredada de Baidu ERNIE-5.5-Flash-Preview |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según ejemplo de uso con `--max-context 262144`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), Q8_0 (proyecciones densas), FP8 (caché KV) |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-v0.3 (etiquetada como "other") |
| Formato de pesos | `.basalt` v2 (pack propio del motor Basalt) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), heredada de `baidu/ERNIE-5.5-Flash-Preview`. Los detalles concretos de número de parámetros totales y activos, número de expertos y composición del dataset de entrenamiento no están disponibles en la información proporcionada. El paquete incluye expertos enrutados en MXFP4 (133,88 GiB) y 44 tensores de proyecciones densas modificadas (1,15 GB) convertidos desde los tensores originales de DealignAI en FP8/BF16/F32 mediante la cuantización `FP8 -> Q8_0` del script `checkpoint_ernie55.py` de Basalt.

La innovación técnica destacable es la integración de un drafter DSpark (10,28 GiB) para decodificación especulativa, que permite generar varios tokens por paso y acelerar la inferencia. El empaquetado en formato `.basalt` v2 incluye verificación SHA-256 por sección mediante `ModelFile.verify()`, y el autor afirma que los expertos enrutados y el drafter son idénticos byte a byte al modelo base upstream. La modificación de DealignAI (eliminación de alineamiento) se aplicó sobre los pesos originales de Baidu, aunque no se documenta la metodología exacta de esa edición.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base ERNIE-5.5-Flash-Preview de Baidu.
- Modo sin censura ("uncensored"/"abliterated"): se han eliminado o reducido las capas de rechazo del modelo original, lo que permite respuestas a peticiones que el modelo base rechazaría.
- Decodificación especulativa mediante el drafter DSpark integrado, que acelera la generación.
- Ventana de contexto larga de hasta 262.144 tokens con caché KV en FP8.
- Soporte de tool calling y capacidades de agente: no confirmado en la información disponible (se infiere del modelo base, pero no se documenta).
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o thinking mode: no disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo sin capas de rechazo frente a uno alineado, útil para análisis de robustez y evaluación de sesgos.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas que el modelo base rechazaría, con contexto largo para tramas extensas.
- Procesamiento de documentos largos: gracias a los 262.144 tokens de contexto, se puede usar para resumir o analizar corpus extensos (informes, expedientes, código) en una sola pasada.
- Despliegue en infraestructura propia con Basalt: el pack `.basalt` está pensado para el motor Basalt, con verificación de integridad por sección, lo que facilita auditorías de pesos en entornos de investigación.
- Experimentación con decodificación especulativa: el drafter DSpark integrado permite medir el impacto de la generación especulativa sobre throughput y latencia en modelos MoE de gran escala.
- Estudio de cuantización MXFP4: sirve como caso práctico para evaluar la calidad de un modelo MoE cuantizado a 4 bits en expertos frente a los pesos originales en FP8/BF16.
- Fine-tuning posterior sobre dominio específico: al ser un modelo sin censura, puede servir de base para ajustes que requieran libertad de expresión en dominios como análisis de discurso o investigación social.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 155,27 GiB (133,88 GiB de expertos MXFP4 + 10,28 GiB de drafter DSpark + ~1,15 GB de proyecciones densas + overhead). Se requiere un mínimo de ~160 GB de memoria de GPU para cargar los pesos, más la caché KV.
- GPU recomendadas: se necesita un conjunto multi-GPU; por ejemplo, 2× H100 80 GB o 4× A100 80 GB. No cabe en una sola GPU de 80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual con los pesos completos en MXFP4.
- Opciones de despliegue: el motor Basalt (comando `bin/basalt serve`), con soporte de caché KV en FP8 y decodificación especulativa (`--spec 8`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible. La presencia del drafter DSpark sugiere una mejora en throughput respecto a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| everzin/ERNIE-5.5-Flash-Preview-UNCENSORED-Basalt | no disponible (MoE) | 262.144 | dealignai-community-v0.3 | `.basalt` v2 | Pack con drafter DSpark, sin censura |
| dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4 | no disponible (MoE) | no disponible | dealignai-community-v0.3 | MXFP4 | Modelo upstream directo de DealignAI |
| baidu/ERNIE-5.5-Flash-Preview | no disponible (MoE) | no disponible | no disponible | safetensors (presumible) | Modelo base original de Baidu, alineado |
| florian862-art/ERNIE-5.5-Flash-Preview-Basalt | no disponible (MoE) | no disponible | no disponible | `.basalt` | Pack de referencia sin la edición sin censura |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas de la misma categoría. No se puede establecer una comparación de rendimiento con otros modelos MoE de gran escala sin cifras publicadas.

## Limitaciones y advertencias

- Modelo sin censura: la eliminación de capas de rechazo implica que puede generar contenido dañino, ofensivo o ilegal. No es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- Idiomas soportados no documentados: se desconoce el rendimiento en castellano u otras lenguas distintas de las del entrenamiento original.
- Licencia `dealignai-community-v0.3`: es una licencia comunitaria con condiciones específicas (etiquetada como "other"), no una licencia de código abierto estándar. Es imprescindible revisar los términos antes de cualquier uso comercial, ya que puede haber restricciones.
- Requisitos de hardware muy elevados: 155 GiB de pesos hacen inviable el despliegue en hardware de consumo y limitan su uso a clústeres.
- Ecosistema limitado: depende del motor Basalt, un proyecto de nicho; no hay soporte documentado en vLLM, llama.cpp u otros motores populares, lo que reduce la portabilidad.
- Sin descargas ni validación comunitaria: el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso o verificación independiente más allá de las comprobaciones SHA-256 del autor.
- Fecha de creación futura (2026-12-09): la marca temporal del repositorio es posterior a la fecha actual, lo que puede indicar un error de metadatos o una fecha manipulada; conviene verificar la procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/everzin/ERNIE-5.5-Flash-Preview-UNCENSORED-Basalt
- Modelo upstream sin censura (DealignAI): https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4
- Modelo base (Baidu): https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Pack de referencia Basalt: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
