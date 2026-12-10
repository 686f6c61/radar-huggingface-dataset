# FJ-Martinez/flint-VortiaxFlow-GGUF

## Resumen

Flint 40B-A2.5B · Vortiax Flow GGUF es un empaquetado especializado del modelo Flint de RecursiveSI, cuantizado por Unsloth en formato UD-IQ2_XXS y reorganizado por FJ-Martinez para su uso con Vortiax Flow, un fork de llama.cpp que implementa streaming de expertos MoE desde el SSD. El modelo base es un transformer MoE de aproximadamente 39.800 millones de parametros totales con unos 2.500 millones activos por token, distribuidos en 49 capas (2 densas y 47 MoE) con 256 expertos por capa, 6 activos mas un experto compartido.

La innovacion principal de este repositorio no reside en el modelo en si, sino en el empaquetado: los tensores se reordenan para colocar primero los pesos residentes y al final los expertos enrutados, y se anade un predictor aprendido de expertos (`vx.pred.n1`, 46 MiB en f16) que anticipa que expertos necesitara la siguiente capa. Esto permite que un iPhone con 12 GB de RAM ejecute un modelo de casi 40.000 millones de parametros a unos 31 tokens por segundo de forma completamente offline, manteniendo solo unos 1,1 GB de pesos residentes en GPU y una cache de unos 4,5 GB de expertos.

El modelo es relevante por demostrar una via practica para llevar modelos MoE de gran tamano a dispositivos con memoria limitada mediante streaming desde almacenamiento, con verificacion de que la salida es identica token a token respecto a la ruta de streaming convencional. La licencia es Apache 2.0, igual que el modelo original y la cuantizacion de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (49 capas: 2 densas, 47 MoE; 256 expertos, 6 activos + 1 compartido; 35 capas de atencion sliding-window de 513 tokens y 14 de atencion completa) |
| Parametros totales | ~39,8 mil millones (39.833.522.164) |
| Parametros activos | ~2,5 mil millones |
| Longitud de contexto | no disponible (las capas sliding-window usan ventana de 513 tokens; contexto total no especificado) |
| Tipos de cuantizacion | UD-IQ2_XXS (Unsloth Dynamic, sin recuantizar); predictores en f16, convertidos a q8_0 al cargar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`flint-UD-IQ2_XXS-VortiaxFlow.gguf`, 11,90 GB); predictores tambien en VPR1 f16 y safetensors F16 |

## Arquitectura y entrenamiento

El modelo base Flint es un transformer con arquitectura de mezcla de expertos (MoE) de 49 capas, de las cuales las dos primeras son densas y las 47 restantes son MoE con 256 expertos, 6 activos por token y un experto compartido. La atencion combina 35 capas de ventana deslizante de 513 tokens con 14 capas de atencion completa. El tamano del hidden state es de 2048 dimensiones, dato deducido de las dimensiones del predictor (`n_in = 2048`, `n_out = 256`).

Este repositorio no reentrena ni recuantiza el modelo: los valores de los pesos son identicos a los del archivo de Unsloth. Las modificaciones son dos: la reordenacion de tensores (mismos bytes, distinto orden) para que el motor pueda mapear la parte residente y leer solo los expertos necesarios por token en una cache por capa en memoria compartida con la GPU; y la incorporacion del tensor `vx.pred.n1`, un predictor de expertos de la siguiente capa entrenado sobre 100 conversaciones trazadas con la plantilla de chat y el muestreo de la app Zion. El predictor alcanza un 83,7 % de acierto en el top 6 de media, frente al 78,9 % de reutilizar el router. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `conversational` y `text-generation`.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Flint, aunque no se detallan en la informacion disponible.
- Ejecucion en dispositivo (on-device): disenado para inferencia local en iPhone sin conexion.
- Streaming de expertos MoE desde SSD: permite ejecutar modelos que no caben en la memoria disponible para una app iOS.
- Prediccion de expertos: el predictor aprendido anticipa los expertos de la siguiente capa para precargarlos desde el SSD.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs de inferencia, aunque el motor Vortiax Flow aun no se ha publicado.
- Soporte de tool calling, agentes y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente personal privado en iPhone: el modelo puede ejecutarse completamente offline en un iPhone 18 Pro Max con 12 GB de RAM, gestionando conversaciones sin enviar datos a la nube, como hace la app Zion para la que fue construido.
- Inferencia en dispositivos con memoria limitada: gracias al streaming de expertos desde SSD, permite desplegar un modelo de ~39,8B en hardware donde no cabria en RAM, manteniendo solo 1,1 GB residentes y 4,5 GB de cache.
- Escenarios con requisitos de privacidad estrictos: al no requerir conexion, es adecuado para aplicaciones donde los datos no pueden salir del dispositivo (salud, legal, entornos corporativos).
- Prototipado de asistentes conversacionales moviles: sirve como referencia para desarrolladores que quieran estudiar tecnicas de streaming de expertos y prediccion de rutas MoE en dispositivos.
- Investigacion sobre cuantizacion agresiva: el uso de UD-IQ2_XXS permite evaluar el equilibrio entre calidad y tamano en modelos MoE de gran escala en entornos con restricciones de memoria.
- Estudio y reentrenamiento de predictores: los archivos en `predictors/` (VPR1 y safetensors) permiten analizar, reutilizar o reentrenar el predictor de expertos sin parsear el GGUF.

