# gzmo/GZ-Dory2-4B-GGUF

## Resumen

GZ-Dory2-4B-GGUF es una cuantizacion GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario gzmo. El modelo resultante se denomina internamente Dory2.0-4B-Wave14DAPO-RecQ8-IOQ5, pesa 3,66 GiB y esta pensado para inferencia en llama.cpp con soporte especifico para arquitecturas de transformer recurrente en bucle (looped transformer / nGPT).

El problema que aborda es doble. Por un lado, comprimir un modelo de 4.116.202.816 parametros a 3,66 GiB fijando el nucleo recurrente en Q8_0 y las capas de entrada/salida y no recurrentes en Q5. Por otro, aplicar un entrenamiento de RL on-policy con DAPO (sin SFT off-policy) que preserva la variedad recurrente del modelo base, algo que, segun el autor, el SFT degrada.

Es relevante ahora porque propone un esquema de decodificacion especulativa sin pesos extra: la misma matriz de pesos se ejecuta en una vuelta (L=1) como borrador y en cuatro vueltas (L=4) como objetivo, con un modo de cache KV `last_loop`. El autor reporta un 91,07 % de precision combinada en un banco propio (ext-bench, n=2140) con una huella de 3,66 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en bucle (looped transformer / nGPT) con profundidad recurrente configurable |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE; la variacion de computo viene de las vueltas recurrentes L) |
| Longitud de contexto | No disponible en la model card (las ordenes de servicio usan `-c 4096` y `-c 8192`; la prueba de contexto largo mas alta declarada es RULER/NoLiMa 16K) |
| Tipos de cuantizacion | Receta RecQ8-IOQ5: nucleo recurrente a Q8_0, capas de E/S y no recurrentes a Q5 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | GGUF (un unico fichero de 3,66 GiB, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente en bucle de inspiracion nGPT (normalized GPT) en el que un mismo bloque se aplica varias veces, con la profundidad recurrente numerica controlable en tiempo de ejecucion mediante la opcion `dory2.num_loops`. El autor documenta una ley empirica de profundidad: L=2 ofrece 89,02 % en ext-bench; L=4 es el optimo con 91,07 %; L=3 queda dominado por las profundidades pares; y L=6 pierde 15 puntos porcentuales sin entrenamiento con profundidad estocastica. El banco de 2.140 elementos se reparte en HumanEval (143/164), MBPP (191/257), BFCL (370/400) y GSM8K (1.245/1.319).

En entrenamiento, la model card insiste en que se uso DAPO puramente on-policy con RLVR (0 SFT off-policy), lo que segun el autor evita una perdida de 0,56 puntos porcentuales en GSM8K observada con SFT. La decodificacion especulativa usa L=1 de los mismos pesos como borrador de L=4, sin VRAM de pesos adicional (aunque si se asigna un contexto KV distinto para el borrador). La cache KV se limita con `dory2.recurrent_kv_cache_mode=str:last_loop`, que reserva el espacio de una sola vuelta en lugar de `per_loop`. Las ordenes de servicio verificadas usan `--spec-dory-draft-loops 1 --spec-draft-n-max 6` sobre `llama.cpp-dory2`, commit `cd7b4c9`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y resolucion de problemas: GSM8K con 1.245/1.319 y MATH-500 con 129/262 en el modo de 4 vueltas con especulacion.
- Generacion de codigo: HumanEval 143/164, MBPP 191/257, LiveCodeBench v5/v6 con 123/342 y BigCodeBench-Hard con 6/148.
- Llamada a funciones y tool calling: BFCL con 370/400.
- Contexto largo: RULER/NoLiMa 16K con 98/100.
- Modo de razonamiento controlable: el servidor se lanza con `--reasoning-budget 0`, es decir, con presupuesto de razonamiento desactivado por defecto.
- Decodificacion especulativa propia sin pesos adicionales (borrador L=1, objetivo L=4).
- Inferencia en llama.cpp con `--jinja` para plantillas de chat y ejecucion por lotes (`-np`).

## Casos de uso

- Asistente de codigo local en estaciones de trabajo: el fichero de 3,66 GiB cabe en una GPU de consumo y, con la especulacion L=1 a L=4, elabora codigo y pasa suites tipo HumanEval/MBPP con la mitad de computo que un L=4 sin especulacion.
- Agente con llamadas a herramientas: el BFCL de 370/400 indica que puede integrarse en orquestadores que emiten JSON de funcion; conviene servirlo con `--jinja` para que la plantilla de chat gestione el turno de herramienta.
- Servicio por lotes con ahorro energetico: la configuracion `-np 4`, `-c 8192` con `last_loop` reduce el consumo a 177,54 J por intento (5,492 aciertos por kJ) frente a 351,5 J de L=4 base, lo que lo hace adecuado para colas asincronas en nodos con presupuesto de energia.
- Analisis de documentos largos de hasta 16K tokens: la tasa de 98/100 en RULER/NoLiMa 16K permite resumir o responder sobre contratos, informes o registros de telemetria en una sola pasada, sin fragmentar.
- Razonamiento matematico asistido en un entorno de pruebas: con MATH-500 al 49,24 % sirve para explicaciones paso a paso; para AIME (21,67 %) solo es viable con verificacion humana o con un verificador externo.
- Evaluacion comparativa en memoria reducida: util como linea base de 4B cuantizado para medir la brecha frente a modelos mayores en bancos mixtos de codigo, herramientas y matematicas con presupuesto de VRAM fijo.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, `verified: false`):

