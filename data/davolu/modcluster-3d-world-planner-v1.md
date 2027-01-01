# davolu/modcluster-3d-world-planner-v1

## Resumen

ModCluster 3D World Planner v1 es un modelo encoder-decoder caracter-level de 20,8 millones de parametros, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) por el autor davolu. Su tarea es convertir prompts en lenguaje natural (casuales o detallados) en recetas procedurales compactas de mundos 3D para la aplicacion ModCluster 3D Video Studio. No es un modelo de proposito general: es un planificador especializado que traduce texto a una representacion estructurada consumible por un motor de generacion 3D.

Es relevante ahora por su enfoque de eficiencia extrema: el paquete completo en formato navegador ocupa 23,2 MB (encoder y decoder ONNX en int8), lo que permite ejecutar la inferencia en el navegador o en CPU sin GPU. La evaluacion del autor sobre un split de test de 500 prompts reporta un 100,0 % de validez de receta y un 100,0 % de precision de layout, con un 96,8 % de acuerdo con el prompt en el conjunto completo y un 99,6 % en prompts casuales o cortos.

El modelo cubre 9 layouts procedurales (calle, plaza, panaderia, habitacion, desierto, bosque, playa, campo y parque), 7 momentos del dia, 3 tipos de clima, sobrescrituras de color y 8 sujetos animados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer caracter-level, entrenado desde cero (from-scratch) |
| Parametros totales | 20,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX), FP32 (ONNX y PyTorch) |
| Idiomas soportados | No disponible (el modelo es caracter-level y la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx, decoder_int8.onnx, encoder_fp32.onnx, decoder_fp32.onnx), PyTorch (planner.pt), vocab.json |

Artefactos incluidos:

| Artefacto | Tamano | Formato |
|---|---|---|
| encoder_int8.onnx | 10,7 MB | ONNX INT8 |
| decoder_int8.onnx | 12,5 MB | ONNX INT8 con decoder incremental KV-cached |
| vocab.json | no disponible | JSON |
| planner.pt | 84,7 MB | Checkpoint PyTorch (formato nativo CPU) |
| encoder_fp32.onnx | no disponible | ONNX FP32 |
| decoder_fp32.onnx | no disponible | ONNX FP32 |
| Repo completo | 0,2 GB | - |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder transformer a nivel de caracter, con un decoder que soporta decodificacion incremental con cache KV (KV-cached incremental decoder). Se entreno desde cero con inicializacion aleatoria y sin pesos preentrenados, sobre 21.924 pares prompt-receta. El conjunto de datos cubre 9 layouts procedurales (street, plaza, bakery, room, desert, forest, beach, field, park), 7 momentos del dia, 3 tipos de clima, sobrescrituras de color y 8 sujetos animados. La model card no detalla la composicion exacta de tokens, si hubo RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la decodificacion incremental con cache KV.

La evaluacion reportada por el autor se realizo sobre un split de test de 500 prompts con 0 fuga de prompts (held-out, 0 prompt leakage). El modelo se distribuye en dos formatos: uno para navegador (ONNX INT8, 23,2 MB en total) y uno nativo para CPU (checkpoint PyTorch FP32 de 84,7 MB y ONNX FP32). La paridad ONNX FP32 frente a PyTorch es de un 100,0 % de coincidencia exacta.

## Capacidades

