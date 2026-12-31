# MoScale/Mistral-5-Nano-95B-DFlash2-47tps-24GB-Mac

## Resumen
MoScale/Mistral-5-Nano-95B-DFlash2-47tps-24GB-Mac es un modelo borrador (draft model) para decodificacion especulativa DFlash2, disenado para acelerar la inferencia de Mistral 5 Nano 95B en ordenadores con poca memoria. Lo desarrolla el usuario MoScale sobre el draft de tlwu/NemoChonk-Nano-95B-A7B-DFlash2, mediante un ajuste (finetune) de 1.000 pasos sobre conversaciones generadas por una version sin censura de 2,8 bits del modelo objetivo.

Con 560 millones de parametros almacenados en BF16 (1,12 GB en safetensors), el borrador no genera respuestas por si mismo: propone tokens que el modelo objetivo verifica. En pruebas sobre 36 conversaciones held-out, consume de media 3,30 tokens por pasada, un 2,8 % mejor que el borrador original de tlwu, y alcanza 47,3 tok/s en un MacBook Pro M5 de 24 GB con un modelo cuantizado a 2,8 bits por peso.

Su relevancia es practica para el despliegue de un MoE de gran tamano (95B totales, ~7B activos segun la nomenclatura del modelo base) en hardware consumo: la decodificacion especulativa permite amortizar las lecturas de expertos desde SSD. Se publica bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con modulo borrador DFlash2 (selector de tokens con dos codebooks) |
| Parametros totales | 559.838.464 (~560M; 134M corresponden a los codebooks del selector) |
| Parametros activos | No aplicable al borrador (modelo objetivo MoE de ~95B totales / ~7B activos segun su nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en BF16; el modelo objetivo se probo con expertos a 2 y 3 bits (IQ2_S, IQ3_XXS) y a 2,8 bpw |
| Idiomas soportados | No disponibles (datos de entrenamiento incluyen ingles y algo de frances) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other, con atribucion "2026 - Mistral") |
| Formato de pesos | safetensors (BF16, 1,12 GB) |

## Arquitectura y entrenamiento
El modelo es un borrador DFlash2 que comparte arquitectura, tamano y configuracion con tlwu/NemoChonk-Nano-95B-A7B-DFlash2, por lo que sustituye al fichero original sin cambios de configuracion. Incluye un selector con dos codebooks (134M de parametros, congelados durante el ajuste) que propone hasta 7 tokens en cadena; el modelo objetivo valida cada propuesta, de modo que el borrador afecta a la velocidad y no a las respuestas.

El ajuste se realizo 1.000 pasos con AdamW, learning rate pico de 2e-5 y 8 textos de 64 posiciones por paso, durante unos 17 minutos en una RTX PRO 6000. Los estados ocultos del modelo objetivo procedian de llama.cpp. La funcion de perdida es KL forward sobre el vocabulario completo mas KL sobre los 16 mejores candidatos del selector, con ponderacion posicional exp(-j/7) y temperatura 1,0.

Los datos consisten en 699 conversaciones (1,3M tokens generados) escritas por el propio modelo objetivo: ediciones de codigo con shell aislado, programas cortos, preguntas y algo de frances, mas textos antiguos de otras builds del modelo sobre tareas de test. No se usaron conversaciones privadas. Experimentos comparados: una LoRA de rango 64 logro un 2,3 % de mejora en lugar del 2,8 %; entrenar los codebooks del selector degradaba entre un 1,5 % y un 3 % en textos held-out.

## Capacidades
- Decodificacion especulativa para Mistral 5 Nano 95B: propone cadenas de hasta 7 tokens que el objetivo verifica.
- Compatibilidad con objetivos cuantizados a 2 y 3 bits sin perdida apreciable de aceptacion (aproximadamente 70 % de primer token aceptado).
- Aceleracion de la generacion en hardware con poca memoria mediante amortizacion de lecturas de expertos desde SSD.
- No genera contenido por si mismo: no es un modelo de chat, codigo ni razonamiento independiente.
- No dispone de tool calling, modo thinking, vision ni capacidades multilingues propias.

## Casos de uso
- Servicio de chat local en portatil Mac de 24 GB: con un objetivo a 2,8 bpw y este borrador se alcanzan 47,3 tok/s en prompts cortos (43,2 tok/s con 126K tokens de contexto), una tasa practica para edicion interactiva.
- Despliegue privado de un asistente de codigo: el borrador esta ajustado sobre ediciones de codigo y programas cortos con shell, por lo que su aceptacion es mayor en ese tipo de texto.
- Evaluacion de modelos en investigacion: permite medir la eficacia de DFlash2 sobre un MoE de ~95B activando solo ~7B parametros, con pruebas reproducibles de tokens por pasada.
- Reduccion de latencia en pipelines de generacion batch: combinado con cuantizacion IQ2_S o IQ3_XXS del objetivo, puede sustituir al borrador original en Splash con `--draft-model` sin reentrenar.
- Prototipado de agentes con shell aislado: los datos de ajuste provienen de conversaciones con comandos y ediciones reales, alineandose con flujos de agente de varios pasos.
- Experimentacion con tecnicas de destilacion selectiva: la experiencia publicada (codebooks congelados, perdida KL sobre top-16, ponderacion posicional) sirve como receta reproducible para otros borradores.

