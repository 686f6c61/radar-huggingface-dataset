# Meshwa/Jeveration-GGUF

## Resumen

Jeveration GGUF es un conjunto de ficheros cuantizados en formato GGUF del modelo Jeveration, un generador de imagenes texto-a-imagen de un solo paso desarrollado por linlinlinlinsdada y publicado en el paper *Jeveration: System One Models Now Generate* (arXiv:2611.24738). Esta version, mantenida por el usuario Meshwa, permite ejecutar el modelo en CPU mediante llama.cpp sin necesidad de GPU, generando imagenes de 512 x 512 pixeles en un unico forward pass, sin pasos de difusion.

El modelo se construye a partir del modelo vision-lenguaje congelado Qwen3.5-4B, al que se le anade un LoRA especifico de Jeveration para convertirlo en generador de imagenes. En una sola pasada decide los 128 tokens que componen la imagen (codigos TA-TiTok). Ademas de generacion de imagenes, el mismo backbone soporta tareas densas de vision como estimacion de profundidad, segmentacion semantica y estimacion de normales de superficie en interiores.

La relevancia de esta publicacion radica en que acerca un modelo generativo de imagenes de un solo paso a hardware de consumo: con el fichero recomendado Q4_K_M (2,74 GB) se puede generar una imagen en un portatil de 2 nucleos y 4 hilos, mientras que la version oficial reporta 78 ms por imagen en una NVIDIA H200. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B vision-lenguaje) con LoRA de Jeveration fusionado; generacion de imagen en un solo forward pass mediante 128 tokens bidireccionales TA-TiTok |
| Parametros totales | 4.205.751.296 (backbone); el modelo completo incluye cabezas de imagen y decodificador de 512 px en PyTorch |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el resto de componentes en PyTorch desde la release original |

## Arquitectura y entrenamiento

Jeveration transforma el modelo vision-lenguaje congelado Qwen3.5-4B en un generador de imagenes de un solo paso. En lugar de un proceso iterativo de difusion, el modelo realiza un unico forward pass en el que combina un prompt causal con 128 "tokens de decision" bidireccionales proporcionados como embeddings, y lee los estados ocultos en lugar de generar texto. Estos 128 tokens corresponden a codigos TA-TiTok que, decodificados por el decodificador de 512 px, producen la imagen final. Casi todo el computo recae en el backbone de 4B, por lo que los ficheros GGUF de este repositorio contienen ese backbone con el LoRA de Jeveration ya fusionado; las cabezas de imagen, las cabezas densas y el decodificador se ejecutan en PyTorch desde la release original.

El repositorio incluye el codigo necesario para ejecutar el modelo: un script de configuracion, herramientas de linea de comandos y un ejemplo en Python que convierte un prompt en un PNG. El helper en C++ `tools/jev_backbone.cpp` implementa el forward pass especifico de Jeveration dentro de llama.cpp. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen de 512 x 512 pixeles en un unico forward pass, sin pasos de difusion.
- Estimacion de profundidad en interiores (depth estimation).
- Segmentacion semantica de imagenes (semantic segmentation).
- Estimacion de normales de superficie (surface normals).
- Ejecucion en CPU mediante llama.cpp, sin requerir GPU.
- Soporte de cuantizacion en multiples niveles (de Q2_K a F16) con distintos compromisos calidad/tamano.
- Capacidad conversacional limitada: el modelo no es un modelo de chat; el forward pass mezcla un prompt causal con tokens de decision y lee estados ocultos, no texto.
- Idiomas: unicamente ingles.

## Casos de uso

- Generacion de imagenes en entornos sin GPU: el modelo puede producir imagenes de 512 x 512 en un portatil de 2 nucleos y 4 hilos con el fichero Q4_K_M (2,74 GB), lo que permite prototipado y demostraciones en hardware modesto.
- Prototipado rapido de conceptos visuales: con un unico forward pass por imagen y sin pasos de difusion, se pueden iterar prompts rapidamente para explorar composiciones antes de pasar a un modelo de mayor calidad.
- Previsualizacion en pipelines de diseno: integracion en herramientas de diseno que necesiten generar miniaturas o bocetos a partir de descripciones textuales en ingles.
- Estimacion de profundidad para reconstruccion 3D: el mismo backbone genera mapas de profundidad de escenas de interior, utiles en pipelines de vision por computador para robotica o realidad aumentada.
- Segmentacion semantica para anotacion automatica: el modelo puede preetiquetar imagenes de interiores, reduciendo el trabajo manual en la creacion de datasets.
- Estimacion de normales de superficie para renderizado: los mapas de normales generados pueden alimentar motores de renderizado o herramientas de relighting.
- Investigacion en modelos generativos de un solo paso: el modelo sirve como referencia para estudiar alternativas a la difusion iterativa y comparar el impacto de la cuantizacion en la calidad generativa.
- Despliegue en dispositivos de borde: al ejecutarse en CPU con llama.cpp, puede integrarse en sistemas empotrados o servidores sin acelerador dedicado.

