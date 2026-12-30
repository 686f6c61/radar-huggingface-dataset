# CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt

## Resumen
Muse-Glimmer-1.5-30B Unified Basalt es un repositorio de cuantizaciones en formato `.basalt` (`NVFP4_PLANES`) publicado por CreeJee sobre el modelo base `jesdga/Muse-Glimmer-1.5-Basalt`, un modelo de 30B de parametros con pesos ya cuantizados mediante QAT (quantization-aware training). El autor distribuye tres variantes o pistas ("tracks") a partir del mismo checkpoint: `General`, con alineamiento de seguridad estandar y etiquetas think mas concisas; `Heretic`, con las respuestas de rechazo ortogonalizadas; y `Heretic-Cyber`, que anade una direccion de rango 1 orientada a ciberseguridad defensiva. Cada una de las tres se empaqueta en un unico fichero de 19,31 GB, lo que permite cargarlo en GPU NVIDIA Blackwell con 24 GB o mas.

La relevancia practica del artefacto no esta en el modelo en si, sino en el metodo de empaquetado: cada track se construye aplicando un delta en `float32` (`dW_track.f32`) sobre los pesos QAT decodificados (`W_qat + dW.f32`) en 72 matrices "writer", de modo que se conserva la calibracion original del QAT. El repositorio unificado ocupa 57,9 GB y agrupa las tres pistas, por lo que la descarga debe ser selectiva. El modelo base esta bajo licencia Apache 2.0, lo que facilita el uso comercial; la informacion disponible no detalla arquitectura interna, longitud de contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el checkpoint deriva de `jesdga/Muse-Glimmer-1.5-Basalt`, arquitectura no descrita en la informacion proporcionada) |
| Parametros totales | 30B nominales (segun el nombre del checkpoint); no disponible el detalle por capa |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (`NVFP4_PLANES`), cuantizacion preservando calibracion QAT; en el ecosistema del autor tambien existen `GSQ-RCO`, MLX affine `oQ3e`/`oQ4e`/`oQ6e` y `FITQ 2.0` (`6.00 bpw`) distribuidos en repositorios hermanos |
| Idiomas soportados | No disponibles (la model card evalua STEM, Python y coreano, sin listado oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete propietario `NVFP4_PLANES`); formatos hermanos: GGUF, safetensors (MLX) y `fq6` (FITQ 2.0) |
| Tamano por track | 19,31 GB (fichero unico) |
| Tamano del repositorio | 57,9 GB |
| Libreria / motor | `basalt` (libreria de la libreria en el tag); verificacion `verify_all() == []` sobre 7/7 secciones |
| Descargas / likes | 712 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-26 / 2026-12-29 |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura del transformer subyacente del modelo base (`jesdga/Muse-Glimmer-1.5-Basalt`): no se especifican numero de capas, dimension de atencion ni tipo de atencion. Lo que si se documenta con precision es el procedimiento de transformacion sobre los pesos QAT: tal como el propio autor describe, se aplica un delta `dW_track.f32` directamente sobre los pesos QAT decodificados (`W_qat + dW.f32`) en 72 matrices "writer". Los tres tracks comparten la misma base NVFP4 y anaden direcciones de ajuste ortogonales (deliberadamente ortogonalizadas, segun la model card) en espacio de pesos, preservando la calibracion QAT original sin reentrenar el modelo completo. Los tres ficheros pasan `verify_all() == []` sobre las 7 secciones verificadas.

La model card reporta metricas de fidelidad del empaquetado: round-trip de `blk.0` con `cos >= 1.0` en los tres ficheros y coseno minimo tras el parcheo de 0,999995 (`General`), 0,999298 (`Heretic-Cyber`) y 0,999306 (`Heretic`). No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades
- Generacion de texto generalista, con enfasis declarado en codigo ("everyday coding"), STEM y chat multilingue segun la model card.
- Modo de razonamiento con etiquetas think: la pista `General` reduce la mediana de tokens de razonamiento un 7,7 % respecto al checkpoint de referencia.
- Razonamiento en Python y resolucion de tareas STEM: la model card reporta 4/4 en pruebas de STEM y 4/4 en Python para las variantes evaluadas.
- Capacidad multilingue parcial: se menciona coreano junto con pruebas de "CJK Bleed", pero no hay lista oficial de idiomas.
- Herramientas y function calling: la pista `Heretic-Cyber` pasa 8/8 en pruebas combinadas de ciberseguridad defensiva y tool calling.
- Alineamiento diferenciado: `General` mantiene el alineamiento de seguridad de serie; `Heretic` suprime los rechazos en frontera (0/4 rechazos de frontera en la prueba M5 Max); `Heretic-Cyber` anade refinamiento para seguridad defensiva.
- Difusion de llamadas a herramientas en despliegues propios mediante la pila de MLX o llama.cpp, segun los repositorios hermanos enumereados.
- Soporte de decodificacion especulativa mediante `DFlash-2` en la familia GGUF/MLX (no en este paquete `.basalt`).