- Traduccion de prompts en lenguaje natural (casuales o detallados) a recetas procedurales compactas de mundos 3D.
- Generacion de layouts entre 9 categorias: calle, plaza, panaderia, habitacion, desierto, bosque, playa, campo y parque.
- Configuracion de 7 momentos del dia y 3 tipos de clima.
- Aplicacion de sobrescrituras de color.
- Inclusión de hasta 8 sujetos animados en la receta.
- Inferencia en navegador mediante ONNX INT8 (23,2 MB totales).
- Inferencia nativa en CPU con PyTorch o ONNX FP32.
- Decodificacion incremental con cache KV para reducir coste de generacion.
- Modelo caracter-level, sin dependencia de tokenizer BPE/SentencePiece mas alla de vocab.json.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Generacion de escenarios en ModCluster 3D Video Studio: el modelo recibe el prompt del usuario y devuelve la receta procedural que el motor 3D consume para construir la escena, con un 100,0 % de validez reportada en el split de test.
- Edicion rapida de escenas desde lenguaje natural: el usuario escribe cambios como el momento del dia o el clima y el modelo regenera la receta con los parametros actualizados, aprovechando la cobertura de 7 momentos del dia y 3 climas.
- Despliegue en navegador sin servidor: con 23,2 MB en ONNX INT8, la planificacion puede ejecutarse en el cliente, eliminando la necesidad de infraestructura GPU y reduciendo la latencia de red.
- Prototipado de herramientas de autoria 3D para educacion: la generacion de layouts de parque, bosque o playa a partir de prompts permite a estudiantes crear escenas sin conocimientos de modelado.
- Integracion en pipelines de generacion de video 3D por lotes: al ser un modelo de 20,8 M de parametros en CPU, se pueden procesar muchos prompts en paralelo sin GPU; el autor reporta aproximadamente 895 ms por prompt en CPU con ONNX INT8.
- Aplicaciones offline en dispositivo: el checkpoint planner.pt de 84,7 MB y las variantes ONNX FP32 permiten ejecutar el planificador en portatiles o equipos sin acceso a red.
- Generacion de fondos y escenarios para juegos pequeños: la combinacion de 9 layouts, 7 momentos del dia y 3 climas cubre un espacio de configuracion amplio para escenas procedurales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Validez de receta (split de 500 prompts) | 100,0 % (500/500) |
| Precision de layout (split de 500 prompts) | 100,0 % (500/500) |
| Acuerdo con el prompt (todos los prompts de test) | 96,8 % (484/500) |
| Acuerdo con el prompt (prompts casuales/cortos, n=247) | 99,6 % (246/247) |
| Paridad ONNX FP32 frente a PyTorch | 100,0 % coincidencia exacta |
| Validez ONNX INT8 (comprobacion de 20 prompts) | 100,0 % valida |
| Acuerdo ONNX INT8 (comprobacion de 20 prompts) | 100,0 % |
| Latencia ONNX INT8 en CPU | Aproximadamente 895 ms/prompt |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica para el formato ONNX INT8 en CPU; el modelo esta disenado para ejecutarse en CPU o navegador. Para inferencia en GPU con planner.pt (84,7 MB) o ONNX FP32 se requiere memoria minima (por debajo de 1 GB), aunque la model card no publica requisitos especificos.
- GPU recomendadas: no disponible. El autor enfatiza la ejecucion en CPU y en navegador.
- Cabe en GPU de consumo: si, por el tamano de 20,8 M de parametros (menos de 1 GB de pesos en FP32), pero no se documentan pruebas en GPU concretas.
- Opciones de despliegue: ONNX Runtime (navegador y CPU), PyTorch (planner.pt). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 895 ms por prompt en CPU con ONNX INT8 (comprobacion de 20 prompts). El throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModCluster 3D World Planner v1 | 20,8 M | No disponible | 100,0 % validez de receta; 96,8 % acuerdo con el prompt (test de 500) | Apache-2.0 | ONNX y PyTorch, 23,2 MB en navegador |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo es un planificador especializado: solo genera recetas procedurales para los 9 layouts definidos; no es un generador de texto general ni un modelo de razonamiento.
- El dominio de salida esta restringido a los 9 layouts, 7 momentos del dia, 3 climas, sobrescrituras de color y 8 sujetos animados definidos en el entrenamiento; cualquier prompt fuera de ese espacio no tiene cobertura garantizada.
- La model card no especifica la longitud de contexto ni el tamano maximo de prompt soportado.
- No se declaran idiomas soportados; al ser caracter-level, el comportamiento multilingue no esta documentado.
- Riesgo de alucinacion o de recetas incoherentes fuera de la distribucion de entrenamiento (prompts muy largos, detallados o con elementos no vistos).
- Los resultados de evaluacion (100,0 % de validez y 96,8 % de acuerdo) proceden del autor sobre un split de 500 prompts; no hay evaluacion independiente ni benchmarks estandar.
- La latencia de 895 ms/prompt en CPU con ONNX INT8 se midio sobre 20 prompts, una muestra pequena.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no se han documentado restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creo y actualizo el mismo dia, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-3d-world-planner-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
