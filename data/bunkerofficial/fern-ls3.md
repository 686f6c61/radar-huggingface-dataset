# BunkerOfficial/Fern-LS3

## Resumen

Fern-LS3 es un verificador de memoria (memory verifier) construido sobre el modelo base ByteDance/Ouro-1.4B, desarrollado por BunkerOfficial. No es un modelo de lenguaje generativo al uso, sino un componente especializado en verificar y puntuar candidatos de memoria temporal: dado un query y una serie de textos candidatos con sus posiciones en un archivo, el modelo estima la probabilidad de que cada candidato sea la respuesta correcta, incorporando relaciones temporales (mas reciente, mas antiguo, igual) y calibracion de abstención.

Tecnicamente combina un transformer con bucles (looped transformer) heredado de Ouro-1.4B —que reutiliza sus 4 loops sobre 24 capas para alcanzar 96 capas efectivas— con LoRA por loop (4 x rank-12), una capa de energia pairwise CRAM (CramSlotEnergyLayer, 1,10 M de parametros) con atencion temporal de 4 cabezas, y un mecanismo de parada adaptativa (Stop-Basin Adaptive Halting) que reduce el numero medio de pasadas por el backbone de 4,00 a 2,23.

Su relevancia radica en que aborda el razonamiento temporal multi-hop y la resolucion de conflictos de memoria (supersesion de hechos) sin retropropagacion a traves del tiempo (0-BPTT), lo que permite entrenarlo con unos 7,3 GB de VRAM pico en una unica RTX 4090. El modelo se distribuye bajo licencia Apache-2.0 y esta pensado para integrarse en el ecosistema `fern-memory` como verificador de respuestas sobre archivos de memoria de proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Universal Transformer sobre Ouro-1.4B) con LoRA por loop y capa de energia pairwise CRAM |
| Parametros totales | no disponible (checkpoint de 691 tensores; capa CRAM: 1,10 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 2,8 GB en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`Fern-LS3.safetensors`) |

## Arquitectura y entrenamiento

Fern-LS3 parte de ByteDance/Ouro-1.4B, un transformer con bucles que aplica 4 pasadas sobre un backbone de 24 capas (96 capas efectivas). Sobre esa base se anaden adaptadores LoRA independientes por loop (4 x rank-12), de modo que cada pasada dispone de su propia parametrizacion. El entrenamiento se realizo con 0-BPTT verdadero, es decir, sin propagar gradientes a traves de los loops, lo que reduce drasticamente el coste de memoria (unos 7,3 GB pico en una RTX 4090). El modelo se inicializo en caliente desde Fern-LS2.

Sobre el backbone se incorpora una capa de energia pairwise CRAM (`CramSlotEnergyLayer`) con atencion de relaciones temporales de 4 cabezas que distingue entre `newer`, `older` y `same`, junto con acoplamientos de puente semantico y de supersesion entre pares de candidatos, y una calibracion de abstención condicionada por hop (`unk_bias = 0.0`). El entrenamiento usa un contraste de residuo lento con compuerta de convergencia basado en energia libre NLL invariante al desplazamiento (`-log_softmax`), que agudiza la resolucion de conflictos multi-hop y temporales. El mecanismo Stop-Basin Adaptive Halting (`halt_thresh = 0.45`) detiene la computacion cuando el ganador se estabiliza de forma monotona a partir del loop 2.

## Capacidades

- Verificacion de candidatos de memoria: puntua textos candidatos frente a un query dados sus posiciones en un archivo y el tamano del archivo.
- Razonamiento temporal: distingue relaciones `newer`, `older` y `same` entre hechos, permitiendo resolver supersesion (que dato es el vigente).
- Razonamiento multi-hop: resuelve consultas que requieren encadenar varios hechos (evaluado en suites de 2-hop y multi-hop).
- Abstención calibrada: devuelve `UNK` cuando ningun candidato es fiable, con calibracion condicionada por hop.
- Computacion adaptativa: ajusta el numero de pasadas por el backbone (media 2,23 de 4,00) segun la dificultad.
- Adaptacion local a un workspace: permite crear un adaptador CRAM de 4,2 MB y un almacen de slots int8 escalable sin llamadas a la nube.
- Integracion como verificador en CLI y API Python (`fern verifier ls3`, `load_fern_ls3_verifier`).
- No se documentan capacidades de generacion abierta, codigo, vision ni audio; su funcion es de scoring/verificacion.

## Casos de uso

