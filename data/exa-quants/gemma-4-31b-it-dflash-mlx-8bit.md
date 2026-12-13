# exa-quants/Gemma-4-31B-IT-DFlash-MLX-8bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-8bit es una cuantizacion en 8 bits del drafter DFlash de z-lab para el modelo Gemma-4-31B-IT de Google. No es un modelo generativo autonomo, sino un modelo auxiliar de decodificacion especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en una sola pasada, acelerando la inferencia sin alterar la salida final. Lo publica el usuario exa-quants en formato MLX, pensado para ejecutarse en Apple Silicon mediante el runtime oMLX.

El modelo base (z-lab/gemma-4-31B-it-DFlash) es un drafter de difusion por bloques de 5 capas y 1.540 millones de parametros que lee las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo y reutiliza sus embeddings, cabeza de salida y tokenizador. Esta version concreta aplica cuantizacion afin de 8 bits con grupo de 64 sobre las 36 capas lineales, reduciendo el peso de 3.072 MB a 1.632 MB.

Su relevancia es practica: permite obtener aceleraciones de hasta 2,75x en decodificacion sobre Gemma-4-31B-IT en hardware Apple, manteniendo respuestas identicas al modelo sin especulacion. Esta pensado especificamente para emparejarse con los quants oQ8e, oQ6e y oQ4e del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion drafter (5 capas: 4 sliding-window, 1 full attention) |
| Parametros totales | 1.535.967.488 (1,54B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin 8-bit, group size 64 (repo publicado); el drafter original admite BF16, 6-bit y 4-bit |
| Idiomas soportados | no disponible (hereda el tokenizador de Gemma-4-31B-IT) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter es un modelo de difusion por bloques que propone 16 tokens por paso de especulacion. Consta de 5 capas (4 de atencion de ventana deslizante y 1 de atencion completa) que consumen las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo. No tiene embeddings ni cabeza de salida propios: reutiliza los de Gemma-4-31B-IT, lo que explica su reducido tamano frente al modelo objetivo de 31B.

El entrenamiento se realizo sobre el Gemma-4-31B-IT original. z-lab reporta una longitud de aceptacion de 4,2 tokens por paso de verificacion en MT-Bench y de 8,6 en MATH-500, con hasta 5,8x de aceleracion a concurrencia 1 medida en vLLM sobre una NVIDIA B300. La cuantizacion de este repo aplica formato afin 8-bit con grupo de 64 a las 36 capas lineales (fc, atencion q/k/v/o y MLP gate/up/down), manteniendo las normas en BF16 (0,13 MB). Al concentrarse casi todo el peso en capas lineales, el tamano escala de forma casi lineal con el nivel de bits. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Decodificacion especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en una pasada.
- Aceleracion de inferencia sin alterar la salida: las respuestas son identicas a las del modelo sin especulacion.
- Compatibilidad con cualquier nivel de cuantizacion de google/gemma-4-31B-it y sus fine-tunes.
- Integracion con oMLX 0.8.6 o superior en Apple Silicon.
- No genera texto de forma autonoma: requiere siempre un modelo objetivo Gemma-4-31B-IT.
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar Gemma-4-31B-IT con oMLX y este drafter reduce el tiempo de decodificacion entre 2,2x y 2,75x segun el quant objetivo, con la misma calidad de respuesta.
- Generacion de codigo interactiva: en prompts de codigo la aceleracion llega hasta 3,6x, lo que hace viable usar Gemma-4-31B-IT en asistentes de programacion sobre un M3 Ultra.
- Razonamiento matematico en produccion: con longitudes de aceptacion de hasta 8,6 tokens en MATH-500, los pipelines de resolucion de problemas se benefician de forma notable.
- Servicio de chat con contexto largo: al mantener la ventana y el comportamiento del modelo objetivo, se puede ofrecer atencion conversacional multi-turno acelerada sin reentrenar nada.
- Evaluacion comparativa de drafters: permite medir en hardware Apple el rendimiento de DFlash frente al drafter asistente de Google (VLM MTP), con ventajas del 13 al 19% en BF16.
- Fine-tunes especializados: funciona con versiones abliterated o uncensored de Gemma-4-31B-IT, aunque la tasa de aceptacion puede ser inferior a las cifras de z-lab.
- Investigacion sobre decodificacion especulativa: sirve como banco de pruebas para estudiar el equilibrio entre bits del drafter, memoria y velocidad en MLX.

## Benchmarks y rendimiento

Rendimiento medido en oMLX 0.8.6rc1 sobre un M3 Ultra, peticion unica, decodificacion greedy, 3 prompts (codigo, explicacion, matematicas), media de tok/s sobre 448 tokens. Objetivo: quants oQe de Gemma-4-31B-IT-Heretic-ARA.

| Configuracion | oQ8e | oQ6e | oQ4e |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, KV cache sin comprimir | 19 | 23 | 29 |
| Drafter asistente de Google (VLM MTP) | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, drafter BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, drafter 8-bit (este repo) | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, drafter 6-bit | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, drafter 4-bit | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

Datos del modelo original reportados por z-lab: longitud de aceptacion de 4,2 (MT-Bench) a 8,6 (MATH-500) tokens por paso, hasta 5,8x de aceleracion a concurrencia 1 en vLLM sobre NVIDIA B300.

## Requisitos de hardware

- Memoria del drafter: 1.632 MB en 8-bit (frente a 3.072 MB en BF16); las variantes 6-bit y 4-bit ahorran entre 1,4 y 2,2 GB adicionales.
- Hardware validado: Apple Silicon; las mediciones se realizaron en un M3 Ultra.
- GPU NVIDIA: no hay datos de rendimiento de este checkpoint MLX en NVIDIA; el modelo original se midio en vLLM sobre una B300.
- Cabe en GPU de consumo: el drafter por si solo si, pero requiere el modelo objetivo de 31B, que en 8-bit ocupa aproximadamente 31 GB, por lo que necesita memorias unificadas o VRAM de gama alta.
- Despliegue: exclusivamente oMLX 0.8.6 o superior (libreria MLX). No es compatible con llama.cpp, Ollama, vLLM ni TGI en este formato.
- Throughput: entre 48 y 62 tok/s segun el quant objetivo, frente a 18-26 tok/s sin especulacion.
- Latencia: la aceleracion varia con el prompt, aproximadamente 1,5x-2x en prosa y hasta 3,6x en codigo y matematicas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (DFlash MLX 8-bit) | 1,54B | Drafter DFlash | 2,2x-2,75x (oQe) | apache-2.0 | Hugging Face, MLX/oMLX |
| z-lab/gemma-4-31B-it-DFlash | 1,54B | Drafter DFlash BF16 | hasta 5,8x (vLLM, B300) | no disponible | Hugging Face |
| Drafter asistente de Google (VLM MTP) | no disponible | Drafter MTP | 1,8x-2,35x (oQe) | no disponible | Integrado en oMLX |
| Drafter DFlash para Qwen4 (mencionado en la card) | no disponible | Drafter DFlash | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un Gemma-4-31B-IT como objetivo no produce ninguna salida util.
- Requiere oMLX 0.8.6 o superior; no funciona en otros runtimes ni en formatos GGUF.
- Incompatible con VLM MTP activo: oMLX solo ejecuta un metodo de especulacion a la vez.
- La cuantizacion del drafter debe dejarse desactivada en oMLX, ya que el checkpoint ya viene cuantizado.
- Entrenado sobre el Gemma-4-31B-IT original: con fine-tunes (abliterated, uncensored) la tasa de aceptacion puede ser inferior a las cifras de z-lab.
- En este drafter el BF16 es mas rapido que las versiones cuantizadas (3-17% mas), por lo que la cuantizacion es un compromiso por memoria, no por velocidad.
- Las mediciones proceden de una sola ejecucion por configuracion en un M3 Ultra; la variabilidad entre equipos y prompts es significativa.
- No se han publicado datos de sesgos, alucinacion ni cobertura idiomatica para este checkpoint; dependen del modelo objetivo.
- Licencia apache-2.0 en el drafter, pero el uso comercial esta condicionado por la licencia de Gemma-4-31B-IT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-8bit
- Modelo base: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo objetivo recomendado (oQ8e): https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Variante oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Variante oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Gemma-4-31B-IT original: https://huggingface.co/google/gemma-4-31B-it
- Runtime oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
