# mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF

## Resumen

`mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por el usuario mradermacher a partir del modelo base `Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster`. No es un modelo entrenado desde cero, sino una conversión a formatos GGUF de precisión reducida (Q2 a F16) pensada para ejecución local con llama.cpp y derivados.

El modelo subyacente tiene 7.463.013.674 parámetros según los metadatos del Hub y pertenece a la familia Gemma 4 (variante E4B), con ajustes de fine-tuning orientados a rol de Game Master de RPG y a eliminar los filtros de contenido del modelo original (etiqueta "Uncensored"). El repositorio ocupa 45,0 GB y contiene el conjunto completo de cuantizaciones, lo que permite elegir el equilibrio entre calidad y requisitos de memoria.

La relevancia de este repositorio es práctica: ofrece variantes listas para usar en entornos con GPU de consumo o CPU, con el mismo pipeline de conversión que mradermacher aplica habitualmente. No obstante, la información pública disponible es muy escasa (sin model card detallada, sin licencia declarada y sin resultados de benchmarks), por lo que cualquier evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, variante E4B; transformer según la familia, no confirmado en la información) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base, no incluido en este repo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 en la variante E4B y su recuento de 7.463.013.674 parámetros. La model card del repositorio GGUF no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El nombre del modelo indica que se trata de un fine-tuning derivado de un modelo Gemma 4 E4B con modificaciones orientadas a dos objetivos: la eliminación de restricciones de contenido ("Uncensored") y el ajuste como Game Master de juegos de rol ("RPG-GameMaster"). El sufijo "Epigon-Delphinus-Delta" sugiere una cadena de fusiones o fine-tunings sucesivos, pero no hay documentación que confirme la metodología exacta.

El repositorio en sí es una conversión de pesos a GGUF mediante el pipeline de mradermacher, con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf` según los metadatos. No se indica si se aplicó una matriz de calibración específica para las cuantizaciones IQ4_XS o K-quants.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta `conversational` en el Hub).
- Ajuste específico como Game Master de RPG: narración, gestión de reglas, descripción de escenas y control de personajes no jugadores.
- Modo "uncensored": el fine-tuning elimina los filtros de contenido del modelo base, lo que permite generar contenido que el modelo original rechazaría.
- Compatibilidad con endpoints compatibles con la API de OpenAI (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas y multilingüismo: no disponibles en la información proporcionada; dependen del modelo base Gemma 4 E4B, pero no se documentan aquí.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Motor de narración para partidas de rol por texto: el modelo puede generar descripciones de escenas, diálogos de PNJ y resolución narrativa de acciones de los jugadores en sesiones multi-turno, aprovechando su ajuste específico como Game Master.
- Asistente de mesa para Dungeon Master: ayuda a improvisar tramas, generar encuentros y mantener coherencia de mundo en campañas largas, con la ventaja de que el modo "uncensored" permite contenido adulto o violento sin rechazos.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa interactiva donde el modelo base Gemma rechazaría ciertos temas; útil para autores que necesitan libertad creativa.
- Despliegue local en equipos de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU con 6-8 GB de VRAM o en CPU con llama.cpp, ideal para prototipos sin acceso a la nube.
- Integración en pipelines de chat compatibles con OpenAI: la etiqueta `endpoints_compatible` permite conectarlo a clientes que esperan la API de OpenAI (por ejemplo, interfaces de chat o frameworks de agentes) mediante servidores como llama.cpp server o vLLM.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes (de Q2_K a F16), lo que permite medir la degradación de calidad frente al modelo base en tareas de narración y diálogo.
- Fine-tuning adicional sobre el modelo base: al estar disponible el modelo original en safetensors, se puede partir de él para nuevos ajustes y usar estas cuantizaciones solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7.463 millones de parámetros):
  - F16: aproximadamente 15 GB.
  - Q8_0: aproximadamente 8 GB.
  - Q6_K: aproximadamente 6,5 GB.
  - Q5_K_M: aproximadamente 5,5 GB.
  - Q4_K_M: aproximadamente 4,5 GB.
  - Q3_K_M: aproximadamente 3,5 GB.
  - Q2_K: aproximadamente 2,8 GB.
  - IQ4_XS: aproximadamente 4,2 GB.
- GPU recomendadas: A100, H100 o L40S para F16 y Q8_0; RTX 4090, RTX 4080 o RTX 3090 para Q5_K_M y Q4_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_S y Q3_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M hacia abajo en GPUs con 6-8 GB de VRAM; las variantes Q2_K y Q3_K_S pueden ejecutarse incluso en GPUs de 4 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui y servidores compatibles con la API de OpenAI (llama.cpp server). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: no hay benchmarks publicados, ni licencia declarada, ni documentación del modelo base. A modo orientativo, se compara con otros modelos de tamaño similar (7-8B) en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-Uncensored-...-GGUF (este) | 7,46B | no disponible | no disponible | GGUF | Fine-tuning RPG Game Master, uncensored |
| Llama 3.1 8B Instruct (GGUF) | 8,03B | 128K | Llama 3.1 Community | GGUF | Referencia generalista, ampliamente evaluada |
| Mistral 7B Instruct v0.3 (GGUF) | 7,24B | 32K | Apache 2.0 | GGUF | Licencia permisiva, benchmarks públicos |
| Qwen2.5 7B Instruct (GGUF) | 7,62B | 128K | Apache 2.0 | GGUF | Buen rendimiento en código y multilingüismo |

La comparación de rendimiento no es posible sin datos de benchmarks; las diferencias principales son la licencia (no declarada aquí frente a Apache 2.0 o Llama Community) y el ajuste específico a rol de Game Master.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo base ni de las cuantizaciones, lo que impide confirmar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo original `Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster` antes de usarlo en producción.
- Modo "uncensored": el fine-tuning elimina los filtros de seguridad del modelo base, lo que incrementa el riesgo de generar contenido ofensivo, ilegal o dañino. No es adecuado para aplicaciones orientadas al público general sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; los modelos de 7B con fine-tuning agresivo suelen degradar su capacidad de seguir instrucciones y de mantener coherencia factual.
- Idiomas soportados no documentados: se desconoce si el fine-tuning preserva el multilingüismo del modelo base Gemma 4.
- Longitud de contexto no documentada: no se puede confirmar si el ajuste mantiene la ventana de contexto original de Gemma 4.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa de la calidad de las cuantizaciones.
- Cuantizaciones Q2_K y Q3_K_S: la degradación de calidad en modelos de 7B es significativa; se recomienda Q4_K_M o superior para tareas de narración coherente.
- Sin model card detallada: no hay información sobre el dataset de entrenamiento, la metodología de fine-tuning ni posibles sesgos introducidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Perfil del autor: https://huggingface.co/mradermacher
- llama.cpp (motor de inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
