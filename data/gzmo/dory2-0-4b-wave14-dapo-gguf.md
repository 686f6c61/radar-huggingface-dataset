# gzmo/Dory2.0-4B-Wave14-DAPO-GGUF

## Resumen

Dory2.0-4B-Wave14-DAPO-GGUF es una cuantizacion GGUF de 3,66 GiB del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario gzmo. El modelo subyacente es un transformer recurrente en bucle (looped transformer) de tipo nGPT, con 4.116.202.816 parametros totales, entrenado con DAPO (RL on-policy con recompensas verificables, RLVR) sin SFT off-policy. Esta orientado a inferencia en el borde (edge AI) mediante llama.cpp.

La ficha destaca por una receta de cuantizacion mixta que fija el nucleo recurrente en Q8_0 (RecQ8) y las capas de entrada/salida y no recurrentes en Q5 (IOQ5), lo que permite mantener precision en la parte recurrente con un peso total de 3,66 GiB. Ademas, incorpora decodificacion especulativa automatica sin pesos extra: el propio modelo a profundidad recurrente L=1 actua como borrador de la ejecucion a L=4, con un coste de VRAM adicional nulo.

El autor declara un 91,07 % de precision combinada (1.949 de 2.140) en un banco interno denominado ext-bench (HumanEval + MBPP + BFCL + GSM8K) a profundidad L=4, y recomienda L=4 como profundidad por defecto. El modelo solo soporta ingles y se distribuye bajo la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en bucle (looped transformer) tipo nGPT, con profundidad recurrente configurable (L) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta: nucleo recurrente en Q8_0 (RecQ8), capas de I/O y no recurrentes en Q5 (IOQ5) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | GGUF (fichero unico de 3,66 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer recurrente en bucle de tipo nGPT: un mismo bloque de capas se aplica repetidamente un numero configurable de veces (profundidad recurrente L). En la cuantizacion publicada, el nucleo recurrente se mantiene en Q8_0 para preservar la fidelidad del bucle, mientras que las capas de entrada/salida y las no recurrentes se cuantizan a Q5. El autor documenta leyes de comportamiento verificadas sobre la profundidad: L=2 alcanza 89,02 % (1.905/2.140) con 218,8 J por intento en modo interactivo; L=4 es el optimo con 91,07 % (1.949/2.140); L=3 (impar) queda dominado por profundidades pares; y L=6 cae 15 puntos porcentuales sin entrenamiento con profundidad estocastica.

El entrenamiento se realizo con DAPO puro on-policy (0 % SFT off-policy), segun el autor, porque las arquitecturas nGPT en bucle degradan bajo SFT off-policy (-0,56 pp en GSM8K). La innovacion operativa principal es la decodificacion especulativa automatica sin pesos extra: la ejecucion a L=1 de los mismos 3,66 GiB actua como borrador para la ejecucion a L=4, con 0 VRAM adicional y perdida nula. Con K=6 tokens de borrador, el coste energetico baja de 351,3 J a 276,99 J por intento en modo interactivo (-22,0 %) y a 177,54 J en modo batched con -np 4 (2,00x frente a L=4 base, 5,492 correct/kJ).

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso mediante profundidad recurrente configurable (L=2 a L=4).
- Generacion de codigo y resolucion de problemas de programacion (evaluado en HumanEval y MBPP).
- Razonamiento matematico (evaluado en GSM8K).
- Soporte de tool calling / function calling (evaluado en BFCL).
- Decodificacion especulativa automatica integrada en llama.cpp-dory2 (commit cd7b4c9 o posterior) mediante las banderas --spec-dory-draft-loops y --spec-draft-n-max.
- Modo conversacional (tag conversational en el Hub).
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistente de codigo en el borde: el modelo puede generar y completar codigo en ingles con 91,07 % de precision combinada en HumanEval y MBPP, ejecutandose en 3,66 GiB de VRAM o RAM, lo que permite desplegarlo en portatiles o dispositivos con GPU consumer.
- Agentes con tool calling en entornos con restricciones energeticas: el soporte de BFCL y la decodificacion especulativa sin pesos extra reducen el coste por intento a 177,54 J en modo batched, adecuado para agentes que ejecutan muchas llamadas a funciones en paralelo.
- Razonamiento matematico en produccion de bajo consumo: GSM8K forma parte del banco de evaluacion; con L=4 y self-speculation se mantiene la precision maxima mientras se reduce el consumo respecto a la ejecucion base.
- Cascada de enrutamiento por dificultad: el autor recomienda usar este modelo como Tier-1 detras de Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF (Tier-0) en una cascada determinista con bwrap y escalado del 10 %, lo que reduce el consumo un 44,8 % frente a Dory2 L=4 en solitario y supera a ambos modelos por separado.
- Servicio de inferencia local con llama-server: los comandos verificados con --dory-loops 4, --spec-dory-draft-loops 1 y --spec-draft-n-max 6 permiten levantar un endpoint compatible con la API de llama.cpp en configuracion interactiva (-np 1) o batched (-np 4).
- Prototipado de investigacion en RLVR y arquitecturas recurrentes: al ser un modelo entrenado con DAPO puro on-policy y con profundidad recurrente ajustable, sirve para estudiar el efecto de L en la precision y el coste energetico sin reentrenar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Modelo / configuracion | Banco | Metrica | Valor |
|---|---|---|---|
| Dory2.0-4B-Wave14DAPO-RecQ8-IOQ5 (L=4, self-spec) | ext-bench (HumanEval + MBPP + BFCL + GSM8K, n=2140) | 4-Axis Combined Accuracy | 91,07 % (1.949/2.140) |
| Dory2.0-4B-Wave14DAPO (L=2) | ext-bench (n=2140) | Precision combinada | 89,02 % (1.905/2.140) |
| Wave3DELLA L=4 | ext-bench (n=2140) | Precision combinada | 90,93 % (+16/-13 frente a L=4) |

El autor reporta ademas que L=4 supera a L=2 en +2,06 pp con p = 4,6e-5, y que L=6 cae 15 pp sin entrenamiento con profundidad estocastica. No se han publicado resultados desglosados por tarea (HumanEval, MBPP, BFCL, GSM8K por separado) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,66 GiB de pesos en el fichero GGUF unico; el autor no publica el pico de memoria adicional por contexto KV.
- GPU recomendadas: no disponible de forma explicita; por tamano, cabe en GPU consumer con 6-8 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPU de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, al ser un modelo de 4,1 B de parametros cuantizado a 3,66 GiB.
- Opciones de despliegue: llama.cpp-dory2 (commit cd7b4c9 o posterior) con llama-server; requiere esa build para las banderas de self-speculation (--spec-dory-draft-loops 1). No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: el autor reporta coste energetico por intento de 276,99 J en interactivo (K=6) y 177,54 J en batched con -np 4 (2,00x frente a L=4 base, 5,492 correct/kJ). No se publican tokens por segundo.
- Profundidad recomendada: L=4 como valor por defecto; evitar profundidades impares (L=3) y no superar L=4 (L=6 pierde 15 pp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-Wave14-DAPO-GGUF | 4,12 B | No disponible | 91,07 % en ext-bench (L=4, self-spec) | NVIDIA Open Model License | GGUF en HF (0 descargas, 0 likes) |
| Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF | No disponible | No disponible | No disponible (recomendado como Tier-0 en cascada) | No disponible | GGUF en HF |
| Wave3DELLA L=4 | No disponible | No disponible | 90,93 % en ext-bench (L=4) | No disponible | No disponible |

La comparativa se limita a los modelos mencionados en la model card; no hay datos suficientes para comparar con alternativas de la misma categoria fuera de ese conjunto.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Requiere la build llama.cpp-dory2 (commit cd7b4c9 o posterior) para la self-speculation; otras builds de llama.cpp no reconoceran --spec-dory-draft-loops.
- La profundidad recurrente debe mantenerse en L=4 como maximo; L=6 degrada 15 pp sin entrenamiento con profundidad estocastica y las profundidades impares (L=3) quedan dominadas.
- El entrenamiento es DAPO on-policy puro sin SFT; el autor advierte de que el SFT off-policy degrada las arquitecturas nGPT en bucle (-0,56 pp en GSM8K).
- Licencia NVIDIA Open Model License: es necesario confirmar los terminos exactos del modelo base upstream antes de redistribuir.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en conversaciones largas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento declarado.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/Dory2.0-4B-Wave14-DAPO-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
