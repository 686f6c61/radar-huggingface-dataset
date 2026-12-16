# Animateus/gemma-3-1b-pt-tr-en-GGUF

## Resumen

Animateus/gemma-3-1b-pt-tr-en-GGUF es una version cuantizada y podada del checkpoint base google/gemma-3-1b-pt de Google, publicada por el usuario Animateus para su uso con llama.cpp. El modelo original es un transformer decoder-only de aproximadamente 1.000 millones de parametros (802.484.992 segun los metadatos del Hub) con una ventana de contexto de 32.000 tokens en la familia Gemma 3, aunque la model card de esta ficha no detalla la longitud de contexto efectiva tras el recorte.

La particularidad de esta publicacion es que el vocabulario original de 262.144 tokens se ha reducido a 90.789, conservando unicamente los tokens relevantes para turco e ingles estadounidense, ademas de los tokens de control, byte y ASCII imprimible. El resultado son archivos GGUF de menor tamano (0,80 GB en Q6_K y 0,64 GB en Q5_K_M) pensados para la funcion de sugerencias de texto en dispositivo de TypeSeer.

Es relevante porque demuestra una tecnica de compresion agresiva del vocabulario aplicada a un modelo base pequeno, con mediciones cuantitativas del impacto en calidad por idioma: el rendimiento en turco e ingles se mantiene practicamente intacto, mientras que en otros idiomas (polaco como ejemplo) cae de forma severa. No es una version oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 base) |
| Parametros totales | 802.484.992 (metadatos del Hub); el checkpoint completo google/gemma-3-1b-pt ronda los 1.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | Turco e ingles (vocabulario podado); otros idiomas funcionan con tokens mas cortos o bytes, con peor rendimiento |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-3-1b-pt, un transformer decoder-only de la familia Gemma 3, distribuido por Google como checkpoint base sin ajuste de instrucciones. La model card de esta ficha no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el recorte del vocabulario: de 262.144 tokens se conservan 90.789. Se mantienen todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para que el tokenizador construya esos tokens y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas correspondientes del tokenizador (y merges donde existan), renumerando los ids de token y remapeando los ids especiales. El proceso se realizo con scripts propios de TypeSeer: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), poda y cuantizacion a Q6_K con la misma importance matrix que Animateus/gemma-3-1b-pt-GGUF. Q5_K_M se cuantiza desde el mismo modelo bf16 podado con la misma importance matrix.

## Capacidades

- Generacion de texto autoregresiva (checkpoint base, no instruction-tuned): se usa con texto crudo para continuar, no con formato de chat.
- Continuacion de texto y sugerencias de escritura en turco e ingles, que es el caso de uso declarado (TypeSeer).
- Capacidad multilingue limitada: el texto en otros idiomas sigue funcionando, pero el modelo los predice notablemente peor al faltar tokens en el vocabulario.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No hay etiquetas think documentadas en la model card.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado): es el caso de uso disenado por TypeSeer. El modelo, en Q6_K, procesa 120 pulsaciones de tecla en 1,6 s con 0,4 s de CPU y 256 MB de pico de memoria, lo que permite integrarlo en aplicaciones de escritorio o moviles sin GPU dedicada.
- Autocompletado en editores de codigo o texto para usuarios de turco e ingles: la poda del vocabulario reduce el tamano del archivo a 0,64-0,80 GB, lo que facilita su empaquetado en instaladores de aplicaciones de escritorio.
- Prototipado rapido de continuacion de texto en local con llama.cpp: el comando `llama-cli -hf Animateus/gemma-3-1b-pt-tr-en-GGUF:Q5_K_M` permite probar el modelo en un portatil sin GPU.
- Aplicaciones de teclado predictivo o corrector ortografico para turco e ingles: las mediciones muestran que la tasa de "primera palabra correcta" se mantiene (30,3% a 30,4% en turco y 55,3% a 55,2% en ingles con Q6_K), por lo que es adecuado para este tipo de tareas.
- Evaluacion comparativa de tecnicas de poda de vocabulario: el repositorio incluye mediciones por idioma que sirven como referencia para investigar el compromiso entre tamano del vocabulario y calidad multilingue.
- Inferencia en entornos con memoria muy restringida: con 256 MB de pico en Q6_K para la prueba de 120 pulsaciones, encaja en dispositivos embebidos o navegadores con llama.cpp compilado a WebAssembly, aunque esto ultimo no esta documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). La model card incluye mediciones propias de TypeSeer sobre continuacion de texto, comparando el modelo podado con el completo Animateus/gemma-3-1b-pt-GGUF:

