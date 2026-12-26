# hexoxygen/zen6-nano-9b-PTQ1_0-to-Q2_0

## Resumen
Zen6 Nano 9B es un modelo conversacional de 8.953.803.264 parámetros (aproximadamente 9B) cuyos pesos se distribuyen en formato ternario mediante el tipo GGML PTQ1_0. El autor del repositorio, hexoxygen, publica aquí una conversión de esos pesos al tipo Q2_0, un reempaquetado que no recalcula valores: copia las escalas FP16 y solo reorganiza la disposición de los bloques para los 202 tensores ternarios del modelo.

La relevancia de esta ficha es práctica: permite cargar el modelo en versiones de llama.cpp que no soportan PTQ1_0 pero sí Q2_0, incluidas las rutas nativas Hexagon/Snapdragon HTP. El repositorio ocupa 2.6 GB y contiene un único archivo GGUF de 2.556.640.352 bytes (2.38 GiB) más la plantilla de chat original. No se dispone de licencia, idiomas ni datos de entrenamiento declarados en la información disponible.

Al ser un repositorio de conversión y no de entrenamiento, no hay arquitectura descrita más allá del formato de cuantización, ni benchmarks, ni documentación de la ventana de contexto original (el ejemplo de uso fija `-c 4096`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo conversacional; pesos en GGUF) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa 4096 tokens) |
| Tipos de cuantizacion | Q2_0 (archivo distribuido), conversión desde PTQ1_0; ambos ternarios con `value = (code - 1) * d` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`zen6-nano-9b-PTQ1_0-to-Q2_0.gguf`, 2,38 GiB) + `chat_template.jinja` |

## Arquitectura y entrenamiento
No hay información sobre la arquitectura del modelo base (familia de atención, capas, embeddings o entrenamiento) más allá de que se trata de un modelo de 8.953.803.264 parámetros con los pesos cuantizados en formato ternario. La model card no documenta tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO.

La conversión aplica únicamente a 202 tensores ternarios: reempaqueta de GGML type 143 (PTQ1_0), con bloques de 128 pesos y 28 B, a dos bloques Q2_0 de 64 pesos y 18 B cada uno. Las escalas FP16 se copian sin recalcular y el resto de tensores se duplica byte a byte. En Hexagon (Snapdragon HTP), Q2_0 es un tipo nativo con tiles de 576 B / 32x64 pesos, equivalente a 2.25 bpw. La verificación publicada indica que la deconvolución de los tensores muestreados coincide elemento a elemento (maxdiff = 0).

## Capacidades
- Conversación multi-turno: el repositorio incluye `chat_template.jinja` y el tag `conversational`, por lo que soporta aplicado de plantilla con `--jinja`.
- Ejecución en llama.cpp: compatible con `llama-server` y con el cargador GGUF estándar.
- Aceleración en dispositivos Qualcomm: tipo Q2_0 soportado de forma nativa en la ruta Hexagon/Snapdragon HTP.
- Razonamiento, código, matemáticas, tool calling, agentes o visión: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Servidor local de chat en GPU de consumo: el GGUF de 2,38 GiB cabe en memoria de una GPU de 8 GB con margen amplio; se lanzaría con `llama-server -m zen6-nano-9b-PTQ1_0-to-Q2_0.gguf --jinja -c 4096` y se consumiría mediante la API OpenAI-compatible de llama-server.
- Inferencia en Snapdragon HTP: la conversión a Q2_0 evita el soporte de PTQ1_0 en el backend Hexagon y permite aprovechar los tiles de 576 B / 32x64 pesos directamente sobre la NPU.
- Evaluación comparativa de cuantizaciones: al ser un reempaquetado sin variación numérica de escalas, sirve para contrastar Q2_0 frente al PTQ1_0 original en tareas de generación manteniendo las mismas salidas esperadas.
- Integración con frontends locales: cualquier cliente que hable la API de llama-server (chat UI, SDK compatible con OpenAI) puede apuntar a este archivo sin reescribir la capa de comunicación.
- Despliegue en entornos con memoria muy limitada: 2,25 bpw en los tensores ternarios y 2,38 GiB totales reducen la huella frente a cuantizaciones de 4 bits, útil en contenedores con límites de RAM estrictos.
- Pipeline de validación de GGUF: el par de SHA256 publicados junto al criterio de maxdiff = 0 permiten integrar el archivo en pruebas automáticas de integridad tras la descarga.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF ocupa 2,38 GiB; con el contexto a 4096 tokens el uso total queda por encima de los 3 GB, aunque no se publican mediciones exactas.
- GPU recomendadas: no disponible; por tamaño, cabe en cualquier GPU con 4 GB o más.
- GPU de consumo: sí, cabe en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y modelos similares con 8 GB o más; también en iGPU y NPU Snapdragon mediante la ruta Hexagon.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) y backends que reconozcan Q2_0, incluida la ruta Hexagon/Snapdragon HTP. vLLM, Ollama y TGI no están confirmados para este tipo de cuantización en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|
| zen6-nano-9b-PTQ1_0-to-Q2_0 | 8.953.803.264 | no disponible | Q2_0 (desde PTQ1_0) | no disponible | Reempacquetado sin recalculo; requiere Q2_0 en llama.cpp |
| zen6-nano-9b-PTQ1_0 (original) | 8.953.803.264 | no disponible | PTQ1_0 | no disponible | Archivo de 1.997.487.200 B, SHA256 `3d0c3370...` |
| zen6-nano-9b-Q2_0 (oficial) | 8.953.803.264 | no disponible | Q2_0 | no disponible | Variante nativa, SHA256 `a293e147...`; no se distribuye para sustituirla |

## Limitaciones y advertencias
- El repositorio no declara licencia: no puede asumirse uso comercial permitido. Debe consultarse la licencia del modelo original `zen6-nano-9b`.
- No hay datos de sesgo, idiomas ni evaluación de calidad; el modelo base procede de una familia sin documentación disponible en esta información.
- Riesgo de alucinación no cuantificado: no existen benchmarks publicados.
- La conversión no mejora precisión: al copiar las escalas FP16 sin recálculo, cualquier error del PTQ1_0 original se traslada por completo al Q2_0.
- Contexto: el ejemplo fija 4096 tokens; no se documenta la ventana máxima real del modelo.
- Requiere una versión de llama.cpp con soporte de Q2_0; versiones antiguas fallarán al cargar el archivo.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-26: no hay evidencia comunitaria de funcionamiento más allá de la validación del autor.
- No debe confundirse con el Q2_0 oficial (`a293e147...`), según la propia aclaración de la model card.

## Enlaces
- Hugging Face: https://huggingface.co/hexoxygen/zen6-nano-9b-PTQ1_0-to-Q2_0
- Modelo original PTQ1_0 (referenciado en la model card): `zen6-nano-9b-PTQ1_0.gguf` (SHA256 `3d0c3370c92f619ed0b06c82129da655451c85f46dfb8c101ed9e84cf19ee135`)
- Variante oficial Q2_0 (referenciada): `zen6-nano-9b-Q2_0.gguf` (SHA256 `a293e147...`)
- llama.cpp (proyecto necesario para cargar el GGUF): no se ha encontrado enlace directo en la model card.