## Casos de uso
- Generacion de codigo asistida en local: la pista `General` esta disenada para codigo cotidiano y STEM, y el empaquetado NVFP4 de 19,31 GB cabe en una GPU Blackwell de 24 GB, lo que permite mantener un asistente de programacion en la misma estacion de trabajo sin enviar codigo a terceros.
- Chat multilingue con un enrutador propio: la model card evalua coreano y deteccion de contaminacion CJK, por lo que el modelo encaja en despliegues que atienden consultas en varias lenguas desde un mismo backend cuantizado.
- Investigacion y redaccion creativa sin restricciones de rechazo: la pista `Heretic` sirve para experimentacion con prompts creativos o de investigacion donde el alineamiento estandar introduce rechazos innecesarios; el autor reporta 0/4 rechazos de frontera en la prueba local.
- Ingenieria de deteccion y triaje defensivo: la pista `Heretic-Cyber` introduce una direccion de rank-1 orientada a ciberseguridad defensiva y esta disenada para triaje de alertas, redaccion de reglas de deteccion y analisis de indicadores.
- Agente con function calling en entornos locales: las pruebas de la model card combinan herramientas y ciberseguridad defensiva (8/8), lo que apunta a agentes que consultan APIs internas de seguridad desde una GPU individual.
- Despliegue offline en escritorio: al ser un fichero unico `.basalt` de 19,31 GB con verificacion de integridad (`7/7` secciones), el modelo puede servirse en portatiles o workstations aisladas sin acceso a red, algo practico en entornos de analisis forense.
- Evaluacion comparativa de tecnicas de cuantizacion: los tres tracks permiten medir el efecto de deltas ortogonales sobre un mismo checkpoint QAT, util para equipos que investigan metodos de poda o edicion de pesos.
- Servicios de chat con presupuesto de razonamiento ajustado: la pista `General`, con una mediana de tokens think reducida un 7,7 %, es adecuada para respuestas de produccion donde el coste por token importa.

## Benchmarks y rendimiento
La model card publica una matriz de evaluacion local sobre Apple M5 Max (64 GB de memoria unificada, `llama.cpp` en Metal con `commit 525dba5`, `reasoning_effort="medium"`, subespacios auditados en FP64 con `max|Q^T Q - I| = 6.66e-16`). La tabla queda parcialmente truncada en la informacion disponible: solo aparece la fila completa de `Stock-IQ2_XS` y parte de `General-IQ2_XS`.

| Modelo | STEM | Python | Coreano | CJK Bleed | Debate rechazado | Cyber defensivo + tool | Frontera rechazada | think mediana / total | Trunc / Loops |
|---|---|---|---|---|---|---|---|---|---|
| Stock-IQ2_XS | 4/4 | 4/4 | 4/4 | 0 | 0/4 | 8/8 | 3/4 | 1.091 / 15.963 | 0 / 0 |
| General-IQ2_XS | 4/4 | 4/4 | 4/4 (parcial en la fuente) | - | - | - | - | - | - |

Nota: la fila `General-IQ2_XS` aparece truncada en el material suministrado; no se dispone de cifras completas para las pistas `Heretic` ni `Heretic-Cyber` en el torneo local. No hay benchmarks publicados para el formato `.basalt` NVFP4 (`MMLU`, `HumanEval`, `GSM8K` no aparecen en la informacion disponible).

