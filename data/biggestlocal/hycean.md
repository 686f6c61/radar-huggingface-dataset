# biggestlocal/hycean

## Resumen

Hycean 12B es un ajuste fino del modelo `unsloth/gemma-4-12b-it` presentado por el usuario `biggestlocal` en Hugging Face. Se define como un agente autónomo de razonamiento y ejecución de código pensado para funcionar en dispositivo (on-device), con un bucle obligatorio de verificación de código y reparación de errores. El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para 14 idiomas, entre ellos el castellano.

La propuesta técnica combina una fase de destilación de trazas de razonamiento de varios modelos docentes, un ajuste supervisado con QLoRA (`r=32`, `lora_alpha=64`) y una fase de aprendizaje por refuerzo con GRPO mediante seis funciones de recompensa verificables. El objetivo declarado es que el modelo escriba código, lo ejecute mediante la herramienta `execute_code`, detecte fallos y itere hasta validar el resultado, además de invocar `web_search` con citas cuando falte información.

El modelo base se anuncia como Gemma 4 12B con ventana de contexto de 128K, aunque el repositorio publica un único artefacto GGUF de aproximadamente 16,2 GB. Existe una discrepancia notable entre el nombre comercial (12B) y el recuento real de parámetros en safetensors del repositorio (1.543.714.304, es decir, unos 1,54 mil millones), que conviene tener en cuenta antes de evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `unsloth/gemma-4-12b-it`); detalles internos no disponibles |
| Parametros totales | 1.543.714.304 según safetensors del repositorio; la model card anuncia 12B (discrepancia no resuelta) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 128K según la model card |
| Tipos de cuantizacion | GGUF Q4_K_M (versión recomendada por el autor); no se listan otras |
| Idiomas soportados | tr, en, de, fr, es, ar, ru, zh, ja, ko, pt, hi, id, bn (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño del repo: 16,2 GB); no se publican safetensors del ajuste |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura del base `unsloth/gemma-4-12b-it`, un transformer decoder-only. No se detallan en la información disponible aspectos como el número de capas, la dimensión oculta, el mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. El entrenamiento se describe en tres fases: primero, destilación de trazas `` sin truncar y para citar resultados de `web_search` con marcadores `[1]`, `[2]`.

## Capacidades

- Generación de texto y razonamiento con trazas explícitas entre ``.
- Generación de código con ejecución y verificación en bucle mediante la herramienta `execute_code`.
- Reparación autónoma de errores: diagnóstico de la causa raíz y reescritura hasta que el código pasa la validación.
- Razonamiento matemático con recompensa de coincidencia exacta de resultado.
- Tool calling con al menos dos herramientas declaradas: `execute_code` y `web_search`.
- Búsqueda web con citación de fuentes en formato numérico.
- Comportamiento de agente multi-paso orientado a tareas de planificación larga.
- Soporte multilingüe en 14 idiomas, incluido el castellano, con recompensa específica de cumplimiento de restricciones idiomáticas.
- Orientación a despliegue on-device por su formato GGUF y su cuantización Q4_K_M.

## Casos de uso

- Agente de resolución de incidencias en CI/CD: el modelo puede recibir un fallo de test, proponer un parche, ejecutarlo en un entorno aislado con `execute_code` y reescribirlo hasta que pase, lo que encaja con su recompensa de verificación obligatoria.
- Asistente de análisis de datos en local: dado un fichero CSV o un dataframe, genera el script de pandas, lo ejecuta y corrige errores de tipos o de API sin intervención humana.
- Automatización de tareas de scraping y síntesis: combinación de `web_search` con citación para producir informes con referencias verificables en formato `[n]`.
- Tutor de matemáticas con verificación: el modelo resuelve el problema, comprueba numéricamente el resultado y explica el razonamiento paso a paso, adecuado para entornos educativos con requisitos de exactitud.
- Copiloto de código en el IDE con despliegue local: al caber en formato GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo sin GPU dedicada y sin enviar código a la nube.
- Atención al cliente multilingüe en 14 idiomas: útil para organizaciones con usuarios en turco, árabe, hindi, bengalí o coreano, con la ventaja de que el ajuste incluye recompensa explícita de cumplimiento idiomático.
- Generación de documentación técnica a partir de repositorios: con contexto de 128K declarado, puede ingerir varios ficheros y producir guías o resúmenes coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio publica un GGUF de 16,2 GB; con cuantización Q4_K_M el peso en memoria ronda los 9-10 GB, aunque no se especifica la correspondencia exacta entre el tamaño del repo y el del fichero cuantizado.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, una GPU con 12-16 GB de VRAM debería alojar la versión Q4_K_M con holgura; para contexto completo de 128K sería necesario evaluar la caché KV, no documentada.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super y RTX 4090, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hycean 12B | 1,54B (safetensors) / 12B (declarado) | 128K | Apache 2.0 | GGUF | Ajuste GRPO para agente con ejecución de código |
| Gemma 4 12B IT (`unsloth/gemma-4-12b-it`) | 12B (declarado) | no disponible | Gemma Terms | safetensors, GGUF | Modelo base; sin bucle de verificación ni tool calling específico |
| Qwen 2.5 Coder 7B Instruct | 7B | 128K | Apache 2.0 | safetensors, GGUF | Referencia en generación de código, sin ejecución autónoma |
| DeepSeek Coder V2 Lite Instruct | 16B MoE (2,4B activos) | 128K | DeepSeek License | safetensors | Alternativa MoE con buen rendimiento en código |

La comparación se ofrece como referencia de categoría; no se dispone de métricas del Hycean 12B que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Discrepancia de tamaño: el recuento real de parámetros en safetensors (1,54B) no coincide con el nombre comercial (12B). Verificar el artefacto antes de dimensionar hardware.
- El modelo base (`unsloth/gemma-4-12b-it`) se distribuye bajo los términos de Gemma, mientras que este ajuste declara Apache 2.0; conviene revisar la compatibilidad de licencias para uso comercial.
- Riesgo de alucinación en las citas de `web_search`: el modelo puede generar marcadores `[n]` sin fuente real si no se valida el resultado de la herramienta.
- El bucle de ejecución de código requiere un sandbox aislado; ejecutar código generado por el modelo sin contenedor es un riesgo de seguridad.
- No hay benchmarks publicados que respalden las capacidades declaradas de razonamiento, código o matemáticas.
- Solo se publica un GGUF Q4_K_M; no hay versiones en safetensors del ajuste ni cuantizaciones alternativas documentadas.
- El modelo tiene un único like y 2.277 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El soporte de 14 idiomas se declara por diseño del dataset, pero no se aportan evaluaciones por idioma; el rendimiento en castellano no está medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biggestlocal/hycean
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- TRL (GRPOTrainer): https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
