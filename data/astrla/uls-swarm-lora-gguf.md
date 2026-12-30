# astrla/uls-swarm-lora-gguf

## Resumen

`astrla/uls-swarm-lora-gguf` es una coleccion de cuatro adaptadores LoRA en formato GGUF (entre 2,44 y 35,24 MiB) entrenados sobre dos modelos base pequenos: `Qwen/Qwen2.5-1.5B-Instruct` y `LiquidAI/LFM2.5-1.2B-Instruct`. El autor, `astrla`, los publica como material para un taller de la Universidad de La Serena ("Workshop AI — Universidad de La Serena, Día 2") con el objetivo de desplegar nodos trabajadores cientificos auditables en GPU de consumo o incluso CPU pura con `llama.cpp`.

La idea de ingenieria es distribuir un unico GGUF base cuantizado (`Q4_K_M`) e intercambiar adaptadores de rol mediante `--lora` en menos de 0,3 s, evitando redistribuir pesos fusionados de ~1 GB por tarea y sin perdida de doble cuantizacion. Los adaptadores cubren roles diferenciados: un trabajador cientifico general (v1, `r=16`), un auditor de solo lectura especializado en invariantes Noether (v2, `r=8`) y dos variantes de ablacion sobre LFM2.5.

Es relevante ahora porque documenta con mediciones repetidas (K=3, semillas `[7, 19, 43]`) que un LoRA especializado de 1,5B puede igualar o superar a un generalista de 7B en tareas cientificas auditables, con mas del doble de throughput y ejecucion en CPU a ~18,5 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de rango bajo) sobre transformers: `Qwen2.5-1.5B-Instruct` (transformer denso) y `LFM2.5-1.2B-Instruct` (hibrida `shortconv` + atencion). Configuracion LoRA: `r=16, alpha=32` (v1) y `r=8, alpha=16` (v2) |
| Parametros totales | No disponible para los adaptadores; los modelos base declarados son de 1,5B (Qwen2.5) y 1,2B (LFM2.5). El tamaño del repo es 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | Base `Q4_K_M` en GGUF; adaptadores en `f16`. El autor indica "zero double-quantization loss" al cargar el LoRA sobre la base cuantizada |
| Idiomas soportados | No disponible |
| Licencia | `apache-2.0` |
| Formato de pesos | GGUF (adaptadores LoRA cargables con `--lora` en `llama.cpp` / `llama-server`) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre dos arquitecturas distintas. El ganador global, `qwen2.5-1.5b-swarm-lora-v1-r16-f16.gguf` (35,24 MiB), usa `r=16, alpha=32`, 3 epocas y todas las capas lineales; `qwen2.5-1.5b-swarm-lora-v2-r8-f16.gguf` (17,64 MiB) usa `r=8, alpha=16`, 2 epocas y se entrena con "hard-negative twins" (pares contrafactuales) orientados a auditar invariantes Noether. Sobre LFM2.5 hay dos ablaciones: `lfm2.5-1.2b-swarm-lora-v1-f16.gguf` (21,20 MiB, `r=16`, todas las lineales, 2 epocas) y `lfm2.5-1.2b-swarm-lora-v2-attn-f16.gguf` (2,44 MiB, `r=16` solo en `self_attn`, con `conv` y FFN congelados).

El entrenamiento se hizo con datasets sinteticos y curados muy compactos, de 356 a 540 ejemplos, orientados a analisis estructurado de CSV, auditorias de contrato tipo Noether y verificacion de abstracts. No se reportan volumenes de tokens, mezclas de datos ni fases de RLHF o DPO. En la evaluacion se aplico un protocolo con los tokens de prompt enmascarados con `-100`, K=3 semillas, hasta dos reparaciones locales en sandbox, y los splits `val_locked` y `val_locked_v2` se abrieron una sola vez tras el congelado. La innovacion practica es el esquema de adaptadores por rol de tipo MoE (varios LoRA especializados sobre una sola base GGUF compartida) y la comprobacion de que la arquitectura condiciona el olvido catastrofico: Qwen2.5-1.5B gana +10 pp en `val_leetcode` tras el LoRA, mientras que LFM2.5-1.2B pierde -30 pp cuando se ajustan `shortconv` y FFN.

## Capacidades

