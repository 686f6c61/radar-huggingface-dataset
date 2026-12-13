# Kotonoha-IME/Kotonoha

## Resumen

Kotonoha-KKC-24M-Q4 es un modelo de lenguaje de pequeno tamano (24,2 millones de parametros) desarrollado por Kotonoha-IME para una tarea muy especifica: el reordenamiento y la puntuacion de candidatos en la conversion de kana a kanji (kana-kanji henkan, KKC) dentro de un teclado de entrada (IME) para japones en Android. No es un modelo de proposito general ni un chatbot: su unica funcion es asignar una puntuacion a cada candidato de conversion generado por el motor del IME, de modo que la opcion mas probable aparezca primero. Esta integrado en la aplicacion "Kotonoha IME" (ことのは入力).

Arquitectonicamente es un transformer decoder-only de 8 capas, dimension oculta 512, 8 cabezas de atencion y FFN de 1.536, con una longitud maxima de secuencia de 128 tokens y un vocabulario de 6.144 entradas (5.061 IDs activos, 4.802 caracteres). Los pesos se almacenan en un formato Q4 propietario con group size 32, con pesos de vocabulario de entrada y salida compartidos y escalas de cuantizacion tambien compartidas, lo que reduce el peso total a unos 14,69 MiB distribuidos en cinco ficheros.

Su relevancia practica esta en el despliegue en dispositivo: el modelo esta disenado para inferencia en CPU de movil (4 hilos, sin spinning) y se distribuye como ONNX cuantizado, no como pesos Transformers convencionales. La model card es transparente sobre el proceso de entrenamiento (inicializacion aleatoria, adaptacion a KKC, destilacion desde un modelo maestro y aprendizaje consciente de la cuantizacion Q4) y sobre las limitaciones de su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 24.200.192 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | Q4 propietario, group size 32 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 (pesos y partes propias; datos y material de terceros bajo sus propias condiciones) |
| Formato de pesos | 5 ficheros propios con estructura en model.json y grafo/implementacion propia; exportacion ONNX; no compatible con carga estandar de Transformers |
| Capas / dimension oculta / cabezas | 8 / 512 / 8 |
| FFN | 1.536 |
| Vocabulario | 6.144 entradas, 5.061 IDs activos, 4.802 caracteres |
| Peso de los pesos | 15.405.056 bytes (14,69140625 MiB) |
| Tamano total (5 ficheros) | 15.464.409 bytes |
| Inferencia IME de referencia | E1_opt-B, CPU 4 hilos, spinning desactivado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only compacto de 8 capas con dimension oculta 512, 8 cabezas de atencion y FFN de 1.536, limitado a secuencias de 128 tokens. Comparte los pesos de embedding de entrada y de la proyeccion de salida, y tambien comparte las escalas de cuantizacion entre ambos, lo que contribuye a mantener el peso en torno a 14,7 MiB. La salida se usa para puntuar candidatos de conversion kana-kanji, no para generar texto libre.

El entrenamiento parte de una inicializacion aleatoria seguida de preentrenamiento sobre texto natural, y despues una fase de adaptacion especifica a la tarea KKC basada en lecturas y candidatos. Se aplica destilacion a partir de las puntuaciones de un modelo maestro independiente (llm-jp/llm-jp-4-8b-base, revision eb7a6efc0e28d180ad1efb26a399f340042f51eb) y un entrenamiento consciente de la cuantizacion Q4, guardando finalmente los pesos en el formato Q4 propietario con group size 32. La model card distingue explicitamente entre datos usados para entrenamiento directo, datos usados solo para puntuacion por el maestro y referencias empleadas para deduplicacion, y no distribuye el corpus original ni las salidas del maestro por ejemplo.

## Capacidades

- Puntuacion de candidatos de conversion kana-kanji dentro de un IME: ordena las alternativas de conversion para que la mas probable aparezca primero.
- Modelado de contexto corto en japones: secuencias de hasta 128 tokens, suficiente para frases y lecturas tipicas de entrada.
- Inferencia en CPU de dispositivo movil: disenado para ejecutarse con 4 hilos y sin spinning, con un peso de modelo inferior a 15 MiB.
- Cuantizacion integrada: el modelo se entrena teniendo en cuenta la cuantizacion Q4, de modo que la version desplegada es la version evaluada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta vision, audio ni modo de pensamiento.
- No es un modelo de dialogo: la model card indica explicitamente que no es un modelo conversacional de proposito general.
- Multilingue: solo japones.

## Casos de uso

