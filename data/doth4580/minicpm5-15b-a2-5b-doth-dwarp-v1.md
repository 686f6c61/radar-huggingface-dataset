# doth4580/MiniCPM5-15B-A2.5B-DotH-DWarp-v1

## Resumen

MiniCPM5-15B-A2.5B-DotH-DWarp-v1 es un modelo borrador (draft model) para decodificacion especulativa del modelo objetivo openbmb/MiniCPM5-15B-A2.5B, un transformer MoE de 28 capas con dimension oculta 2048 y vocabulario de 130.560 tokens. Lo desarrolla el usuario doth4580 sobre el borrador oficial DSpark de OpenBMB, del que hereda 62 tensores en BF16 mediante warm-start 1:1 (paridad exacta de 0.00e+00 en el paso 0) y al que anade 5,04 millones de parametros nuevos inicializados a cero. El resultado son 433,67 millones de parametros totales en 74 tensores BF16 (867,3 MB).

El modelo no genera texto de forma autonoma: su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica mediante rejection sampling de Leviathan, acelerando la inferencia del modelo grande. La innovacion principal es la ampliacion del tamano de bloque de B=7 a B=16 y la incorporacion de una cabeza Markov trilineal condicionada por contexto, edicion de borradores con carry-over y calibracion de muestreo para temperatura mayor que cero.

Es relevante porque mejora la tasa de aceptacion agregada un 34,6% respecto al DSpark original (de 4,042 a 5,440 tokens aceptados por paso) y hasta un 111,8% en el regimen de codigo y herramientas (de 3,623 a 7,675), con una calibracion de confianza mucho mejor (ECE de 0,0223 frente a 0,1190). Comparte embed_tokens y lm_head con el modelo objetivo, por lo que su huella de memoria adicional es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa: 5 capas GQA bidireccional por bloques (32Q / 2KV, head_dim=128, inter=8192, q_norm/k_norm, NeoX RoPE theta=5e6) con cabeza Markov trilineal |
| Parametros totales | 433.670.402 (74 tensores BF16) |
| Parametros activos | No aplica (no es MoE; el modelo objetivo si es MoE) |
| Longitud de contexto | No disponible de forma explicita; depende del modelo objetivo y de los taps en las capas [1, 7, 13, 19, 25] |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El borrador consta de 5 capas de atencion GQA organizadas en bloques bidireccionales que consumen las salidas post-capa de las capas 1, 7, 13, 19 y 25 del modelo objetivo (verificado con acc@0 = 100,0% en la compuerta en vivo). El contrato de bloques define el slot 0 como el token ancla en anchor_pos y los slots 1 a B-1 como token mascara (ID 5, `<|fim_prefix|>`), compatible con B=7 sin coste adicional y ampliable hasta B=16. Sobre la base DSpark, se anaden tres mecanismos inicializados a cero: un slot_pos_embed[16, 2048] para bloques de hasta 16 posiciones, una cabeza Markov trilineal que modula el sesgo bigrama estatico con delta_down (2048 a 256) y pair_gate (2048 a 1) condicionados por contexto, y compuertas de edicion (edit_gate, edit_proj, commit_embed) para edicion de borradores con carry-over y arbol pivote de doble rama.

El entrenamiento uso 35,66 millones de tokens nativos de rollouts del profesor Gold-BF16 (31.908 secuencias de entrenamiento y 490 de evaluacion bloqueada en 5 regimenes: prosa, razonamiento con thinking, codigo y herramientas, matematicas y contexto largo), cubriendo enable_thinking verdadero y falso y temperaturas T en {0,0; 0,7; 1,0}. La optimizacion fue de 1,5 epocas (1.994 pasos con DDP=8, grad_accum=3, 24 anclas por 16 slots por secuencia) con FP32MasterAdamW, lr_new=2e-4, lr_warm=5e-5, decaimiento coseno y warmup de 100 pasos. La mezcla de entrenamiento fue 45% bloques frios B=16, 30% edicion con carry-over (incluyendo 15% de negativos obsoletos corrompidos) y 25% bloques de arbol pivote de doble rama aislados por hermanos. La calibracion de muestreo usa KL forward multi-T escalada por T^2 sobre el vocabulario completo (130.560 tokens), penalizacion de cobertura base Top-64 solo por deficit y calibracion exacta de la probabilidad de aceptacion de Leviathan.

