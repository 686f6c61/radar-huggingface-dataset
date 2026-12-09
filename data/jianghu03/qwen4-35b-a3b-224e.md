# jianghu03/qwen4-35b-a3b-224e

## Resumen

Qwen4-35B-A3B-224E es una variante podada a nivel de expertos del modelo Qwen4-35B-A3B, desarrollada por el usuario jianghu03 (yanyu03 en GitHub). El modelo base es un transformer MoE de 40 capas con 256 expertos por capa, 8 expertos enrutados activos mas 1 compartido y una ventana de contexto de 1.048.576 tokens. Esta derivacion reduce el numero de expertos de 256 a 224 por capa, manteniendo intactas el resto de dimensiones arquitectonicas (hidden dimension 2048, atencion, tokenizer y embeddings).

El objetivo declarado es puramente practico: conseguir que los pesos en cuantizacion Q4 de un modelo de 35B quepan en una GPU de 8 GB de VRAM y que la decodificacion alcance velocidades utiles. Para ello se apoya en el hecho de que, con llama.cpp, los expertos que no caben en VRAM se leen desde memoria a traves de PCIe, lo que limita la velocidad de decode a la relacion entre bytes de expertos transferidos por token y el ancho de banda del bus. Al reducir el numero de expertos, disminuye el volumen que cruza PCIe por token y aumenta la tasa de acierto de la cache de expertos.

El resultado es un unico archivo GGUF de 16,51 GB (frente a los 29,84 GB en dos volumenes del original), con un pico de VRAM de aproximadamente 7,4 GB y un decode de unos 100 tok/s en una RTX 4060 Ti de 8 GB con PCIe 4.0 x16, segun la medicion del propio autor. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos originales reducidos a 224) |
| Parametros totales | 31.008.453.760 (dato de safetensors del repo) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (TopK configurable; el autor usa TopK 6 en su motor) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF UD-IQ4_XS (unico publicado en el repo) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de 40 capas, con hidden dimension de 2048, 256 expertos por capa en el original y 8 expertos enrutados mas 1 compartido activados por token. La derivacion 224E elimina 32 expertos por capa seleccionados por su baja puntuacion de importancia segun la matriz imatrix, borrando tambien las filas correspondientes del router y los tensores asociados, y reescribiendo el metadato `n_expert` del GGUF. No se ha reentrenado ni ajustado el modelo: el resto de pesos (atencion, tokenizer, embeddings n-gram, cabecera MTP y codificador visual) permanece identico al upstream.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada. El autor indica que no ha realizado benchmarks oficiales ni comparaciones de puntuacion con el original; solo reporta diferencias objetivas de tamano, VRAM y velocidad. Como innovacion tecnica, el proyecto publica el pipeline completo de poda (analisis de imatrix, script de poda, evaluacion) y un gateway que realiza inyeccion de reglas, alivio de presion hacia delante, normalizacion de cache de prefijo y truncado de reinyeccion de herramientas, con una tasa de acierto de cache de prefijo del 97,7 % (99,1-99,8 % en sesiones largas).

## Capacidades

- Generacion de texto conversacional y razonamiento en chino e ingles.
- Capacidad de codigo y matematicas segun la model card, aunque sin benchmarks publicados que lo cuantifiquen.
- Soporte de modo pensamiento (thinking mode) con parametros de muestreo recomendados distintos (temperature 1.0 en modo pensamiento, 0.7 en modo no pensamiento).
- Compatibilidad con tool calling y function calling a traves del gateway incluido (`dsh-gateway.py`), que gestiona la reinyeccion de resultados de herramientas.
- Soporte de agentes y razonamiento multi-paso mediante el mismo gateway y la ventana de contexto extendida.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.
- Entrada multimodal teoricamente posible (el codificador visual no fue modificado), pero no verificada por el autor.

## Casos de uso

- Inferencia local en GPU de 8 GB: el caso de uso central. Permite ejecutar un modelo de 31B parametros en una RTX 4060 Ti u otra GPU consumer de 8 GB, con un pico de VRAM de aproximadamente 7,4 GB y sin necesidad de descargar expertos a RAM por PCIe en la mayoria de los tokens.
- Asistentes conversacionales de larga duracion: la ventana de 1.048.576 tokens y el gateway con normalizacion de cache de prefijo (97,7 % de acierto) lo hacen adecuado para sesiones prolongadas con contexto acumulado, donde el coste por token se reduce aproximadamente un 88 % frente a no usar cache.
- Agentes con tool calling en local: el gateway incluido gestiona la inyeccion de reglas y el truncado de reinyeccion de herramientas, lo que permite construir agentes que llaman a APIs o ejecutan acciones sin depender de un proveedor en la nube.
- Desarrollo y pruebas de pipelines de IA en estaciones de trabajo modestas: al caber en una sola GPU consumer, sirve para iterar sobre prompts, cadenas de agentes y evaluaciones sin coste de API.
- Prototipado de aplicaciones en chino e ingles: el modelo conserva el tokenizer y los embeddings del original, por lo que mantiene el soporte bilingue del upstream para tareas de generacion y resumen.
- Servicio de inferencia ligero con llama-server: el comando de arranque documentado (`llama-server -m ... --n-expert 224 --top-k 6 -c 131072 -ngl 99`) permite levantar un endpoint compatible con la API de OpenAI en un solo equipo.
- Experimentacion con poda de MoE: el repositorio de GitHub publica los scripts de analisis de imatrix, poda y evaluacion, lo que permite reproducir y auditar el proceso sobre otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no realiza afirmaciones sobre puntuaciones en Terminal Bench, FrontierCode ni otras pruebas, y que solo reporta diferencias objetivas de tamano, VRAM y velocidad.

