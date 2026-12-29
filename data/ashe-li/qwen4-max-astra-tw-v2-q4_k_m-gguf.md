# ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF

## Resumen

Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF es una cuantización comunitaria en formato GGUF de un modelo derivado de Qwen4 con arquitectura MoE (mezcla de expertos), orientada a generación de texto en chino tradicional y en inglés. El autor de la conversión es `ashe-li`, y los pesos proceden de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, un modelo de base con tuning orientado a eliminar filtros de contenido (la receta Astra de cinco LoRA fusionados, según la model card).

El modelo resuelve un problema muy concreto: permitir la ejecución en local de un MoE de gran tamaño en equipos Windows x64 con GPU NVIDIA de gama media. La cuantización Q4_K_M reduce el peso a 36,08 GB y, combinada con inferencia híbrida CPU/GPU en llama.cpp, permite operar con 12 GB de VRAM y 64 GB de RAM mediante el almacenamiento en memoria principal de los expertos menos usados.

Es relevante ahora porque el ecosistema llama.cpp ha incorporado gestión explícita de caché de expertos y decodificación especulativa para MoE, lo que hace viable en hardware doméstico un modelo que de otro modo requeriría GPUs de gran memoria. El modelo se publica bajo licencia Apache 2.0 y está orientado a conversación y generación de texto (no incluye visión ni componentes de agente).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), formato tensor GGUF cuantizado Q4_K_M; arquitectura base no detallada en la información disponible |
| Parámetros totales | 56.376.690.560 (56,38 mil millones), según metadatos del Hub. El nombre del repositorio y la tarjeta citan "35B-A3B" |
| Parámetros activos | No disponible con precisión (el sufijo A3B sugiere ~3 mil millones activos, no confirmado en la ficha) |
| Longitud de contexto | 17.408 tokens en las configuraciones probadas (`-c 17408`). Máximo arquitectónico no disponible |
| Tipos de cuantización | Q4_K_M (única variante publicada en este repositorio) |
| Idiomas soportados | Chino tradicional (zh-tw) e inglés (etiquetas del Hub: zh, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, un único archivo de 36.078.207.520 bytes (36,08 GB / 33,60 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de mezcla de expertos (MoE), cuantizado a Q4_K_M a partir de pesos BF16 resultantes de la fusión de cinco LoRA sobre la receta Astra. La model card indica que la conversión sigue la receta GGUF de `chang416/Qwen4-Max-Astra` v2.0.0 y que un único archivo GGUF incluye los pesos fusionados y la tabla PLE.

No se dispone de detalle sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO de los modelos originales: esa información pertenece a la model card del modelo base y no está recogida en la información disponible de este repositorio. La model card sí documenta que la variante es una conversión no oficial hecha por la comunidad y que no incluye Basalt, STQ-2.85-Apex, el agente Cognition 3.5, el proyector de visión ni herramientas de conexión a red.

El aspecto técnico más destacable es el despliegue híbrido CPU/GPU: los expertos de las capas seleccionadas se mantienen en RAM (`--n-cpu-moe 40`) mientras la GPU actúa como caché de expertos frecuentes (`--moe-cache-mib`). La model card también emplea decodificación especulativa con borrador MTP (`--spec-type draft-mtp --spec-draft-n-max N`) exclusivamente en las configuraciones de generación JSON.

## Capacidades

- Generación de texto conversacional en chino tradicional e inglés.
- Escritura de prosa en chino tradicional (pruebas de "散文" documentadas a ~96 tokens/s en configuración `fast`).
- Generación de código Python (prueba documentada a ~67 tokens/s en configuración `fast`).
- Salida estructurada JSON en lote: la model card reporta 200 registros generados con formato fijo, con resultados correctos en la prueba de formato fijo.
- Razonamiento de lectura larga: la model card documenta pruebas de lectura de 16.676 tokens y respuestas correctas sobre datos concretos de un documento.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub) y con plantillas de chat para Claude Code.
- Modo de predicción múltiple (MTP) opcional para acelerar la generación de JSON.
- No se documentan capacidades de visión, audio, tool calling estructurado ni agentes multi-paso.

## Casos de uso

- Escritura y edición de contenido en chino tradicional (zh-tw): el modelo está específicamente orientado a este idioma y ofrece velocidad de generación alta (~94-97 tokens/s en configuración híbrida con RTX 4070 SUPER), lo que lo hace útil para redacción asistida local sin servicios en la nube.
- Resumen y preguntas y respuestas sobre documentos largos: con contexto de 17.408 tokens y pruebas documentadas sobre lectura de ~16,7K tokens, sirve para analizar informes extensos en local y con datos que no salen del equipo.
- Generación de código Python en local: la model card incluye pruebas de generación de código Python a ~60-67 tokens/s, adecuado para asistencia puntual en un IDE sin enviar código a terceros.
- Generación masiva de datos estructurados en JSON: la configuración `fastjson` genera 200 registros a ~214 tokens/s con la decodificación especulativa activada, útil para construir datasets sintéticos o poblar bases de datos con formato fijo.
- Despliegue en estaciones de trabajo modestas: la combinación de cuantización Q4_K_M y offload de expertos a RAM permite operar el modelo en una RTX 4070 SUPER (12 GB) con 64 GB de RAM, cubriendo entornos sin acceso a GPUs de centro de datos.
- Chat conversacional en escritorio Windows: la distribución incluye un lanzador (`Astra-TW-Windows.zip`) que automatiza la verificación del modelo, la descarga de llama.cpp y el arranque, lo que permite ofrecer un asistente de chat local a usuarios no técnicos.
- Uso en entornos con requisitos de privacidad o sin conexión: al ejecutarse íntegramente en local mediante llama.cpp, sirve para procesar texto sensible que no debe salir de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica medidas de rendimiento de inferencia propias, resumidas a continuación:

| Configuración | Métrica | Valor | VRAM del equipo |
|---|---|---|---|
| Opción 3 (equilibrada, long) | Lectura de 16.676 tokens | 3.050,75 tokens/s | 8,90 GiB |
| Opción 4 (poco consumo de VRAM) | Lectura de 16.676 tokens | 3.042,87 tokens/s | 8,10 GiB |
| Opción 1 (configuración original) | Lectura de 16.676 tokens | 2.141,58 tokens/s | 8,94 GiB |
| Opción 2 (JSON original) | Generación de 200 registros | 133,76 tokens/s | 9,81 GiB |
| Opción 5 (JSON acelerada) | Generación de 200 registros | 213,90 tokens/s | 11,25 GiB |
| Configuración `fast` | Prosa, respuesta corta y Python | 96,66 / 82,02 / 67,39 tokens/s | 9,07 GiB |
| Configuración `eco` | Prosa, respuesta corta y Python | 93,67 / 74,59 / 60,76 tokens/s | 8,18 GiB |

Hardware de medida: RTX 4070 SUPER de 12 GB y 64 GB de RAM, llama.cpp b13385, Windows. La model card advierte de que las pruebas se realizaron con el mismo equipo y que los datos de comparación con la versión del autor externo (RTX 5060 y Basalt) no son estrictamente equiparables.

## Requisitos de hardware

- Modelo cuantizado a Q4_K_M: archivo de 36,08 GB; se recomiendan al menos 45 GB de almacenamiento libre, más espacio adicional si el cliente de descarga guarda caché.
- Memoria: la model card documenta un pico de RAM de proceso de ~20,2 GB y una RAM mínima disponible de ~34,3-35,1 GB en las pruebas realizadas.
- VRAM: las configuraciones probadas oscilan entre 8,10 GiB y 11,25 GiB de VRAM total del equipo, con la GPU actuando como caché de expertos. No se ha medido el requisito mínimo.
- GPU: probado en RTX 4070 SUPER de 12 GB. La model card no indica GPUs recomendadas adicionales ni el comportamiento en tarjetas con menos de 12 GB; la lógica del esquema de offload sugiere que con menos VRAM habría que mover más expertos a RAM, con impacto en latencia.
- Despliegue: llama.cpp (versión b13385 para Windows x64 CUDA 12.4) y el lanzador `Astra-TW-Launcher`. No se documenta soporte en vLLM, TGI, Ollama ni LM Studio.
- Rendimiento observado: ~96 tokens/s en generación de prosa, ~67 tokens/s en código, ~3.050 tokens/s en lectura de prompts largos (setup equilibrado), con un tiempo medio de 6,65-7,38 segundos por pregunta completa en el conjunto de pruebas de seis preguntas de la model card.
- Latencia de primer token: 0,65 s en configuración `fast` y 0,73 s en `eco`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF (este) | 56,38 mil millones (MoE) | 17.408 en configuraciones probadas | Q4_K_M | Apache 2.0 | Hugging Face (ashe-li) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | Modelo base, cifras no disponibles | No disponible | Pesos completos / no disponible | No disponible | Hugging Face |
| audreyt/Qwen4-Max-Astra (versión de 唐鳳) | No disponible | No disponible | Formatos YASAKANI y DS4 | No disponible | Hugging Face |
| chang416/Qwen4-Max-Astra v2.0.0 | No disponible | No disponible | GGUF (receta de referencia) | No disponible | GitHub |

La información disponible no permite comparar resultados de benchmarks entre los modelos de la tabla, ya que la model card indicada por el autor solo publica medidas de velocidad de inferencia y no datos de evaluación estandarizada. La diferencia principal documentada entre este modelo y la versión de audreyt es el método de cuantización y los formatos ofrecidos, que según la propia model card pueden producir salidas distintas.

## Limitaciones y advertencias

- Es una conversión no oficial hecha por la comunidad, no publicada por el desarrollador original de Qwen4. No incluye Basalt, STQ-2.85-Apex, el agente Cognition 3.5, el proyector de visión ni herramientas de conexión a red.
- El modelo base es una variante "uncensored" (sin filtros de contenido); puede producir respuestas inapropiadas o no alineadas con políticas de uso en entornos expuestos a usuarios finales.
- Riesgo de alucinación y de errores aritméticos: la propia model card reconoce que en sus pruebas de seis preguntas en chino tradicional el modelo calculó mal el saldo y omitió información de la pregunta en todas las configuraciones.
- Idiomas: soporte real limitado a chino tradicional e inglés. No hay datos de calidad en castellano ni en otros idiomas.
- Longitud de contexto: las configuraciones probadas usan 17.408 tokens; no se ha verificado el máximo de la arquitectura base.
- Licencia Apache 2.0 declarada en el repositorio, pero el modelo base tiene etiqueta "base_model" sin licencia explícita en la información disponible; conviene verificar antes de uso comercial.
- Requiere hardware específico: las pruebas se han hecho en Windows x64 con GPU NVIDIA CUDA 12.4 y llama.cpp; el soporte en macOS o con GPU AMD no está documentado.
- En las pruebas de la model card, la configuración con menor uso de VRAM (opción 4) reduce el consumo en ~2,46 GiB pero la lectura de documentos tardó ~5,48 s, con un rendimiento del 76,8 % frente al autor de la receta original.
- El modo JSON con decodificación especulativa consume más VRAM (~11,25 GiB en el equipo de prueba), lo que deja poco margen en GPUs de 12 GB.
- El lanzador descarga ~782 MB del repositorio oficial de llama.cpp desde GitHub; es necesario permitir scripts no firmados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF
- Guía en inglés de la model card: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF/blob/main/README.en.md
- Descarga directa del GGUF: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF/resolve/main/Astra-TW-v2-Q4_K_M.gguf
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Receta GGUF de referencia (chang416): https://github.com/chang416/Qwen4-Max-Astra/blob/v2.0.0/docs/GGUF.md
- Versión de audreyt (唐鳳): https://huggingface.co/audreyt/Qwen4-Max-Astra
- Lanzador Astra TW Launcher: https://github.com/lucifiel0121/Astra-TW-Launcher
- Lanzador Windows ZIP: https://github.com/lucifiel0121/Astra-TW-Launcher/releases/latest/download/Astra-TW-Windows.zip
- Notas de la versión v1.1.1: https://github.com/lucifiel0121/Astra-TW-Launcher/releases/tag/v1.1.1
- Benchmarks r3: https://github.com/lucifiel0121/Astra-TW-Launcher/tree/main/benchmarks/r3
- Benchmarks r4: https://github.com/lucifiel0121/Astra-TW-Launcher/tree/main/benchmarks/r4
- llama.cpp release b13385: https://github.com/ggml-org/llama.cpp/releases/tag/b13385
- Documentación de Claude Code: https://code.claude.com/docs/en/setup
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