## Capacidades

- Propuesta de borradores especulativos para decodificacion acelerada del modelo objetivo MiniCPM5-15B-A2.5B.
- Generacion de cadenas de hasta 16 tokens por paso (B=16), con aceptacion de 7 a 8 o mas tokens por paso en codigo, herramientas y matematicas.
- Edicion de borradores con carry-over: reutiliza tokens ya aceptados y corrige borradores obsoletos mediante compuertas de edicion entrenadas.
- Arbol pivote de doble rama para explorar ramas alternativas hermanas en una segunda pasada.
- Cabeza Markov trilineal condicionada por contexto que modela dependencias bigrama ajustadas al contexto oculto.
- Calibracion de muestreo para temperatura mayor que cero (T=0,7 y T=1,0), con probabilidad de aceptacion de Leviathan exacta.
- Soporte bilingue ingles y chino heredado del modelo objetivo.
- No realiza generacion autonoma, razonamiento ni tool calling por si mismo: hereda esas capacidades del modelo objetivo al que acelera.

## Casos de uso

- Aceleracion de inferencia en produccion de MiniCPM5-15B-A2.5B: el borrador propone bloques de hasta 16 tokens que el modelo objetivo verifica, reduciendo el numero de pasos de decodificacion necesarios en cargas de trabajo de codigo y herramientas, donde la aceptacion sube un 111,8%.
- Servidores de generacion de codigo asistida: con 7,675 tokens aceptados por paso en el regimen code_tools, resulta adecuado para IDE y asistentes de autocompletado que necesitan baja latencia por token generado.
- Razonamiento matematico interactivo: el regimen math alcanza 6,871 tokens aceptados por paso a T=1,0 (7,388 a T=0,0), lo que reduce el tiempo de respuesta en pipelines de resolucion de problemas paso a paso.
- Despliegue con muestreo estocastico: la calibracion para T=0,7 y T=1,0 (ECE de 0,0223) permite usar el borrador en aplicaciones que requieren diversidad de salida sin degradar la tasa de aceptacion.
- Procesamiento de contexto largo: con 3,633 tokens aceptados por paso en long_ctx, es util en tareas de resumen y recuperacion sobre documentos extensos donde el modelo objetivo procesa entradas largas.
- Investigacion en decodificacion especulativa: la paridad exacta de paso 0 y los ficheros de evaluacion incluidos (eval.json, final_eval.json, probe_result.json) permiten reproducir y comparar variantes de borradores sobre la misma base.
- Ajuste fino de borradores sobre modelos MoE: la receta de warm-start 1:1 con parametros inicializados a cero sirve como plantilla para entrenar borradores de otros modelos objetivo con arquitectura similar.

## Benchmarks y rendimiento

Evaluacion retenida en 5 regimenes con rejection sampling exacto de Leviathan (tokens aceptados por paso):

| Regimen | DSpark B=7, T=1.0 | DWarp-v1 B=7, T=1.0 | DWarp-v1 B=16, T=1.0 | DWarp-v1 B=16, T=0.7 | DWarp-v1 B=16, T=0.0 | Masa Top-64 (T=1.0) |
|---|---:|---:|---:|---:|---:|---:|
| code_tools | 3,623 | 5,706 (+57,5%) | 7,675 (+111,8%) | 8,106 | 8,213 | 0,955 |
| math | 5,974 | 5,855 | 6,871 (+15,0%) | 7,179 | 7,388 | 0,929 |
| think_reas | 4,174 | 4,498 (+7,8%) | 5,065 (+21,3%) | 5,242 | 5,375 | 0,850 |
| long_ctx | 3,332 | 3,393 (+1,8%) | 3,633 (+9,0%) | 3,865 | 4,312 | 0,711 |
| prose | 2,538 | 2,485 | 2,510 (2,535 adapt.) | 2,538 | 2,425 | 0,666 |
| Agregado | 4,042 | No disponible | 5,440 (+34,6%) | 5,676 | 5,777 | ECE de confianza: 0,0223 (frente a 0,1190) |

