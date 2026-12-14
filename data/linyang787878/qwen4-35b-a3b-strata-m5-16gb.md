# Linyang787878/Qwen4-35B-A3B-Strata-M5-16GB

## Resumen

Qwen4-35B-A3B-Strata-M5-16GB es un conjunto de pesos cuantizados y empaquetados para el motor de inferencia Strata (fork strata-qwen4-m5), derivado del modelo MoE Qwen/Qwen4-35B-A3B de Alibaba Qwen. Su objetivo es ejecutar el conjunto completo de expertos (22,6 GB) de un modelo de 35B parametros con 3B activos en un MacBook Air de 16 GB de RAM unificada, mediante streaming de expertos desde el SSD interno y decodificacion especulativa sin perdida (bit-identica respecto al build de referencia).

El paquete incluye pesos densos en Q5_0/Q6_K con rotacion Hadamard, expertos en formato Balanced de Strata, embeddings por capa en Q8_0, proyector de vision y un drafter DFlash2 en Q4_0. El modelo conserva el pipeline image-text-to-text, contexto de 192K y soporte para ingles y chino. Es relevante porque demuestra inferencia practica de un MoE de gran tamano en hardware consumer Apple Silicon con memoria limitada, algo que normalmente exige GPUs de 24-48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B) |
| Parametros totales | 20.480.395.008 (metadatos del Hub); 35B nominales segun nombre del modelo base |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 192K |
| Tipos de cuantizacion | Expertos en formato Balanced mixto de Strata; densos Q5_0 + Q6_K (LM head); PLE Q8_0; drafter Q4_0 |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata (.strata), GGUF, pack nativo, .sxhot, .bin |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 3B parametros activos por token. Este paquete no reentrena el modelo: reorganiza y cuantiza los pesos para el motor Strata. Los 10.240 expertos enrutados se almacenan en un fichero .strata de 21,1 GiB; 4.471 expertos permanecen residentes en un arena de GPU de 8 GB y el resto se lee del SSD interno bajo demanda (unos 0,6 ms por experto de 2 MB), con prefetch en segundo plano de los expertos predichos para la siguiente capa. En decodificacion estable, entre el 93% y el 97% de las lecturas de expertos aciertan en memoria.

El paquete incorpora un perfil de expertos calientes (.sxhot), pesos densos Q5_0 con rotacion Hadamard y LM head Q6_K, embeddings por capa en Q8_0, un proyector de vision en GGUF y un drafter DFlash2 repackado a Q4_0 con vocabulario de borrador de 40K tokens para decodificacion especulativa. El autor indica que las optimizaciones del motor son sin perdida (KL = 0,00000000 en un conjunto held-out de 697 tokens frente al build de referencia), aunque aclara que "sin perdida" se refiere al motor y no a la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Razonamiento matematico avanzado (AIME 2025-I: 13/15 segun el autor).
- Generacion y edicion de codigo (LiveCodeBench 80,0%, LiveBench 100%).
- Entrada de imagen (pipeline image-text-to-text) mediante proyector de vision.
- Contexto largo de 192K con needle-in-a-haystack y chart QA (100% reportado).
- Tareas de agente y razonamiento multi-paso (88,9% en tareas de agente).
- Decodificacion especulativa con drafter DFlash2 para acelerar la generacion.
- API compatible con OpenAI en el motor (endpoint /v1, modelo "qwen4-35b-a3b-balanced").

## Casos de uso

- Asistente local en MacBook Air de 16 GB: ejecutar un MoE de 35B en un portatil sin GPU dedicada gracias al streaming de expertos desde SSD, con contexto de 192K para conversaciones largas.
- Analisis de documentos extensos con imagenes: usar la ventana de 192K y el proyector de vision para extraer informacion de PDFs, graficos y tablas en un flujo local.
- Generacion y edicion de codigo en local: el modelo rinde bien en LiveCodeBench y LiveBench; se puede exponer la API OpenAI-compatible en 127.0.0.1:8080 e integrarla en editores o scripts.
- Razonamiento matematico asistido: con ~27 tok/s en decodificacion de matematicas, es viable para resolver problemas paso a paso en entornos sin conexion.
- Agentes autonomos de corta duracion: las tareas de agente reportadas (88,9%) y el soporte multi-paso permiten prototipar flujos de tool calling en local.
- Investigacion y evaluacion de tecnicas de streaming de expertos: el paquete sirve como referencia reproducible para estudiar el equilibrio entre arena de GPU, prefetch y latencia de SSD.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con pesos Apache-2.0, es adecuado para datos sensibles que no deben salir del equipo.

