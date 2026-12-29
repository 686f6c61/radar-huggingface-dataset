# karwin7664/VX-Qwen3-32B-Uncensored-VTQ

## Resumen

VX-Qwen3-32B-Uncensored-VTQ es una conversión cuantizada en formato GGUF del modelo roslein/Qwen3-32B-abliterated, una versión sin censura (abliterated) de Qwen3-32B de arquitectura densa. Lo publica el usuario karwin7664 bajo el ecosistema VoltaXceed-Dense (librería `voltaxceed-dense`), orientado a la ejecución nativa de modelos densos en GPUs NVIDIA Volta (V100, Titan V) y arquitecturas compatibles mediante el motor CUDAXceed.

El modelo se distribuye en dos niveles de cuantización propietaria VTQ (vector/lattice quantizer, sin calibración), T3 y T4, e incluye dos borradores para decodificación especulativa: un DFlash de 5 capas con bloque 16 derivado de AICP-Labs/qwen3-32b-dflash-en-zh y un companion autorregresivo Qwen3-0.6B. Es relevante porque permite ejecutar un modelo de 32B en una única V100 de 16 GB con la variante T3 (12,46 GiB) y decodificación especulativa, algo habitualmente inviable en GPUs de memoria limitada (la variante T4 ocupa 15,74 GiB).

La ficha se basa en los metadatos de Hugging Face y en la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B); cuantización VTQ, decodificación especulativa DFlash/companion |
| Parametros totales | No disponible de forma verificada (el nombre indica Qwen3-32B); alcance de recuento sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ_T3 (FFN T3 + Attention T3P5 + Head T4, fichero 12,46 GiB); VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB, fichero 15,74 GiB); DFlash VTQ_T4 (1,23 GiB); Qwen3-0.6B companion VTQ_T4 (299 MiB) |
| Idiomas soportados | No disponible (la card menciona generación coherente EN + KO en la verificación) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (cuantización VTQ), safetensors no disponible |

## Arquitectura y entrenamiento

El modelo base es Qwen3-32B en versión abliterated (roslein/Qwen3-32B-abliterated), un transformer denso de la familia Qwen3 modificado por abliteración para eliminar la dirección de rechazo del modelo original. Sobre él, el autor aplica cuantización VTQ (calibration-free VTQ 1.0, GGUF v3 vector/lattice) con precisión mixta: T3 en FFN, T3P5 en atención y T4 en la head para el fichero más compacto, o T4 uniforme a ~4,13 bits por peso con SQNR de 22,3 dB. No se indican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base.

La innovación principal es el empaquetado con decodificación especulativa: un drafter DFlash de 5 capas y bloque 16 (AICP-Labs/qwen3-32b-dflash-en-zh) y un companion autorregresivo Qwen3-0.6B, ambos cuantizados en VTQ_T4, que permiten verificación especulativa sin pérdida. El autor afirma haber verificado la integridad de los artefactos en GPU física (generación coherente EN y KO y verificación especulativa) con checksums en SHA256SUMS.txt. La ejecución requiere el motor CUDAXceed o alguno de sus forks por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense).

## Capacidades

- Generación de texto y razonamiento en un modelo denso de 32B (según el nombre del modelo; no hay benchmarks publicados que lo confirmen).
- Versión abliterated: el autor la etiqueta como "uncensored", con rechazos reducidos respecto al Qwen3-32B original.
- Decodificación especulativa integrada mediante DFlash y companion Qwen3-0.6B, con verificación sin pérdida.
- Ejecución en CUDA nativa en GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_121a) mediante los repositorios Xceed.
- Multilingüe: la verificación menciona EN y KO; el resto de idiomas no disponible.
- Tool calling, function calling, modo thinking y capacidades de agente: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de un 32B en V100 de 16 GB: la variante VTQ_T3 (12,46 GiB) más el drafter DFlash (1,23 GiB) cabe en una sola V100 16GB, lo que permite desplegar un modelo grande en infraestructura Volta antigua sin adquirir GPUs nuevas.
- Servicio de generación de texto en producción con requisitos de latencia moderados: el autor reporta 33,88 tok/s en V100 16GB con VTQ_T3 en modo autorregresivo puro (temperatura 0,0, suite sparkDash EN Code), lo que sirve para evaluar si cumple los requisitos de un chatbot interno.
- Investigación sobre alineación y abliteración: el modelo permite estudiar el comportamiento de un 32B sin rechazos, útil para comparar con Qwen3-32B estándar en tareas de seguridad y red teaming controlados.
- Evaluación de cuantización VTQ: al ofrecer dos niveles (T3 y T4) más los borradores, permite medir el impacto de ~4,13 bpw (SQNR 22,3 dB) frente a T3 mixta en tareas reales.
- Despliegue en clústeres con GPUs heterogéneas: los forks por arquitectura permiten ejecutar el mismo GGUF en V100, T4/2080 Ti, A100, RTX 40, H100/H200 y Blackwell con ejecución nativa o portable.
- Generación de código en pipelines internos: la suite de benchmark usada es de código (sparkDash EN Code) y el modelo base Qwen3 destaca en código, aunque no hay HumanEval ni otros datos publicados en la información disponible.
- Prototipado académico sin GPUs de gama alta: el companion Qwen3-0.6B (299 MiB) permite pruebas rápidas de pipeline especulativo antes de pasar al 32B.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| V100 16GB · VTQ_T3 (AR puro) | sparkDash EN Code | 0,0 | 33,88 | E[tau] 1,00 (autorregresivo puro) |