Trayectoria de convergencia (T=1.0, top_p=0.95):

| Checkpoint | Agregado B=16, T=1.0 | T=0.7 | T=0.0 | ECE de confianza |
|---|---:|---:|---:|---:|
| DSpark B=7 | 4,042 | 4,088 | 4,129 | 0,1190 |
| Paso 500 | 4,863 (+20,3%) | 5,053 | 5,253 | 0,0175 |
| Paso 1000 | 5,135 (+27,0%) | 5,348 | 5,625 | 0,0190 |
| Paso 1500 | 5,349 (+32,3%) | 5,582 | 5,723 | 0,0166 |
| Paso 1994 (final) | 5,440 (+34,6%) | 5,676 | 5,777 | 0,0223 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este borrador en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,87 GB en BF16 (867,3 MB de pesos), mas la memoria compartida de embed_tokens y lm_head con el modelo objetivo.
- VRAM total del sistema: la del modelo objetivo MiniCPM5-15B-A2.5B (15B parametros totales, 2,5B activos por token) mas el borrador; en BF16 el objetivo requiere del orden de 30 GB, reducible con cuantizacion.
- GPU recomendadas: A100 40/80 GB o H100 para el objetivo en BF16; RTX 4090 (24 GB) viable con el objetivo cuantizado a 8 bits o 4 bits.
- Cabe en GPU de consumo: el borrador por si solo si; el sistema completo depende de la cuantizacion del modelo objetivo.
- Opciones de despliegue: vLLM y TGI con soporte de decodificacion especulativa para el modelo objetivo; llama.cpp/Ollama solo si se implementa el borrador en el mismo formato.
- Latencia y throughput: no disponibles de forma absoluta; la mejora relativa es de 34,6% en tokens aceptados por paso en agregado y hasta 111,8% en code_tools, lo que se traduce proporcionalmente en reduccion de pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Bloque maximo | Agregado (tokens aceptados/paso) | Licencia |
|---|---|---:|---:|---:|---|
| DotH DWarp-v1 (este) | 433,67 M | Borrador especulativo | 16 | 5,440 (B=16, T=1.0) | Apache 2.0 |
| openbmb DSpark | 428,63 M | Borrador especulativo | 7 | 4,042 (B=7, T=1.0) | No disponible en la informacion |
| Modelos EAGLE/Medusa | No disponible | Borradores especulativos | No disponible | No disponible | No disponible |

La comparativa se limita al DSpark original, del que este modelo es continuacion directa; no se dispone de datos de otros borradores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo produce borradores que el modelo objetivo debe verificar; no puede usarse de forma independiente.
- Dependencia estricta del modelo objetivo openbmb/MiniCPM5-15B-A2.5B y de sus taps en las capas [1, 7, 13, 19, 25]; no es portable a otras arquitecturas sin reentrenamiento.
- Idiomas limitados a ingles y chino; el rendimiento en otros idiomas no esta evaluado.
- El regimen de prosa apenas mejora (2,510 frente a 2,538 del DSpark) e incluso empeora a T=0,0 (2,425); la ganancia se concentra en codigo, matematicas y razonamiento.
- La masa Top-64 en prosa (0,666) y contexto largo (0,711) es baja, lo que indica menor cobertura de la distribucion del objetivo en esos regimenes.
- Riesgo de borradores obsoletos en contextos con cambios bruscos: el entrenamiento incluye un 15% de negativos corrompidos para mitigarlo, pero no lo elimina.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el objetivo tienen sus propias condiciones que deben verificarse por separado.
- Los resultados de benchmarks se limitan a la evaluacion interna del autor (5 regimenes, rejection sampling de Leviathan); no hay verificacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/MiniCPM5-15B-A2.5B-DotH-DWarp-v1
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Borrador base DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
