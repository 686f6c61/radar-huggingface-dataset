# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-Abliterated-GGUF es una cuantización GGUF del modelo base `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`, publicada por el usuario IsValorum dentro de su serie APEX. El modelo base es un transformer de tipo Mixture of Experts (MoE) con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token, afinado para tareas generales y con soporte multimodal de imagen y texto (pipeline `image-text-to-text`).

La publicación es relevante porque ofrece una versión "abliterated" (con la capa de rechazo neutralizada) y cuantizada con imatrix, pensada para ejecución local en llama.cpp y en el agente V-Agent del autor, con un footprint de entre 8,75 GiB (PicoPlus) y 14,39 GiB (MiniPlus) más un módulo NGRAM opcional. El repositorio ocupa 124,0 GB y agrupa varias variantes de cuantización en una misma familia.

La licencia declarada es Apache 2.0 y el modelo se distribuye únicamente en formato GGUF, sin pesos safetensors. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, contexto nativo ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, multimodal (mmproj) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantización selectiva: Q6_K en `token_embd.weight` y `output.weight`; mapa por tensor en `tensor-map.tsv`; variantes MiniPlus, NanoPlus, MicroPlus y PicoPlus |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), incluye mmproj para visión |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales y 3B activos, según se refleja en el nombre `Qwen4-35B-A3B`. Los tags del repositorio indican componentes PLE, ngram, MTP, Strata y mmproj, lo que sugiere atención multimodal con proyector de visión y mecanismos adicionales de decodificación y probabilidad de n-gramas, aunque no se detalla su implementación. Esta ficha es una cuantización: el autor no entrena el modelo, sino que aplica cuantización quirúrgica por tensor auditada desde el GGUF resultante.

Los pesos globales `token_embd.weight` y `output.weight` se mantienen en Q6_K, mientras que otras capas y submódulos reciben precisión variable documentada en el mapa por tensor. La variante incluye el sufijo "Abliterated", lo que indica que se ha neutralizado la tendencia del modelo a rechazar peticiones, y el sufijo "imatrix", que señala cuantización guiada por matriz de importancia. No se han publicado detalles sobre el dataset de entrenamiento, número de tokens, o si hubo RLHF o DPO. Tampoco se documentan datos de entrenamiento del proceso de abliteración ni del merge de los 10 modelos que sugiere el nombre del base.

## Capacidades

- Generación de texto y razonamiento general en el modelo base de 35B A3B.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`, artefacto mmproj).
- Soporte de cuantización local para llama.cpp y motores compatibles (Strata / PolyStrata, Strata Rust).
- Integración con el agente V-Agent del autor, que ofrece servidores MCP para archivos, comandos, búsqueda web DuckDuckGo, navegador, herramientas de escritorio y descargas.
- Capacidad de reescritura de contenido sin rechazos por la abliteración aplicada.
- No se documentan capacidades explícitas de tool calling, función calling, agentes multi-paso, matemáticas, código ni modo thinking más allá de las funciones del agente externo.

## Casos de uso

- Ejecución local de asistencia conversacional general: el modelo cabe en tarjetas gráficas de consumo con la variante MiniPlus (14,39 GiB + NGRAM) y evita depender de API en entornos con privacidad.
- Análisis de documentos con imagen: gracias al pipeline `image-text-to-text` y al mmproj, puede describir capturas, gráficas o páginas escaneadas en flujos de digitalización.
- Agente de escritorio con V-Agent: se integra con los siete servidores MCP (archivos, comandos, búsqueda web, navegador, escritorio, descargas y Hugging Face) para tareas de automatización local.
- Búsqueda y lectura web asistida: a través de DuckDuckGo y el navegador autónomo del agente, se usa para resumir páginas y extraer información sin enviar datos a la nube.
- Automatización de gestión de archivos y descargas: los servidores MCP permiten operaciones con documentos, comandos y descargas con verificación SHA-256.
- Generación de texto sin censura en entornos de investigación: la variante abliterated permite estudiar respuestas en dominios sensibles donde el modelo base rechazaría peticiones, con la cautela de que la calidad puede degradarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según variantes APEX: PicoPlus 8,75 GiB; MicroPlus 9,94 GiB; NanoPlus 11,58 GiB; MiniPlus 14,39 GiB. Todas requieren añadir el NGRAM elegido y el mmproj para visión.
- Cabe en GPU de consumo como RTX 3090, RTX 4080, RTX 4090 ya que las variantes más pequeñas quedan por debajo de 12 GiB y la MiniPlus cabe en 16-24 GiB. GPUs de 8 GiB solo pueden usar PicoPlus con cierto margen.
- GPU recomendadas: RTX 4090 o RTX 3090 para MiniPlus; A100, H100 o L40 para despliegues de producción con contexto largo o mayor concurrencia.
- Despliegue: llama.cpp (CUDA, Vulkan, CPU), Strata / PolyStrata, Strata Rust / RustingStrata, Project Maya opcional y V-Agent como cliente de escritorio. No hay informes de soporte en vLLM ni TGI en la información disponible, ni pesos safetensors para ello.
- Latencia y throughput: no disponibles. Con 3B parámetros activos el modelo debería ser sensiblemente más rápido que un denso de 35B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B General AAPEX MiniPlus Abliterated (esta) | 35B totales, 3B activos | no disponible | Apache 2.0 | GGUF | Publicado 2026-12-30, 2722 descargas, 11 likes |
| Uni-Merge-Qwen4-35B-A3B General VAL-APEX NanoPlus V3 (base, no abliterated) | 35B totales, 3B activos | no disponible | Apache 2.0 | GGUF | Publicado por el mismo autor, 11,58 GiB |
| Uni-Merge-Qwen4-35B-A3B General VAL-APEX MicroPlus / PicoPlus | 35B totales, 3B activos | no disponible | Apache 2.0 | GGUF | Publicados por el mismo autor, 9,94 y 8,75 GiB |
| Modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B totales, 3B activos | no disponible | Apache 2.0 | no disponible | Referencia de la cuantización |

No hay otros modelos de la misma categoría en la información proporcionada para comparar rendimiento o contexto. La comparativa se limita a variantes del mismo autor.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo; puede reducir la calidad en tareas seguras y aumenta el riesgo de generar contenido dañino o incorrecto.
- No hay datos de benchmarks ni dataset de entrenamiento documentados; el rendimiento real es desconocido.
- El modelo está etiquetado como MoE con 3B activos según el nombre; el comportamiento real de la cuantización puede variar por tensor.
- Los cuantizados GGUF de precisión mixta (Q6_K en embeddings y salida, otras capas con precisión variable) pueden introducir degradación no uniforme.
- No se dispone de datos de idiomas soportados ni de longitud de contexto; la ficha no puede garantizar cobertura multilingüe ni ventanas largas.
- Se requiere instalar el mmproj para usar visión; sin él, las capacidades multimodales no funcionan.
- El repositorio agrupa varias variantes y ocupa 124 GB; descargar solo la variante necesaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes derivadas pueden estar sujetos a condiciones adicionales no documentadas.
- La integración con V-Agent y los motores Strata depende de software del mismo autor y puede no estar verificada por terceros.
- La fecha del repositorio es 2026-12-30 y la versión puede evolucionar sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Variante base MiniPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus Abliterated: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus Abliterated: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- Variante PicoPlus Abliterated: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- V-Agent: https://github.com/IsValorum/V-Agent
- Descargas de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Notas de versión de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
