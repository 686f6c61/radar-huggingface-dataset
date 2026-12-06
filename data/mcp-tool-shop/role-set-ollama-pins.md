# mcp-tool-shop/role-set-ollama-pins

## Resumen

`role-set-ollama-pins` es un repositorio espejo publicado por el colectivo mcp-tool-shop que archiva, byte a byte, una compilación concreta del modelo `google/gemma-4-31B-it` distribuida originalmente a través del registro de Ollama con la etiqueta `gemma4:31b` y el manifiesto `6316f062`. No se trata de un modelo entrenado por el autor del repositorio, sino de una copia de preservación de los pesos GGUF originales de Google, empaquetados con el diseño nativo del directorio `OLLAMA_MODELS` para que los blobs y manifiestos puedan verificarse directamente por SHA-256.

El problema que resuelve es la reproducibilidad de evaluaciones: Ollama volvió a publicar la etiqueta `gemma4:31b` como una compilación distinta (manifiesto `17ba34c0`, con pesos diferentes y capas adicionales de borrador y visión), de modo que cualquier experimento fijado al manifiesto anterior dejaría de ser replicable si el registro deja de servir esos blobs. Este repositorio congela exactamente esa versión histórica.

El modelo subyacente es un transformer de 31 000 millones de parámetros de la familia Gemma 4, en variante instruida (`-it`), orientado a generación de texto. El repositorio pesa 19,9 GB y se distribuye bajo licencia Apache 2.0, con la nota adicional de que los modelos Gemma siguen sujetos a la política de usos prohibidos de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante instruida; detalles internos no disponibles) |
| Parámetros totales | 31 000 millones (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (cuantización concreta del blob no especificada); pesos de 19,87 GB para 31B |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0, con política de usos prohibidos de Gemma aplicable |
| Formato de pesos | GGUF (blob `sha256-280af683...`, 19 868 969 920 bytes) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento, ya que es un espejo de pesos y no una model card técnica del modelo original. La información disponible indica únicamente que el modelo base es `google/gemma-4-31B-it`, un transformer de 31 000 millones de parámetros en variante instruida. El blob GGUF ocupa 19,87 GB, lo que sugiere una cuantización de aproximadamente 4-5 bits por parámetro, aunque el repositorio no especifica el esquema exacto.

La innovación técnica de este repositorio no está en el modelo sino en el método de preservación: replica la estructura nativa de Ollama (`manifests/registry.ollama.ai/library/gemma4/31b` más `blobs/sha256-*`) e incluye los parámetros de muestreo por defecto (`temperature=1`, `top_k=64`, `top_p=0.95`) como blob independiente. Cada fichero se verifica por SHA-256 contra el manifiesto original, extraído el 11 de septiembre de 2026. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés, heredada del modelo base `gemma-4-31B-it`.
- Modo instruido: el sufijo `-it` indica ajuste para seguir instrucciones.
- Capacidades de visión y decodificación especulativa: la model card menciona que la compilación posterior (`17ba34c0`) añade capas de borrador y visión, pero no confirma que esta compilación histórica (`6316f062`) las incluya; no disponible con certeza.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidad especial de preservación: verificación de integridad por SHA-256 de cada blob.

## Casos de uso

- Reproducción de evaluaciones fijadas a un manifiesto: investigadores que publicaron resultados contra `gemma4:31b` con manifiesto `6316f062` pueden restaurar exactamente los mismos pesos y parámetros de muestreo, garantizando que las métricas sean comparables aunque el registro de Ollama haya cambiado la etiqueta.
- Auditoría de integridad de artefactos: equipos de cumplimiento pueden descargar el repositorio y verificar cada blob contra el SHA-256 documentado para confirmar que los pesos no han sido alterados.
- Archivado a largo plazo de dependencias de modelos: organizaciones que necesitan que sus pipelines de inferencia sigan funcionando dentro de varios años pueden apuntar a este espejo en lugar de a una etiqueta mutable de Ollama.
- Despliegue local con Ollama: al respetar el layout nativo de `OLLAMA_MODELS`, los blobs pueden colocarse directamente en el directorio de modelos de Ollama y servirse sin conversión adicional.
- Comparación de compilaciones: permite contrastar la compilación histórica `6316f062` con la posterior `17ba34c0` (que incluye pesos actualizados y capas de visión y borrador) para medir el impacto de esos cambios en tareas concretas.
- Base para experimentos controlados: al fijar pesos y parámetros de muestreo por defecto, sirve como referencia estable en estudios de sensibilidad a hiperparámetros de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio declara explícitamente que no reclama puntuaciones de benchmark propias más allá de la verificación de integridad por digest y tamaño en bytes.

## Requisitos de hardware

- VRAM estimada para inferencia: el blob GGUF pesa 19,87 GB, por lo que se necesitan al menos ~20 GB de VRAM para cargarlo en memoria de GPU sin offloading; con offloading parcial a RAM puede ejecutarse en GPUs con menos VRAM a costa de latencia.
- GPU recomendadas: A100 (40 GB o 80 GB), H100, L40S o RTX 6000 Ada para carga completa en GPU; una RTX 4090 (24 GB) queda muy justa y probablemente requiera offloading parcial.
- ¿Cabe en consumer GPU? Solo en tarjetas de 24 GB o más con offloading parcial; no cabe en GPUs de 8-16 GB sin dividir el modelo entre CPU y GPU.
- Opciones de despliegue: Ollama (layout nativo, caso de uso principal), llama.cpp y servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `mcp-tool-shop/role-set-ollama-pins` (este) | 31B | no disponible | Apache 2.0 | Hugging Face (espejo) | Compilación histórica fija, manifiesto `6316f062` |
| `google/gemma-4-31B-it` | 31B | no disponible | Apache 2.0 | Hugging Face (oficial) | Modelo base original, pesos safetensors |
| `gemma4:31b` (Ollama, manifiesto `17ba34c0`) | 31B | no disponible | Apache 2.0 | Registro de Ollama | Compilación actual, pesos distintos y capas de visión y borrador |

## Limitaciones y advertencias

- Es un pin histórico: el manifiesto `6316f062` fue reemplazado por `17ba34c0` en Ollama; no debe usarse esperando los pesos más recientes.
- No es un modelo entrenado por el autor: cualquier sesgo, alucinación o limitación proviene del modelo base `google/gemma-4-31B-it` y no se documenta aquí.
- Idiomas: solo se declara inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: aunque el repositorio es Apache 2.0, los modelos Gemma siguen sujetos a la política de usos prohibidos de Google, que debe revisarse antes de un uso comercial.
- Contexto y cuantización: la longitud de contexto y el esquema exacto de cuantización no están documentados, lo que dificulta planificar despliegues de producción.
- Sin benchmarks: no hay métricas de calidad publicadas, por lo que no puede evaluarse su rendimiento relativo sin ejecutar pruebas propias.
- Mantenimiento: al ser un espejo de preservación, es probable que no reciba actualizaciones ni correcciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mcp-tool-shop/role-set-ollama-pins
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Organización en Hugging Face: https://huggingface.co/mcp-tool-shop
- Código open source: https://github.com/mcp-tool-shop-org
- Tienda del proyecto: https://mcptoolshop.com
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
