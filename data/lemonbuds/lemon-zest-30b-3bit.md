# Lemonbuds/Lemon-Zest-30B-3bit

## Resumen

Lemon Zest 30B 3bit es una cuantizacion de 3 bits del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario Lemonbuds. No es un modelo nuevo ni ha sido entrenado de nuevo: sus pesos son una version cuantizada de los originales en BF16, con un formato propietario legible unicamente por el motor CPU-LLMs del mismo autor. Su proposito es ejecutar un modelo de 30B en procesadores de servidor x86 sin tarjeta grafica, con un peso en disco de 13,9 GB y una matriz en memoria de 12,30 GB.

La relevancia tecnica reside en que permite inferencia de contexto largo (hasta 131.072 tokens, con 118.784 utilizables en una maquina de 16 GB) en CPU gracias al uso de AMX de Intel (Sapphire Rapids o posteriores) o AVX-512 VBMI (Ice Lake en Intel, Zen 4 en AMD), alcanzando 15,4 tokens/s en tareas variadas y 12,4 tokens/s con 131.619 tokens de contexto, segun las mediciones del autor. Es la segunda iteracion de esta familia, junto a Lemon Drop, con mayor fidelidad al modelo original a cambio de un coste computacional ligeramente superior por token.

La licencia es Apache 2.0, aunque el modelo base procede de Meta y este artefacto no esta aprobado ni respaldado por Meta segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Muse Glimmer 1.5 30B, 52 capas); no disponible mas detalle |
| Parametros totales | 30B (nominal del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens; 118.784 utiles en servidor de 16 GB segun el autor |
| Tipos de cuantizacion | 3 bits mayoritario (casi tres cuartas partes de los pesos) y 4 bits en el resto, con codigos almacenados en tablas; formato propietario |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario del motor CPU-LLMs (no compatible con llama.cpp ni transformers); repositorio de 13,9 GB con fichero SHA256SUMS |
| Tamano en memoria | 12,30 GB de matrices mas el modelo borrador (drafter) de decodificacion especulativa |
| Modalidades | Solo texto (la parte de imagen del modelo original no esta incluida) |
| Decodificacion especulativa | Si, mediante modelo borrador incluido |

## Arquitectura y entrenamiento

El modelo subyacente, Muse Glimmer 1.5 30B, es un transformer de 52 capas. Sobre el se aplica un proceso de cuantizacion capa por capa mediante algebra lineal y busqueda, sin ningun paso de gradiente, utilizando aproximadamente 400.000 tokens de textos publicos y de respuestas generadas por el propio modelo. Casi tres cuartas partes de los pesos de las capas tienen 3 bits y el resto 4 bits, almacenados en tablas de codigos.

El artefacto incorpora decodificacion especulativa con un drafter incluido, orientada a acelerar la generacion autoregresiva sobre CPU. El autor declara que la distancia al original BF16 es menor que la de la version INT4 de Meta en texto plano (KL divergencia 50,6 frente a 67,8, por 1.000) y en respuestas propias (32,8 frente a 40,5), y practicamente equivalente en conversaciones del conjunto publico basalt-quality-v2 (69,0 frente a 71,0). No se ha realizado ningun entrenamiento adicional ni ajuste por preferencias.

## Capacidades

- Generacion de texto en ingles con contexto largo, validado por el autor sobre documentos de mas de 131.000 tokens.
- Razonamiento de multiples pasos: la model card menciona "private reasoning", es decir, razonamiento interno previo a la respuesta.
- Generacion de codigo: 8 de 8 programas con pruebas ocultas resueltos en las mediciones del autor, a unos 23 tokens/s.
- Comprension de documentos extensos y preguntas sobre ellos:
  - 28 de 28 respuestas correctas en 29 preguntas sobre un documento de 131.619 tokens.
  - 28 de 28 correctas tambien tras modificar un hecho del documento.
- Automatizacion de tareas variadas: 18 de 19 tareas verificables mediante programa resolverse con el muestreo por defecto.
- Decodificacion especulativa integrada para mejorar el rendimiento en CPU.
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.
- No hay capacidades de vision: la parte de imagen del modelo original ha sido eliminada.
- No se documenta soporte multilingue efectivo; los metadatos indican unicamente "en", aunque el conjunto de evaluacion de distancia incluye "diez lenguas" no especificadas.

## Casos de uso

- Analisis de documentos legales o normativos extensos en CPU: el modelo puede atender un documento de 131.000 tokens completo y responder preguntas en ingles, con 28 de 28 aciertos documentados en el conjunto del autor. Es adecuado cuando no hay GPU pero si un servidor x86 con AMX o AVX-512 VBMI.
- Asistentes de programacion en entornos aislados: el modelo resuelve tareas de codigo con verificacion automatica (8 de 8 en pruebas ocultas) y genera codigo a unos 23 tokens/s, util para pipelines sin GPU donde la confidencialidad impide usar servicios externos.
- Servidores de inferencia con memoria restringida: con 12,30 GB de matrices en memoria y 16 GB de RAM totales, encaja en maquinas economicas que no pueden alojar el modelo INT4 de Meta (14,21 GB) ni el BF16.
- Evaluacion de proximidad a modelos originales en investigacion: la model card aporta metricas reproducibles de KL divergencia frente al BF16, lo que permite estudiar el impacto de cuantizacion a 3 bits en un modelo de 30B.
- Procesamiento por lotes en CPU de tareas de generacion variada: 15,4 tokens/s con un usuario en 4 nucleos virtuales Xeon con AMX, suficiente para rellenado, resumen o clasificacion de lotes moderados.
- Entornos de desarrollo sin GPU para prototipado: el motor se compila con g++ 13 y Python 3 en Linux x86 y abre una conversacion en un solo comando, lo que reduce la friccion de pruebas locales de modelos grandes.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad al modelo BF16 (KL divergencia por 1.000, menor es mejor) y de velocidad. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica | Lemon Zest 30B 3bit | INT4 de Meta | Lemon Drop |
|---|---:|---:|---:|
| KL, 8.704 tokens de texto plano | 50,6 | 67,8 | 57,3 |
| KL, 5.827 tokens de respuestas propias | 32,8 | 40,5 | 43,4 |
| KL, 60 conversaciones basalt-quality-v2 (44.281 tokens) | 69,0 | 71,0 | 94,8 |
| Palabras que pierden mas de la mitad de probabilidad por 1.000 | 2,8 | 2,9 | 5,7 |

| Escenario (1 usuario, 131.619 tokens de contexto) | Tokens generados | Segundos | Tokens/s | Aciertos |
|---|---:|---:|---:|---|
| 40 tareas variadas, palabra mas probable | 18.327 | 1.473 | 12,4 | 18/19 verificables |
| 29 preguntas sobre el documento | 4.033 | 298 | 13,5 | 28/28 |
| Igual con un hecho cambiado | 4.024 | 317 | 12,7 | 28/28 con el nuevo hecho |
| 8 programas con pruebas ocultas | 8.293 | 554 | 15,0 | 8/8 |
| Seis piezas de prosa inglesa, dos pasadas | 5.838 cada una | 710 y 644 | 8,2 y 9,1 | - |
| Igual con INT4 de Meta, en turnos con este modelo | 5.965 cada una | 1.113 y 959 | 5,4 y 6,2 | - |

En contexto corto y en turnos con Lemon Drop, este modelo rinde 18,5, 15,2 y 17,3 tokens/s frente a 20,8, 15,4 y 20,6 de Lemon Drop: el autor concluye que no hay ganancia de velocidad y posiblemente una pequena perdida.

## Requisitos de hardware

- 12,30 GB de matrices en memoria mas el drafter; 13,9 GB de descarga.
- RAM recomendada: 16 GB para aprovechar hasta 118.784 tokens de contexto; con menos memoria el programa recorta la ventana y lo indica.
- CPU soportadas: Intel Xeon con AMX (Sapphire Rapids o posteriores) o procesadores Intel o AMD con AVX-512 VBMI (Ice Lake o posteriores en Intel; Zen 4 o posteriores en AMD).
- Para AVX-512 sin VBMI, solo AVX2 o Apple Silicon, el autor recomienda Lemon Drop o, con 24 GB o mas, los pesos INT4 de Meta.
- No requiere GPU; es un formato exclusivo de CPU y no funciona con llama.cpp ni con transformers.
- Despliegue: motor CPU-LLMs vía `python3 CPU-llms/engines/glimmer/src/setup.py` con g++ 13 o superior y Python 3 en Linux x86. Se necesita una copia del repositorio posterior al 25 de diciembre de 2026.
- Rendimiento medido: 15,4 tokens/s en 40 tareas con contexto corto y 4 nucleos virtuales de Xeon con AMX; 12,4 tokens/s con 131.619 tokens de contexto; 8 a 10 tokens/s en prosa y unos 23 tokens/s en codigo con contexto largo. El autor indica variacion de hasta un quinto del rendimiento a lo largo del dia y hasta un 30% entre ejecuciones iguales.
- Latencia de lectura del contexto: 131.619 tokens procesados en 24 minutos.
- Opciones de despliegue alternativas (vLLM, TGI, Ollama, llama.cpp): no disponibles para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Memoria | Uso en CPU | Licencia |
|---|---|---|---|---|---|---|
| Lemon Zest 30B 3bit | 30B (base) | 3/4 bits, formato CPU-LLMs | Hasta 131.072 | 12,30 GB (+drafter) | AVX-512 VBMI o AMX | Apache 2.0 |
| Lemon Drop 30B 3bit | 30B (base) | 3 bits, formato CPU-LLMs | 65.536 en sus pruebas (hasta 127.377 en algunas) | 12,95 GB | Cualquier AVX-512, AVX2 o Apple | Apache 2.0 |
| Muse Glimmer 1.5 30B INT4 (Meta, via Lemonbuds) | 30B (base) | 4 bits | No disponible | 14,21 GB | AVX-512 / CPU-LLMs | Apache 2.0 |
| Muse Glimmer 1.5 30B BF16 de Meta | 30B | BF16 | No disponible | No disponible | No orientado a CPU | Apache 2.0 |

Lemon Zest es mas ligero en memoria que INT4 de Meta (12,30 frente a 14,21 GB) y ofrece mayor fidelidad en texto plano y respuestas propias, pero exige instrucciones AVX-512 VBMI o AMX. Lemon Drop es mas rapido en procesadores sin esas extensiones y soporta un contexto utilizable menor en la misma maquina.

## Limitaciones y advertencias

- No es un modelo nuevo ni ha sido aprobado ni respaldado por Meta; su nombre es propio porque sus pesos difieren de cualquier version publicada por Meta.
- Solo funciona con el motor CPU-LLMs; no es compatible con llama.cpp ni con transformers, lo que limita la portabilidad y el ecosistema de herramientas.
- Idioma: los metadatos indican solo ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- Sesgos: no se ha publicado analisis de sesgos en la informacion disponible; al derivar del modelo de Meta, hereda los sesgos de este.
- Riesgo de alucinacion: no se cuantifica, pero el autor senala que una respuesta incorrecta se estaba escribiendo aun al alcanzar el limite de 768 tokens, lo que indica que el corte por longitud puede truncar razonamientos.
- Modo de muestreo: las pruebas usan la palabra mas probable; el comportamiento con muestreo estocastico no esta documentado en detalle.
- Contexto efectivo: aunque el modelo admite 131.072 tokens, en 16 GB de RAM solo caben 118.784, y el programa reduce la ventana automaticamente si no hay memoria.
- Rendimiento inconsistente: variaciones de hasta un 30% entre ejecuciones del mismo modelo y de hasta un quinto por hora del dia en el servidor de pruebas del autor, segun sus propios logs.
- Requisito de version: copias del repositorio CPU-LLMs anteriores al 25 de diciembre de 2026 no pueden leer estos pesos.
- Revision de cadena de suministro: el autor recomienda verificar la descarga con `sha256sum -c SHA256SUMS`.
- Sin vision: la parte de imagen del modelo original esta excluida.
- Licencia Apache 2.0 declarada por el usuario para un derivado cuantizado de un modelo de Meta; conviene verificar las condiciones de redistribucion para uso comercial en funcion de los terminos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lemonbuds/Lemon-Zest-30B-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante hermana Lemon Drop 30B 3bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Pesos INT4 de Meta para CPU: https://huggingface.co/Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs
- Motor CPU-LLMs, subdirectorio glimmer: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Repositorio principal CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Logs de ejecuciones: https://github.com/Lemonbuds/CPU-llms/tree/main/results/runs
- Conjunto de evaluacion basalt-quality-v2: https://huggingface.co/datasets/jesdga/basalt-quality-v2
