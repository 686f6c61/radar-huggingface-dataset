# HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF

## Resumen

HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B, un transformer Mixture-of-Experts (MoE) del que se derivan esta variante compacta para ejecucion local. La ficha corresponde a un unico archivo de pesos de 32,1 GB (29,91 GiB) pensado para hardware de consumo con 16 GB de VRAM y aproximadamente 32 GB de memoria del sistema, manteniendo parte de los expertos en CPU mediante el soporte `--cpu-moe` de llama.cpp.

La relevancia de esta publicacion radica en que comprime el modelo base (55.518.065.792 parametros totales segun los metadatos del Hub) en un fichero unico con cuantizacion mixta propia del autor, sin recortar la arquitectura original. El autor declara una coincidencia del 94,6 % en next-token frente al modelo original en 8 pasajes cortos (1.571 tokens), y reporta resultados de GPQA Diamond, HumanEval y MATH-500 medidos en una unica RTX 5060 Ti de 16 GB, con unas 89 tokens por segundo de generacion.

Es un modelo solo de texto, con soporte para los cinco idiomas declarados por el modelo base (ingles, chino, frances, aleman y japones) y con pesos publicados el 14 de diciembre de 2026 y actualizados el 29 de diciembre de 2026. No es un lanzamiento oficial de Qwen: los pesos han sido modificados por cuantizacion y la responsabilidad de la variante recae en HadrianLabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nomenclatura del modelo: 35B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha tecnica; el comando de ejemplo de llama.cpp usa `-c 32768` (32.768 tokens) |
| Tipos de cuantizacion | IQ4_XS propio del autor (mezcla de formatos, no el IQ4_XS estandar); claves y valores de cache KV en `q8_0` en la configuracion recomendada |
| Idiomas soportados | Ingles, chino, frances, aleman, japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 32.113.618.016 bytes) |
| Tamano del repo | 32,1 GB |
| Libreria de inferencia | GGUF / llama.cpp (compatible con Ollama y LM Studio segun los metadatos; no probado por el autor) |
| Modalidad | Solo texto (el caso multimodal queda cubierto por la variante Aether de HadrianLabs) |
| SHA-256 del fichero | `1c04cd4f6aa43973d4407f3a5b55c1802ae642921b4445432aeab1aa264b1b10` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen4-35B-A3B: un transformer con capas Mixture-of-Experts, en el que solo una fraccion de los expertos se activa por token. Los metadatos del Hub registran 55,5 mil millones de parametros totales, lo que concilia con la nomenclatura comercial de 35B del modelo base y con el hecho de que la variante Hadrian no cambia la topologia, solo los valores de los pesos. El fichero conserva tensores como `per_layer_token_embd.*`, que en la configuracion recomendada se fuerzan a CPU con `-ot "per_layer_token_embd.*=CPU"`, y requiere un llama.cpp reciente que reconozca el tipo de arquitectura `qwen4exp`.

Sobre el entrenamiento no hay datos en la informacion disponible: no se indican numero de tokens, composicion del dataset, ni si el modelo base paso por RLHF, DPO o fases de razonamiento. La cuantizacion si esta documentada: el autor aplica un esquema mixto al que llama IQ4_XS aunque advierte explicitamente de que no es el estandar de ese nombre. El modelo base declara un modo de razonamiento con etiquetas think, desactivado en todos los benchmarks publicados (`thinking=off`). El autor indica que la variante mantiene una coincidencia del 94,6 % en el siguiente token respecto al original en 8 pasajes cortos, pero no ha ejecutado el original sobre los benchmarks de la model card.

## Capacidades

- Generacion de texto conversacional en cinco idiomas (ingles, chino, frances, aleman y japones).
- Razonamiento cientifico: 69,7 % en GPQA Diamond en modo sin razonamiento explicito.
- Generacion de codigo: 91,46 % de pass@1 en HumanEval con ejecucion estricta, tambien en modo sin razonamiento explicito.
- Razonamiento matematico: 89,4 % en MATH-500 evaluado por equivalencia simbolica con SymPy.
- Modo de razonamiento extenso mediante etiquetas think, heredado del modelo base y desactivado en las mediciones publicadas.
- Compatibilidad con plantilla de chat Jinja (`--jinja`) y endpoints compatibles segun los metadatos del Hub.
- Generacion de un unico turno o por lotes con `-np 1`; el ejemplo del autor limita a un slot paralelo.
- No dispone de vision, audio ni salida multimodal: la model card lo declara explicitamente como modelo solo de texto.
- Soporte de tool calling y function calling: no disponible en la informacion publicada para esta variante.