| Metrica | 256E (original) | 224E (este repo) | Cambio |
|---|---|---|---|
| Tamano de pesos (UD-IQ4_XS) | 29,84 GB (dos volumenes) | 16,51 GB (un archivo) | -44,6 % |
| Pico de VRAM | Supera 8 GB, requiere swap | Aprox. 7,4 GB | Cabe en 8 GB |
| Decode (TopK 6) | No medido | Aprox. 100 tok/s | - |
| Decode (TopK 8) | Aprox. 60 tok/s | No medido | Referencia base |
| Acierto de cache de expertos | No medido | 87-93 % | - |
| Acierto de lectura KV en VRAM | No medido | 98,6-98,7 % | - |

Las cifras proceden de una unica medicion en RTX 4060 Ti 8 GB, PCIe 4.0 x16 y motor Strata 0.1.75.2, y no son extrapolables a otro hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,4 GB de pico con cuantizacion UD-IQ4_XS y TopK 6.
- GPU recomendadas: RTX 4060 Ti 8 GB (medicion del autor), cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070), y GPUs de datacenter (A100, H100) si se busca mayor ancho de banda de PCIe y mas VRAM para cache de expertos.
- Cabe en GPU consumer: si, en modelos de 8 GB o superior con la cuantizacion IQ4_XS publicada.
- Opciones de despliegue: llama.cpp (llama-server, documentado por el autor), llama.cpp con backend GGUF, y el gateway propio `dsh-gateway.py` para gestion de cache de prefijo y tool calling. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: aproximadamente 100 tok/s de decode con TopK 6 y aproximadamente 60 tok/s con TopK 8 en RTX 4060 Ti 8 GB con PCIe 4.0 x16. No se proporcionan datos de prefill ni de latencia de primer token.
- Nota critica: el flag `--n-expert 224` debe coincidir con el numero de expertos podados o el modelo no cargara por incompatibilidad de formas de tensor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-224E | 31,0B (MoE, 224 expertos) | 1.048.576 | GGUF UD-IQ4_XS | Apache 2.0 | Poda de expertos para 8 GB VRAM |
| Qwen4-35B-A3B (original) | 31,0B (MoE, 256 expertos) | 1.048.576 | safetensors, GGUF | Apache 2.0 | Modelo base sin podar |
| Qwen4-35B-A3B-GGUF (unsloth) | 31,0B (MoE, 256 expertos) | 1.048.576 | GGUF (varias cuantizaciones) | Apache 2.0 | Cuantizacion estandar del original |

La diferencia practica frente al original y a la version de unsloth es el tamano del archivo (16,51 GB frente a 29,84 GB) y la posibilidad de ejecutarlo en 8 GB de VRAM. A cambio, el autor reconoce que no hay garantia de que las capacidades se mantengan y que no existen benchmarks comparativos publicados.

## Limitaciones y advertencias

- La poda se realizo por importancia segun imatrix, no por categoria funcional: los 32 expertos eliminados por capa pueden afectar a tareas de cola larga sin que el autor haya hecho una atribucion por capacidad.
- No se realizaron pruebas de regresion multimodal: el codificador visual no fue modificado, pero la calidad de salida con imagenes o video no esta verificada.
- No hay puntuaciones oficiales de benchmarks; no debe asumirse que el modelo iguala al original en MMLU, HumanEval, GSM8K u otras pruebas.
- Las cifras de velocidad (100 tok/s) estan ligadas a RTX 4060 Ti 8 GB y PCIe 4.0 x16; en otro hardware deben remedirse.
- El uso de TopK 6 (en lugar de 8) reduce aun mas la capacidad a cambio de velocidad; para maxima calidad debe usarse TopK 8.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje y potencialmente agravado por la poda.
- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor exige mantener la atribucion al upstream y documentar la modificacion (expertos 256 a 224), segun `NOTICE` y `docs/UPSTREAM.md`.
- El proyecto no tiene afiliacion con Alibaba, Qwen Team ni Unsloth AI; el nombre solo indica el origen derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jianghu03/qwen4-35b-a3b-224e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del upstream (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio GitHub del proyecto de poda: https://github.com/yanyu03/qwen4-224-expert-prune
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Pesos (arbol del repo): https://huggingface.co/jianghu03/qwen4-35b-a3b-224e/tree/main
