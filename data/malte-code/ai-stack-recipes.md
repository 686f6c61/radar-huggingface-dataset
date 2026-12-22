# Malte-Code/ai-stack-recipes

## Resumen

`Malte-Code/ai-stack-recipes` no es un modelo de lenguaje, sino un repositorio de catálogo que recopila configuraciones ajustadas (recipes) para instalar modelos en el NVIDIA DGX Spark, un equipo de sobremesa con GPU GB10. El repositorio contiene únicamente un fichero `catalog.json` que referencia, para cada receta, el repositorio donde reside y el SHA-256 de sus ficheros, sin pesos ni código propio.

Su relevancia es operativa: sirve como índice reproducible de configuraciones de inferencia (motor, parámetros y rendimiento medido en tokens por segundo) para modelos como Swift Qwen4 35B-A3B con motor Basalt y Swift 1.5 (Qwen3.8 Flash-Next) con vLLM. Es útil para quien despliega en DGX Spark y necesita saber qué combinación de modelo y motor ofrece mejor rendimiento en ese hardware concreto.

La herramienta que consume este catálogo, ai-stack, es privada y no está publicada; sin ella, las recetas referenciadas funcionan como documentación de referencia de los ajustes empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de catálogo, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

El repositorio no implementa ni entrena ningún modelo. Su función es almacenar `catalog.json`, una lista de recetas donde cada entrada indica el repositorio de la receta, un commit fijo y el hash SHA-256 de sus ficheros, lo que permite verificar integridad y reproducibilidad de las configuraciones.

Las recetas referenciadas apuntan a modelos y motores de inferencia concretos para DGX Spark (GB10): Swift Qwen4 35B-A3B sobre Basalt y Swift 1.5 (Qwen3.8 Flash-Next) sobre vLLM. No se detalla en la información disponible información sobre arquitectura interna, datos de entrenamiento, RLHF/DPO ni innovaciones técnicas de esos modelos.

## Capacidades

- Catálogo reproducible de configuraciones de inferencia para NVIDIA DGX Spark (GB10).
- Referencia a recetas con motor y ajustes concretos: Basalt para Swift Qwen4 35B-A3B y vLLM para Swift 1.5 (Qwen3.8 Flash-Next).
- Verificación de integridad mediante SHA-256 de los ficheros de cada receta.
- Fijado de versiones por commit, lo que permite reproducir exactamente una configuración.
- No incluye pesos, código de inferencia ni pipeline de Hugging Face.
- No dispone de capacidades de generación de texto, visión, tool calling ni agentes por sí mismo.

## Casos de uso

- Despliegue en DGX Spark: consultar el catálogo para elegir qué receta instalar según el motor deseado (Basalt o vLLM) y el rendimiento medido en tokens por segundo.
- Auditoría de configuraciones: usar los hashes SHA-256 y los commits fijados para verificar que los ficheros de una receta no han cambiado antes de desplegarla.
- Benchmarking comparativo de motores: las cifras publicadas (86,5 / 295 tokens/s para Basalt y 35,9 / 104 tokens/s para vLLM, con 1 y 8 peticiones) permiten comparar velocidad de motores sobre el mismo hardware, aunque los modelos difieren y la comparación es de velocidad, no de calidad.
- Reproducción de entornos: fijar versiones de receta para reconstruir un entorno de inferencia idéntico en otra máquina DGX Spark.
- Documentación interna de ajustes: servir como referencia de parámetros de configuración cuando no se dispone de ai-stack, que es privado.
- Integración en pipelines de aprovisionamiento: consumir `catalog.json` desde scripts de instalación para resolver qué repositorio y commit descargar.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card, medidos en un DGX Spark con prompts sintéticos de 8k tokens (el total corresponde a 8 peticiones):

| Receta | Modelo | Motor | Tokens/s, 1 petición | Tokens/s, 8 peticiones |
|---|---|---|---:|---:|
| swift-qwen4-basalt | Swift Qwen4 35B-A3B | Basalt | 86,5 | 295 |
| swift-1.5-vllm | Swift 1.5 (Qwen3.8 Flash-Next) | vLLM | 35,9 | 104 |

El autor advierte de que los modelos son distintos, por lo que la tabla compara velocidad y no calidad. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NVIDIA DGX Spark con GPU GB10.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: DGX Spark (GB10); no se indican otras GPU compatibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motores Basalt y vLLM según la receta; no se mencionan llama.cpp, Ollama ni TGI.
- Rendimiento medido: entre 35,9 y 86,5 tokens/s con una petición, y entre 104 y 295 tokens/s con ocho peticiones, según receta y motor, con prompts sintéticos de 8k tokens.
- Latencia: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio es un catálogo de recetas y no un modelo, por lo que no hay modelos comparables de la misma categoría en la información proporcionada. La única comparación interna posible es entre las dos recetas listadas, que emplean modelos y motores distintos:

| Receta | Modelo | Motor | Tokens/s (1 / 8 peticiones) | Licencia |
|---|---|---|---:|---|
| swift-qwen4-basalt | Swift Qwen4 35B-A3B | Basalt | 86,5 / 295 | no disponible para la receta |
| swift-1.5-vllm | Swift 1.5 (Qwen3.8 Flash-Next) | vLLM | 35,9 / 104 | no disponible para la receta |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni código, solo `catalog.json` con referencias y hashes.
- La herramienta ai-stack que consume el catálogo es privada y no está publicada; sin ella, las recetas solo sirven como referencia de ajustes.
- Las cifras de rendimiento comparan modelos distintos, por lo que no son una comparación de calidad.
- Las mediciones se realizaron con prompts sintéticos de 8k tokens en un único DGX Spark; no hay datos de otras cargas, contextos mayores ni hardware distinto.
- No se especifican sesgos, riesgo de alucinación ni limitaciones de idioma porque el repositorio no ejecuta inferencia.
- La licencia Apache 2.0 cubre el repositorio de catálogo; las licencias de los modelos y recetas referenciados no están indicadas en la información disponible y deben verificarse en cada repositorio enlazado.
- Los commits fijados y los hashes SHA-256 implican que cualquier cambio en una receta requiere actualizar el catálogo; no hay mecanismo de actualización automática descrito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Malte-Code/ai-stack-recipes
- Receta swift-qwen4-basalt: https://huggingface.co/Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe
- Receta swift-1.5-vllm: https://huggingface.co/Malte-Code/Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe
