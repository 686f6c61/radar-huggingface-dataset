# Chungulus/Qwen4-35B-A3B-Uncensored-JANG_4S

## Resumen

Qwen4-35B-A3B-Uncensored-JANG_4S es una cuantización en formato JANG_4S del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una conversión orientada al ecosistema MLX (Apple Silicon) que emplea el cuantizador JANG MSE con un tamaño de grupo base de 64, pensada para ejecutar un modelo de arquitectura MoE de la familia Qwen4 en hardware de Apple con requisitos de memoria reducidos respecto a los pesos originales.

El modelo base es una variante "uncensored" de Qwen4-35B-A3B, es decir, un modelo con las capas de alineación de seguridad relajadas o eliminadas por la comunidad. El identificador indica una arquitectura MoE con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones de parámetros activos por token (denominación A3B), aunque el recuento real de tensores en safetensors asciende a 56.823.261.843 parámetros, un dato que no coincide con la nomenclatura del nombre y que conviene tener en cuenta.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización MLX de un modelo multimodal (pipeline image-text-to-text); por otro, advierte de la naturaleza del modelo base sin censura, lo que condiciona su uso en producción. El repositorio no registra descargas ni likes en el momento de la consulta y la información publicada por el autor es mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parámetros totales | 56.823.261.843 (según safetensors); el nombre indica 35B-A3B |
| Parámetros activos | aproximadamente 3B según la denominación A3B (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | JANG_4S (JANG MSE, group size 64); cuantización de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) identificado en los tags como qwen4_moe, perteneciente a la familia Qwen4. La nomenclatura 35B-A3B sugiere 35.000 millones de parámetros totales con unos 3.000 millones activos por token, si bien el inventario de tensores del repositorio arroja 56.823.261.843 parámetros, discrepancia que el autor no aclara. El modelo es multimodal, con pipeline image-text-to-text, lo que implica un codificador visual acoplado al decodificador de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. El autor solo documenta el proceso de cuantización: conversión JANG_4S mediante el cuantizador JANG MSE con tamaño de grupo 64, a partir de la revisión 5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored. Se verificaron la configuración, el inventario de tensores y las sumas de comprobación de la subida.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text), con entrada visual y salida textual.
- Razonamiento y generación de código, heredados del modelo base Qwen4 (no verificados en esta cuantización).
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling y function calling: no documentado.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Comportamiento sin censura: el modelo base relaja los filtros de seguridad, lo que afecta a la naturaleza de las respuestas generadas.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización JANG_4S permiten ejecutar un MoE de gran tamaño en equipos con memoria unificada, usando mlx-vlm para generación multimodal.
- Prototipado de asistentes conversacionales multimodales: útil para experimentar con entrada de imágenes y diálogo en entornos de desarrollo sobre macOS.
- Investigación sobre cuantización: sirve como caso de estudio para evaluar la degradación de calidad del cuantizador JANG MSE con group size 64 frente a los pesos originales.
- Análisis de contenido sin restricciones: escenarios de investigación que requieren respuestas no filtradas, siempre con revisión humana y dentro de marcos éticos y legales.
- Evaluación comparativa de variantes "uncensored": permite contrastar el comportamiento del modelo base frente a su versión alineada en tareas de clasificación y generación.
- Despliegue experimental en pipelines de visión-lenguaje: descripción de imágenes, respuesta a preguntas visuales y tareas de captioning en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 32,9 GB, por lo que se necesita al menos esa cantidad de memoria libre; en la práctica, entre 36 y 40 GB para margen de contexto y caché KV.
- Hardware objetivo: Apple Silicon con memoria unificada de 48 GB o superior (M2 Pro/Max, M3 Max, M4 Pro/Max); en equipos de 32 GB el modelo no cabe con holgura.
- GPU NVIDIA: no es el objetivo de esta cuantización MLX; para CUDA habría que usar los pesos originales o una cuantización GGUF/AWQ equivalente.
- Opciones de despliegue: MLX-VLM con soporte Qwen4, mediante `python -m mlx_vlm.generate --model Chungulus/Qwen4-35B-A3B-Uncensored-JANG_4S --trust-remote-code`.
- Latencia y throughput: no disponibles; dependerán del chip Apple y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-Uncensored-JANG_4S | 56,8B (safetensors); 35B-A3B nominal | no disponible | safetensors MLX (JANG_4S) | apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B nominal | no disponible | safetensors | no disponible | Hugging Face |
| Qwen4-35B-A3B (modelo base oficial) | 35B-A3B nominal | no disponible | safetensors, GGUF | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored": no incorpora los filtros de seguridad habituales, por lo que puede generar contenido ofensivo, ilegal o dañino. No es apto para aplicaciones de cara al público sin moderación adicional.
- Discrepancia entre el nombre (35B-A3B) y el recuento real de parámetros en safetensors (56,8B): conviene verificar la arquitectura antes de dimensionar el hardware.
- La cuantización JANG_4S de 4 bits puede degradar la calidad respecto a los pesos originales, especialmente en tareas de razonamiento y código.
- No hay información sobre idiomas soportados ni sobre el rendimiento multilingüe.
- No se documentan capacidades de tool calling ni modo de razonamiento extendido; no deben asumirse.
- El repositorio no registra descargas ni likes, y la documentación del autor es mínima: el soporte y el mantenimiento no están garantizados.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de alineación de seguridad traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- Requiere `--trust-remote-code` en MLX-VLM, lo que implica ejecutar código del repositorio; conviene auditar los ficheros antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-JANG_4S
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