- Teclado japones en Android: integrado en la aplicacion Kotonoha IME para reordenar los candidatos de conversion kana-kanji mientras el usuario escribe, mejorando la primera opcion propuesta sin salir del dispositivo.
- Correccion de conversion en entradas cortas: al puntuar lecturas y candidatos de frases de hasta 128 tokens, ayuda a resolver ambiguedades tipicas del japones (homofonos, nombres propios frecuentes) en el momento de la escritura.
- Procesamiento 100% local y privado: al ejecutarse en CPU del telefono con un modelo de menos de 15 MiB, permite conversion sin enviar texto del usuario a servidores externos.
- Integracion en otros IME o editores japoneses: cualquier motor de conversion que genere una lista de candidatos puede usar este modelo como reordenador, siempre que se implemente el formato de pesos y el grafo de inferencia propios.
- Investigacion sobre modelos compactos: sirve como caso de estudio de destilacion hacia un modelo de 24M de parametros con entrenamiento consciente de cuantizacion Q4 y despliegue en dispositivo.
- Evaluacion de tecnicas de cuantizacion: el formato Q4 con group size 32 y pesos compartidos es un ejemplo reproducible de compresion agresiva manteniendo una tarea concreta funcional.
- Filtrado y puntuacion de listas de candidatos en pipelines de texto japones: como componente ligero para reordenar alternativas generadas por un diccionario o un motor externo.

## Benchmarks y rendimiento

| Metrica | Modelo solo | Con motor IME y diccionario fijo |
|---|---|---|
| Allowed Top-1 | 66,14% | 69,16% |
| Strict Top-1 | 65,16% | 68,00% |

La evaluacion se realizo sobre 6 documentos publicos con 5.003 lineas (4.912 entradas unicas), agregadas ponderando por numero de lineas. La propia model card advierte que el conjunto incluye solapamiento y exposicion con material de entrenamiento y desarrollo conocido, por lo que no es una evaluacion completamente sobre datos no vistos. La seleccion de checkpoint uso datos internos distintos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no procede inventarlos.

## Requisitos de hardware

- VRAM/espacio de pesos: aproximadamente 14,69 MiB de pesos (15.464.409 bytes en los cinco ficheros), mas el coste de activaciones y del grafo de inferencia.
- Inferencia de referencia: CPU de movil con 4 hilos y spinning desactivado (perfil E1_opt-B), lo que confirma que no requiere GPU.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. Cualquier GPU moderna podria ejecutarlo, pero no es el objetivo de despliegue.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles; no necesita GPU dedicada.
- Opciones de despliegue: implementacion propia del autor con los cinco ficheros y el grafo ONNX; no es compatible con la carga estandar de Transformers, por lo que vLLM, llama.cpp, Ollama o TGI no lo soportan de forma nativa.
- Latencia y throughput: la model card remite a PERFORMANCE.md para las condiciones de medida; no se proporcionan cifras concretas de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Kotonoha-KKC-24M-Q4 | 24,2M | 128 tokens | Puntuacion de candidatos KKC para IME | Apache-2.0 | Q4 propio / ONNX |
| llm-jp-4-8b-base (maestro) | 8B (aprox.) | no disponible | Modelo base de lenguaje japones | no disponible | Transformers |
| Modelos IME neuronales comerciales (p. ej. integrados en Google Japanese Input o ATOK) | no disponible | no disponible | Conversion kana-kanji | propietaria | no disponible |

No se dispone de datos publicos comparables de otros modelos de puntuacion KKC de tamano similar en la informacion proporcionada; la comparativa con el modelo maestro es relevante solo como origen de la destilacion, no como alternativa de despliegue.

## Limitaciones y advertencias

- No es un modelo de proposito general: no debe usarse para dialogo, generacion de texto libre ni tareas fuera de la puntuacion de candidatos KKC.
- Longitud de contexto muy limitada (128 tokens), lo que restringe su uso a frases y lecturas cortas.
- Solo japones; no hay soporte multilingue.
- La evaluacion publica incluye solapamiento con material de entrenamiento y desarrollo conocido, por lo que las cifras de Top-1 pueden estar optimistas respecto a datos completamente nuevos.
- La propia model card reconoce posibles errores de conversion y sesgos derivados de los datos y del diccionario de candidatos.
- No se garantiza la ausencia de memorizacion de datos de entrenamiento ni la ausencia de problemas de derechos sobre los datos.
- La licencia Apache-2.0 cubre las partes propias y los pesos en la medida en que el autor puede licenciarlos; los datos de entrenamiento, el modelo maestro y materiales de terceros mantienen sus propias condiciones (ver LICENSE_SCOPE.md, DATA_ATTRIBUTION.txt y TRAINING_REFERENCES.md).
- El modelo no se carga con Transformers estandar; requiere la implementacion propia y los cinco ficheros con nombres exactos, lo que limita su portabilidad a otros entornos.
- No se ofrece reproducibilidad completa del proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kotonoha-IME/Kotonoha
- Repositorio de la aplicacion e implementacion de inferencia: https://github.com/Kotonoha-IME/kotonoha-ime/tree/v1.0.0-rc4
- Referencia tecnica de inferencia: https://github.com/Kotonoha-IME/kotonoha-ime/blob/v1.0.0-rc4/TECHNICAL_REFERENCE.md
- Precision de conversion y rendimiento de ejecucion: https://github.com/Kotonoha-IME/kotonoha-ime/blob/v1.0.0-rc4/PERFORMANCE.md
- Limitaciones conocidas: https://github.com/Kotonoha-IME/kotonoha-ime/blob/v1.0.0-rc4/KNOWN_LIMITATIONS.md
- Modelo maestro citado: https://huggingface.co/llm-jp/llm-jp-4-8b-base
