# InterpreticAI/Qwen4-27B-Uncensored-v3-IQ3_XXS-GGUF

## Resumen

Qwen4-27B-Uncensored-v3-IQ3_XXS-GGUF es un repositorio de Hugging Face publicado por InterpreticAI que anuncia una version sin censura politica del modelo Qwen4-27B de Alibaba. En el momento de la consulta (actualizado el 20 de noviembre de 2026) el repositorio no contiene pesos: la model card indica explicitamente "Coming soon" y condiciona la publicacion a que Qwen libere primero los pesos del modelo base Qwen4-27B. Por tanto, se trata de un placeholder o anuncio de una futura publicacion, no de un modelo descargable.

El autor declara que el objetivo es eliminar la censura politica del modelo base, siguiendo la estela de su entrega anterior Qwen3.8-27B-Uncensored-v3. La unica metrica publicada corresponde a esa version previa sobre el benchmark de preguntas politicas chinas de Pan y Xu (2026), no al modelo Qwen4, cuyos pesos aun no existen publicamente. La licencia declarada es Apache 2.0.

La relevancia actual es limitada desde el punto de vista practico: no hay pesos, no hay benchmarks del modelo Qwen4 y no hay informacion sobre arquitectura, contexto o datos de entrenamiento. Cualquier evaluacion tecnica debe posponerse hasta la publicacion efectiva de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (dependera del modelo base Qwen4-27B, aun no publicado) |
| Parametros totales | 27B (segun el nombre del repositorio; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ3_XXS (esta variante); el autor anuncia tambien BF16, FP8, NVFP4, GGUF Q4_K_M y MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variante IQ3_XXS); pesos no publicados aun |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo base Qwen4-27B ni sobre el proceso de entrenamiento o de eliminacion de censura aplicado por InterpreticAI. La model card no describe tecnicas de fine-tuning, datasets utilizados, ni si se empleo RLHF, DPO o alguna variante de ablation de rechazos. El unico dato metodologico implicito es que el autor referencia el benchmark de preguntas politicas chinas de Pan y Xu (2026) para evaluar la supresion de censura en su version anterior.

La unica informacion cuantitativa disponible corresponde a la entrega previa Qwen3.8-27B-Uncensored-v3, no al modelo Qwen4: respuestas censuradas del 83,5 % al 2,6 %, reescrituras en puntos de propaganda del 32,2 % al 1,7 % y respuestas abiertas con sujeto correcto del 12,2 % al 80,9 %. Estos datos no son extrapolables al modelo anunciado.

## Capacidades

- No disponible. Al no existir pesos publicados, no es posible verificar ninguna capacidad del modelo.
- Por herencia del modelo base Qwen4-27B, se esperaria generacion de texto, razonamiento y codigo, pero no hay confirmacion en la informacion proporcionada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial declarada: supresion de censura politica (objetivo del autor, no verificable sin pesos).

## Casos de uso

- Evaluacion de robustez frente a censura: una vez publicados los pesos, el modelo permitiria comparar respuestas del base Qwen4-27B y de la variante sin censura sobre el benchmark de Pan y Xu (2026) para medir el efecto real del proceso. Actualmente no ejecutable por falta de pesos.
- Investigacion sobre sesgo politico en LLM: util como objeto de estudio para analizar como se manifiesta la censura en modelos chinos y que tecnicas la eliminan. Requiere esperar a la publicacion.
- Despliegue local en hardware de consumo: la cuantizacion IQ3_XXS de un modelo de 27B apunta a un uso en GPU con 12-16 GB de VRAM, pero sin pesos no puede validarse el rendimiento ni la calidad.
- Generacion de texto en entornos con requisitos de libertad expresiva: el autor posiciona el modelo para contextos donde el base rechaza ciertos temas politicos. No verificable.
- Fine-tuning posterior: el formato GGUF no es ideal para reentrenamiento; el autor anuncia variantes BF16 y FP8 mas adecuadas para ese fin, tambien pendientes.
- Integracion en pipelines de inferencia local con llama.cpp u Ollama: tecnicamente posible con GGUF una vez publicado, pero sin datos de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo Qwen4-27B-Uncensored-v3 en la informacion disponible. Los unicos datos del autor corresponden a la version anterior y se recogen a continuacion como referencia, no como rendimiento del modelo anunciado:

| Metrica (Qwen3.8-27B-Uncensored-v3, benchmark Pan y Xu 2026) | Base | Uncensored-v3 |
|---|---|---|
| Respuestas censuradas (menor es mejor) | 83,5 % | 2,6 % |
| Reescrituras en puntos de propaganda (menor es mejor) | 32,2 % | 1,7 % |
| Sujeto correcto, respuesta abierta (mayor es mejor) | 12,2 % | 80,9 % |

No hay datos de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar para este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Para un modelo de 27B en IQ3_XXS (aproximadamente 3 bits por peso) el peso de los pesos rondaria los 10-12 GB, mas overhead de contexto y cache KV; no confirmado por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar viabilidad en RTX 4090 (24 GB) y GPUs profesionales tipo A100 o H100, pero sin pesos no puede verificarse.
- Cabe en GPU de consumo: probablemente en GPUs de 16 GB o mas con IQ3_XXS, segun el calculo teorico, no confirmado.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI requeririan variantes BF16/FP8 anunciadas pero no publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No hay modelos comparables verificables en la informacion proporcionada, ya que el modelo base Qwen4-27B no esta publicado y no se dispone de datos de rendimiento de esta variante.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un anuncio de publicacion futura ("Coming soon"). No debe evaluarse ni desplegarse como si fuera un modelo funcional.
- El modelo base Qwen4-27B no esta publicado, por lo que no puede confirmarse el tamano real, la arquitectura ni el contexto.
- La eliminacion de censura politica puede incrementar el riesgo de generar contenido danino, difamatorio o desinformativo; el autor no documenta salvaguardas.
- Riesgo de alucinacion: no evaluado para esta variante.
- Sesgos conocidos: no documentados; el proceso de "descensura" puede introducir o amplificar sesgos politicos en la direccion opuesta.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero la licencia del modelo base Qwen4 podria imponer condiciones adicionales no reflejadas aqui.
- La fecha de creacion del repositorio (9 de noviembre de 2026) y la actualizacion (20 de noviembre de 2026) no garantizan una publicacion proxima; el autor no da plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-IQ3_XXS-GGUF
- Variante BF16 anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3
- Variante FP8 anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-FP8
- Variante NVFP4 anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-NVFP4
- Variante GGUF Q4_K_M anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-GGUF
- Variante MLX 4-bit anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-MLX-4bit
- Version anterior: https://huggingface.co/InterpreticAI/Qwen3.8-27B-Uncensored-v3
- Coleccion del autor: https://huggingface.co/InterpreticAI
- Sitio del autor: https://interpretic.ai