| Banco | Resultado | Metrica |
|---|---:|---|
| ext-bench (HumanEval + MBPP + BFCL + GSM8K, n=2140) | 91,07 % | Precision combinada en 4 ejes con especulacion L=4 |
| HumanEval | 143/164 | Aciertos |
| MBPP | 191/257 | Aciertos |
| BFCL | 370/400 | Aciertos |
| GSM8K | 1.245/1.319 | Aciertos |
| MATH-500 L4-L5 (`n=262`) | 129/262 (49,24 %) | Tasa de acierto; 580,3 J de media |
| AIME 24/25 (`n=60`) | 13/60 (21,67 %) | Tasa de acierto; 2.755,4 J de media |
| LiveCodeBench v5/v6 (`n=342`) | 123/342 (35,96 %) | Tasa de acierto; 1.844,7 J de media |
| BigCodeBench-Hard (`n=148`) | 6/148 (4,05 %) | Tasa de acierto; 610,0 J de media |
| RULER / NoLiMa 16K (`n=100`) | 98/100 (98,00 %) | Tasa de acierto; 1.479,2 J de media |
| Combinado de la puerta dura (`n=912`) | 369/912 (40,46 %) | Tasa de acierto; 1.301,0 J de media |

Comparaciones declaradas por el autor:

| Comparacion | Dato |
|---|---|
| Frente al hermano Wave3DELLA L=4 | 90,93 % (1.946/2.140); +0,14 pp, p = 0,711, +16/-13 |
| Salto L=2 a L=4 (last_loop) | 89,02 % a 91,07 %; +2,06 pp, McNemar p = 4,61e-5 |
| Eficiencia interactiva (`-np 1`, K=6) | 276,99 J/intento, 39/40, 3,520 aciertos/kJ |
| Eficiencia por lotes (`-np 4`, K=6) | 177,54 J/intento, 1,98x frente a L=4 base |

## Requisitos de hardware

- Huella de pesos: 3,66 GiB en el unico fichero GGUF `Dory2.0-4B-Wave14DAPO-RecQ8-IOQ5.gguf`; el repositorio completo ocupa 3,9 GB.
- VRAM estimada: los pesos caben en GPU de consumo de 8 GB con margen para cache KV. La cache KV real depende del modo: una sola vuelta con `last_loop`, dos veces eso al usar especulacion L=1 (un contexto KV de borrador adicional) y unas 3,5 veces con `per_loop` mas borrador, segun el autor.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB para L=4 con `last_loop` y ventana de 4K; para `-c 8192 -np 4` se recomienda 12-16 GB. No se indican cifras especificas de A100/H100/RTX 4090 porque el carga con `-ngl 999`.
- Opciones de despliegue: `llama-server` del fork `llama.cpp-dory2` (commit `cd7b4c9`) con `-fa on`, `--jinja`, `--no-context-shift` y la opcion `--override-kv` para fijar `dory2.num_loops` y `dory2.recurrent_kv_cache_mode`. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y rendimiento: no se publican tokens por segundo; si se publican cifras de energia por intento (351,5 J en L=4 base, 276,99 J interactivo con especulacion, 177,54 J por lotes) medidas con NVML en 40 tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado declarado | Licencia |
|---|---|---|---|---|
| GZ-Dory2-4B-GGUF (Wave14DAPO) | 4.116.202.816 | RULER/NoLiMa 16K al 98 % | 91,07 % en ext-bench (n=2140) | NVIDIA Open Model License |
| GZ-Dory2-4B Wave3DELLA L=4 | 4.116.202.816 | Igual | 90,93 % en ext-bench (n=2140) | NVIDIA Open Model License |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4.116.202.816 | No disponible | No disponible | NVIDIA Open Model License |

No se dispone de resultados en esta informacion para comparar con modelos de 4B ajenos a la familia Dory2 (por ejemplo, otros cuantizados GGUF de codigo y herramienta). La unica referencia cuantitativa es la comparacion interna entre variantes y frente al modelo base sin cuantizar, cuyo rendimiento no se reporta.

## Limitaciones y advertencias

- Monolingue: solo ingles; no hay declaracion de capacidad en castellano ni en otros idiomas.
- La precision de 91,07 % es un dato declarado por el autor (`verified: false`) sobre un banco propio (ext-bench) cuyas dos ases de codigo incluidas (HumanEval y MBPP) son las versiones clasicas y el cruce de tareas puede no ser comparable con otros informes.
- Los resultados de la puerta dura muestran debilidades claras: BigCodeBench-Hard cae al 4,05 % y AIME al 21,67 %, por debajo de lo aceptable sin verificacion.
- Las cifras de energia y throughput de NVML y el barrido de profundidad L se midieron en el hermano Wave3DELLA, no en los pesos de este repositorio, segun reconoce la propia model card.
- No conviene ejecutar con profundidad recurrente L=6: pierde 15 pp sin entrenamiento con profundidad estocastica; las profundidades impares estan dominadas por las pares.
- La decodificacion especulativa anade un contexto KV de borrador: la VRAM real es aproximadamente el doble de la de un solo pase, no esta exenta de coste.
- Dependencia de un fork no oficial: `llama.cpp-dory2` en el commit `cd7b4c9`. Sin ese fork no se aplican las opciones de bucle ni de especulacion.
- Licencia NVIDIA Open Model License con clausulas adicionales; revisar condiciones para uso comercial y de redistribucion antes de desplegar en produccion.
- Riesgo de alucinacion propio de un 4B: no usar en tareas de alto riesgo (decisiones medicas, legales o financieras) sin verificacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/GZ-Dory2-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Pagina de laboratorio: https://www.gzmo.at
- Demo interactiva de Pareto: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Dataset de telemetria NVML: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
