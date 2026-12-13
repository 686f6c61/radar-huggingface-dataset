# jianghu03/qwen4-35b-a3b-224e

## Resumen

Qwen4-35B-A3B-224E es una variante derivada del modelo MoE Qwen4-35B-A3B de Qwen Team (Alibaba), publicada por el usuario jianghu03 (yanyu03 en GitHub). El autor ha aplicado una poda de expertos: reduce el numero de expertos por capa de 256 a 224, manteniendo intactos el resto de componentes de la arquitectura (40 capas, hidden dimension 2048, 8 expertos routed + 1 shared activos, contexto de 1.048.576 tokens). El objetivo es puramente practico: conseguir que los pesos en cuantizacion Q4 (UD-IQ4_XS) pasen de 29,84 GB a 16,51 GB y quepan en una GPU consumer de 8 GB de VRAM.

El modelo resuelve un problema de despliegue concreto: cuando los pesos no caben en VRAM, llama.cpp descarga expertos por PCIe durante el decode, y la velocidad queda limitada por el ancho de banda del bus. Al reducir el numero de expertos, disminuye el trafico PCIe por token y sube la tasa de acierto de la cache de expertos (87-93 % medido), alcanzando unos 100 tok/s en decode con TopK 6 en una RTX 4060 Laptop.

