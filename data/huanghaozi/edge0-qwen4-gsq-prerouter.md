# huanghaozi/edge0-qwen4-gsq-prerouter

## Resumen

edge0-qwen4-gsq-prerouter es un componente experimental publicado por el usuario huanghaozi en Hugging Face. No se trata de un modelo de lenguaje independiente, sino de un predictor de expertos (expert prefetch heads) en formato F16 y GGUF pensado para el port comunitario Edge0 del modelo Qwen4 GSQ, orientado a ejecucion en CPU. Su funcion es anticipar la demanda de expertos en un modelo de mezcla de expertos (MoE) para permitir una carga especulativa; el router objetivo del modelo principal sigue siendo el que decide la ejecucion real.

El artefacto contiene 33 cabezas predictoras (capas 6 a 38, 512 unidades ocultas cada una) entrenadas sobre una mezcla reducida de trazas de CPU y muestras de profesor forzado en Vulkan procedentes de tool calling publico, resumenes en chino y text-to-SQL, con un total de 112 documentos de entrenamiento. El repositorio pesa aproximadamente 0,1 GB y los metadatos del Hub indican 69.206.016 parametros en los pesos completos.

Es relevante ahora porque ilustra una linea de trabajo poco habitual: optimizar la inferencia de modelos MoE en hardware de consumo mediante prediccion de enrutamiento en lugar de reentrenamiento. No obstante, su alcance es muy limitado, no incluye modelo base ni PLE, y el propio autor advierte que no es QAT y que una mayor cobertura de expertos no garantiza aceleracion. La licencia no esta declarada, lo que condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas predictoras de expertos (expert prefetch heads) sobre un modelo MoE Qwen4 GSQ; no es un transformer autonomo |
| Parametros totales | 69.206.016 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (pesos del predictor); el PLE probado usa Q8_0 |
| Idiomas soportados | zh, en |
| Licencia | no disponible |
| Formato de pesos | GGUF (predictor `qwen4-gsq-domain-v2.gguf`); requiere GGUF principal y PLE adicionales no incluidos |

## Arquitectura y entrenamiento

El componente es un conjunto de 33 cabezas predictoras asociadas a las capas 6 a 38 de un modelo Qwen4 GSQ con enrutamiento MoE. Cada cabeza opera con 512 unidades ocultas y su objetivo es predecir que expertos seran solicitados por el router en las siguientes etapas, de modo que el sistema pueda precargarlos de forma especulativa. La decision final de enrutamiento recae siempre en el router del modelo principal; el predictor solo informa la precarga.

El entrenamiento se realizo sobre 112 documentos que combinan trazas de ejecucion en CPU y muestras de profesor forzado en Vulkan, provenientes de tres datasets publicos: glaiveai/glaive-function-calling-v2 (tool calling), suolyer/lcsts (resumen en chino) y gretelai/synthetic_text_to_sql (text-to-SQL). El autor indica explicitamente que los pesos no son QAT (quantization-aware training) y que la cobertura es limitada. No se distribuyen benchmarks, trazas crudas ni ejemplos de entrenamiento. Se documentan hashes SHA256 para el GGUF principal requerido, el PLE Q8_0 probado y el propio predictor.

## Capacidades

- Prediccion de demanda de expertos para carga especulativa en un modelo MoE Qwen4 GSQ.
- Integracion con el port Edge0 para CPU mediante el script `tools/assets/qwen4_gsq.py`, con seleccion `experts=slots` y `routing=learned`.
- Soporte de escenarios de tool calling (dataset Glaive function calling), resumen en chino (LCSTS) y text-to-SQL (Gretel synthetic text-to-SQL) como dominios de entrenamiento.
- Idiomas de trabajo: chino y ingles.
- No genera texto, no razona de forma autonoma y no realiza tool calling por si mismo: es un modulo auxiliar de enrutamiento.
- No soporta vision, audio ni modos de pensamiento propios.

## Casos de uso

- Aceleracion de inferencia MoE en CPU: el predictor permite precargar expertos antes de que el router los solicite, reduciendo esperas de carga en el port Edge0 cuando se ejecuta con `routing=learned`.
- Investigacion sobre enrutamiento especulativo: sirve como banco de pruebas para estudiar la relacion entre acierto de prediccion y ganancia real de latencia en modelos MoE.
- Evaluacion de ports comunitarios: util para validar el pipeline Edge0 con el GGUF principal y el PLE Q8_0 documentados mediante sus hashes.
- Experimentos de tool calling en entornos con recursos limitados: las muestras de Glaive function calling permiten probar la precarga en flujos de llamadas a funciones.
- Procesamiento de texto en chino con resumen: el entrenamiento con LCSTS hace que el predictor tenga cobertura en cargas de resumen en chino, util para probar el comportamiento del enrutamiento en ese dominio.
- Generacion de SQL asistida en local: las muestras de text-to-SQL permiten evaluar la precarga en pipelines de consulta a bases de datos ejecutados en CPU.
- Docencia y divulgacion: ejemplo concreto de como se desacopla la prediccion de enrutamiento del modelo principal en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se distribuyen datos de benchmark, trazas crudas ni ejemplos de entrenamiento, y advierte que una mejor cobertura de expertos no garantiza una aceleracion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el predictor ocupa aproximadamente 0,1 GB en el repositorio, pero requiere ademas el GGUF principal y el PLE del modelo Qwen4 GSQ, cuyos tamanos no se detallan.
- GPU recomendadas: el componente esta disenado para el port CPU Edge0; las muestras de entrenamiento incluyen profesor forzado en Vulkan, por lo que se asume compatibilidad con GPUs con soporte Vulkan, sin modelos concretos especificados.
- Encaje en GPU de consumo: no disponible; depende del modelo principal y del PLE, no del predictor.
- Opciones de despliegue: script `tools/assets/qwen4_gsq.py` del repositorio Edge0 con `--prerouter qwen4-gsq-domain-v2.gguf`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no aporta mediciones y senala que la mejora no esta garantizada.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada predictores de expertos comparables de proposito general, y el artefacto no es equiparable a un modelo de lenguaje completo. Como referencia, el modelo objetivo es el Qwen4 GSQ en su port comunitario Edge0, pero no se aportan datos de parametros, contexto ni rendimiento de ese modelo.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: no genera texto ni puede usarse sin el modelo base y el PLE correspondientes, que no se incluyen en el repositorio.
- Entrenamiento muy reducido (112 documentos) y cobertura limitada; el propio autor advierte que un mayor recall de expertos no implica necesariamente aceleracion.
- Los pesos no son QAT, lo que puede afectar a la calidad de la prediccion en configuraciones cuantizadas distintas de las probadas.
- Licencia no declarada: no se puede asumir uso comercial permitido; ademas deben respetarse los terminos de los modelos y datasets subyacentes (Glaive, LCSTS, Gretel).
- Dependencia de hashes concretos: el GGUF principal, el PLE Q8_0 y el predictor tienen SHA256 especificos; usar otras versiones puede invalidar el comportamiento esperado.
- Riesgo de predicciones erroneas del router especulativo que degraden el rendimiento en lugar de mejorarlo.
- Idiomas limitados a chino e ingles; sin soporte documentado para castellano.
- Sin benchmarks publicos ni trazas de validacion, lo que impide estimar su beneficio en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huanghaozi/edge0-qwen4-gsq-prerouter
- Repositorio del port Edge0: https://github.com/huanghaozi/edge0-qwen4-gsq
- Dataset Glaive function calling: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset LCSTS: https://huggingface.co/datasets/suolyer/lcsts
- Dataset Gretel synthetic text-to-SQL: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
