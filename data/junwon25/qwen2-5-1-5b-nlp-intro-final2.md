# junwon25/qwen2.5-1.5b-nlp-intro-final2

## Resumen

`junwon25/qwen2.5-1.5b-nlp-intro-final2` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario junwon25 como proyecto de fin de asignatura de Introduccion al Procesamiento de Lenguaje Natural. Se trata de un modelo derivado de la familia Qwen2.5 en su variante Instruct de 1.500 millones de parametros, adaptado al idioma coreano mediante LoRA (Low-Rank Adaptation) y posteriormente fusionado con los pesos base.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 y su licencia Apache 2.0, pero su proposito es academico y experimental, no un lanzamiento de produccion. Su relevancia es limitada: se trata de un ejercicio de clase con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util como ejemplo de fine-tuning eficiente con LoRA sobre modelos pequenos y como punto de partida para experimentos en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (aproximado, segun modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko); el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (probablemente safetensors, no confirmado) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo de ajuste | LoRA + fusion de pesos |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de aproximadamente 1.500 millones de parametros. Sobre esta base se aplico un ajuste fino con LoRA, una tecnica de parametrizacion eficiente que congela los pesos originales e introduce matrices de bajo rango entrenables en las capas de atencion y proyeccion. Posteriormente, los adaptadores LoRA se fusionaron con los pesos base para producir un modelo unico con pesos completos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. La model card solo indica que se trata de un proyecto de fin de curso de Introduccion al NLP y que el ajuste se realizo con LoRA sobre Qwen2.5-1.5B-Instruct, con el coreano como idioma objetivo.

## Capacidades

- Generacion de texto en coreano (idioma declarado en la model card).
- Hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct: razonamiento basico, generacion de codigo, matematicas elementales y comprension lectora.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible, aunque el modelo base lo soporta.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este ajuste.
- Capacidades multilingues: limitadas al coreano segun los tags; el modelo base soporta varios idiomas, pero el ajuste puede haber degradado el rendimiento en otros.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado academico de fine-tuning con LoRA: sirve como referencia para estudiantes que quieran reproducir un pipeline de ajuste eficiente sobre un modelo pequeno en coreano.
- Experimentos de NLP en coreano: util para tareas basicas de generacion y clasificacion de texto en coreano dentro de un entorno de investigacion.
- Generacion de texto en coreano para pruebas de concepto: el modelo puede producir respuestas conversacionales en coreano para demos internas, aunque sin garantias de calidad.
- Evaluacion comparativa de tecnicas de ajuste: permite comparar el efecto de LoRA frente a otros metodos sobre el mismo modelo base.
- Docencia y formacion: ejemplo practico de como publicar un modelo ajustado en Hugging Face con licencia Apache 2.0.
- Base para futuros ajustes: al estar fusionado, puede servir como punto de partida para nuevos fine-tunings en coreano.
- No se recomienda su uso en produccion ni en aplicaciones criticas dado el caracter academico y la ausencia de evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3-4 GB (1.500 millones de parametros a 2 bytes por parametro, mas overhead).
- VRAM estimada en cuantizacion 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, RTX 4090) o 2 GB para cuantizacion 4 bits.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers (si los pesos estan en safetensors; no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| junwon25/qwen2.5-1.5b-nlp-intro-final2 | ~1.500 M | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 tokens (segun documentacion de Qwen2.5) | Apache 2.0 | Hugging Face (ampliamente usado) |
| Qwen/Qwen2.5-1.5B | ~1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| Otros ajustes LoRA comunitarios de Qwen2.5-1.5B | ~1.500 M | Variable | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a variantes de la misma familia, ya que no se dispone de datos de rendimiento del ajuste. El modelo base Qwen2.5-1.5B-Instruct es la referencia natural y cuenta con documentacion y benchmarks publicados por Alibaba, mientras que este ajuste carece de evaluaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinacion: presente, como en cualquier modelo de 1.500 millones de parametros; sin evaluaciones que lo cuantifiquen.
- Limitaciones de contexto o idioma: el ajuste se declara solo en coreano; el rendimiento en otros idiomas puede haberse degradado respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter academico del ajuste y la falta de evaluaciones desaconsejan su uso en produccion.
- Caveats para produccion: cero descargas y cero likes en Hugging Face, sin benchmarks, sin documentacion tecnica detallada y sin pipeline declarado. No se recomienda su despliegue en entornos productivos.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que impide evaluar riesgos de contaminacion o sesgos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/junwon25/qwen2.5-1.5b-nlp-intro-final2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Qwen2.5 (referencia): https://github.com/QwenLM/Qwen2.5
