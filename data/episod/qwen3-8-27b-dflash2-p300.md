# episod/qwen3.8-27b-dflash2-p300

## Resumen

`episod/qwen3.8-27b-dflash2-p300` es un paquete de despliegue (bundle) para servir el modelo Qwen3.8-27B sobre hardware Tenstorrent Blackhole, no un modelo entrenado de forma independiente. Lo publica el usuario `episod` y empaqueta los pesos de `Qwen/Qwen3.8-27B` junto con un drafter de decodificacion especulativa (`incoai/Qwen3.8-27B-DFlash2`) y una pila de software (tt-metal, ttnn, vLLM 0.26.0 y un plugin propio) preparada para dos chips de una placa p300-class con TP=2.

El objetivo es ejecutar el modelo a su ventana de contexto completa de 262.144 tokens sobre aceleradores Tenstorrent, con decodificacion especulativa DFlash2 y hasta 4 usuarios concurrentes con KV en bf8. El formato es un bundle `tt-model` "v6 thin", marcado por el propio autor como beta y sin soporte; se distribuye bajo licencia Apache 2.0 y solo declara ingles como idioma.

Es relevante porque documenta cifras medidas de latencia, throughput y recuperacion en contexto largo sobre una plataforma no convencional (Blackhole), con verificacion de instalacion y arranque, aunque con varias comprobaciones pendientes (conversion de pesos en frio, HumanEval sobre el bundle y validacion en otros hosts).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B); bundle de despliegue con decodificacion especulativa DFlash2 |
| Parametros totales | 27B (modelo base Qwen3.8-27B; no se detalla desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos en bfp4 (gate/up) y bfp8 (resto); KV cache en bf8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle `tt-model` v6 thin (beta); pesos base referenciados como `Qwen/Qwen3.8-27B@1d4bf0f2` y drafter `incoai/Qwen3.8-27B-DFlash2@dedf8df6` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.000 millones de parametros del que esta ficha no aporta detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO): esa informacion no esta disponible en la documentacion proporcionada. Lo que si se documenta es la capa de servicio: el bundle configura el modelo en dos chips de una misma placa p300-class (mesh P150x2) con paralelismo tensorial TP=2 y FABRIC_1D, sobre firmware 19.15.0 y tt-kmd 2.11.0.

La innovacion tecnica principal es la decodificacion especulativa DFlash2 con verificacion GDN fusionada, limitada a decodificacion greedy. Los pesos se almacenan en bfp4 para las proyecciones gate/up y bfp8 para el resto, lo que permite mantener 262.144 tokens de contexto con 24,90 GiB de los 30,83 GiB por chip asignados tras el warmup de prefill (5,93 GiB libres). La vision esta deshabilitada en este bundle. El paquete incluye parsers de tool calling (`qwen3_coder`) y de razonamiento (`qwen3`), pero el decodificador no respeta temperatura, top-p ni semilla: con el drafter activo solo se muestrea el primer token y el resto se genera de forma determinista.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Qwen3.8-27B.
- Recuperacion en contexto largo: passkey retrieval verificado hasta 255.924 tokens de prompt.
- Tool calling / function calling mediante el parser `qwen3_coder`.
- Modo de razonamiento mediante el parser `qwen3` (etiquetas think).
- Uso como agente de codigo en lectura y razonamiento sobre repositorios (prueba informal con qwencode sobre dos repositorios).
- Servidor compatible con OpenAI en el puerto 20000 (no 8000) mediante `tt-model serve`.
- Hasta 4 usuarios concurrentes con KV en bf8.
- Vision: deshabilitada en este bundle.
- Multilingue: no disponible; solo se declara ingles.
- Muestreo estocastico: no soportado de forma efectiva (solo greedy).

## Casos de uso

- Analisis de repositorios de codigo: el autor verifico de forma informal que el modelo puede leer un directorio de proyecto, responder preguntas sobre el y razonar sobre dos repositorios (`tt-model-manager` y `tenstorrent/skills`); encaja por su contexto de 262.144 tokens para volcar arboles de proyecto completos.
- Recuperacion sobre documentos muy largos: con prompts de hasta 255.924 tokens y passkey retrieval correcto, es adecuado para preguntas sobre manuales, expedientes o bases de codigo extensas en una sola pasada.
- Asistentes de codigo en modo greedy: los 20 prompts de codigo de SPEED-Bench corrieron a 86,9 tok/s por usuario con 1 usuario y 57,2 con 4 (190,7 agregados), suficiente para autocompletado y generacion de fragmentos en flujos interactivos.
- Servicio interno multiusuario ligero: el bundle admite hasta 4 usuarios concurrentes con un throughput agregado de 104 tok/s en ISL/OSL 128/128 y 123 tok/s en 1.024/128, apropiado para equipos pequenos sobre hardware Tenstorrent.
- Evaluacion de plataformas Tenstorrent: sirve como referencia reproducible (comandos `tt-model pull` y `tt-model serve`) para medir el rendimiento de Blackhole con vLLM y decodificacion especulativa.
- Procesamiento por lotes de prompts cortos: en ISL/OSL 128/128 alcanza 46,8 tok/s con un usuario y 104 tok/s con cuatro, util para clasificacion o extraccion sobre entradas breves.
- Tool calling en pipelines de agentes: los parsers `qwen3_coder` y `qwen3` permiten integrarlo en orquestadores que esperan el formato OpenAI, con la advertencia de que la generacion es determinista.

## Benchmarks y rendimiento

Rendimiento medido sobre la build equivalente desde arbol de fuentes (no sobre el bundle empaquetado), con `vllm bench serve`, `/v1/completions`, prompts aleatorios de exactamente ISL tokens, `--ignore-eos` y temperatura 0. `t/s` es el total agregado de tokens de salida por segundo; `(t/s/u)` es por usuario e incluye prefill.