## Benchmarks y rendimiento

**Tokens por pasada** (36 conversaciones held-out, temperatura 1,0, hasta 7 propuestas en cadena, objetivo a 2,8 bits):

| Borrador | Tokens por pasada |
|---|---:|
| Este modelo | 3,30 |
| tlwu (punto de partida) | 3,21 |
| andginja v12 | 3,16 |
| momokokong zhTW-v2 (ajustado a chino tradicional) | 3,09 |

Mejora media del 2,8 % por conversacion (IC 95 %: 2,2 a 3,4), con mejora en las 36 conversaciones.

**Velocidad en MacBook Pro M5, 24 GB, objetivo a 2,8 bpw** (2 ejecuciones alternadas):

| Escenario | tlwu | Este modelo | Este modelo, umbral de verificacion 0,16 |
|---|---:|---:|---:|
| Prompt corto | 46,2 tok/s | 47,3 tok/s | 48,8 tok/s |
| 126K tokens de contexto | 40,1 tok/s | 43,2 tok/s | 43,7 tok/s |

**Sensibilidad del objetivo** (50 textos, borrador original de tlwu, temperatura 0,8):

| Objetivo | Tokens por pasada | Primer token aceptado |
|---|---:|---:|
| Pesos originales | 2,951 | 69,7 % |
| Original sin censura (OpenUncensored v2) | 2,957 | 69,7 % |
| Expertos 3 bits (IQ3_XXS), sin censura | 2,964 | 70,0 % |
| Expertos 2 bits (IQ2_S) | 2,959 | 70,0 % |
| Expertos 2 bits (IQ2_S), sin censura | 2,961 | 70,0 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, ya que el modelo es un borrador y no se evalua como generador independiente.

## Requisitos de hardware
- Memoria: 1,12 GB de pesos BF16 para el borrador; el modelo objetivo a 2,8 bpw domina el consumo en 24 GB.
- Hardware probado: MacBook Pro con chip M5 de 24 GB, donde la mayor parte de una pasada se dedica a leer expertos desde SSD.
- GPU de entrenamiento usada: una RTX PRO 6000 (unos 17 minutos para 1.000 pasos).
- No se han publicado pruebas en A100, H100 ni RTX 4090.
- Motor de inferencia: Splash (repositorio incoai/splash), pasando la carpeta con `--draft-model`; los estados ocultos de entrenamiento se obtuvieron con llama.cpp.
- Rendimiento: 47,3 tok/s en prompt corto y 43,2 tok/s con 126K tokens en M5 de 24 GB (variacion del 5 % entre ejecuciones).

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Tokens por pasada | Licencia |
|---|---|---:|---:|---|
| Este modelo | 560M | Borrador DFlash2 para Mistral 5 Nano 95B | 3,30 | Mistral 5 Ecosystem Open-Weight License |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | 560M | Borrador DFlash2 (original) | 3,21 | No disponible |
| andginja v12 | No disponible | Borrador ajustado a otros usos | 3,16 | No disponible |
| momokokong zhTW-v2 | No disponible | Borrador ajustado a chino tradicional | 3,09 | No disponible |

## Limitaciones y advertencias
- Los chats de prueba se parecen a los datos de entrenamiento, por lo que la mejora sera menor en otros estilos de texto.
- La variacion entre ejecuciones del mismo entorno llega al 5 %, de modo que diferencias pequenas en tok/s no son concluyentes.
- Solo se ha probado con el objetivo Mistral-5-Nano-95B-Uncensored-47tps-24GB-Mac-2.8bpw; el autor afirma que deberia funcionar con otras builds (incluido el modelo original), pero no lo ha verificado.
- No genera respuestas propias: es un componente auxiliar que requiere el modelo objetivo y un motor que soporte DFlash2.
- Licencia Mistral 5 Ecosystem Open-Weight License: revisar terminos y obligaciones de atribucion ("2026 - Mistral") antes de uso comercial; el modelo base de tlwu presenta una licencia no disponible en la informacion.
- Repositorio recien publicado (0 descargas, 0 likes) y sin pipeline declarado, por lo que la integracion requiere configuracion manual.

## Enlaces
- Hugging Face: https://huggingface.co/MoScale/Mistral-5-Nano-95B-DFlash2-47tps-24GB-Mac
- Modelo base: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Motor Splash: https://github.com/incoai/splash
- Modelo objetivo previsto: https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-47tps-24GB-Mac-2.8bpw
- Licencia: LICENSE.md en el repositorio del modelo
