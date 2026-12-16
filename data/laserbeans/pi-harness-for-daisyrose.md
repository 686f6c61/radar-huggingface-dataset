# laserbeans/pi-harness-for-daisyrose

## Resumen

`laserbeans/pi-harness-for-daisyrose` es un repositorio experimental que contiene adaptadores LoRA en formato GGUF, no un modelo completo. Lo publica el usuario `laserbeans` y su proposito es transferir el adaptador PI-harness, originalmente entrenado para la arquitectura Qwen3.8-27B, sobre el modelo afinado `RadixArk/DaisyRose-27B`, del que se indica que comparte arquitectura y tokenizador con Qwen3.8-27B.

El repositorio incluye unicamente la LoRA PI-harness empaquetada para DaisyRose, en dos cuantizaciones (F16 y Q8_0), con rango 32 y alpha 32 sobre 256 pares de tensores. La model card documenta tambien un experimento adicional de extraccion del delta de pesos entre Qwen3.8-27B y DaisyRose mediante SVD de rango 32, y su concatenacion sin perdida con la LoRA PI-harness, aunque ese artefacto combinado no se distribuye en este repositorio.

Su relevancia es metodologica: sirve como banco de pruebas para estudiar la transferencia de adaptadores entre modelos derivados por fine-tuning completo y para medir la fidelidad de serializacion y cuantizacion de LoRAs en GGUF. No es un modelo listo para produccion ni cuenta con evaluaciones de calidad publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer de la familia Qwen3.8 (modelo base: RadixArk/DaisyRose-27B) |
| Parametros totales | No disponible (el repositorio contiene adaptadores, no pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 y Q8_0 (solo para los ficheros de adaptador) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (adaptadores LoRA; no son pesos PEFT `adapter_model.safetensors`) |

Ficheros incluidos:

| Fichero | Formato | Tamano | Pares de tensores | Rango | Alpha |
|---|---|---:|---:|---:|---:|
| `PI-Harness-for-DaisyRose-F16.gguf` | F16 | 304,03 MiB | 256 | 32 | 32 |
| `PI-Harness-for-DaisyRose-Q8_0.gguf` | Q8_0 | 161,53 MiB | 256 | 32 | 32 |

## Arquitectura y entrenamiento

El artefacto es una LoRA de rango 32 con alpha 32 aplicada sobre 256 pares de tensores del modelo base. La model card indica que la LoRA PI-harness se creo originalmente para la arquitectura Qwen3.8-27B (fuente: `harness-hub/Qwen3.8-27B-pi-adapted`) y se transfiere a DaisyRose por compatibilidad arquitectonica, sin haber sido entrenada contra los pesos finales de DaisyRose. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO para esta LoRA.

El experimento de fondo descrito en la model card es la extraccion de un adaptador SVD de rango 32 que aproxima la diferencia de pesos `DaisyRose - Qwen3.8`. Segun el autor, la extraccion retuvo aproximadamente el 11 % de la energia cuadratica media del delta, con un error de reconstruccion relativo de Frobenius medio por tensor del 94,3 %. Esas cifras miden la reconstruccion del delta de pesos, no la calidad de las respuestas. El delta extraido se combino despues con la LoRA PI-harness mediante concatenacion de rango sin perdida sobre tensores compartidos: 400 pares de tensores en total (224 compartidos, 32 solo de PI, 144 solo del delta de DaisyRose), con los 224 compartidos a rango 64 y el resto a rango 32. Ese adaptador combinado representa un delta respecto a Qwen3.8-27B y no debe aplicarse sobre DaisyRose, ya que duplicaria el cambio de DaisyRose; ademas, no forma parte de los ficheros publicados en este repositorio.

## Capacidades

- No se han documentado capacidades especificas del adaptador en la informacion disponible.
- El modelo base declarado es de generacion de texto (`text-generation`), por lo que la capacidad esperada es la del propio modelo base, no verificada para este adaptador.
- No hay evidencia publicada de soporte de tool calling, function calling ni uso en agentes para este adaptador.
- No hay evidencia publicada de capacidades multilingues, vision, audio ni modo de razonamiento extendido.
- Las unicas comprobaciones realizadas por el autor son pruebas de coherencia basicas (smoke tests) con Ternary Bonsai 2 27B, no con DaisyRose-27B: prompts de aritmetica, Python y Blender con el delta de DaisyRose, y una prueba de los 30 primeros numeros de Fibonacci en las condiciones base, solo PI y fusionada. El propio autor advierte que estas pruebas no demuestran capacidad de tarea ni mejora atribuible al adaptador.

## Casos de uso

- Investigacion sobre transferencia de LoRA entre modelos derivados: el repositorio permite estudiar como se comporta un adaptador entrenado para Qwen3.8-27B al aplicarse sobre un fine-tune completo de ese mismo modelo, comparando con la linea base sin adaptador.
- Validacion de fidelidad de serializacion GGUF: los datos de verificacion (similitud coseno media de 1,000000 en F16 y 0,999977 en Q8_0, con error relativo medio de 0,00024 y 0,00684 respectivamente) sirven como referencia para pipelines de conversion de LoRA a GGUF.
- Estudio de cuantizacion de adaptadores: la comparacion entre F16 (304,03 MiB) y Q8_0 (161,53 MiB) permite medir el impacto de la cuantizacion en el tamano y la fidelidad de factores, sin fallbacks F16 en el fichero Q8_0.
- Reproduccion de experimentos de aproximacion de deltas de pesos: el metodo SVD de rango 32 descrito puede replicarse para analizar cuanto de un fine-tune completo es capturable por un adaptador de bajo rango.
- Pruebas de concatenacion de rango de adaptadores: el esquema de fusion (224 tensores compartidos a rango 64, resto a rango 32) es un caso practico para validar herramientas de merge de LoRAs.
- Evaluacion comparativa de adaptadores en entornos de investigacion: el autor propone evaluar la LoRA PI-only sobre DaisyRose frente a una linea base sin adaptador con prompts repetibles y puntuacion especifica de tarea, lo que constituye un caso de uso directo para quien quiera completar ese trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son de fidelidad de serializacion y cuantizacion, no de calidad de tarea:

| Metrica | F16 | Q8_0 |
|---|---:|---:|
| Similitud coseno media frente a la LoRA fuente | 1,000000 | 0,999977 |
| Error relativo medio | 0,00024 | 0,00684 |
| Tensores con fallback F16 | No aplica | 0 |

Para el artefacto combinado (no incluido en el repositorio) el autor reporta:

| Metrica | F16 | Q8_0 |
|---|---:|---:|
| Similitud coseno media | 1,000000 | 0,999971 |
| Similitud coseno minima | 1,000000 | 0,999962 |
| Error relativo medio | 0,00031 | 0,00763 |
| Fallbacks F16 | 0 | 0 |

## Requisitos de hardware

- Los ficheros del repositorio son adaptadores, no modelos completos: el requisito de VRAM viene determinado por el modelo base `RadixArk/DaisyRose-27B`, cuyo tamano de pesos y requisitos no se detallan en la informacion disponible.
- El tamano del repositorio es de 0,5 GB, coherente con adaptadores de 304,03 MiB (F16) y 161,53 MiB (Q8_0).
- Se requiere un runtime GGUF con soporte de adaptadores LoRA; la model card no especifica runtimes concretos ni recomienda vLLM, llama.cpp, Ollama o TGI de forma explicita.
- La model card indica cargar un solo fichero de cuantizacion a la vez, empezar con escala de adaptador 1,0 y no cargar ninguno como modelo independiente.
- No hay datos de latencia ni throughput publicados.
- No hay datos publicados sobre si el modelo base cabe en GPU de consumo; el recuento de parametros del repositorio aparece marcado como no verificado y no debe usarse para inferir VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `laserbeans/pi-harness-for-daisyrose` | Adaptador LoRA GGUF (rango 32) | No disponible (adaptador) | No disponible | No disponible | Hugging Face, 113 descargas, 0 likes |
| `RadixArk/DaisyRose-27B` | Modelo base completo (fine-tune de Qwen3.8-27B) | No disponible | No disponible | No disponible | Hugging Face |
| `harness-hub/Qwen3.8-27B-pi-adapted` | LoRA PI-harness original para Qwen3.8-27B | No disponible | No disponible | No disponible | Hugging Face |
| `laserbeans/DaisyRose-27B-Experimental-LoRA-gguf` | LoRA experimental de DaisyRose sin fusion con PI-harness | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: son adaptadores GGUF que deben cargarse sobre `RadixArk/DaisyRose-27B` con un runtime compatible con LoRA; cargarlos como modelo independiente no es valido.
- La LoRA PI-harness no se entreno contra los pesos finales de DaisyRose; la compatibilidad se asume por compartir arquitectura con Qwen3.8-27B y no esta validada.
- No se ha completado ninguna evaluacion dedicada de la LoRA PI-only sobre DaisyRose frente a una linea base sin adaptador.
- Las pruebas realizadas por el autor se hicieron con Ternary Bonsai 2 27B, no con DaisyRose-27B, y son comprobaciones de coherencia basica, no benchmarks.
- En una prueba de Python, la salida con y sin adaptador fue coherente en ambos casos y practicamente identica, por lo que no se demostro mejora medible.
- La aproximacion SVD del delta de DaisyRose es con perdida: retuvo aproximadamente el 11 % de la energia cuadratica media del delta y presenta un error relativo de Frobenius medio por tensor del 94,3 %; estas cifras no miden calidad de respuestas.
- El adaptador combinado (PI + delta de DaisyRose) no se distribuye en este repositorio y, si se usara, representa un delta respecto a Qwen3.8-27B: aplicarlo sobre DaisyRose duplicaria el cambio de DaisyRose.
- No se dispone de licencia declarada, lo que impide verificar si el uso comercial esta permitido.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- El propio autor recomienda ampliar las pruebas antes de hacer afirmaciones de calidad o mejora, y evaluar el adaptador combinado por separado si su comportamiento interesa.
- El repositorio contiene GGUF, no pesos PEFT `adapter_model.safetensors`, por lo que no es directamente compatible con flujos PEFT estandar sin conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/laserbeans/pi-harness-for-daisyrose
- Modelo base DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- LoRA PI-harness original para Qwen3.8-27B: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- LoRA experimental de DaisyRose sin fusion con PI-harness: https://huggingface.co/laserbeans/DaisyRose-27B-Experimental-LoRA-gguf/tree/main
- Modelo Qwen3.8-27B (referenciado en la model card como `Qwen/Qwen3.8-27B`): no disponible como enlace verificado en la informacion proporcionada
