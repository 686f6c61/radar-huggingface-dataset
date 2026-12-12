# Hunterx/Swift-Qwen4-35B-A3B-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Basalt es una conversión no oficial del modelo ukisai/Swift-Qwen4-35B-A3B a un paquete `.basalt`, el formato propietario del motor de inferencia Basalt. Lo publica el usuario Hunterx y no modifica los pesos del modelo original más allá del cambio de formato y la cuantización. Todo el crédito del modelo base corresponde a ukisai y al equipo de Qwen.

El modelo de partida es un Qwen4 de 35B parámetros totales con arquitectura MoE (3B activos, a juzgar por el sufijo A3B) e incluye un codificador de visión, según se deduce de la presencia del vision encoder en el paquete. La conversión emplea cuantización NVFP4 para los expertos, int8 para las capas densas y la cabeza, y fp8 para el módulo de atención, además de incorporar un drafter integrado para decodificación especulativa.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización para un motor concreto, sin model card técnica propia del modelo base, sin benchmarks publicados y sin datos de idiomas. Es útil para quien ya use Basalt y quiera ejecutar un Qwen4 MoE de 35B en una GPU de consumo, pero no aporta información sobre el entrenamiento o las capacidades intrínsecas del modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (sufijo A3B indica 3B parámetros activos); incluye vision encoder |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible (se menciona una prueba con prompt de 250K tokens, sin confirmar contexto máximo) |
| Tipos de cuantizacion | Expertos NVFP4, capas densas int8, cabeza int8, atención fp8; empaquetado `.basalt` de 34,4 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (un único archivo `Swift-Qwen4-35B-A3B-NVFP4.basalt`) |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base. Se sabe que el modelo original (ukisai/Swift-Qwen4-35B-A3B) es un Qwen4 con mezcla de expertos de 35B totales y 3B activos, e incluye un codificador de visión. No se detallan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La conversión a Basalt se realizó con la versión v0.7.2 de `convert.py`, partiendo de la revisión 18f70199 de los pesos Swift en BF16 y siguiendo la receta Qwen4 de Basalt en los pasos 2 a 5, con las opciones `--ple-q iq4_nl`, `--dense-i8 only`, `--head-i8 --hc-fp8 --drafter` y `--one-copy`. El paso 1 (estadísticas de expertos) se omitió, por lo que el paquete es "uncalibrated": las escalas de los expertos son ajustes por mínimos cuadrados. Según la documentación de Basalt, esto produce una calidad ligeramente inferior a un paquete calibrado (KLD ~0,104 frente a ~0,097; acuerdo top-1 del 91,4% frente al 91,9% en Qwen4 base). El paquete incluye un drafter para decodificación especulativa: RadixArk/Qwen4-35B-A3B-Dflash2 (Apache-2.0).

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen4, sin detalles publicados en esta conversión.
- Procesamiento de visión: el paquete incluye el vision encoder, por lo que se espera soporte de entrada de imágenes.
- Decodificación especulativa: drafter integrado (Dflash2) para acelerar la generación.
- Tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con 34,4 GB en NVFP4, el paquete está pensado para ejecutarse en una sola RTX 5090 (32 GB) según las pruebas del autor, lo que permite desplegar un MoE de 35B en hardware de gama alta de escritorio.
- Procesamiento de documentos largos: el autor reporta la lectura de un prompt de 250K tokens en menos de 10 segundos, adecuado para resumir o consultar corpus extensos en una sola pasada.
- Generación de alto throughput: con 550–950 tok/s en decodificación, encaja en escenarios de generación masiva por lotes donde la latencia por token importa.
- Transcripción y análisis de imágenes: al incluir vision encoder, puede emplearse en pipelines que combinen texto e imagen, como extracción de datos de capturas o análisis de documentos escaneados.
- Prototipado con Basalt: útil para equipos que ya usan el motor Basalt y quieren evaluar un Qwen4 MoE sin convertir los pesos ellos mismos.
- Experimentación con decodificación especulativa: sirve como banco de pruebas del drafter Dflash2 integrado en un paquete listo para servir con `basalt serve`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es empírico y del autor: en una RTX 5090 (32 GB), ~550–950 tok/s en decodificación y lectura de un prompt de 250K tokens en menos de 10 segundos.

## Requisitos de hardware

- VRAM estimada: ~34,4 GB solo para los pesos; se necesita margen adicional para KV cache y activaciones, por lo que 32 GB es el mínimo práctico reportado por el autor con una RTX 5090.
- GPU recomendadas: RTX 5090 (32 GB) validada por el autor; GPUs profesionales con 40–80 GB (A100 40/80 GB, H100) dan más holgura para contextos largos.
- GPU de consumo: cabe en RTX 5090; en GPUs de 24 GB (RTX 4090, 3090) no cabe el paquete completo sin offloading.
- Despliegue: exclusivamente mediante el motor Basalt (`basalt serve --model Swift-Qwen4-35B-A3B-NVFP4.basalt`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Parámetros de muestreo probados: temperature 0.1, top-k 20, top-p 0.95; el modelo original recomienda temperature 1.0, top-k 20, top-p 0.95.
- Latencia y throughput: ~550–950 tok/s de decodificación en RTX 5090 según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | `.basalt` NVFP4 | Apache-2.0 | Conversión no oficial, solo motor Basalt |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors BF16 | no disponible | Modelo base del que deriva esta conversión |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Apache-2.0 | Drafter de decodificación especulativa incluido en el paquete |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no la respalda ukisai ni el equipo de Qwen; los posibles fallos de calidad son atribuibles al proceso de conversión.
- Paquete sin calibrar: al omitir el paso de estadísticas de expertos, la calidad es ligeramente inferior a la de un paquete calibrado (KLD ~0,104 frente a ~0,097; top-1 91,4% frente a 91,9%).
- Dependencia de un motor concreto: solo funciona con Basalt, lo que limita la portabilidad y ata el despliegue a ese ecosistema.
- Sin datos de benchmarks, idiomas ni evaluación de sesgos: no hay evidencia publicada para validar calidad, multilingüismo o alucinación.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones específicas en esta conversión.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del drafter por separado.
- Reproducibilidad: el autor advierte de un problema en el repositorio Swift (shard 11 dividido en dos archivos) que obliga a fusionarlos antes de reconvertir.

## Enlaces

- [Hugging Face: Hunterx/Swift-Qwen4-35B-A3B-Basalt](https://huggingface.co/Hunterx/Swift-Qwen4-35B-A3B-Basalt)
- [Modelo base: ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Drafter: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Motor de inferencia Basalt](https://github.com/jesdga95/basalt)