## Benchmarks y rendimiento

La model card incluye una comparativa de calidad de cuantizacion frente a F16, medida con 3 prompts con semillas fijas y 3 imagenes de test de NYUv2:

| Fichero | Tamano | KL de codigo vs F16 (menor mejor) | Mismo codigo top que F16 (mayor mejor) | Cambio en profundidad vs F16 (menor mejor) | Error de profundidad (3 imagenes NYUv2) |
|---|---|---|---|---|---|
| Q2_K | 1,97 GB | 1,079 | 29 % | 7,1 % | 0,312 m |
| Q3_K_S | 2,07 GB | 0,928 | 39 % | 3,3 % | 0,276 m |
| Q3_K_M | 2,30 GB | 0,444 | 51 % | 2,7 % | 0,291 m |
| Q3_K_L | 2,49 GB | 0,625 | 51 % | 2,5 % | 0,295 m |
| Q4_0 | 2,54 GB | 0,161 | 68 % | 2,1 % | 0,289 m |
| Q4_K_S | 2,57 GB | 0,176 | 72 % | 1,7 % | 0,294 m |
| Q4_K_M | 2,74 GB | 0,085 | 76 % | 1,5 % | 0,290 m |
| Q5_K_S | 2,99 GB | 0,069 | 75 % | 1,0 % | 0,309 m |
| Q5_K_M | 3,09 GB | 0,072 | 77 % | 0,9 % | 0,306 m |
| Q6_K | 3,46 GB | 0,047 | 83 % | 0,7 % | 0,298 m |
| Q8_0 | 4,48 GB | 0,014 | 89 % | 0,3 % | 0,301 m |
| F16 | 8,42 GB | 0,000 | 100 % | 0,0 % | 0,302 m |

El paper original reporta 78 ms por imagen en una NVIDIA H200 con la version oficial. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo, dado que no es un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el backbone cuantizado requiere entre 1,97 GB (Q2_K) y 8,42 GB (F16) de memoria, mas el decodificador y cabezas en PyTorch.
- GPU recomendadas: la version oficial reporta 78 ms por imagen en una NVIDIA H200; no se dispone de datos de latencia para otras GPU en la informacion proporcionada.
- Cabe en GPU de consumo: si, el fichero Q4_K_M (2,74 GB) cabe en GPU con 4 GB o mas de VRAM, aunque el modelo esta disenado para ejecutarse en CPU.
- Opciones de despliegue: llama.cpp con el helper `tools/jev_backbone.cpp` y el codigo Python del repositorio. No es compatible con `llama-cli`, `llama-server`, Ollama ni LM Studio para generacion de imagenes, ya que estos cargan el fichero pero no ejecutan el forward pass especifico de Jeveration.
- Latencia y throughput: en CPU de 2 nucleos y 4 hilos se generan imagenes con Q4_K_M en un unico forward pass; no se especifica el tiempo exacto en la informacion disponible. En H200, 78 ms por imagen.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Jeveration es un modelo de generacion de imagenes de un solo paso basado en un backbone vision-lenguaje, una categoria poco comun; no se han facilitado datos de alternativas como modelos de difusion (Stable Diffusion, FLUX) ni de otros generadores de un solo paso para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration GGUF | 4,2 B (backbone) | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es un modelo de chat: `llama-cli`, `llama-server`, Ollama y LM Studio pueden cargar el fichero pero no generan imagenes; es necesario usar el helper y el codigo Python del repositorio.
- Solo soporta ingles; los prompts en otros idiomas pueden degradar la calidad de la imagen.
- La cuantizacion agresiva (Q2_K, Q3_K_S) provoca deriva notable respecto a F16: el KL de codigo supera 0,9 y solo el 29-39 % de los codigos top coinciden con F16, lo que cambia la composicion de la imagen.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes incoherentes o no fieles al prompt, especialmente con cuantizaciones bajas.
- La resolucion de salida esta fijada en 512 x 512 pixeles.
- Las tareas densas (profundidad, segmentacion, normales) estan orientadas a escenas de interior; su rendimiento en otros dominios no esta documentado.
- No se dispone de informacion sobre sesgos del modelo en la informacion proporcionada.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen3.5-4B y del modelo original Jeveration.
- El repositorio ocupa 39,1 GB, aunque cada fichero individual es mucho menor; es necesario descargar solo el fichero deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Meshwa/Jeveration-GGUF
- Modelo base: https://huggingface.co/linlinlinlinsdada/Jeveration
- Paper Jeveration: https://arxiv.org/abs/2611.24738
- Paper referenciado (arXiv:2501.07730): https://arxiv.org/abs/2501.07730
- Paper referenciado (arXiv:2103.00020): https://arxiv.org/abs/2103.00020
- Fichero recomendado Q4_K_M: https://huggingface.co/Meshwa/Jeveration-GGUF/resolve/main/jeveration-backbone-Q4_K_M.gguf
