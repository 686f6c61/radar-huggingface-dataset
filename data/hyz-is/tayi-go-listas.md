# hyz-is/tayi-go-listas

## Resumen

Tayi Go Listas es un modelo experimental desarrollado por HYZIS (Paulo R. Lima) y publicado por el usuario hyz-is en Hugging Face. Se trata de un modelo entrenado desde cero para una tarea muy acotada: generar cuerpos de funciones en Go que operan sobre listas de enteros, a partir de una petición breve en inglés o portugués y una firma de función con una lista de enteros, un umbral entero y un tipo de retorno `int` o `bool`.

El modelo es extremadamente pequeno: 61.728 parámetros en FP32 que ocupan 247.368 bytes en un único archivo SafeTensors. Su arquitectura es personalizada (no se especifica si es transformer u otra variante) y emplea un vocabulario de 85 palabras y un espacio de salida de 33 símbolos. El entrenamiento se realizó con 1.152 peticiones sintéticas y 4.000 actualizaciones.

Su relevancia es fundamentalmente como demostración de un modelo especialista minimo que se ejecuta íntegramente en el navegador sobre CPU local mediante un runtime JavaScript propio (`runtime.js`), sin servidor ni GPU. No debe interpretarse como un modelo de propósito general: el propio autor declara que no permite estimar capacidad de programación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (no especificada; no disponible si es transformer) |
| Parametros totales | 61.728 (FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (representación de entrada de 85 palabras) |
| Tipos de cuantizacion | No disponible (pesos FP32; 247.368 bytes en SafeTensors) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es personalizada y el autor no detalla la familia (no se confirma transformer, MoE ni SSM). Se conocen dos restricciones de diseño: la representación de entrada pierde el orden de las palabras, y el modelo opera sobre un vocabulario de 85 palabras y un espacio de salida de 33 símbolos, lo que limita la generación a la produccion de cuerpos de función Go sobre listas de enteros.

El entrenamiento se realizó desde cero con 1.152 peticiones sintéticas y 4.000 actualizaciones. Las herramientas de entrenamiento y evaluación interna son privadas. La evaluación interna reporta 48/48 en regresión, 140/144 (greedy) y 143/144 (con búsqueda limitada) en diagnóstico, y 188/192 (greedy) y 191/192 (búsqueda) en nuevas formulaciones; la búsqueda se aplica solo en ciclos o en el límite de generación, y los tests no seleccionan respuestas.

## Capacidades

- Generación de cuerpos de funciones Go para seis operaciones sobre listas de enteros (por ejemplo, sumar los valores mayores que un límite).
- Acepta peticiones breves en inglés o portugués junto con una firma de función (lista de enteros, umbral entero, retorno `int` o `bool`).
- Ejecución en navegador sobre CPU local mediante un runtime JavaScript propio (`runtime.js`) y el archivo `vocabulary.json`.
- Búsqueda limitada en la generación (solo en ciclos o en el límite de generación).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Demostración educativa de un modelo especialista minimo: se puede ejecutar en el espacio de Hugging Face con la aplicación de la tienda, que incluye seis ejemplos precompilados en Go, para ilustrar cómo un modelo de 61.728 parámetros resuelve una familia concreta de tareas.
- Prototipado de asistentes de código acotados: integrar el modelo en un editor o en el navegador para sugerir el cuerpo de funciones Go de reducción/filtrado sobre listas de enteros, revisando siempre la respuesta antes de ejecutar.
- Pruebas de despliegue sin servidor: uso del runtime `runtime.js` para ejecutar inferencia íntegramente en cliente (CPU), útil en entornos con restricciones de red o de privacidad.
- Investigación sobre modelos especialistas y evaluación de correlación: su serie de evaluación (48/48 en regresión, 140/144 en diagnóstico, 188/192 en nuevas formulaciones con generación gulosa) sirve como referencia para estudiar cómo se comporta la generalización en dominios restringidos.
- Generación de snippets para tests de regresión: el modelo puede producir candidatos de funciones Go que luego se validan con la suite de pruebas del proyecto, aprovechando la licencia MIT para integrarlo en pipelines internos.
- Comparativa de metodologias de entrenamiento: los whitepapers en portugués e inglés documentan el diseño y los límites de un entrenamiento de 4.000 actualizaciones sobre 1.152 peticiones sintéticas, útil como caso de estudio metodológico.

## Benchmarks y rendimiento

| Pedidos | Generación gulosa | Con busca limitada |
|---|---:|---:|
| Regresión | 48/48 | 48/48 |
| Diagnóstico | 140/144 | 143/144 |
| Nuevas formulaciones | 188/192 | 191/192 |

Estos datos provienen de la evaluación interna del autor y cubren un dominio restringido. La última serie reformula seis combinaciones de tarea y comparación, y una función en inglés para detectar igualdad presentó un error de sintaxis. No hay resultados publicados de benchmarks generales (MMLU, HumanEval, GSM8K) y el autor no reclama capacidad de programación general.

## Requisitos de hardware

- VRAM estimada para inferencia: no se usa GPU; el modelo ocupa 247.368 bytes en SafeTensors y se ejecuta sobre CPU local.
- GPU recomendadas: no aplica (no requiere GPU).
- Cabe en cualquier equipo: incluso en un navegador, con un footprint inferior a 1 MB.
- Opciones de despliegue: runtime JavaScript propio (`runtime.js`) con los bytes crudos del modelo y `vocabulary.json`; el espacio de Hugging Face `hyz-is/tayi-go-listas` ejecuta la inferencia en el navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Procedencia | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Tayi Go Listas | HYZIS | 61.728 | No disponible | MIT | Hugging Face y espacio web |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos directamente comparables en la información disponible: Tayi Go Listas es un especialista de dominio único y tamano minimo, no un modelo de codigo general con el que contrastar parametros o benchmarks.

## Limitaciones y advertencias

- Dominio muy restringido: solo seis operaciones sobre listas de enteros con firma prefijada; el propio autor declara que no permite estimar desempeño general en programación.
- La representación de entrada pierde el orden de las palabras, por lo que peticiones con sintaxis libre pueden no ser interpretadas correctamente.
- Vocabulario de 85 palabras y espacio de salida de 33 símbolos: fuera de ese rango, el modelo no puede generar.
- Se documentó al menos un error de sintaxis en una función en inglés para detectar igualdad.
- Los pedidos libres en el terminal generan texto: conviene revisar cada respuesta antes de ejecutar el código.
- Los tests de evaluación no seleccionan respuestas y la búsqueda solo se aplica en ciclos o en el límite de generación; los resultados no equivalen a un benchmark validado externamente.
- Sin soporte documentado de tool calling, agentes, visión ni razonamiento multi-paso.
- Licencia MIT: permite uso comercial, pero no hay garantías ni soporte del autor; las herramientas de entrenamiento y evaluación interna son privadas, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/hyz-is/tayi-go-listas
- Espacio de demostración: https://huggingface.co/spaces/hyz-is/tayi-go-listas
- Runtime en navegador (runtime.js): https://huggingface.co/spaces/hyz-is/tayi-go-listas/blob/main/runtime.js
- Aplicacion de ejemplo: https://huggingface.co/spaces/hyz-is/tayi-go-listas/tree/main
- Whitepaper en portugués: https://huggingface.co/hyz-is/tayi-go-listas/resolve/main/whitepaper-pt.pdf
- Whitepaper en inglés: https://huggingface.co/hyz-is/tayi-go-listas/resolve/main/whitepaper-en.pdf
- SHA-256 de model.safetensors: `ec7bc07447c9ee524252472ea47304db5263b91197eb6ec8273887445bc43ab7`