## Casos de uso

- Asistente de programacion en local: con 91,5 % de pass@1 en HumanEval sin cadena de pensamiento, el modelo puede resolver autocompletado, generacion de funciones y refactorizacion en estaciones de trabajo con una GPU de 16 GB, sin enviar codigo a servicios externos.
- Analisis de contenidos tecnicos en varios idiomas: la combinacion de ingles, chino, frances, aleman y japones permite traducir, resumir y responder preguntas sobre documentacion tecnica multilingue en un unico despliegue.
- Razonamiento cientifico asistido: el 69,7 % en GPQA Diamond es util para filtrado y revision preliminar de cuestiones de dominio cientifico antes de escalarlas a un revisor humano.
- Resolucion de problemas matematicos paso a paso: el 89,4 % en MATH-500 lo hace adecuado como motor de tutoria o de verificacion de derivaciones en entornos educativos locales, activando las etiquetas think cuando se necesita mas precision.
- Chat de atencion interna o soporte tecnico de primer nivel: con 32.768 tokens de contexto configurados en el ejemplo del autor, se pueden mantener conversaciones multi-turno con manuales o historiales extensos en memoria.
- Evaluacion de modelos y benchmarking reproducible: al venir con SHA-256 publico y resultados de referencia declarados, sirve como baseline cuantizado para comparar hardware o versiones de llama.cpp en tareas de codigo y matematicas.
- Desarrollo de aplicaciones de escritorio con Ollama o LM Studio: los metadatos del repo lo etiquetan como compatible, de modo que puede empaquetarse como backend local de generacion de texto offline.

## Benchmarks y rendimiento

Resultados declarados por el autor (`hadrian-labs/evals`, `temperature=0`, `seed=42`, thinking off, una RTX 5060 Ti de 16 GB, una ejecucion por metrica). Ninguno de los valores esta verificado por el Hub.

| Test | Dataset | Metrica | Valor | Aciertos |
|---|---|---|---|---|
| Razonamiento cientifico | GPQA Diamond (test, n=198) | Accuracy pass@1, thinking=off | 69,7 % | 138 |
| Generacion de codigo | HumanEval (test, n=164) | pass@1 estricto, thinking=off | 91,46 % | 150 |
| Razonamiento matematico | MATH-500 (test, n=500) | Accuracy por equivalencia SymPy, thinking=off | 89,4 % | 447 |
| Conjunto agregado de los tres | n=862 | Accuracy media | 85,3 % | 735 |
| Perplejidad | WikiText-2 Raw (test, ctx=512) | Perplexity | 7,5149 | no aplica |
| Fidelidad al modelo original | 8 pasajes cortos (1.571 tokens) | Coincidencia de next-token | 94,6 % | no disponible |

Notas de interpretacion publicadas por el autor: la metrica de matematicas se corrigio en diciembre de 2026 (version v2.2 del marcador), pasando del 80,8 % al 89,4 % al recalificar las mismas respuestas guardadas; el resto de tests no cambio. El rendimiento medido es de aproximadamente 89 tokens por segundo en una RTX 5060 Ti de 16 GB con la configuracion recomendada y sin modelo borrador para decodificacion especulativa. No se compara el modelo original sobre estos mismos benchmarks.

## Requisitos de hardware

