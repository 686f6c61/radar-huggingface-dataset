# BlackwellBoy/Qwen4-35B-A3B-The-Italian-Job

## Resumen

The Italian Job V8.1 K4 es un checkpoint derivado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4, publicado por el usuario BlackwellBoy. No es un modelo entrenado desde cero: parte del base cuantizado RadixArk/Qwen4-35B-A3B-NVFP4 y le aplica las ediciones Swift y Spellbreaker, que modifican 130 proyecciones del modelo, junto con un sidecar QTIP denso y un runtime especifico (ALDRISE V8.1). El resultado es un build orientado a codigo y vision, empaquetado para ejecutarse en una unica NVIDIA DGX Spark (GB10).

La relevancia del release esta en su perfil de despliegue: un MoE de 35B parametros totales y 3B activos (segun la nomenclatura A3B) cuantizado en NVFP4 con expertos OSAQ10, KV en FP8, keep-out 4 y ocho slots, con el que el autor reporta 281,2 tokens/s en decodificacion de codigo sobre una sola Spark. La longitud de contexto configurada es de 1.048.576 tokens, aunque la recuperacion solo se ha probado hasta aproximadamente 128K. El repo ocupa 50,0 GB.

Conviene tratarlo con cautela: el autor indica que las ediciones Swift y Spellbreaker pueden alterar el comportamiento de rechazo (refusal), que la instalacion limpia del paquete aun no se ha confirmado en una Spark nueva y que la licencia del modelo base es Apache 2.0, sin que este release implique una licencia nueva para los activos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`); base cuantizada NVFP4 con expertos OSAQ10 |
| Parametros totales | 35B (segun la nomenclatura del ID `Qwen4-35B-A3B`; no verificado en la model card) |
| Parametros activos | 3B (segun la nomenclatura `A3B`; no verificado en la model card) |
| Longitud de contexto | 1.048.576 tokens configurados; recuperacion probada solo hasta ~128K |
| Tipos de cuantizacion | NVFP4 (base), OSAQ10 (expertos), FP8 (KV cache), sidecar QTIP denso, etiqueta `8-bit` y `modelopt` |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha; el autor indica que la model card del base declara Apache 2.0 y que este release no implica licencia nueva para activos de terceros |
| Formato de pesos | safetensors (once shards editados), indice, tokenizer y ficheros de vision; sidecar QTIP y overlay de verificacion en `assets/` |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con 35B parametros totales y 3B activos, en la linea de los modelos Qwen con mezcla de expertos. El checkpoint publicado no entrena el modelo: parte de `RadixArk/Qwen4-35B-A3B-NVFP4`, una version cuantizada en NVFP4, y sobre ella aplica las ediciones Swift (de @jovan_kis) y Spellbreaker (de @benthecarman), que segun el autor modifican 130 proyecciones. Se anaden expertos OSAQ10, un sidecar QTIP denso empaquetado, KV en FP8, keep-out 4 y ocho slots.

El despliegue esta pensado para el runtime ALDRISE V8.1 sobre una DGX Spark (GB10), con una imagen de vLLM fijada por digest. El autor advierte que la configuracion medida necesita el runtime ALDRISE y sidecars adicionales, que el checkpoint raiz ya incluye la edicion (no debe aplicarse dos veces) y que la instalacion limpia del paquete aun no se ha confirmado en una Spark nueva. No se publican datos de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el base.

## Capacidades

- Generacion de texto y codigo: el perfil medido se centra en decodificacion de codigo (281,2 tokens/s con el modo de pensamiento desactivado, media de dos medianas de ejecucion).
- Vision: pipeline `image-text-to-text`, con ficheros de vision en el repo; el autor reporta 4/4 en la prueba de vision.
- Razonamiento con modo de pensamiento: la medicion de codigo se hizo con "thinking off", lo que implica que el modelo soporta un modo de pensamiento activable.
- Contexto largo: 1.048.576 tokens configurados; 18/18 en pruebas de contexto largo hasta aproximadamente 128K.
- Uso como agente: 24/24 turnos de agente y 8/8 ediciones en las pruebas del autor.
- Formato y edicion de codigo: 30/30 en la prueba de formato LRU.
- Compatibilidad con API: 24/25 en las pruebas de API del perfil; el autor recomienda usar chat completions y revisar los `finish_reason`, porque la prueba de completions en bruto alcanzo su limite de ocho tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local sobre una DGX Spark: el perfil K4 esta optimizado para decodificacion de codigo a 281,2 tokens/s en una sola GB10, lo que permite iterar sobre parches y refactors sin depender de la nube.
- Agente de edicion de repositorio: las pruebas de 24/24 turnos y 8/8 ediciones indican que el modelo puede encadenar pasos de agente y aplicar cambios sobre ficheros; encaja en flujos de tipo "lee, edita, verifica".
- Analisis de imagenes y capturas en pipelines de desarrollo: el pipeline `image-text-to-text` y los ficheros de vision permiten pasar capturas de error o diagramas junto con el codigo para tareas de depuracion.
- Procesamiento de documentos largos: con 1.048.576 tokens configurados (recuperacion probada hasta ~128K) puede resumir o consultar repositorios, logs o documentacion extensa en una sola pasada.
- Servidor compatible con la API de OpenAI: el runtime vLLM fijado por digest y la prueba de API 24/25 permiten exponer el modelo como endpoint de chat completions para herramientas internas.
- Evaluacion de modelos cuantizados en NVFP4: como build de referencia para medir calidad y latencia de una configuracion NVFP4 + OSAQ10 + FP8 KV en hardware Blackwell de consumo profesional.
- Generacion de codigo con formato estricto: la prueba de formato LRU (30/30) sugiere uso en tareas donde la salida debe respetar una estructura fija, como plantillas o DSL.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una unica DGX Spark (GB10). Las dos ejecuciones repetidas usaron un limite de reloj de 2.000 MHz; las pruebas de agente, contexto largo, vision y API provienen de una ejecucion separada.

| Prueba | Resultado medido |
|---|---|
| Decodificacion de codigo, thinking off | 281,2 tokens/s (media de dos medianas de ejecucion) |
| Suite | 54/54 en cada una de dos ejecuciones |
| Calidad | 53/56 en cada ejecucion |
| Formato LRU | 30/30 en cada ejecucion |
| Turnos de agente y ediciones | 24/24 turnos y 8/8 ediciones |
| Contexto largo | 18/18 hasta aproximadamente 128K |
| Vision | 4/4 |
| API | 24/25 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son pruebas internas del perfil, no comparables directamente con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 50,0 GB en disco y el perfil esta disenado para una unica NVIDIA DGX Spark (GB10); no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el objetivo declarado y el unico hardware con mediciones publicadas. El uso de NVFP4 y `modelopt` sugiere hardware Blackwell; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible. No hay confirmacion de ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: runtime ALDRISE V8.1 con imagen de vLLM fijada por digest (`vllm/vllm-openai`); el autor indica que la configuracion medida necesita el runtime ALDRISE y sidecars adicionales, y que una descarga suelta solo sirve para inspeccionar ficheros. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 281,2 tokens/s en decodificacion de codigo con thinking off sobre una Spark con limite de reloj de 2.000 MHz. No hay datos de latencia de primer token ni de throughput en otras tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Italian Job V8.1 K4 (este) | 35B totales / 3B activos (segun nomenclatura) | 1.048.576 configurados; probado ~128K | 281,2 tokens/s en codigo (medicion del autor, DGX Spark) | no disponible en la ficha; base Apache 2.0 | Hugging Face, 0 descargas, 0 likes; requiere runtime ALDRISE |
| Qwen4-35B-A3B (upstream) | 35B / 3B | no disponible | no disponible | Apache 2.0 (segun el autor) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face (base de este release) |

No hay datos publicados para comparar con alternativas de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- Las ediciones Swift y Spellbreaker cambian 130 proyecciones y pueden alterar el comportamiento de rechazo; el autor recomienda revisar las salidas antes de usar codigo generado.
- El checkpoint raiz ya incluye la edicion: no debe aplicarse dos veces.
- La configuracion medida requiere el runtime ALDRISE y sidecars adicionales; no es un checkpoint autonomo para vLLM estandar.
- La instalacion limpia del paquete aun no se ha confirmado en una DGX Spark nueva.
- La recuperacion en contexto largo solo se ha probado hasta aproximadamente 128K, muy por debajo de los 1.048.576 tokens configurados.
- La prueba de API fue 24/25 y la de completions en bruto alcanzo el limite de ocho tokens; se recomienda usar chat completions y comprobar `finish_reason`.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; las pruebas de calidad (53/56) son internas y de alcance limitado.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia: no disponible en la ficha; el autor aclara que no se implica licencia nueva para activos de terceros y que siguen vigentes las licencias y permisos upstream. Verificar antes de uso comercial.
- Repo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las mediciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-The-Italian-Job
- Receta de instalacion en GitHub: https://github.com/Blackwellboy/qwen4-the-italian-job-release#install
- Modelo base upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada RadixArk NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7
- Runtime ALDRISE V8.1: https://github.com/Aldrise/aldrise-qwen4-spark/tree/82d8055f39a10f7545d8c25469568cdf088e92dc
- Ficheros del runtime ALDRISE: https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121/tree/c3ec3195aad055550da53d7508ea34936b79fd0b
- Imagen de vLLM: https://hub.docker.com/r/vllm/vllm-openai