- Generacion de texto para tareas cientificas estructuradas: analisis de CSV, verificacion de contratos de invariantes y de abstracts.
- Codigo: resolucion de problemas tipo LeetCode con `pass@1` y `pass^3` medidos sobre `val_leetcode`.
- Auditoria de solo lectura con el adaptador v2 sobre el rol 2 (auditor Noether), con un 80% de `pass^3` en `val_locked_v2`.
- Especializacion por rol combinable con un modelo base compartido, lo que permite alternar "personalidades" tecnicas sin recargar pesos.
- Ejecucion en CPU pura y en GPU de consumo mediante `llama.cpp`.
- No disponible: tool calling, function calling, agentes, vision, audio, modo de razonamiento con etiquetas think o soporte multilingue declarado.

## Casos de uso

- Nodos trabajadores cientificos en red local: cada equipo ejecuta el mismo GGUF base y carga el LoRA de su rol con `--lora` en menos de 0,3 s, lo que simplifica la distribucion de software en aulas y laboratorios.
- Auditoria automatizada de contratos e invariantes: el adaptador v2 (`r=8`) actua como auditor de solo lectura con 80% de `pass^3` en el rol 2 de `val_locked_v2`, igualando a un modelo de 7B en esa tarea.
- Extraccion y validacion sobre CSV cientificos: el adaptador v1 (`r=16`) esta entrenado para scripts de datos auditables del rol 1, con 40% de `pass^3` frente al 0% de la base en ese mismo rol.
- Triaje en portatiles sin GPU dedicada: con `Q4_K_M` sobre CPU se obtienen 18,5 tok/s con v1 y ~22 tok/s con las bases, suficiente para lotes de verificacion en segundo plano.
- Prototipado de pipelines de evaluacion determinista: el protocolo descrito (K=3 semillas, hasta dos reparaciones en sandbox, `--network=none`) sirve como plantilla para montar evaluaciones reproducibles de modelos pequenos.
- Comparativa de arquitecturas para despliegue: los adaptadores de ablacion sobre LFM2.5 permiten medir en el propio laboratorio el efecto de congelar `conv`/FFN frente a ajustar solo atencion.
- Enrutado por rechazo: usar el nodo pequeno como primera linea y escalar las salidas rechazadas al orquestador mayor, tal y como recomienda el autor.

## Benchmarks y rendimiento

Resultados verificados con K=3 (semillas `[7, 19, 43]`), maximo dos reparaciones locales en sandbox. Cada split tiene 15 tareas no vistas x K=3 = 45 ensayos. `p^3` indica consistencia 3/3.

| Modelo / hardware | `val_locked` (`p@1 / p^3`) | `val_locked_v2` (`p@1 / p^3`) | `val_locked_v2` p^3 por rol (1 / 2 / 3) | `val_leetcode` (`p@1 / p^3`) | tok/s mediana GPU / CPU |
|---|---:|---:|---|---:|---:|
| `Qwen2.5-1.5B` base (RTX 2060) | 48,9% / 46,7% | 26,7% / 20,0% | 0% / 20% / 40% | 50,0% / 50,0% | 108,6 / 22,0 |
| `Qwen2.5-1.5B` + LoRA v1 (35 MiB) | 75,6% / 73,3% | 37,8% / 33,3% | 40% / 20% / 40% | 60,0% / 60,0% | 87,0 / 18,5 |
| `Qwen2.5-1.5B` + LoRA v2 (17,6 MiB) | — | 44,4% / 40,0% | 20% / 80% / 20% | 60,0% / 50,0% (`p@3`: 80%) | 77,3 / — |
| `LFM2.5-1.2B` base (RTX 2060) | 6,7% / 6,7% | 20,0% / 20,0% | 0% / 40% / 20% | 76,7% / 70,0% | 151,2 / 22,0 |
| `LFM2.5-1.2B` + LoRA v1 (21 MiB) | 48,9% / 46,7% | — | — | 50,0% / 40,0% | 122,2 / — |
| `LFM2.5-1.2B` + LoRA v2 attn (2,4 MiB) | — | 8,9% / 6,7% | 0% / 0% / 20% | 63,3% / 50,0% | 120,0 / — |
| `Qwen2.5-7B` base (Hadron GTX 1080) | 68,9% / 66,7% | 42,2% / 40,0% | 0% / 80% / 40% | 100,0% / 100,0% | 38,5 / — |

