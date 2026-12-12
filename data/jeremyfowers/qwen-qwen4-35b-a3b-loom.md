# jeremyfowers/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen-Qwen4-35B-A3B-loom es un paquete de despliegue para el motor Loom (AMD ROCm) que empaqueta el checkpoint GGUF sin modificar `Qwen4-35B-A3B-Q4_K_M.gguf` del repositorio `loom-fun/Qwen4-35B-A3B-GGUF`. Lo publica jeremyfowers y su funcion no es reentrenar el modelo, sino proporcionar los programas `.loom` y la tarjeta `model.json` necesarios para servir el modelo en GPUs AMD concretas: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un Qwen de la familia Qwen4 con 35B de parametros totales y 3B activos, es decir, una arquitectura de mezcla de expertos (MoE) con decodificacion especulativa basada en MTP (multi-token prediction) y capacidad de vision (pipeline `image-text-to-text`). El paquete anade, respecto a la tarjeta original de loom-fun, dos cambios: eleva los limites de concurrencia a 32 sesiones simultaneas y 64 peticiones en cola, y corrige un fallo de pagina de GPU que corrompia la salida con 64 peticiones concurrentes.

Es relevante ahora porque demuestra inferencia MoE de 35B en hardware AMD de consumo y estacion de trabajo con un rendimiento medido de 421,7 tok/s agregados a 32 peticiones concurrentes, frente a 225,1 tok/s de llama.cpp ROCm b1397 en el mismo escenario. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificacion especulativa (MTP); pesos en GGUF |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos; hasta 262.144 tokens por peticion en R9700 con pool elastico |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por token manteniendo la capacidad de un modelo grande. Incorpora decodificacion especulativa mediante MTP (multi-token prediction) y soporte de vision, ya que el pipeline declarado es `image-text-to-text`. El checkpoint distribuido esta cuantizado a Q4_K_M en formato GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion de atencion mas alla de la mencion a MTP. Lo que si documenta la model card es el trabajo de ingenieria del paquete: el planificador `qsa_plan` escribia solo las entradas listadas de la lista de tiles por pasada, dejando entradas sin inicializar que `qsa_attend_tiles` indexaba antes de comprobar si el tile estaba listado, provocando lecturas de memoria no mapeada (fallo de pagina UTCL2/SQC) con 64 peticiones concurrentes. La correccion escribe el token 0 en las entradas posteriores al conteo hasta `ntile + 1`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con modo thinking desactivable (las pruebas de rendimiento se hicieron con thinking off).
- Procesamiento de imagen y texto (`image-text-to-text`), segun el pipeline declarado.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Servicio concurrente: hasta 32 secuencias decodificando a la vez y 64 peticiones en cola con salida correcta.
- Contexto largo nativo de 1.048.576 tokens; en R9700 se sirven hasta 262.144 tokens por peticion.
- Generacion determinista con decodificacion greedy (usada en las pruebas de correccion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat concurrente en estacion de trabajo AMD: con 32 sesiones simultaneas y 64 en cola, el paquete sostiene 421,7 tok/s agregados en Strix Halo, adecuado para equipos pequenos que atienden varias conversaciones a la vez desde una sola APU.
- Asistente documental con contexto largo: la ventana nativa de 1.048.576 tokens y el limite de 262.144 tokens por peticion en R9700 permiten cargar manuales o bases de codigo extensas sin trocear.
- Analisis de imagenes y documentos mixtos: el pipeline image-text-to-text habilita descripcion de capturas, extraccion de datos de figuras o respuesta a preguntas sobre diagramas tecnicos.
- Evaluacion de modelos MoE en hardware AMD: sirve como banco de pruebas reproducible con baseline publicado frente a llama.cpp ROCm, util para comparar motores de inferencia.
- Despliegue local con privacidad de datos: al ejecutarse en una APU o GPU local con pesos MIT, encaja en entornos donde los datos no pueden salir de la maquina, como sanidad o legal.
- Generacion de resumenes y redaccion asistida por lotes: con decodificacion greedy y thinking off, el modelo produce salidas deterministas utiles para pipelines de procesamiento masivo de textos.
- Prototipado de agentes con contexto largo: aunque el tool calling no esta documentado, la ventana de contexto y la concurrencia permiten experimentar con cadenas de razonamiento sobre documentos extensos.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-09 en AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), local, Linux. Carga: N peticiones de chat enviadas a la vez, prompt de un ensayo de una linea, thinking off, greedy, 400 tokens de completado, mediana de 3 ejecuciones.

