# exalandru/Gemma-4-31B-IT-DFlash-MLX-6bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-6bit es una cuantizacion en 6 bits del drafter DFlash de z-lab para el modelo Gemma-4-31B-IT de Google, publicada por el usuario exalandru en formato MLX. No se trata de un modelo generativo autonomo, sino de un modelo auxiliar de decodificacion especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en una sola pasada, de modo que la salida final es identica a la de Gemma-4-31B-IT ejecutado en solitario, pero con una latencia menor.

El drafter original (z-lab/gemma-4-31B-it-DFlash) es un modelo de difusion por bloques de 5 capas y 1,54 mil millones de parametros que lee las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo y reutiliza sus embeddings, su cabeza de salida y su tokenizador. Esta version concreta aplica cuantizacion afin de 6 bits con grupo de 64 sobre las 36 capas lineales, reduciendo el peso de 3.072 MB en BF16 a 1.248 MB.

Su relevancia es practica: permite acelerar la inferencia de Gemma-4-31B-IT en hardware Apple Silicon mediante oMLX, con incrementos medidos de hasta 2,85x en decodificacion sobre el objetivo en oQ8e y de hasta 3,6x en prompts de codigo y matematicas. Esta pensado para emparejarse con la familia de cuantizaciones oQe de exa-quants, aunque funciona con cualquier cuantizacion de google/gemma-4-31B-it o de sus fine-tunes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion drafter (5 capas: 4 sliding-window, 1 full attention) sobre Gemma-4-31B-IT |
| Parametros totales | 1,54 mil millones (modelo base DFlash); el recuento del repo no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin 6 bits, group size 64 (capas lineales); normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 1.248 MB |

## Arquitectura y entrenamiento

El drafter DFlash es un modelo de difusion por bloques que propone 16 tokens de golpe en cada paso de especulacion. Consta de 5 capas (4 de ventana deslizante y 1 de atencion completa) que consumen las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo, y comparte con este los embeddings de entrada, la cabeza de salida y el tokenizador. El modelo original fue entrenado por z-lab sobre Gemma-4-31B-IT; no se dispone de detalles sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

La innovacion principal es la decodificacion especulativa por bloques: el modelo objetivo verifica en una unica pasada los 16 tokens propuestos y conserva los que acepta, garantizando una salida identica a la de la inferencia sin especulacion. z-lab reporta una longitud de aceptacion de 4,2 tokens (MT-Bench) a 8,6 tokens (MATH-500) por paso de verificacion y hasta 5,8x de aceleracion con concurrencia 1 en vLLM sobre una NVIDIA B300. Esta version cuantizada conserva el mismo layout que oMLX genera al cuantizar el drafter en tiempo de carga, pero guardado con antelacion.

## Capacidades

- Generacion especulativa de tokens para Gemma-4-31B-IT: propone bloques de 16 tokens que el modelo objetivo valida.
- Aceleracion de decodificacion sin alterar la salida: los resultados son identicos, palabra por palabra, a los de Gemma-4-31B-IT sin especulacion.
- Compatibilidad con cualquier nivel de cuantizacion de google/gemma-4-31B-it y con sus fine-tunes (incluidas versiones abliterated o uncensored, con posible menor tasa de aceptacion).
- Integracion con oMLX 0.8.6 o superior mediante el modo DFlash.
- No soporta tool calling, agentes ni capacidades multimodales por si mismo: hereda las del modelo objetivo al que asiste.
- No es un modelo de chat ni de instrucciones: no debe usarse de forma autonoma.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar Gemma-4-31B-IT en oMLX con este drafter reduce el tiempo de decodificacion entre 2,15x y 2,85x segun la cuantizacion del objetivo, manteniendo la calidad intacta.
- Generacion de codigo interactiva: en prompts de codigo el incremento llega hasta 3,6x, lo que hace viable un asistente de programacion local con respuestas largas sobre un Mac con memoria unificada.
- Razonamiento matematico por lotes: la longitud de aceptacion en MATH-500 (8,6 tokens por paso) favorece tareas de resolucion de problemas con cadenas de razonamiento largas.
- Servicio de chat de baja concurrencia: con concurrencia 1 el drafter ofrece su maximo rendimiento, adecuado para asistentes personales o herramientas internas de un solo usuario.
- Redaccion y explicaciones en prosa: el incremento se situa en torno a 1,5x-2x, suficiente para mejorar la experiencia en tareas de generacion de texto extenso.
- Evaluacion comparativa de drafters: permite medir en MLX el rendimiento de DFlash frente al drafter asistente de Google (VLM MTP) sobre el mismo objetivo.

