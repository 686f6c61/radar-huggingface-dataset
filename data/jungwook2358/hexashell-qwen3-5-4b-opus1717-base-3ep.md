# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Base-3ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Base-3ep es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face. El modelo esta orientado a robótica: el pipeline declarado es `image-text-to-text` y los tags incluyen `hexashell`, `robotics` y `supervised-fine-tuning`, lo que indica que genera respuestas completas a partir de observaciones visuales y textuales, incluidas variables escalares de tipo espacial.

La relevancia practica reside en que no es un modelo generalista, sino una destilacion de la linea base HexaShell sobre el corpus LIBERO: 1.717 pares de tarea y semilla, 13.183 ejemplos por epoca y 1.236 actualizaciones del optimizador durante tres epocas, con batch global de 32. El repositorio publica los pesos finales en BF16 junto con el procesador, y la licencia es Apache 2.0 heredada del modelo base.

Es un artefacto muy reciente (creado y actualizado el 24 de diciembre de 2026), sin descargas ni likes, y sin model card ampliada: los datos disponibles sobre arquitectura, entrenamiento y capacidades proceden de los metadatos del Hub y de unas pocas lineas de README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal base Qwen3.5 (pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; pesos publicados en BF16 (cuantizable a posteriori con herramientas estandar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Relacion con modelo base | finetune |
| Pipeline | image-text-to-text |
| Superficie de despliegue | `endpoints_compatible` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un modelo multimodal con codificador visual y fusionador (merger) de imagenes incorporados. Durante el ajuste fino supervisado se congelaron tanto el codificador de vision como el merger, de modo que la actualizacion se concentra en el backbone de lenguaje y las capas de salida. No se especifica el numero de capas, dimensiones ocultas ni la atencion configurada; unicamente se conoce el recuento de parametros totales (4,539 B) y que se conserva la arquitectura completa del base.

El entrenamiento usa un corpus de 1.717 pares tarea/semilla procedentes de la coleccion LIBERO. Con 13.183 ejemplos por epoca se realizaron tres epocas, equivalentes a 1.236 actualizaciones del optimizador con batch global de 32 y un ultimo batch parcial. El corpus incluye 66 episodios con indices de estado inicial 25 o 26, un detalle que el autor recomienda tener en cuenta al comparar resultados. No se documenta uso de RLHF, DPO ni decodificacion especulativa, y no se publica la composicion detallada del dataset ni el numero de tokens vistos. El autor exige usar la misma revision del modelo y del procesador, junto con las instrucciones de rol originales de HexaShell y el protocolo de generacion correspondiente.

## Capacidades

- Generacion multimodal de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Emision de respuestas completas que incluyen escalares espaciales, segun la model card.
- Generacion de codigo Python como parte de la respuesta en tareas de robotica, orientado a ejecucion en simulador.
- Seguimiento de instrucciones de rol especificas de HexaShell mediante system prompt.
- Ajuste fino supervisado con formato conversacional (`conversational` en tags).
- No hay evidencia de soporte documentado de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento extendido.

## Casos de uso

- Control de manipulacion en simulacion: el modelo recibe observaciones de imagen y estado textual, y devuelve acciones junto con escalares espaciales, lo que permite cerrar el bucle de politica en entornos tipo LIBERO antes de pasar a hardware real.
- Generacion de scripts de politicas en Python: la model card indica que la salida incluye codigo Python completo; es util como generador de controladores ejecutables en un simulador, con validacion previa obligatoria.
- Evaluacion de tareas LIBERO con semillas controladas: los 1.717 pares tarea/semilla y la advertencia sobre los 66 episodios de indices 25 y 26 permiten reproducir la condicion de evaluacion del autor en comparativas propias.
- Investigacion en ajuste fino multimodal: al congelar el codificador visual y el merger, es una referencia practica de SFT de solo backbone de lenguaje, con 13.183 ejemplos por epoca y 1.236 actualizaciones, para replicar curvas de entrenamiento.
- Prototipado de asistencia visual con salida estructurada: la combinacion de descripcion visual y escalares espaciales sirve para tareas donde hace falta localizacion numerica ademas de texto (por ejemplo, estimacion de desplazamientos en escenas controladas).
- Base para iteraciones de la familia HexaShell: es la variante "Base-3ep", util como punto de partida antes de probar versiones mas entrenadas o afinadas con refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos completos en BF16: 4,539 B parametros implican en torno a 9,1 GB en el disco (coincide con el tamano del repo) y aproximadamente 9-10 GB de VRAM solo para pesos, mas memoria para activaciones y KV cache.
- En cuantizacion 8 bits: aproximadamente 5-6 GB de VRAM; en 4 bits: aproximadamente 3-3,5 GB, un orden de magnitud manejable para GPU de consumo. No se publican cuantizaciones oficiales en el repositorio.
- GPU recomendadas para produccion: A100 40/80 GB o H100 para inferencia por lotes con contexto amplio; L40S o RTX 6000 Ada como alternativa de coste. Para uso individual, RTX 4090 (24 GB) ejecuta el modelo en BF16 sin problema; RTX 3060/4060 Ti de 12 GB pueden hacerlo en BF16 sin margen para contextos grandes, o en cuantizacion de 8/4 bits con holgura.
- Opciones de despliegue: transformers (libreria declarada), y servidores compatibles con el formato y el pipeline image-text-to-text; el tag `endpoints_compatible` permite desplegarlo en Hugging Face Inference Endpoints. vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura concreta en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo | Licencia | Notas |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Base-3ep | 4,54 B | no disponible | SFT multimodal orientado a robotica | Apache 2.0 | Publicado 2026-12-24, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4,54 B | no disponible | Multimodal general | Apache 2.0 (heredada) | Es el punto de partida del ajuste |
| Otros ajustes finos de robotica sobre Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | No identificados en la informacion suministrada |

No se dispone de datos de alternativas comparables con cifras de rendimiento verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin traccion ni validacion externa: 0 descargas y 0 likes en el Hub; no hay informes de terceros sobre calidad.
- Model card minima: no se documentan idiomas, longitud de contexto, composicion completa del dataset ni metricas de evaluacion, lo que impide estimar rendimiento fuera del dominio LIBERO.
- Riesgo de alucinacion en la generacion de codigo Python: el propio autor advierte de validar el codigo completo antes de ejecutarlo, y de validar las acciones generadas en simulacion antes de cualquier uso sobre hardware fisico.
- Sesgo de evaluacion: el corpus incluye 66 episodios con indices de estado inicial 25 o 26; cualquier comparativa debe interpretarse en el contexto de esas tareas y entornos.
- Dependencia del protocolo: es obligatorio usar la misma revision para modelo y procesador, ademas del system prompt y el protocolo de generacion originales de HexaShell; otra configuracion puede degradar la salida.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B por si anade clausulas adicionales no reflejadas en esta ficha.
- Orientado a robotica: no hay evidencia de capacidades generalistas (razonamiento abierto, tool calling, multilingue) que se suelen esperar de un modelo de 4 B; no deberia usarse como sustituto generalista sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Base-3ep
- Modelo base Qwen3.5-4B (revision referenciada en la model card): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Coleccion LIBERO (origen del corpus de entrenamiento, citada en la model card): no disponible como enlace directo en la informacion suministrada.
