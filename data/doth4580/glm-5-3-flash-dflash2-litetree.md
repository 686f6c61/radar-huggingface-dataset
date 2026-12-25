# doth4580/GLM-5.3-Flash-DFlash2-LiteTree

## Resumen

GLM-5.3-Flash-DFlash2-LiteTree es un paquete de drafting especulativo derivado, no un modelo de lenguaje completo por si mismo. Lo publica el usuario doth4580 y combina dos piezas: los pesos sin modificar del drafter de difusion por bloques `model.safetensors` de incoai/GLM-5.3-Flash-DFlash2 (Apache-2.0) y una cabeza de puntuacion de arbol residual denominada LiteTree (`litetree/`, 3,58M parametros, 8,0 MB) entrenada por Stav Katsoulis para VeloEngine.

Su proposito es acelerar la inferencia del modelo objetivo zai-org/GLM-5.3-Flash (y de su variante cuantizada VeloQ1 a 2,25 bpw) mediante decodificacion especulativa con verificacion en arbol. La relevancia es practica: se presenta como un bundle listo para usar con VeloEngine `velo_inference v0.9.0+`, con activacion automatica de `--glm53-litetree auto` al detectar `litetree/head.safetensors`.

El repo ocupa 2,4 GB y no declara idiomas ni parametros totales del objetivo; la informacion disponible se centra en el rendimiento del mecanismo de especulacion, no en las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bundle de decodificacion especulativa: drafter de difusion por bloques (DFlash2) mas cabeza residual LiteTree con renormalizacion LSE; modelo objetivo Qwen3/GLM-5.3 |
| Parametros totales | No disponible para el bundle; cabeza LiteTree: 3,58M parametros (8,0 MB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262144 tokens en la configuracion de ejemplo de VeloEngine (`--max-seq-len 262144`) |
| Tipos de cuantizacion | Depende del modelo objetivo (ejemplo con VeloQ1 a 2,25 bpw); el drafter se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (objetivo zai-org/GLM-5.3-Flash: MIT; backbone DFlash2: Apache-2.0) |
| Formato de pesos | safetensors (`model.safetensors`, `litetree/head.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es el drafter de difusion por bloques DFlash2 de incoai, que se incluye sin cambios. Sobre el se anade LiteTree, una cabeza de puntuacion de arbol residual con renormalizacion LSE (3,58M parametros, 8,0 MB) entrenada sobre rollouts retenidos con temperatura T = 1,0. El mecanismo no requiere reentrenar el backbone DFlash2.

La verificacion combina muestreo Gumbel Sample-and-Match con Philox4x32-10 (`hedge_w = 0.5`) en arboles ramificados (`M_tree` en {4, 5, 6, 8}) y el algoritmo 2 Optimal Block Verification de Sun et al. en cadenas lineales. El autor declara verificacion sin perdida (0-ULP en rollback/commit) sobre Tree-KDA, sin fugas entre hermanos en Tree-DSA con `kpool = 4`. No se especifican datos de entrenamiento del modelo objetivo ni del backbone DFlash2.

## Capacidades

- Decodificacion especulativa en arbol para modelos de la familia GLM-5.3-Flash, con ramificacion configurable (`M_tree` en {4, 5, 6, 8}).
- Verificacion exacta (sin perdida) para toda temperatura `>= 0`, incluida decodificacion greedy a `T = 0.0`.
- Compatibilidad con Tree-KDA y Tree-DSA (`kpool = 4`) para verificacion de bloques y atencion dispersa.
- Integracion automatica en VeloEngine `velo_inference v0.9.0+` mediante `--draft-dir` y `--glm53-litetree auto`.
- Inferencia en multiples topologias: TP = 1, 2, 4 y 8, con despliegue multi-nodo (`--node`, puerto 29500).
- Compatibilidad con KV pool lazy, prefix cache, `max-batch 32`, `max-seq-len 262144` y `max-tokens 65536` segun el ejemplo facilitado.
- Soporte de CUDA Graph Replay (98,8 % a 99,2 % de captura segun topologia).
- No es un modelo generativo autonomo: no se documentan capacidades propias de texto, codigo, vision, tool calling ni agentes mas alla de las que herede el modelo objetivo GLM-5.3-Flash.

## Casos de uso

- Aceleracion de servidores de inferencia GLM-5.3-Flash en DGX Spark GB10: el bundle se carga con `--draft-dir` y eleva el throughput de 27,3-28,6 tok/s (TP = 1) a 41,8 tok/s con T = 0,6, lo que reduce coste por token en despliegues de una sola maquina.
- Servicio de chat interactivo a gran escala: con TP = 8 se alcanzan 150,7 tok/s a T = 0,6, adecuado para atender peticiones concurrentes con `max-batch 32`.
- Razonamiento de contexto largo con atencion dispersa: el bundle supera las pruebas NIAH de 5,3K con Tree-DSA al 100 % de acierto, lo que permite usarlo en pipelines de resumen de documentos extensos.
- Generacion determinista en produccion: a T = 0,0 mantiene exactitud (38,2 tok/s en TP = 1, 155,0 tok/s en TP = 8), util para tareas que requieren reproducibilidad, como generacion de codigo o extraccion estructurada.
- Despliegue multi-nodo: la opcion TP = 4 y TP = 8 con nodos pares admite servir modelos grandes sobre varios GB10 en cluster, con throughput de hasta 117,5 tok/s en T = 1,0.
- Investigacion en decodificacion especulativa: el repo permite reproducir el articulo de LiteTree, comparar Tree-KDA frente a Tree-DSA y evaluar cabezas de puntuacion residual sobre el drafter DFlash2 sin reentrenar el backbone.
- Evaluacion de cuantizacion agresiva: al emparejarse con VeloQ1 a 2,25 bpw, permite medir el equilibrio entre perdida de calidad y ganancia de velocidad en GPUs de memoria limitada.

## Benchmarks y rendimiento

Datos medidos por el autor con GLM-5.3-Flash-VeloQ1-2.25bpw + DFlash2-LiteTree sobre DGX Spark GB10:

| Topologia | T = 1,0, top_p = 0,95 | T = 0,6, top_p = 0,95 | Tree-DSA NIAH 5,3K | T = 0,0 greedy | CUDA Graph Replay |
|---|---|---|---|---|---|
| TP = 1 | 27,3-28,6 tok/s | 41,8 tok/s (+10,9 %) | 39,2 tok/s (100 % pass) | 38,2 tok/s | 98,8 % |
| TP = 2 | 47,5-51,3 tok/s (+14,9 %) | 71,6 tok/s (+16,7 %) | 60,0 tok/s (100 % pass) | 65,5 tok/s (+10,2 %) | 99,0 % |
| TP = 4 | 74,9-87,3 tok/s (+18,2 %) | 107,2 tok/s (+16,3 %) | 94,8 tok/s (100 % pass) | 94,6 tok/s | 99,2 % |
| TP = 8 | 99,3-117,5 tok/s (+13,4 %) | 150,7 tok/s (+9,1 %) | 132,0 tok/s (100 % pass) | 155,0 tok/s (+13,0 %) | 99,0 % |

Segun el autor, LiteTree eleva la tasa de acierto de rama `b = 2` entre un +10,2 % y un +12,2 % absoluto para profundidades d = 0..2 en rollouts retenidos con T = 1,0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el bundle; el backbone DFlash2 y la cabeza LiteTree ocupan 2,4 GB de repo en safetensors, y la memoria de ejecucion depende del modelo objetivo GLM-5.3-Flash (o su variante VeloQ1 a 2,25 bpw).
- GPU recomendadas: las cifras publicadas corresponden a DGX Spark GB10 (arquitectura Blackwell); no se documentan resultados en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no hay datos sobre ejecucion en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: VeloEngine `velo_inference v0.9.0+` en modo `--server`, con soporte de TP = 1, 2, 4 y 8 y despliegue multi-nodo sobre puerto 29500; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 27,3 y 117,5 tok/s en T = 1,0 y entre 41,8 y 150,7 tok/s en T = 0,6 segun topologia; en greedy, hasta 155,0 tok/s con TP = 8.
- Ajustes de memoria recomendados en el ejemplo: `--kv-pool lazy`, `--prefix-cache on`, `--max-seq-len 262144`, `--max-tokens 65536`, `--max-batch 32`.

## Comparativa con modelos similares

| Modelo o componente | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| doth4580/GLM-5.3-Flash-DFlash2-LiteTree | Bundle de drafter especulativo | 3,58M en LiteTree; resto no disponible | 262144 tokens (ejemplo) | Hasta 150,7 tok/s (TP = 8, T = 0,6) en GB10 | Apache-2.0 | Repo de 2,4 GB |
| incoai/GLM-5.3-Flash-DFlash2 | Drafter de difusion por bloques (backbone) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| doth4580/GLM-5.3-Flash-VeloQ1-2.25bpw | Modelo objetivo cuantizado | No disponible | No disponible | Depende del drafter empleado | No disponible | Hugging Face |
| zai-org/GLM-5.3-Flash | Modelo objetivo base | No disponible | No disponible | No disponible | MIT | Hugging Face |

No se comparan con modelos de la misma categoria (drafters especulativos de otros familias como EAGLE, Medusa o n-gram drafting) porque la informacion disponible no incluye datos de terceros.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere GLM-5.3-Flash y un motor compatible; fuera de VeloEngine no se documenta su uso.
- La version minima es `velo_inference v0.9.0+`; motores mas antiguos o alternativos pueden no detectar `litetree/head.safetensors`.
- Todos los datos de rendimiento provienen de un unico hardware (DGX Spark GB10) y de una cuantizacion concreta (VeloQ1 2,25 bpw); su extrapolacion a A100, H100 o RTX 4090 no esta verificada.
- Se trata de una cuantizacion agresiva a 2,25 bpw en el modelo objetivo; puede degradar la calidad respecto al modelo base y no se ofrecen metricas de calidad comparativas.
- Riesgo de alucinacion, sesgos e idiomas del sistema final dependen por completo de GLM-5.3-Flash, no del bundle; la fuente no aporta datos al respecto.
- El repo no declara idiomas soportados ni parametros del objetivo, y la cuenta de parametros no esta verificada.
- El ejemplo de despliegue usa `max-seq-len 262144` y `max-tokens 65536`, valores que exigen gran cantidad de memoria KV; validarlos antes de llevarlos a produccion.
- Licencia efectiva: el bundle es Apache-2.0, el backbone DFlash2 Apache-2.0 y el objetivo GLM-5.3-Flash MIT; revisar el cumplimiento de las tres al redistribuir.
- Ganancias de throughput citadas (hasta +18,2 %) son las reportadas por el autor y no han sido replicadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/GLM-5.3-Flash-DFlash2-LiteTree
- Modelo objetivo: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante cuantizada: https://huggingface.co/doth4580/GLM-5.3-Flash-VeloQ1-2.25bpw
- Backbone DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Motor VeloEngine: https://github.com/sf-stav/VeloEngine