| ISL / OSL | 1 usuario | 2 usuarios | 4 usuarios |
|---|---|---|---|
| 128 / 128 | 46,8 (46,8) | 65,8 (32,9) | 104 (26,1) |
| 1.024 / 128 | 60,2 (60,2) | 88,5 (44,3) | 123 (30,7) |
| 2.048 / 128 | 51,2 (51,2) | 79,1 (39,6) | 106 (26,5) |
| 4.096 / 128 | 41,0 (41,0) | 58,0 (29,0) | 76,8 (19,2) |
| 8.192 / 128 | 33,5 (33,5) | 42,7 (21,4) | 49,2 (12,3) |
| 16.384 / 128 | 23,8 (23,8) | 27,7 (13,9) | 30,4 (7,6) |
| 32.768 / 128 | 12,5 (12,5) | 13,9 (6,9) | 14,9 (3,7) |
| 65.536 / 128 | 6,5 (6,5) | 6,8 (3,4) | - |
| 131.072 / 128 | 2,8 (2,8) | - | - |
| 200.000 / 128 | 1,6 (1,6) | - | - |

Passkey retrieval en el servidor empaquetado (un intento por caso):

| Tokens de prompt | Passkey recuperado | Tiempo total (prefill + 24 tokens) |
|---|---|---|
| 2.075 | si | 5 s |
| 13.321 | si | 8 s |
| 132.784 | si | 46 s |
| 255.924 | si | 111 s |

Otras cifras verificadas en el bundle: 87,2 tok/s por usuario con 1 usuario en los primeros 20 prompts de codigo; 86,9 tok/s por usuario con 1 usuario y 57,2 con 4 (190,7 agregados) en los 20 prompts de SPEED-Bench, con 8.827 tokens de salida identicos a la build de fuentes. Arranque hasta `Application startup complete` en unos 30 minutos, dominado por compilacion en frio de kernels. HumanEval y la rejilla completa no se verificaron sobre el bundle.

## Requisitos de hardware

- Dos chips Blackhole de la misma placa p300-class (mesh P150x2), TP=2, FABRIC_1D; firmware 19.15.0 y tt-kmd 2.11.0.
- Memoria por chip: 24,90 GiB asignados de 30,83 GiB tras el warmup de prefill; 5,93 GiB libres.
- Host con hugepages de 1G montadas en `/dev/hugepages-1G` y toolchain SFPI en `/opt/tenstorrent/sfpi`.
- Disco: unos 60 GB para pesos mas decenas de GB para caches; la primera ejecucion descarga aproximadamente 54 GB y convierte los pesos antes de compilar.
- No cabe en GPU de consumo: no hay soporte para RTX 4090 ni similares; el bundle depende de ttnn y tt-metal, no de CUDA.
- Despliegue mediante `tt-model pull` y `tt-model serve` (servidor compatible con OpenAI en el puerto 20000); incluye vLLM 0.26.0 compilado para target vacio y el plugin correspondiente.
- Throughput de referencia: 86,9 tok/s por usuario con 1 usuario y 190,7 tok/s agregados con 4 en SPEED-Bench (20 prompts).
- Existe un hermano mono-chip con contexto de 16K: `episod/qwen3.8-27b-dflash2-p150`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| episod/qwen3.8-27b-dflash2-p300 | 27B | 262.144 | 2 chips Blackhole (p300) | Apache 2.0 | Greedy, DFlash2, hasta 4 usuarios |
| episod/qwen3.8-27b-dflash2-p150 | 27B | 16.384 | 1 chip Blackhole (p150) | Apache 2.0 | Hermano mono-chip del mismo autor |
| Qwen/Qwen3.8-27B | 27B | No disponible en la informacion | GPU convencional | No disponible en la informacion | Modelo base de referencia |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se incluye comparacion de rendimiento.

## Limitaciones y advertencias

- Formato beta y sin soporte: el bundle `tt-model` v6 thin puede cambiar de flags y de estructura; el autor indica que no ha sido revisado ni respaldado por terceros.
- Decodificacion solo greedy: temperatura, top-p y semilla no se respetan de forma efectiva; con el drafter activo solo se muestrea el primer token, por lo que no debe confiarse en esos parametros.
- Vision deshabilitada en este bundle.
- Solo se declara ingles; el rendimiento en castellano no esta documentado.
- Verificacion incompleta: HumanEval, la rejilla completa de rendimiento, la conversion de pesos en frio y la descarga desde cero no se probaron sobre el bundle; los numeros de la rejilla provienen de la build de fuentes.
- La prueba con qwencode fue un ensayo informal de una sola persona, sin versiones de herramientas ni prompts registrados; no se evaluaron sesiones largas de edicion multi-paso.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen3.8-27B.
- Dependencia de hardware especifico: requiere chips Blackhole de la misma placa, firmware y driver concretos; no es portable a GPU convencional.
- Primer arranque lento: unos 25-30 minutos por compilacion en frio de kernels, mas la descarga y conversion inicial de pesos.
- El servidor escucha en el puerto 20000, no en el 8000 habitual.
- Uso comercial: la licencia Apache 2.0 del bundle lo permite, pero conviene verificar la licencia del modelo base y del drafter por separado.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/episod/qwen3.8-27b-dflash2-p300
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Hermano mono-chip 16K: https://huggingface.co/episod/qwen3.8-27b-dflash2-p150
- Resultados de busqueda web: no se han encontrado enlaces tecnicos relevantes (los resultados corresponden a un gimnasio homonimo, sin relacion con el modelo).
