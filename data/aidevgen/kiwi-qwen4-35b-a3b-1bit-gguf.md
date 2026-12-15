# aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF

## Resumen

Kiwi es una cuantizacion experimental en formato GGUF de 1 bit del modelo Qwen4-35B-A3B, publicada por aidevgen. Se construye sobre el archivo UD-IQ1_S de Unsloth y aplica una receta de re-cuantizacion de precision mixta a los tensores que se leen siempre (dense), manteniendo los expertos enrutados a 1-2 bits por peso. El resultado ocupa unos 21 GB en dos particiones, frente a los aproximadamente 34 GB de la variante Mango del mismo autor.

El modelo esta pensado para inferencia en CPU en equipos con 32 GB de RAM, donde el modelo base en precision completa no cabe. Su interes practico es que demuestra que un MoE de 56.376 millones de parametros totales puede ejecutarse en un PC de gama media-alta con velocidades de 16-21 tokens por segundo, a costa de una divergencia de calidad notablemente mayor que las variantes de mayor precision.

La ficha describe la version 1bit-GGUF; el autor la marca explicitamente como EXPERIMENTAL y no recomienda su uso cuando la memoria no es la restriccion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (arquitectura GGUF `qwen4exp`) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | 1-bit mixta: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS en expertos enrutados; Q4_K y Q5_K en tensores dense; IQ4_NL en la tabla de embeddings n-gram |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos particiones: 9,63 GB + 11,52 GB) |

## Arquitectura y entrenamiento

Kiwi no es un modelo entrenado desde cero, sino una re-cuantizacion. Parte del GGUF `UD-IQ1_S` de Unsloth para Qwen4-35B-A3B, cuyos expertos enrutados ya estaban almacenados a 1-2 bits. Sobre esa base, aidevgen aplica la misma receta de tensores dense que uso en Mango (Q4_K, con el grupo de hyper-connection en Q5_K) bajo una regla de "nunca subir": un tensor solo se modifica si el tipo de la receta es menor que el que envio Unsloth. El resultado son 272 tensores dense rebajados y los 123 tensores de expertos enrutados byte a byte identicos al archivo original (verificado con SHA-256 tensor por tensor).

Los tensores rebajados se re-cuantizan a partir de los valores ya cuantizados de Unsloth, lo que introduce un segundo paso de redondeo. La particion 2 (11,52 GB) contiene la tabla de embeddings n-gram `per_layer_token_embd.weight` en IQ4_NL y es identica a la de Unsloth, por lo que puede reutilizarse sin descargarla de nuevo. El modelo hereda del base la arquitectura `qwen4exp` y un cabezal de decodificacion especulativa MTP (multi-token prediction) integrado, que el autor explota para acelerar la inferencia en CPU con un token de anticipacion.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de chat mediante plantilla Jinja (`--jinja`).
- Decodificacion especulativa nativa mediante el cabezal MTP del modelo, con configuracion de borrador de un token.
- Ejecucion en CPU pura (`-ngl 0`) con offload selectivo de tensores concretos.
- Inferencia en llama.cpp (build b12969 o superior), ik_llama.cpp y el motor aidevgen.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Razonamiento, codigo y matematicas: el autor reporta resultados de pruebas en prompts de chat, codigo, matematicas y prosa, aunque sin benchmarks estandar.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Inferencia local en PC sin GPU dedicada: el modelo cabe en 32 GB de RAM (no medido) y permite ejecutar un MoE de 56.000 millones de parametros en un Ryzen 9 5900X a 16-21 tokens por segundo, un escenario imposible con el modelo original en precision completa.
- Laboratorio de cuantizacion y evaluacion: util como referencia para medir el impacto de la precision mixta extrema en modelos MoE, comparando divergencia KL frente al modelo original y frente a variantes como Mango.
- Prototipado de asistentes conversacionales en ingles: la ventana de contexto de ejemplo (8192 tokens) y el soporte de chat con plantilla Jinja permiten mantener conversaciones multi-turno en entornos de desarrollo sin infraestructura de servidor.
- Generacion de codigo y matematicas en entornos aislados: el autor incluye prompts de codigo y matematicas en su bateria de pruebas; el modelo puede usarse para autocompletado o resolucion de problemas en maquinas con RAM limitada, asumiendo mayor tasa de error que las variantes de mayor precision.
- Evaluacion comparativa de motores de inferencia: sirve para medir el rendimiento de llama.cpp frente a ik_llama.cpp y al motor aidevgen en el mismo archivo, gracias a que la decodificacion especulativa MTP esta disponible de serie.
- Despliegue en estaciones de trabajo con 32 GB de RAM para tareas de resumen y redaccion en ingles: la velocidad de 21,5 tokens por segundo con decodificacion especulativa es suficiente para generacion interactiva sin GPU.
- Reutilizacion de particiones en pipelines de distribucion: la particion 2 es identica a la de Unsloth y puede enlazarse sin descarga, lo que simplifica la gestion de artefactos en espejos internos.