| Idioma | Podado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo a podado) | Primera palabra correcta (completo a podado) |
|---|---|---|---|---|---|
| tr | si | 97,6% | 93,9% | 1,00 a 1,00 | 30,3% a 30,4% |
| en | si | 97,6% | 76,4% | 2,26 a 2,29 | 55,3% a 55,2% |
| pl | no | 0,0% | 12,6% | 1,27 a 0,34 | 35,9% a 11,6% |

Resultados con Q5_K_M frente al mismo modelo completo:

| Idioma | Podado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo a podado) | Primera palabra correcta (completo a podado) |
|---|---|---|---|---|---|
| tr | si | 97,6% | 69,7% | 1,00 a 0,99 | 30,3% a 29,1% |
| en | si | 97,6% | 59,0% | 2,26 a 2,26 | 55,3% a 54,8% |
| pl | no | 0,0% | 12,5% | 1,27 a 0,33 | 35,9% a 11,4% |

Latencia medida para 120 pulsaciones de tecla: modelo completo 1,9 s, 0,6 s de CPU, 334 MB de pico; modelo podado 1,6 s, 0,4 s de CPU, 256 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM; el autor reporta 256 MB de pico de memoria en CPU para Q6_K en la prueba de 120 pulsaciones. Los archivos ocupan 0,80 GB (Q6_K) y 0,64 GB (Q5_K_M).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, por tamano (menos de 1 GB de pesos), aunque el autor no documenta pruebas en GPU concretas.
- Opciones de despliegue: llama.cpp (con `llama-cli -hf ...`), y por el formato GGUF es compatible con el resto del ecosistema llama.cpp (Ollama, servidores compatibles). No se documentan vLLM ni TGI para este formato.
- Latencia y throughput estimados: 1,6 s para 120 pulsaciones en Q6_K con 0,4 s de CPU (prueba de continuacion de texto en CPU, segun el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-tr-en-GGUF (este) | 802.484.992 | no disponible | Mediciones propias de continuacion: 97,6% mismos tokens en tr/en; caida fuerte en pl | Gemma Terms of Use | GGUF en HF, Q5_K_M y Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | ~1.000 millones | no disponible | Referencia completa frente a la que se mide la poda (1,01 GB en Q6_K) | Gemma Terms of Use | GGUF en HF |
| google/gemma-3-1b-pt | ~1.000 millones | no disponible en la informacion proporcionada | Checkpoint base oficial, sin mediciones publicadas aqui | Gemma Terms of Use | Pesos originales en HF |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de 1.000 millones de parametros; no disponible.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste de instrucciones: no debe usarse con formato de chat ni como asistente; hay que alimentarlo con texto crudo para continuar.
- El vocabulario esta podado para turco e ingles: en otros idiomas el rendimiento cae drasticamente (en polaco, "primera palabra correcta" baja del 35,9% al 11,6% en Q6_K y los caracteres ahorrados de 1,27 a 0,34).
- El modelo tiene un sesgo estructural hacia turco e ingles; no es adecuado para aplicaciones multilingues fuera de esos dos idiomas.
- Riesgo de alucinacion propio de un modelo base de 1.000 millones de parametros; no hay evaluaciones de fidelidad en la informacion disponible.
- Restricciones de licencia: sujeto a Gemma Terms of Use y a la Gemma Prohibited Use Policy (seccion 3.2); el uso comercial esta permitido bajo esas condiciones, pero hay que cumplir las restricciones de uso prohibido.
- No es una publicacion oficial de Google: "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- La cuantizacion Q5_K_M reduce la coincidencia de sugerencias frente a Q6_K (69,7% frente a 93,9% en turco), aunque el autor reporta que no se pierde capacidad de ahorro de caracteres en sus idiomas.
- No se documentan longitudes de contexto efectivas tras la poda ni el comportamiento del modelo con prompts largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-tr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Repositorio de referencia completo: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
