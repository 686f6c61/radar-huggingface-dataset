# Aperfold/Fimno-1-9B-GGUF

## Resumen

Fimno 1 9B GGUF es una cuantización en formato GGUF del modelo denso Qwen/Qwen3.5-9B, publicada por Aperfold el 12 de diciembre de 2026. Se trata de un derivado que parte de la variante abliterated de Huihui (huihui-ai/Huihui-Qwen3.5-9B-abliterated) y que el autor exporta en cuantización Q4_K_M para su uso con llama.cpp. El modelo cuenta con 8.953.803.264 parámetros y está orientado a generación de texto conversacional en inglés y ruso.

La relevancia de esta ficha radica en su perfil de despliegue: un archivo de 5,64 GB (Q4_K_M) que cabe en GPUs de consumo y expone una API compatible con OpenAI a través de llama-server. El modelo base Qwen3.5-9B declara una ventana original de 262.144 tokens y un perfil extendido con YaRN 2× hasta 524.288 tokens, si bien el autor advierte explícitamente de que los ajustes máximos de contexto no garantizan precisión de recuperación ni velocidad de generación a esa longitud.

La model card incluye una corrección sobre evaluaciones pasadas: los totales históricos de 41/48 en el conjunto denominado 48Q no pueden vincularse de forma verificada al GGUF público actual, por lo que el autor no respalda ninguna puntuación de release ni ranking entre modelos. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens original; 524.288 con perfil extendido YaRN 2× |
| Tipos de cuantizacion | Q4_K_M (archivo publicado de 5,64 GB); importmatrix (imatrix) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Fimno 1 es un modelo transformer denso de aproximadamente 9.000 millones de parámetros construido sobre Qwen/Qwen3.5-9B. El linaje declarado es Qwen3.5-9B → Huihui-Qwen3.5-9B-abliterated (variante abliterated de Huihui) → Fimno-1-9B-GGUF (cuantización Q4_K_M con importmatrix de Aperfold). La cuantización se realizó con matriz de importancia (imatrix), técnica que reduce la pérdida de calidad al cuantizar a 4 bits.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco describe innovaciones técnicas propias más allá de la exportación GGUF y la configuración de contexto extendido mediante YaRN 2× sobre una ventana original de 262.144 tokens. El autor advierte que las cifras de contexto máximo configurado no implican precisión de recuperación ni throughput a esas longitudes.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento y generación de código heredados del modelo base Qwen3.5-9B (no se documentan evaluaciones específicas en la ficha).
- Servidor compatible con la API de OpenAI mediante llama-server (`/v1`), lo que habilita integración con clientes estándar.
- Ejecución local con llama.cpp, incluyendo descarga con `hf download` y verificación de integridad mediante manifiesto SHA-256.
- Ajuste de contexto configurable: el ejemplo de la ficha arranca con 8.192 tokens y sin escalado; el perfil extendido aplica YaRN 2×.
- Soporte multilingüe limitado a los dos idiomas declarados (en, ru); no se documentan otros.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un equipo con GPU de consumo mediante llama-server, exponiendo un endpoint compatible con OpenAI para integrarse en aplicaciones de chat sin depender de servicios en la nube.
- Procesamiento de documentos en inglés y ruso: la ventana nominal de 262.144 tokens permite ingerir documentos extensos, aunque el autor advierte que la precisión de recuperación a longitudes máximas no está verificada y conviene validar con pruebas propias.
- Prototipado de pipelines de generación de texto: la API compatible con OpenAI facilita sustituir un modelo remoto por este GGUF local en entornos de desarrollo sin cambiar el código cliente.
- Despliegue con requisitos de soberanía de datos: al ejecutarse íntegramente en local con pesos Apache 2.0, es adecuado para escenarios donde los datos no pueden salir de la infraestructura propia.
- Evaluación y benchmarking interno: el tamaño manejable (5,64 GB en Q4_K_M) permite ejecutar comparativas reproducibles en una sola GPU, verificando la integridad del archivo con el manifiesto SHA-256 incluido.
- Integración en herramientas de línea de comandos y scripts: llama.cpp ofrece binarios que permiten incorporar generación de texto en utilidades locales, con control explícito de contexto (`-c`) y offload de capas (`-ngl auto`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card corrige explícitamente evaluaciones históricas (totales de 21/24 + 20/24 = 41/48 en el conjunto 48Q) y declara que esos registros no tienen un vínculo verificado con el GGUF público actual, por lo que no respalda ninguna puntuación de release ni ranking entre modelos. Tampoco se documentan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M pesa 5,64 GB; con overhead de contexto y caché KV, se sitúa en torno a 6-8 GB para contextos moderados (el ejemplo usa 8.192 tokens). A contextos muy largos, el consumo de caché KV crece de forma proporcional.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el perfil de ejemplo; para contexto extendido (hasta 524.288 tokens con YaRN 2×) se requiere VRAM adicional significativa, no cuantificada en la ficha.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070/4080/4090) para contextos moderados con offload completo (`-ngl auto`).
- Opciones de despliegue: llama.cpp (llama-server con endpoint OpenAI-compatible en `http://127.0.0.1:11435/v1`); el autor indica usar una build de llama.cpp con soporte para esta familia de modelos. No se documentan otras opciones (vLLM, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fimno-1-9B-GGUF | ~8,95B | 262.144 (524.288 con YaRN 2×) | GGUF Q4_K_M | Apache 2.0 | Hugging Face (1.098 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9B (no detallado) | 262.144 (según ficha de Fimno) | Safetensors (base) | No disponible en la información | Hugging Face |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | ~9B (no detallado) | No disponible | No disponible | No disponible | Hugging Face |

Los datos de los modelos comparables no están detallados en la información proporcionada; solo se confirma su existencia como origen del linaje de Fimno 1. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- La model card no respalda ninguna puntuación de benchmark para el GGUF público actual; las evaluaciones históricas no tienen vínculo verificado con este archivo.
- Los ajustes de contexto máximo (262.144 original / 524.288 con YaRN 2×) no garantizan precisión de recuperación ni velocidad de generación a esas longitudes; el autor lo advierte explícitamente.
- El modelo deriva de una variante abliterated, lo que puede implicar cambios en el comportamiento de rechazo respecto al modelo base; no se documentan evaluaciones de seguridad.
- Idiomas soportados limitados a inglés y ruso; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no cuantificado en la información disponible; aplican las limitaciones habituales de un modelo de ~9B cuantizado a 4 bits.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución y aviso de la licencia; el linaje incluye un derivado abliterated whose términos propios no se detallan.
- La cuantización Q4_K_M introduce pérdida de calidad respecto al modelo en precisión completa; no se documenta la magnitud de esa pérdida.
- El autor recomienda verificar el archivo descargado contra el manifiesto SHA-256 incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Aperfold/Fimno-1-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Derivado abliterated de Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Manifiesto SHA-256: ./SHA256SUMS.txt (en el repositorio)
- Procedencia del modelo: ./NOTICE.md (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
- Aplicaciones Tavi: https://aperfold.vercel.app/#ecosystem