| Peticiones concurrentes | Motor | Completadas | tok/s agregados | Latencia mediana (s) | Latencia maxima (s) |
|---|---|---|---|---|---|
| 32 | Loom, tarjeta loom-fun (antes) | 32 de 32 | 421,7 | 29,3 | 30,4 |
| 32 | Loom, esta tarjeta | 32 de 32 | 420,7 | 29,3 | 30,4 |
| 32 | llama.cpp ROCm b1397 | 32 de 32 | 225,1 | 56,9 | 56,9 |
| 64 | Loom, tarjeta loom-fun (antes) | 32-39 de 64 (algunas corruptas) | 435,0 | 31,9 | 33,1 |
| 64 | Loom, esta tarjeta | 64 de 64 | 421,7 | 44,0 | 60,7 |
| 64 | llama.cpp ROCm b1397 | 64 de 64 | 319,5 | 80,1 | 80,1 |

Correccion de salida concurrente frente a la misma peticion en solitario (greedy; las diferencias deben ser casi empates frente a llama.cpp):

| Motor | 4 peticiones | 32 peticiones | 64 peticiones |
|---|---|---|---|
| Loom, tarjeta loom-fun (antes) | pasa | pasa | falla (33 de 64 prompts divergen fuera del top 10 de llama.cpp) |
| Loom, esta tarjeta | pasa | pasa | pasa |

Decodificacion de un solo flujo, misma sesion, antes y despues: prompt corto 96,3 a 94,8 tok/s; contexto de 2k 91,9 a 99,8 tok/s (el cambio solo aplica por encima de 32 peticiones concurrentes). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Strix Halo (Ryzen AI Max+ 395, gfx1151): presupuesto de memoria de servicio de 83.000.000.000 bytes (unos 83 GB) configurado con `--memory_bytes`.
- Radeon AI PRO R9700 (gfx1201, 32 GB): presupuesto de 33.800.000.000 bytes (unos 33,8 GB), con `--pool_backing=elastic`, `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib`.
- VRAM estimada para inferencia: no disponible de forma desglosada; el checkpoint Q4_K_M de 35B se sirve dentro de los presupuestos anteriores.
- GPU recomendadas: las dos plataformas AMD soportadas explicitamente (Strix Halo y R9700). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en la APU Strix Halo con memoria unificada; en R9700 de 32 GB con pool elastico.
- Opciones de despliegue: Loom (`loom-serve` con `hrx-loom[hf]==0.3.0` desde PyPI) y Lemonade (`lemonade pull jeremyfowers/Qwen-Qwen4-35B-A3B-loom`). Baseline comparativo con llama.cpp ROCm b1397.
- Latencia y throughput: 94,8 a 99,8 tok/s en un solo flujo; 420,7 tok/s agregados a 32 peticiones concurrentes; 421,7 tok/s a 64 peticiones en dos oleadas de 32 (sin ganancia frente a c=32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido (32 conc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen4-35B-A3B-loom (esta ficha) | 35B totales, 3B activos | 1.048.576 nativo | 420,7 tok/s agregados; 64 de 64 correctas | MIT | Hugging Face, Loom, Lemonade |
| Qwen4-35B-A3B (tarjeta loom-fun original) | 35B totales, 3B activos | 1.048.576 nativo | 421,7 tok/s a c=32; falla correccion a c=64 | MIT | Hugging Face |
| Qwen4-35B-A3B con llama.cpp ROCm b1397 | 35B totales, 3B activos | Configurado a 32k o 64k en las pruebas | 225,1 tok/s a c=32; 319,5 tok/s a c=64 | MIT | llama.cpp |

## Limitaciones y advertencias

- El rendimiento solo esta medido en Strix Halo; la model card indica explicitamente que no se midio en la R9700.
- En R9700 el contexto por peticion queda limitado a 262.144 tokens frente a los 1.048.576 nativos, por el presupuesto de memoria de 33,8 GB.
- A 64 peticiones concurrentes el rendimiento no mejora frente a 32: se ejecutan en dos oleadas de 32 y la latencia mediana sube de 29,3 a 44,0 s.
- El paquete depende de versiones concretas (`hrx-loom[hf]==0.3.0`) y de las dos GPUs AMD listadas; no hay soporte documentado para otras plataformas.
- Solo se distribuye cuantizacion Q4_K_M, lo que implica la perdida de precision habitual de una cuantizacion de 4 bits.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base.
- La licencia MIT aplica al paquete de despliegue; conviene verificar la licencia del checkpoint base `loom-fun/Qwen4-35B-A3B-GGUF` antes de uso comercial.
- El modo thinking debe desactivarse para reproducir las cifras de rendimiento publicadas; con thinking activo los tiempos no estan caracterizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeremyfowers/Qwen-Qwen4-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Tarjeta original de loom-fun: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom
- Motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Correccion del fallo de pagina de GPU (PR #2242): https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
