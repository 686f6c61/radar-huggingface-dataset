# Ertugrul1611/AKIL-2.0-107M-MLX-bf16

## Resumen

AKIL 2.0 (107M) en formato MLX bf16 es la conversión a precisión completa para Apple Silicon del modelo base AKIL-2.0-107M, un modelo de chat en turco entrenado desde cero por Ertugrul1611 (Ertuğrul Akkuş). Con 106.992.128 parámetros reales y una ventana de contexto de 2048 tokens, está pensado para ejecutarse localmente en hardware Apple mediante la librería MLX. No es un modelo derivado de un LLM mayor: el autor indica explícitamente que el entrenamiento parte de cero, lo que lo convierte en un caso de estudio interesante para investigación en modelos pequeños de una sola lengua.

La relevancia de esta publicación es doble. Por un lado, ofrece una alternativa ligera (218 MB en bf16, 118 MB en la variante de 8 bits) para experimentar con generación de texto en turco en equipos de consumo. Por otro, la model card documenta con inusual honestidad las limitaciones del modelo: alucina hechos, comete errores aritméticos y no ha recibido entrenamiento para rechazar peticiones dañinas. Es, en palabras del autor, un modelo de investigación, no un asistente listo para producción.

La arquitectura declarada en los tags es qwen3, y el formato de pesos es safetensors en bf16 convertido con mlx-lm 0.32.2. La licencia es Apache 2.0, aunque el nombre y el logotipo AKIL quedan excluidos de la concesión (cláusula 6 de la licencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo qwen3 (según tags del repositorio) |
| Parametros totales | 106.992.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | bf16 (este repositorio); 8 bits en repositorio separado; 4 bits descartado por el autor |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 (nombre y logotipo AKIL excluidos) |
| Formato de pesos | safetensors (MLX, bf16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo qwen3 según los tags del repositorio, con 107 millones de parámetros y entrenamiento desde cero sobre datos en turco. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información debe consultarse en la tarjeta del modelo base AKIL-2.0-107M, a la que esta versión remite. El modelo utiliza una plantilla de chat ChatML incluida en el repositorio.

La innovación técnica destacable de esta publicación concreta es el proceso de conversión y verificación: los pesos se convirtieron con `mlx_lm convert --dtype bfloat16` usando mlx-lm 0.32.2, manteniendo los pesos originales en bf16 sin pérdida. El autor validó la conversión comparando las respuestas codiciosas con la versión de transformers en 8 prompts en turco (236 tokens de respuesta): coincidencia del token más probable del 96,6 %, token de referencia siempre entre los dos primeros y tokenización idéntica en 8 de 8 casos. La variante de 8 bits alcanzó un 97,5 % de coincidencia. La prueba se realizó en CPU Linux con MLX 0.32.5, no en Apple Silicon.

## Capacidades

- Generación de texto conversacional en turco con plantilla ChatML.
- Respuestas con citas: si se proporcionan párrafos en el mensaje de sistema bajo el encabezado `Bilgiler:` con el formato `[1] …`, `[2] …`, el modelo responde citando las fuentes como `[n]`.
- Conversación multi-turno dentro de la ventana de 2048 tokens.
- Ejecución local en Apple Silicon mediante MLX (`mlx_lm.chat`).
- No dispone de soporte declarado de tool calling ni function calling.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- No hay capacidades multilingües: el modelo está entrenado únicamente en turco.

## Casos de uso

- Investigación en modelos pequeños desde cero: sirve como base reproducible para estudiar el comportamiento de un transformer de 107M entrenado en una sola lengua, con pesos abiertos y licencia permisiva.
- Experimentación con MLX en Mac: permite probar el flujo completo de carga, plantilla de chat y generación en Apple Silicon con un consumo de disco de 218 MB y requisitos de memoria muy bajos.
- Generación de texto en turco con citas: en tareas de resumen o respuesta sobre documentos cortos, se pueden inyectar párrafos numerados en el mensaje de sistema y obtener respuestas que referencian las fuentes con `[n]`.
- Docencia y prototipado de chatbots: su tamaño reducido permite montar demos de conversación en turco en un portátil sin GPU dedicada, aceptando las limitaciones de fiabilidad del modelo.
- Pruebas de pipelines de conversión y cuantización: la model card documenta la metodología de verificación (coincidencia de tokens top-1 y top-2), útil como referencia para validar conversiones propias a MLX.
- Benchmarking de infraestructura local: al ser un modelo pequeño y determinista en modo codicioso, sirve para medir latencia y throughput de MLX en distintos equipos Apple.
- Filtrado y etiquetado lingüístico en turco: para tareas de clasificación o generación muy acotada donde el error factual no sea crítico y se pueda validar la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad de la conversión a MLX frente a la versión de transformers:

| Versión | Token más probable idéntico | Token de referencia en el top 2 | Tokenización idéntica |
|---|---|---|---|
| bf16 | 96,6 % | 100 % | 8/8 |
| 8 bits | 97,5 % | 100 % | 8/8 |
| 4 bits | 74,6 % | no disponible | no disponible |

Las pruebas se realizaron con 8 prompts en turco (236 tokens de respuesta), decodificación codiciosa, MLX 0.32.5 en CPU Linux. No se han publicado resultados en Apple Silicon.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 0,2 GB; en bf16 el modelo requiere aproximadamente 218 MB de pesos más el overhead del runtime y la caché KV para 2048 tokens, por lo que cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (serie M1 en adelante) es suficiente; no requiere GPU dedicada NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de memoria libre si se convierte a otros formatos, aunque el formato publicado está orientado a MLX.
- Opciones de despliegue: MLX (`mlx-lm`, versión de referencia 0.32.2/0.32.5) mediante `mlx_lm.chat` o la API de Python `load`/`generate`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponibles. Al ser un modelo de 107M, la latencia esperada es muy baja en Apple Silicon, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AKIL-2.0-107M-MLX-bf16 | 107M | 2048 | turco | Apache 2.0 | safetensors MLX bf16 |
| AKIL-2.0-107M-MLX-8bit | 107M | 2048 | turco | Apache 2.0 | safetensors MLX 8 bits |
| AKIL-2.0-107M (base) | 107M | 2048 | turco | Apache 2.0 | safetensors (transformers) |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos pequeños entrenados desde cero para turco) en la documentación proporcionada. Los datos de rendimiento frente a alternativas no están disponibles.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo de investigación y no un asistente: inventa información y comete errores de cálculo.
- No ha recibido entrenamiento para rechazar peticiones dañinas, por lo que no debe exponerse sin filtros adicionales.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado únicamente en turco; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo elevado de alucinación en preguntas factuales; las citas `[n]` dependen de que el usuario proporcione las fuentes en el mensaje de sistema y no garantizan veracidad.
- La licencia Apache 2.0 no cubre el nombre AKIL, AKIL AI ni el logotipo; distribuir un modelo modificado o un servicio con esa marca requiere permiso escrito previo.
- Al distribuir el modelo debe conservarse el archivo `NOTICE`; las atribuciones de datos están en `ATTRIBUTION.md`.
- La verificación de la conversión se hizo en CPU Linux, no en Apple Silicon; el comportamiento en Mac no está validado por el autor.
- La cuantización a 4 bits degrada notablemente la fidelidad (74,6 % de coincidencia top-1) y el autor decidió no publicarla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ertugrul1611/AKIL-2.0-107M-MLX-bf16
- Modelo base: https://huggingface.co/Ertugrul1611/AKIL-2.0-107M
- Versión 8 bits: https://huggingface.co/Ertugrul1611/AKIL-2.0-107M-MLX-8bit