- Memoria de proyecto en asistentes de codigo: el verificador puntua que fragmento del historial de un repositorio responde a una pregunta como "que base de datos migramos en el Q3", usando posiciones y relaciones temporales para descartar hechos obsoletos.
- Sistemas de preguntas y respuestas sobre registros de auditoria: con candidatos ordenados temporalmente, el modelo resuelve que configuracion o version estaba vigente en un momento dado.
- Agentes con memoria a largo plazo: actua como capa de verificacion antes de que un agente responda, reduciendo alucinaciones al exigir que el candidato elegido supere la verificacion de memoria.
- Deteccion de conflictos en documentacion viva: identifica cuando dos entradas de un vault se contradicen y determina cual es la mas reciente mediante los acoplamientos de supersesion.
- Abstención en produccion: en dominios donde una respuesta incorrecta es costosa, el modo de abstención estricta (91,7 % de recall UNK en la suite de 12 casos) permite rechazar consultas sin evidencia suficiente.
- Razonamiento multi-hop sobre archivos largos: resuelve consultas que combinan varios hechos (evaluado en MAB-CR con tamanos de 6k a 262k), adecuado para bases de conocimiento extensas.
- Despliegue en hardware de consumo: al entrenar e inferir con pico de 7,3 GB, puede ejecutarse en una unica RTX 4090 para entornos de desarrollo o prototipado local.

## Benchmarks y rendimiento

| Suite no vista | Fern-LS2 (`unk_bias=0`) | Fern-LS3 Fixed-4 | Fern-LS3 Stop-Basin Adaptive |
|---|---:|---:|---:|
| `eval_2hop_180` (6 categorias reales) | 76,11 % | 93,89 % | 94,44 % (2,18 loops, AbsAUC 99,71 %) |
| `41k Probe Main` (48 casos 2-hop) | 37/48 | 37/48 | 43/48 (+6 vs. LS2) |
| `41k Probe Sum` (Main + Temp + Para, 144) | 128/144 | 123/144 | 126/144 (2,22 loops) |
| `MAB-CR Single-Hop` (200, 6k-262k) | 94,0 % | 93,0 % | 95,0 % (2,10 loops) |
| `MAB-CR Multi-Hop` (200, 6k-262k) | 57,0 % | 58,0 % | 55,5 % (2,51 loops) |
| `Strict Abstention` UNK Recall (12) | 58,3 % (7/12) | 91,7 % (11/12) | 91,7 % (11/12, +33,4 pts) |
| `Strict Abstention` ANS Kept (12) | 100,0 % (12/12) | 91,7 % (11/12) | 100,0 % (12/12) |
| Loops medios de Ouro | 4,00 (LS2: 3,51) | 4,00 (170,2 s) | 2,23 / 4,00 (108,3 s, 1,57x mas rapido) |

El informe `eval_report.json` recoge 8/8 comprobaciones superadas en la evaluacion Gate 4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de entrenamiento: aproximadamente 7,3 GB pico en una unica RTX 4090 con 0-BPTT.
- VRAM de inferencia: no disponible de forma explicita; el checkpoint ocupa 2,8 GB en safetensors, por lo que deberia caber en GPUs de consumo con 8 GB o mas, aunque el dato no esta confirmado.
- GPUs recomendadas: RTX 4090 (validada para entrenamiento); A100/H100 no documentadas pero compatibles por capacidad.
- Cabe en GPU de consumo: si, segun el dato de entrenamiento en RTX 4090.
- Opciones de despliegue: libreria `fern-memory` (CLI `fern` y API Python `load_fern_ls3_verifier`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la evaluacion reporta 170,2 s con Fixed-4 frente a 108,3 s con halting adaptativo (1,57x mas rapido) sobre el conjunto evaluado; no se dan cifras por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fern-LS3 | no disponible (base 1,4B + LoRA + CRAM 1,10 M) | no disponible | Verificador de memoria temporal con halting adaptativo | Apache-2.0 | Hugging Face |
| Fern-LS2 | no disponible (misma base) | no disponible | Verificador de memoria predecesor, sin halting adaptativo | no disponible | Hugging Face |
| ByteDance/Ouro-1.4B | 1,4B | no disponible | Transformer con bucles generativo (modelo base) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otros verificadores de memoria de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en verificacion/scoring, no en generacion abierta: no debe usarse como LLM generalista.
- Resultados de benchmarks limitados a suites internas del autor (2-hop, 41k Probe, MAB-CR, Strict Abstention); no hay evaluacion en benchmarks estandar.
- El rendimiento en multi-hop adaptativo (55,5 %) es inferior al de Fixed-4 (58,0 %) y al de LS2 (57,0 %), por lo que el halting adaptativo puede penalizar en esa tarea.
- El repo registra 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo muy reciente y poco validado por la comunidad.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; al ser un verificador, el riesgo principal es la falsa aceptacion de un candidato incorrecto.
- La licencia Apache-2.0 permite uso comercial, pero se apoya en ByteDance/Ouro-1.4B, cuyos terminos deben verificarse por separado.
- La libreria `fern-memory` es especifica del autor; la integracion en otros stacks no esta documentada.
- No se especifican requisitos de contexto maximo ni comportamiento con archivos de memoria muy grandes mas alla de los 262k reportados en MAB-CR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BunkerOfficial/Fern-LS3
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Predecesor: https://huggingface.co/BunkerOfficial/Fern-LS2