Es relevante para quienes quieren ejecutar un modelo de ~31.000 millones de parametros totales en hardware modesto, aceptando una perdida de capacidad no cuantificada en tareas de cola larga. La distribucion es en formato GGUF para llama.cpp, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 40 capas, hidden dimension 2048 |
| Parametros totales | 31.008.453.760 (~31B) |
| Parametros activos | 8 expertos routed + 1 shared por token (estructura sin cambios respecto al base) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | UD-IQ4_XS (unico publicado en el repo) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Expertos por capa | 224 (frente a 256 en el modelo base) |
| Tamano del repo | 17,7 GB (pesos UD-IQ4_XS: 16,51 GB en un solo archivo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con capas MoE de 40 niveles, 256 expertos por capa en el modelo base y 8 expertos routed mas 1 shared activados por token. La intervencion del autor no reentrena nada: aplica una poda estructurada de expertos guiada por puntuaciones de importancia derivadas de una matriz de importancia (imatrix). Por cada capa puntua los 256 expertos y conserva los 224 mejores; el resto se elimina por columna completa, incluyendo las filas correspondientes del router y los tensores asociados, y se reescribe el metadato `n_expert` del GGUF.

No hay informacion en la model card sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base; esos datos corresponden a la publicacion original de Qwen Team y no se detallan aqui. Tampoco se documentan innovaciones como decodificacion especulativa o attention lineal. La unica optimizacion adicional descrita es externa al peso: un ajuste de TopK a 6 en el runtime (activando 6 expertos routed en lugar de 8) y un gateway opcional que normaliza la cache de prefijos y gestiona el reenvio de herramientas.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento y conocimiento general (MMLU 72,25 % en la evaluacion propia del autor).
- Generacion de codigo Python a nivel de funcion (HumanEval 86,59 %, MBPP 66,67 %).
- Razonamiento matematico basico (GSM8K 86,67 %).
- Conocimiento especializado en chino, con C-Eval de derecho al 73,76 %.
- Modo de razonamiento explicito (thinking mode) con parametros de muestreo propios, aunque las etiquetas think no se detallan en la card.
- Soporte de contexto muy largo (1.048.576 tokens) para conversaciones y documentos extensos.
- Compatibilidad con endpoints estilo OpenAI mediante llama-server.
- Capacidad multimodal teorica (el codificador visual no se ha tocado), pero no verificada en este derivado.

## Casos de uso

- Asistente conversacional local en equipos con 8 GB de VRAM: el modelo cabe en una RTX 4060 Laptop o similar y permite desplegar un chatbot multi-turno con contexto largo sin depender de la nube.
- Generacion de codigo en estaciones de trabajo sin GPU de datacenter: con HumanEval cercano al 87 %, sirve para autocompletar funciones, escribir tests y refactorizar en un IDE integrado via llama-server.
- Procesamiento de documentos extensos en chino: la ventana de 1M tokens permite resumir contratos, expedientes o normativa sin trocear, aprovechando el rendimiento en C-Eval de derecho.
- Agentes con tool calling y razonamiento multi-paso: el gateway incluido en el repositorio gestiona la inyeccion de reglas, el reenvio de herramientas y la cache de prefijos, lo que facilita pipelines de agentes con sesiones largas.
- Prototipado e investigacion en entornos con recursos limitados: permite estudiar el comportamiento de un MoE de 31B sin acceso a A100/H100, comparando el efecto de la poda frente al modelo completo.
- Backend de bajo coste para tareas de clasificacion, extraccion y resumen en ingles y chino: la cache de prefijos al 97,7-99,8 % reduce el coste de prompts repetidos en produccion.
- Educacion y demostraciones offline: al ser un unico archivo GGUF de 16,5 GB, se puede distribuir y ejecutar en portatiles con GPU consumer.

## Benchmarks y rendimiento

Resultados publicados por el autor (cierre de thinking, `temperature=0`, misma maquina y configuracion). El propio autor advierte que la metodologia no es la oficial y que las cifras no deben compararse directamente con leaderboards.

| Benchmark | Muestra | Puntuacion 224E | Referencia 256E (si disponible) |
|---|---|---|---|
| HumanEval | 164 (completo) | 86,59 % | 85,98 % |
| MBPP | 150 / 500 | 66,67 % | no disponible |
| GSM8K | 150 / 1319 | 86,67 % | no disponible |
| MMLU | 400 / 14042 | 72,25 % | no disponible |
| C-Eval (derecho) | 221 (completo) | 73,76 % | no disponible |

Rendimiento de inferencia medido en RTX 4060 Laptop 8 GB, PCIe 4.0 x8, motor Strata 0.1.75.2:

| Metrica | 256E (base) | 224E (este repo) |
|---|---|---|
| Tamano de pesos | 29,84 GB | 16,51 GB |
| VRAM pico | supera 8 GB, requiere swap | ~7,4 GB |
| Decode (TopK 6) | no disponible | ~100 tok/s |
| Decode (TopK 8) | ~60 tok/s | no disponible |
| Acierto de cache de expertos | no disponible | 87-93 % |
| Acierto de lectura KV en VRAM | no disponible | 98,6-98,7 % |

## Requisitos de hardware

- VRAM estimada: ~7,4 GB pico con la cuantizacion UD-IQ4_XS y TopK 6; el modelo base requeria mas de 8 GB y swap.
- GPU recomendadas: RTX 4060 Laptop 8 GB (medida por el autor), RTX 3060 Ti/4060 Ti 8 GB, RTX 4070 12 GB o superiores con margen. Para TopK 8 conviene disponer de 10-12 GB.
- Cabe en GPU consumer de 8 GB, pero con margen ajustado y dependencia del ancho de banda PCIe (el autor mide sobre PCIe 4.0 x8).
- Despliegue: llama.cpp (llama-server), con `--n-expert 224` obligatorio para que las formas de los tensores coincidan. Tambien compatible con runtimes que lean GGUF y respeten el metadato de expertos.
- Latencia y throughput: ~100 tok/s de decode con TopK 6 y ~60 tok/s con TopK 8 en el hardware citado; no hay datos de prefill ni de otras GPUs.
- Gateway opcional incluido en el repositorio para cache de prefijos (97,7 % de acierto medido, 99,1-99,8 % en sesiones largas) y reduccion de coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-224E (este) | 31B (MoE, 224 expertos) | 1.048.576 | GGUF UD-IQ4_XS, 16,51 GB | Apache 2.0 | Optimizado para 8 GB VRAM, ~100 tok/s con TopK 6 |
| Qwen4-35B-A3B (base) | 31B (MoE, 256 expertos) | 1.048.576 | GGUF Q4 ~29,84 GB | Apache 2.0 | Referencia de calidad; no cabe en 8 GB |
| unsloth/Qwen4-35B-A3B-GGUF | 31B (MoE, 256 expertos) | 1.048.576 | Multiples GGUF | Apache 2.0 | Distribucion estandar del base, sin poda |

No se dispone de datos de benchmarks oficiales del modelo base en la informacion proporcionada, por lo que la comparacion de calidad se limita al unico punto medido (HumanEval: 86,59 % vs 85,98 %, diferencia no significativa).

## Limitaciones y advertencias

- La poda se hizo por importancia, no por categoria funcional: no hay garantia de que ninguna capacidad concreta (matematicas, codigo, idiomas) quede intacta en tareas de cola larga.
- No se realizo regresion multimodal: el codificador visual esta presente, pero la calidad con imagenes o video no esta verificada.
- No existen puntuaciones oficiales de benchmark del derivado; las cifras del autor usan metodologia propia (generacion + parseo en MMLU, greedy en HumanEval) y no son comparables con leaderboards.
- TopK 6 reduce aun mas la capacidad; para maxima calidad hay que usar TopK 8, con menor velocidad.
- Las cifras de velocidad estan ligadas a RTX 4060 Laptop 8 GB y PCIe 4.0 x8; en otras GPUs o versiones del motor hay que revalidar.
- Riesgo de alucinacion propio de un modelo de ~31B sin datos de alineacion publicados en esta ficha.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero exige conservar el aviso de licencia y la atribucion al modelo base y a Unsloth; el autor declara no tener afiliacion con Alibaba, Qwen Team ni Unsloth.
- El flag `--n-expert 224` es obligatorio en el runtime; un valor incorrecto provoca fallo de carga por desajuste de formas.

## Enlaces

- Hugging Face: https://huggingface.co/jianghu03/qwen4-35b-a3b-224e
- Repositorio GitHub (scripts de poda, gateway y benchmarks): https://github.com/yanyu03/qwen4-224-expert-prune
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion de benchmarks: docs/BENCHMARK.md (dentro del repositorio GitHub)
- FAQ y limitaciones: docs/FAQ.md (dentro del repositorio GitHub)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