## Benchmarks y rendimiento

El autor publica mediciones propias en CPU (Ryzen 9 5900X, motor aidevgen) sobre 8 prompts de prueba, con dos ejecuciones en orden invertido:

| Metrica | Kiwi | Unsloth UD-IQ1_S |
|---|---|---|
| Tamano particiones (1 + 2) | 9,63 + 11,52 GB | 9,75 + 11,52 GB |
| Velocidad CPU con MTP especulativo (1 token) | 21,50 tok/s | 21,05 tok/s |
| Velocidad CPU con decodificacion simple | 16,85 tok/s | 15,89 tok/s |
| Divergencia KL media frente al original | 0,302 ± 0,011 | 0,294 ± 0,011 |
| Mismo token top que el original | 80,16 % | 79,92 % |

Frente a Mango (misma familia, unos 34 GB), la divergencia KL es 0,099 y la coincidencia de token top es 87,45 %, es decir, Kiwi diverge aproximadamente tres veces mas. Mango midio 20,81 tok/s en la misma configuracion de produccion en una sesion distinta, por lo que la ventaja de velocidad de Kiwi (~3 %) es aproximada. El autor indica que no se ha ejecutado ninguna prueba de precision de respuesta a preguntas sobre Kiwi; la divergencia KL es su unica medida de calidad.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; los archivos suman unos 21 GB en disco y el autor estima que caben en maquinas con 32 GB de RAM (no medido).
- GPU recomendadas: no disponible; el ejemplo de ejecucion usa `-ngl 0`, es decir, sin capas en GPU.
- Cabe en GPU de consumo: no disponible para este archivo; existe una variante GPU de la misma familia (Cherry).
- Opciones de despliegue: llama.cpp build b12969 o superior, ik_llama.cpp y el motor aidevgen; carga directa con `llama-server -hf aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF`.
- Latencia y throughput: 21,50 tok/s con decodificacion especulativa MTP y 16,85 tok/s en decodificacion simple, medidos en un Ryzen 9 5900X con 8 hilos (`-t 8`), contexto de 8192 y offload de `per_layer_token_embd.weight` a CPU.
- Configuracion de referencia: `--spec-type draft-mtp --spec-draft-n-min 0 --spec-draft-n-max 1 --spec-draft-p-min 0` para activar el borrador MTP.

## Comparativa con modelos similares

| Modelo | Tamano | Precision | Velocidad CPU | Divergencia KL | Licencia |
|---|---|---|---|---|---|
| Kiwi (esta ficha) | ~21 GB | 1-bit mixta | 21,50 tok/s (MTP) | 0,302 | Apache-2.0 |
| Unsloth UD-IQ1_S | ~21,3 GB | IQ1_S | 21,05 tok/s (MTP) | 0,294 | Apache-2.0 |
| Mango (aidevgen) | ~34 GB | mixta mayor | 20,81 tok/s (MTP, otra sesion) | 0,099 | Apache-2.0 |
| Cherry (aidevgen) | no disponible | orientada a GPU | no disponible | no disponible | Apache-2.0 |

Kiwi y Unsloth UD-IQ1_S son casi equivalentes en tamano y calidad; la diferencia es que Kiwi reduce 272 tensores dense y gana una pequena velocidad. Mango es la alternativa recomendada por el propio autor cuando la memoria no es el limite: cuesta unos 13 GB mas y reduce la divergencia a un tercio.

## Limitaciones y advertencias

- Estado EXPERIMENTAL: el autor advierte explicitamente de que la calidad cae de forma apreciable frente a variantes de mayor precision (divergencia KL tres veces mayor que Mango).
- No se ha ejecutado ninguna prueba de precision de respuesta a preguntas; la unica medida de calidad es la divergencia KL sobre 8 prompts.
- La re-cuantizacion de tensores dense se hace sobre valores ya cuantizados, lo que anade un segundo redondeo acumulativo.
- El uso en 32 GB de RAM es una estimacion del autor y no se ha medido.
- El modelo solo declara soporte de ingles en los metadatos.
- La longitud de contexto no se documenta; el ejemplo de ejecucion usa 8192 tokens.
- Los parametros activos del MoE no se publican en la informacion disponible.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero el autor no ofrece garantias de calidad para produccion.
- La divergencia KL de 0,302 implica que aproximadamente un 20 % de las predicciones de token top no coinciden con el modelo original, lo que puede afectar a tareas sensibles a la precision.
- El archivo depende de llama.cpp b12969 o superior; versiones anteriores no cargaran la arquitectura `qwen4exp`.
- La particion 2 debe descargarse o enlazarse junto a la particion 1 en la misma carpeta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante Lemon: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Variante Lime: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Variante Yuzu: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Variante Pomelo: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Variante Citron: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Cuantizacion upstream de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de resultados tecnicos: https://github.com/aiddevgen-dev/aidevgen-findings
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Web del autor: https://aidevgen.org