## Benchmarks y rendimiento

Rendimiento medido en oMLX 0.8.6rc1 sobre un M3 Ultra, peticion unica, decodificacion greedy, 3 prompts (codigo, explicacion, matematicas), media de tok/s de decodificacion sobre 448 tokens, una ejecucion por configuracion. Objetivo: cuantizaciones oQe de Gemma-4-31B-IT-Heretic-ARA.

| Configuracion | oQ8e | oQ6e | oQ4e |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, KV cache sin comprimir | 19 | 23 | 29 |
| Drafter asistente de Google (VLM MTP) | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, drafter BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, drafter 8 bits | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, drafter 6 bits | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, drafter 4 bits | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

Datos reportados por z-lab para el modelo original: longitud de aceptacion de 4,2 (MT-Bench) a 8,6 (MATH-500) tokens por paso de verificacion y hasta 5,8x de aceleracion con concurrencia 1 en vLLM sobre NVIDIA B300. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este drafter en la informacion disponible.

## Requisitos de hardware

- Memoria del drafter: 1.248 MB en 6 bits; el original en BF16 ocupa 3.072 MB. Las versiones de 4 y 8 bits ahorran entre 1,4 y 2,2 GB respecto a BF16.
- Memoria total: la del drafter mas la del modelo objetivo Gemma-4-31B-IT en la cuantizacion elegida (oQ8e, oQ6e u oQ4e).
- Hardware medido: Apple M3 Ultra con memoria unificada; el formato MLX esta orientado a Apple Silicon.
- GPU NVIDIA: no aplica a esta version MLX; el drafter original esta pensado para vLLM sobre NVIDIA B300.
- Despliegue: exclusivamente mediante oMLX 0.8.6 o superior, con VLM MTP desactivado, DFlash activado y la cuantizacion del drafter desactivada en la configuracion.
- Latencia y throughput: entre 48 y 62 tok/s de decodificacion en las configuraciones medidas, frente a 18-26 tok/s sin especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Aceleracion medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DFlash MLX 6 bits) | 1,54 mil millones (base) | MLX safetensors 6 bits | 2,15x-2,75x (M3 Ultra) | apache-2.0 | Hugging Face |
| z-lab/gemma-4-31B-it-DFlash | 1,54 mil millones | BF16 | hasta 5,8x (vLLM, B300) | no disponible | Hugging Face |
| Drafter asistente de Google (VLM MTP) | no disponible | integrado en oMLX | 1,8x-2,35x (M3 Ultra) | no disponible | integrado en oMLX |
| Drafter DFlash para Qwen4 | no disponible | MLX | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre Gemma-4-31B-IT o un fine-tune suyo como modelo objetivo.
- La tasa de aceptacion puede bajar al emparejarse con fine-tunes (abliterated, uncensored) respecto a las cifras de z-lab sobre el modelo original.
- El drafter cuantizado decodifica entre un 3 % y un 17 % mas lento que en BF16, a cambio de 1,4-2,2 GB menos de memoria.
- Solo funciona con oMLX 0.8.6 o superior y no puede combinarse con el drafter asistente de Google ni con compresion de KV cache en modo VLM MTP.
- Los datos de rendimiento provienen de una unica ejecucion por configuracion en un M3 Ultra; no deben generalizarse a otro hardware.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o cobertura idiomatica del drafter; al heredar la salida del objetivo, estos riesgos son los de Gemma-4-31B-IT.
- Licencia apache-2.0 para el drafter; conviene verificar los terminos del modelo objetivo y de los fine-tunes utilizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-6bit
- Modelo base DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo objetivo Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31B-it
- Cuantizacion oQ6e de referencia: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Cuantizacion oQ8e de referencia: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Cuantizacion oQ4e de referencia: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Repositorio oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