La información disponible solo incluye la primera fila de la tabla de benchmarks (cortada en la model card); no hay resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos. El resto de filas y el rendimiento con decodificación especulativa activa no están disponibles.

## Requisitos de hardware

- VRAM para pesos: 12,46 GiB (VTQ_T3) o 15,74 GiB (VTQ_T4) para el modelo principal; el drafter DFlash añade 1,23 GiB y el companion Qwen3-0.6B 299 MiB.
- GPU recomendadas según la card: 1× V100 16GB con VTQ_T3 + DFlash/Companion; 1× V100 32GB o RTX 3090 24GB con VTQ_T4 + DFlash.
- Cabe en GPU de consumo: RTX 3090 24GB de forma holgada con VTQ_T4; en RTX 4090/L40S (Ada) se ejecuta mediante AdaXceed-Dense, aunque no hay medidas de rendimiento publicadas para esas GPUs.
- Opciones de despliegue: los motores propietarios CUDAXceed y sus forks por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). La compatibilidad con vLLM, llama.cpp, Ollama o TGI no está indicada en la información disponible, y la librería declarada es `voltaxceed-dense` (no `llama.cpp` ni equivalente).
- Latencia/throughput: 33,88 tok/s en V100 16GB con VTQ_T3 en AR puro (temperatura 0,0); no hay más datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor de ejecucion |
|---|---|---|---|---|---|
| VX-Qwen3-32B-Uncensored-VTQ | Qwen3-32B dense | No disponible | GGUF VTQ | Apache-2.0 | CUDAXceed / forks Xceed |
| roslein/Qwen3-32B-abliterated | Qwen3-32B dense | No disponible | Original del base | No disponible | Motores estándar (vLLM, transformers...) |
| AICP-Labs/qwen3-32b-dflash-en-zh | Drafter DFlash 5L | No aplica | Original del drafter | No disponible | Requiere motor compatible con especulación |
| Qwen/Qwen3-0.6B | 0,6B dense | No disponible | Original del companion | No disponible | Motores estándar |

El rendimiento comparativo frente a estos modelos no está disponible; el único dato medido es el throughput de 33,88 tok/s en V100 16GB.

## Limitaciones y advertencias

- Es un modelo abliterated y etiquetado como "uncensored": los filtros de seguridad del Qwen3 original están reducidos, por lo que puede generar contenido sensible o inapropiado. Requiere evaluación de seguridad antes de cualquier uso en producción o con usuarios finales.
- Riesgo de alucinación: no se han publicado benchmarks que permitan estimar la degradación introducida por la abliteración ni por la cuantización VTQ (~4,13 bpw, SQNR 22,3 dB).
- Dependencia fuerte del ecosistema del autor: los pesos se distribuyen para CUDAXceed y sus forks; la card no documenta soporte en llama.cpp, vLLM u Ollama. La biblioteca `voltaxceed-dense` es poco común y de un solo autor, lo que añade riesgo de mantenimiento.
- Datos de integridad: el autor afirma verificación en GPU física con checksums, pero no hay revisión independiente en la información disponible; conviene validar SHA256SUMS.txt y ejecutar smoke tests propios.
- Idiomas: solo consta verificación en EN y KO; el soporte real multilingüe (incluido español) no está documentado.
- Contexto: la longitud de contexto no se especifica; no debe asumirse la del Qwen3-32B original sin comprobarlo en el motor de ejecución.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base abliterated y los drafter/compañeros incluidos tienen licencias no detalladas en la información disponible, lo que conviene revisar antes de distribuir.
- El alcance del recuento de parámetros no está verificado en Hugging Face; no infieras tamaño de pesos ni VRAM adicional a partir de él (los tamaños de fichero sí están indicados en la card).

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen3-32B-Uncensored-VTQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