## Benchmarks y rendimiento

Datos reportados por el autor en MacBook Air M5, 16 GB, GPU de 10 nucleos:

| Metrica | Resultado |
|---|---|
| Media de 6 ejes | 90,4% |
| GPQA Diamond | 86,7% |
| AIME 2025-I | 13/15 |
| LiveCodeBench | 80,0% |
| LiveBench | 100% |
| Tareas de agente | 88,9% |
| Needle 192K + chart QA | 100% |
| KL vs build de referencia | 0,00000000 |
| Decodificacion (matematicas) | ~27 tok/s |
| Decodificacion (edicion de codigo) | ~26 tok/s |
| Decodificacion (codigo nuevo) | ~18 tok/s |
| Decodificacion (prosa) | ~19 tok/s |
| Prefill (4K-64K) | ~250-270 tok/s |

No se han publicado resultados de benchmarks independientes ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Mac con Apple Silicon y 16 GB o mas de memoria unificada (medido en MacBook Air M5, 16 GB, GPU de 10 nucleos, sin ventilador).
- Aproximadamente 55 GB libres en el SSD interno (el repo ocupa 53,9 GB).
- Arena de GPU de 8 GB para expertos residentes; 531 MiB de memoria de GPU libres tras la carga.
- Requiere el runtime Strata instalado una vez y el fork strata-qwen4-m5.
- Despliegue: motor Strata con API compatible con OpenAI en http://127.0.0.1:8080/v1.
- Latencia de lectura de experto: ~0,6 ms por experto de 2 MB desde SSD; 93-97% de aciertos en memoria en decodificacion estable.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el paquete depende del motor Strata.
- Sin ventilador, tras una hora de carga continua el Air se estrangula: hasta ~7% mas lento en decodificacion y mas en prefill largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata-M5-16GB | 20,48B en metadatos (35B nominales, 3B activos) | 192K | Apache-2.0 | Hugging Face (933 descargas) | Requiere motor Strata y Mac Apple Silicon |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 192K | Apache-2.0 | Hugging Face | Modelo base sin empaquetar para 16 GB |
| strata-engine/Qwen4-35B-A3B-Strata | no disponible | no disponible | Apache-2.0 | Hugging Face | Fuente de expertos, PLE y vision |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Hugging Face | Drafter de decodificacion especulativa |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Mediciones realizadas en una sola maquina (MacBook Air M5, 16 GB); otros Apple Silicon no han sido medidos.
- El estrangulamiento termico sin ventilador reduce el rendimiento en cargas prolongadas.
- La cuantizacion (Q5_0 en densos, Balanced mixto en expertos, Q4_0 en drafter) introduce perdida respecto al modelo base; "sin perdida" solo aplica a las optimizaciones del motor.
- Dependencia estricta del motor Strata y del fork strata-qwen4-m5; no hay soporte documentado para otros runtimes.
- Solo ingles y chino; no se declara soporte para castellano.
- Riesgo de alucinacion propio de un modelo de lenguaje; los benchmarks son autoinformados por el autor y no verificados de forma independiente.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos (LICENSE y NOTICE) de los proyectos upstream.
- Requiere SSD interno con ~55 GB libres; el streaming de expertos depende de la velocidad del almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Linyang787878/Qwen4-35B-A3B-Strata-M5-16GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Expertos Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor strata-qwen4-m5: https://github.com/GORXE111/strata-qwen4-m5
- Strata upstream: https://github.com/Niko1221/Strata
- README en chino: https://github.com/GORXE111/strata-qwen4-m5/blob/main/README.zh-CN.md