## Benchmarks y rendimiento

Rendimiento medido en iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-10, decodificacion greedy, generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 61 tokens | 73 tok/s | 0,83 s | 31,1 tok/s |
| 718 tokens | 224 tok/s | 3,20 s | 30,5 tok/s |
| 2.222 tokens | 292 tok/s | 7,62 s | 30,9 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en el iPhone de referencia, ~1,1 GB de pesos residentes en GPU y ~4,5 GB de cache de expertos (116 de 256 expertos por capa); el resto se lee del SSD bajo demanda.
- Almacenamiento: el archivo GGUF ocupa 11,90 GB; el repositorio completo, 23,9 GB.
- GPU recomendadas: el caso documentado es un iPhone 18 Pro Max con A20 Pro. Para escritorio o servidor no se recomienda este empaquetado; el autor sugiere usar el GGUF original de Unsloth con llama.cpp estandar.
- Compatibilidad con GPU de consumo: no disponible para este empaquetado; depende del motor Vortiax Flow, aun no publicado.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD) es obligatorio; llama.cpp estandar no es compatible porque los tensores `vx.pred.*` no forman parte de la arquitectura `flint`.
- Latencia y throughput: prefill de 73 a 292 tok/s segun longitud del prompt; generacion estable en torno a 30,5-31,1 tok/s; time to first token de 0,83 a 7,62 s.
- Nota: el rendimiento varia con la longitud del prompt, los ajustes de muestreo y la temperatura del dispositivo; conversaciones largas seguidas son mas lentas que un dispositivo frio.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint Vortiax Flow GGUF (este) | ~39,8B / ~2,5B | no disponible (sliding-window 513) | UD-IQ2_XXS (11,90 GB) | Apache 2.0 | Motor Vortiax Flow no publicado |
| Flint GGUF de Unsloth | ~39,8B / ~2,5B | no disponible | UD-IQ2_XXS | Apache 2.0 | Disponible en Hugging Face; requiere llama.cpp estandar |
| Flint (RecursiveSI) | ~39,8B / ~2,5B | no disponible | pesos completos | Apache 2.0 | Disponible en Hugging Face |

No se dispone de datos de rendimiento de calidad para comparar con modelos de la misma categoria; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Calidad de cuantizacion: UD-IQ2_XXS es una cuantizacion agresiva de muy bajo bit, por lo que cabe esperar perdida de calidad respecto al modelo en precision completa.
- Compatibilidad restringida: solo funciona con Vortiax Flow; llama.cpp estandar no soporta los tensores adicionales. Para escritorio o servidor debe usarse el GGUF original de Unsloth.
- Motor no publicado: ni Vortiax Flow ni la app Zion estan disponibles aun, por lo que el repositorio no es utilizable de forma inmediata por terceros.
- Rendimiento variable: la velocidad depende de la longitud del prompt, los ajustes de muestreo y la temperatura del dispositivo; el calentamiento reduce el throughput en conversaciones largas.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo.
- Sesgos e idiomas: no se dispone de informacion sobre sesgos conocidos ni sobre los idiomas soportados.
- Contexto: no se especifica la longitud total de contexto; solo se conoce la ventana deslizante de 513 tokens en 35 capas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la dependencia de un motor no publicado limita su aplicacion en produccion por ahora.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/flint-VortiaxFlow-GGUF
- Modelo base Flint (RecursiveSI): https://huggingface.co/RecursiveSI/flint
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/flint-GGUF
- llama.cpp (base de Vortiax Flow): https://github.com/ggml-org/llama.cpp