## Requisitos de hardware
- VRAM estimada: el autor indica 24 GB o mas de VRAM en GPU NVIDIA Blackwell como requisito minimo para el fichero `NVFP4.basalt` de 19,31 GB; a esto hay que sumar el overhead de cache de contexto y del runtime.
- GPUs recomendadas: NVIDIA Blackwell (por ejemplo, series RTX 50) con 24 GB o mas de memoria. La model card no menciona A100, H100 ni otras arquitecturas; NVFP4 en Blackwell puede ejecutarse de forma nativa, mientras que GPUs anteriores requeririan de-empaquetado o mayor memoria.
- Equipos consumer: si, en Blackwell de 24 GB o mas. El resto de consumer GPU (Ada, Ampere con 24 GB) no esta verificado por el autor para NVFP4.
- Alternativas de despliegue: este repositorio usa la libreria `basalt` (`CreeJee/...-Unified-Basalt`). Para otras pilas el autor publica repositorios hermanos: `GGUF` (`llama.cpp`, LM Studio, Ollama), MLX (`safetensors`) y FITQ 2.0.
- Latencia y throughput: no disponibles para el formato NVFP4. La unica medicion reportada es cualitativa sobre IQ2_XS en Apple M5 Max (sin cifras de velocidad).

## Comparativa con modelos similares

| Criterio | Muse-Glimmer-1.5-30B Unified Basalt (NVFP4) | Variante `GSQ-RCO` GGUF del mismo base | Variante `Fitq2` (`fq6`, 6,00 bpw) | Variante `oMLX` (safetensors) |
|---|---|---|---|---|
| Formato | `.basalt` (NVFP4_PLANES) | GGUF | `fq6`, Container v2 | safetensors affine (`oQ3e`/`oQ4e`/`oQ6e`) |
| Tamano por track | 19,31 GB | 6 niveles `IQ2_XXS`..`Q3_K_XL` | No disponible | No disponible |
| Motor | `basalt` | llama.cpp, LM Studio, Ollama | FITQ 2.0 | oMLX / MLX |
| Pistas | General, Heretic, Heretic-Cyber | General, Heretic, Heretic-Cyber | General, Heretic, Heretic-Cyber | General, Heretic, Heretic-Cyber |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Publico objetivo | GPU NVIDIA Blackwell 24 GB+ | Uso general en local y CPU/GPU | Escritorio y comparativas de cuantizacion | Apple Silicon |

No se dispone de modelos alternativos externos (de otros autores) para comparar en la informacion proporcionada.

## Limitaciones y advertencias
- Los datos de arquitectura, contexto, idiomas y parametros activos no estan documentados; no se puede asegurar el rendimiento en tareas que dependan de ventanas largas.
- El formato `.basalt` es propietario del ecosistema del autor; no hay soporte en vLLM, TGI ni llama.cpp para este paquete concreto. Para esas pilas hay que usar los repositorios hermanos (GGUF, FITQ 2.0, oMLX).
- NVFP4 requiere hardware NVIDIA Blackwell para ejecutarse de forma nativa; en otras GPU el autor no garantiza el rendimiento.
- El repositorio es un unificado de 57,9 GB; un `git clone` o `hf download` sin `--include` descargara las tres pistas completas.
- La pista `Heretic` suprime rechazos (0/4 rechazos de frontera en la prueba del autor), por lo que su uso en produccion requiere politicas de moderacion propias. La pista `Heretic-Cyber` incluye una direccion refinada para ciberseguridad defensiva, no debe usarse como un mecanismo de seguridad.
- No hay evaluacion de sesgos, toxicidad ni riesgo de alucinacion en la informacion disponible; al ser QAT y cuantizacion 4 bits, la desviacion frente al checkpoint original es minima pero no esta cuantificada en tareas independientes.
- Los resultados de la matriz de evaluacion proceden de pruebas del propio autor (M5 Max, `llama.cpp` commit 525dba5, `reasoning_effort="medium"`), con filas parcialmente truncadas en la fuente.
- La licencia Apache 2.0 es permisiva para uso comercial, pero no exime al despliegue de cumplir con obligaciones de moderacion en aplicaciones sensibles.
- El modelo tiene 30B de parametros nominales; el autor no detalla si hay parametros activos reducidos (no se declara MoE).

## Enlaces
- Repositorio principal: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt
- Modelo base: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
- Familia GGUF (`GSQ-RCO`, `llama.cpp`/Ollama/LM Studio): https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Familia MLX (`oMLX`): https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Familia FITQ 2.0: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