El autor reporta ademas que `Qwen2.5-1.5B + LoRA v1` supera a `Qwen2.5-7B` en `dev` (`pass^3` 66,7% frente a 60,0%) y en `val_locked` (`pass^3` 73,3% frente a 66,7%), y que el adaptador v2 empata con el 7B en `val_locked_v2` (`pass^3` 40,0%; `pass@1` 44,4% frente a 42,2%) con mas del doble de throughput. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1,5B en `Q4_K_M` ocupa del orden de 1 GB, y los adaptadores anaden entre 2,44 y 35,24 MiB al cargarse con `--lora`.
- GPU recomendadas: el autor mide con una RTX 2060; el modelo base de 7B de comparacion se ejecuto en una GTX 1080 (Hadron). No se citan A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas de gama media con pocos GB de VRAM; tambien funciona en CPU pura a 18,5-22 tok/s.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--lora`, `-c 4096 -ngl 99 -t 8 -np 1`) y el script `setup_worker.py --role general|audit --cpu`.
- Latencia y throughput: medianas reportadas de 77,3-151,2 tok/s en RTX 2060 y 18,5-22 tok/s en CPU; la carga del adaptador tarda menos de 0,3 s.
- Seguridad de despliegue: el ejemplo enlaza en `127.0.0.1`; el autor prohibe explicitamente `0.0.0.0` (invariante INV-01) y recomienda ejecutar la verificacion en sandbox sin red (`--network=none`) con datos de solo lectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `astrla/uls-swarm-lora-gguf` (Qwen2.5-1.5B + LoRA v1) | Base 1,5B + LoRA 35,24 MiB | Contexto base no disponible; ejemplo con 4096 | `val_locked` `p^3` 73,3%; `val_locked_v2` 33,3% | Apache 2.0 | GGUF LoRA en Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1,5B | No disponible | `val_locked` `p^3` 46,7%; `val_locked_v2` 20,0%; `val_leetcode` 50,0% | Apache 2.0 | GGUF/safetensors en Hugging Face |
| `LiquidAI/LFM2.5-1.2B-Instruct` (base) | 1,2B | No disponible | `val_locked` `p^3` 6,7%; `val_locked_v2` 20,0%; `val_leetcode` 70,0% | No disponible | Hugging Face |
| `Qwen2.5-7B` (base, 4,7x mayor) | 7B | No disponible | `val_locked` `p^3` 66,7%; `val_locked_v2` 40,0%; `val_leetcode` 100,0% | No disponible | Requiere despliegue propio (medido en GTX 1080 a 38,5 tok/s) |

La conclusion declarada por el autor es que el LoRA especializado de 1,5B supera al generalista de 7B en tareas cientificas auditables, mientras que el 7B sigue siendo muy superior en algoritmia pura (`val_leetcode` 100% frente a 60%).

## Limitaciones y advertencias

- Entrenado sobre conjuntos sinteticos y curados muy pequenos (356-540 ejemplos); no es apto para chat abierto general ni para ingenieria de software sobre multiples ficheros.
- Riesgo de alucinacion en tareas fuera del dominio de entrenamiento; el autor exige acompanar cada nodo con verificacion determinista en sandbox y escalar los rechazos a un orquestador mayor.
- Sesgos conocidos: no disponibles; no se documenta composicion del dataset ni evaluacion de sesgo.
- Idiomas soportados: no declarados; el material del taller esta en espanol, pero no hay evaluacion multilingue.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero la licencia y los terminos del modelo base `LiquidAI/LFM2.5-1.2B-Instruct` no se detallan en la informacion disponible, por lo que conviene verificarlos antes de uso comercial.
- El adaptador de atencion sobre LFM2.5 (2,44 MiB) tiene capacidad insuficiente: 6,7% de `pass^3` en `val_locked_v2` y 0% en los roles 1 y 2.
- Ajustar `shortconv` y FFN en LFM2.5 provoca olvido catastrofico (-30 pp en `val_leetcode`); para algoritmia pura el autor recomienda usar la base sin LoRA.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Exposicion en red: el servidor no debe enlazarse a `0.0.0.0` (INV-01).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astrla/uls-swarm-lora-gguf
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base LFM2.5: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Otros enlaces (paper, blog, demo): no disponible
