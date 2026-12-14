# korodexios/ThinkingCap-Qwen4-35B-A3B-Strata-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-Strata-GGUF es un reempaquetado comunitario de las cuantizaciones GGUF del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune desarrollado por BottleCap AI sobre el modelo base Qwen4-35B-A3B del equipo Qwen. El modelo original está disenado para "pensar con menos tokens", es decir, reducir la longitud de las cadenas de razonamiento manteniendo la calidad de las respuestas. Este repositorio no introduce cambios en los pesos: únicamente reorganiza los tensores para adaptarlos al motor de inferencia Strata, que espera un diseño de dos shards en lugar de los tres ficheros que publica BottleCap.

La relevancia de este repositorio es puramente operativa: permite ejecutar un modelo MoE de gran tamano en el motor Strata, especializado en inferencia eficiente de mezclas de expertos con soporte para decodificacion especulativa (MTP), visión y contexto largo. Los pesos completos declarados en los metadatos del Hub suman 56.376.690.560 parámetros, aunque el nombre comercial del modelo indica 35B y una arquitectura A3B (probablemente con unos 3B de parámetros activos por token, aunque este dato no se confirma en la información disponible).

El modelo es multimodal (image-text-to-text), con licencia Apache 2.0 y un pipeline orientado a conversación con entrada de imágenes. El repositorio acumula 2.078 descargas y un único "like", lo que sugiere un uso nicho pero activo dentro de la comunidad que experimenta con motores de inferencia alternativos para MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) transformer, fine-tune de Qwen4-35B-A3B; inferencia optimizada para el motor Strata |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); nombre comercial 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmación explícita) |
| Longitud de contexto | hasta 1.048.576 tokens (configurado en el ejemplo de setup con `--context 1048576`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0 (no se ofrece BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards por cuantización) + mmproj F16 para visión (0,90 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B. ThinkingCap es un fine-tune de BottleCap AI orientado a reducir el número de tokens de razonamiento, es decir, a producir cadenas de pensamiento más cortas sin degradar la calidad de la respuesta final. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el fine-tune.

La innovación técnica destacable de este repositorio no está en el modelo sino en el empaquetado: los tensores se dividen en dos ficheros en lugar de tres, con el shard 2 conteniendo exclusivamente la tabla `per_layer_token_embd.weight` (tabla n-gram / PLE). El motor Strata genera además un fichero `trunk40.gguf` (~23 GB en Q4_K_M) con los pesos del núcleo almacenados en el formato que lee su engine, y soporta decodificacion especulativa mediante MTP (multi-token prediction) con una capa draft propia de ~2,7 GB. El modelo incluye un proyector multimodal (`mmproj`) copiado sin cambios del repositorio original para el procesamiento de imágenes.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens configurados).
- Razonamiento con modo "thinking" activable y desactivable, optimizado para reducir tokens de pensamiento.
- Procesamiento de imágenes (image-text-to-text) mediante el proyector mmproj incluido.
- Generación de código (el autor reporta pruebas con respuestas de código de ~900 tokens).
- Soporte de tool calling / function calling, con la opción `undeclared_tool_calls: "call"` para harnesses de agentes que invocan herramientas no declaradas en la petición.
- Decodificacion especulativa MTP para acelerar la generación (hasta 216 tok/s en Q4_K_M según el autor).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con ventanas de hasta 1.048.576 tokens, adecuado para analizar documentos extensos o historiales de chat prolongados sin truncar.
- Análisis de imágenes con descripción textual: gracias al proyector mmproj, puede procesar capturas, diagramas o fotografías y generar descripciones o respuestas contextualizadas, útil en herramientas de accesibilidad o documentación técnica.
- Generación de código en local: con cuantización IQ4_XS (32 GB) o Q4_K_M (35 GB) puede ejecutarse en una RTX 3090 con 20,5 GB de VRAM ocupados, lo que lo hace viable para autocompletado y generación de funciones en entornos de desarrollo sin conexión.
- Agentes con tool calling: la opción `undeclared_tool_calls` permite integrarlo en harnesses de agentes que invocan APIs externas, útil para automatización de tareas multi-paso.
- Razonamiento eficiente en tokens: al estar fine-tuneado para "pensar con menos tokens", es adecuado para pipelines donde el coste por token de salida es crítico, como clasificación con justificación o extracción de datos con razonamiento breve.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q6_K y Q8_0 permiten ejecución parcial en VRAM con lectura de expertos desde RAM, útil para prototipado en máquinas de 24 GB.
- Procesamiento por lotes con MTP: la decodificacion especulativa (hasta 216 tok/s en Q4_K_M) lo hace apto para tareas de generación masiva donde el throughput importa más que la latencia individual.

## Benchmarks y rendimiento

El autor reporta mediciones de velocidad de una ejecución corta (~900 tokens de respuesta de código, thinking desactivado) en una RTX 3090 con el motor Strata, que no constituyen un benchmark formal:

| Cuantizacion | Descarga | VRAM | Velocidad (tok/s) | Notas |
|---|---|---|---|---|
| IQ4_XS | 32 GB | 20,5 GB | 167 | MTP off |
| Q4_K_M | 35 GB | no disponible | 148 (216 con MTP) | MTP on |
| Q6_K | 51 GB | no cabe entera en 24 GB | 123 | Parte de expertos desde RAM |
| Q8_0 | 60 GB | no cabe entera en 24 GB | 116 | Parte de expertos desde RAM |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,5 GB para IQ4_XS; Q4_K_M requiere espacio adicional no especificado; Q6_K y Q8_0 no caben completos en 24 GB y leen parte de los expertos desde RAM.
- GPU probada por el autor: RTX 3090 (24 GB) en Linux, con Strata commit `7db50583b` y engine 0.1.77.
- GPU recomendadas: RTX 3090 o superior para IQ4_XS y Q4_K_M; para Q6_K y Q8_0 se recomienda VRAM superior a 24 GB o aceptar lectura desde RAM.
- Cabe en GPU de consumo: sí, IQ4_XS y Q4_K_M en RTX 3090; Q6_K y Q8_0 de forma parcial.
- Opciones de despliegue: motor Strata (único soportado oficialmente por este repack); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Espacio en disco: ~36 GB de descarga para Q4_K_M, ~59 GB durante el setup (se genera `trunk40.gguf` de ~23 GB) y ~36 GB para ejecución tras mover el shard 1.
- Throughput: 116-167 tok/s sin MTP y hasta 216 tok/s con MTP en Q4_K_M, según mediciones del autor.
- Descarga adicional: capa draft MTP de ~2,7 GB si se activa `--mtp on`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Strata-GGUF (este) | 56,4B totales (35B nominal) | hasta 1.048.576 | Apache 2.0 | GGUF (2 shards) | Hugging Face, motor Strata |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (original) | 56,4B totales | no disponible | Apache 2.0 | safetensors / GGUF (3 shards) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Repack no oficial: no está revisado ni respaldado por BottleCap AI, el equipo Qwen ni el proyecto Strata; los pesos son idénticos byte a byte, pero el empaquetado es responsabilidad del autor del repack.
- Dependencia del motor Strata: el setup espera nombres de fichero concretos (los de Unsloth) y requiere crear enlaces simbólicos; no es un GGUF estándar directamente cargable en llama.cpp u Ollama sin adaptación.
- Versión de Strata fijada: probado solo con el commit `7db50583b` (engine 0.1.77); otras versiones pueden comportarse de forma distinta.
- Sin BF16: Strata no tiene kernels BF16 para expertos, por lo que no se ofrece esa precisión.
- Q6_K y Q8_0 no caben completos en 24 GB de VRAM y dependen de lectura desde RAM, con la penalización de latencia correspondiente.
- El setup genera una copia adicional del núcleo (`trunk40.gguf`, ~23 GB) y verifica su integridad contra el shard 1, por lo que conviene conservar el shard 1 si se repite el setup.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Las cifras de velocidad son de una única ejecución corta y no de un benchmark reproducible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/korodexios/ThinkingCap-Qwen4-35B-A3B-Strata-GGUF
- Modelo base (fine-tune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- GGUF original de BottleCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