- VRAM recomendada: tarjeta grafica de 16 GB; el fichero de 32,1 GB no cabe integro en GPU a esa capacidad, por lo que parte de los expertos se ejecuta en CPU (`--cpu-moe`).
- Memoria del sistema: aproximadamente 32 GB o mas, segun indica el autor.
- Cache de expertos: `--moe-cache-mib 11776` en la configuracion de referencia, o `10240` si la misma GPU alimenta tambien la pantalla.
- GPU recomendadas: RTX 5060 Ti de 16 GB es la unica placa en la que el autor ha probado la variante. Con 24 GB o mas, la model card sugiere omitir `--cpu-moe` y `--moe-cache-mib`, aunque indica que no lo ha verificado.
- Hardware no probado por el autor: tarjetas AMD, Apple Silicon (Macs) y las aplicaciones Ollama y LM Studio; solo llama.cpp ha sido validado, y unicamente sobre la placa mencionada.
- Opciones de despliegue: llama.cpp con `llama-server` y soporte para la arquitectura `qwen4exp`; los metadatos indican compatibilidad con Ollama y LM Studio, y el repo se declara compatible con endpoints.
- Flags relevantes de la configuracion de referencia: `-ngl 99 --cpu-moe -lm none -fa on -ctk q8_0 -ctv q8_0 -c 32768 -np 1 --jinja`.
- Muestreo recomendado por Qwen: `--temp 1.0 --top-p 0.95 --top-k 20`.
- Rendimiento: unas 89 tokens/s con la configuracion anterior; no hay datos de latencia por peticion ni de throughput en lote.
- Variante alternativa del mismo autor: archivo Aether para una sola GPU de 16 GB, mas rapido y con lectura de imagenes, disponible solo para tarjetas de la serie RTX 50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hadrian-Qwen4-35B-A3B-Compact-IQ4 (esta variante) | 55,5 mil millones totales (MoE, 35B comercial) | No disponible en la ficha; el ejemplo emplea 32.768 tokens | GPQA-D 69,7 %; HumanEval 91,5 %; MATH-500 89,4 % | Apache 2.0 | Fichero GGUF unico de 32,1 GB, solo texto |
| Qwen/Qwen4-35B-A3B (modelo base) | 55,5 mil millones totales (MoE) | No disponible | No evaluado por el autor en estos benchmarks; coincidencia de next-token del 94,6 % | Apache 2.0 | Pesos originales en el Hub |
| HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether | No disponible | No disponible | No disponible | No disponible | Archivo para una GPU de 16 GB, mas rapido y multimodal segun el autor |

Otras alternativas del mismo tamano o tarea cuyos datos no figuran en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- La cuantizacion es una mezcla propia del autor etiquetada como IQ4_XS, pero no es el formato IQ4_XS estandar; herramientas que asuman el esquema estandar pueden interpretarla de forma distinta.
- Todos los benchmarks son declarados y no verificados por el Hub, con una unica ejecucion por metrica y sin comparacion sobre el modelo base en los mismos conjuntos.
- El marcador de matematicas del autor tuvo un error corregido en diciembre de 2026 que cambio el resultado de MATH-500 de 80,8 % a 89,4 %; conviene recalcular cualquier comparativa previa.
- El modelo es solo de texto: no admite vision, audio ni entrada multimodal. Para imagenes existe otra publicacion del mismo autor.
- El soporte se ha validado unicamente en una RTX 5060 Ti de 16 GB con un llama.cpp reciente; no hay pruebas en AMD, Mac ni en Ollama o LM Studio, por lo que la ruta de despliegue fuera de ese entorno es experimental.
- Requiere al menos 16 GB de VRAM y aproximadamente 32 GB de memoria del sistema; en configuraciones mas ajustadas el rendimiento caera al desplazar mas expertos a CPU.
- No hay datos publicados sobre sesgos, licencia o evaluacion de seguridad del modelo base en la informacion disponible; la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero al ser pesos modificados no cuenta con el respaldo oficial de Qwen.
- Riesgo de alucinacion propio de un modelo de este tamano y de su cuantizacion a aproximadamente 4 bits efectivos; los resultados de HumanEval y MATH-500 corresponden a evaluaciones automatizadas en modo sin razonamiento explicito, no a fiabilidad en produccion.
- La longitud de contexto no esta documentada en la ficha; el valor de 32.768 tokens procede del ejemplo de ejecucion y no de una especificacion oficial de la variante.
- El repositorio tiene un uso limitado (1.881 descargas y 1 me gusta en la fecha de consulta), por lo que hay poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Aether de un solo GPU: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Repositorio de evaluacion del autor: https://github.com/hadrian-labs/evals
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset GPQA Diamond: https://huggingface.co/datasets/fingertap/GPQA-Diamond
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
