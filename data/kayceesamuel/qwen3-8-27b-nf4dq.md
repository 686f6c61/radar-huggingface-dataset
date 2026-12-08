# kayceesamuel/Qwen3.8-27B-NF4DQ

## Resumen

Qwen3.8-27B-NF4DQ es una cuantizacion del modelo Qwen/Qwen3.8-27B publicada por el usuario kayceesamuel (cuantizador identificado como runciu) bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales de Qwen a un nuevo tipo de bloque ggml denominado NF4DQ, que almacena 1024 pesos en 532 bytes, es decir, 4,1562 bits por peso. El resultado es un fichero GGUF de 13,23 GiB que ocupa menos que un Q4_K_M (15,652 GiB) y ofrece una perplexity mas cercana a este ultimo que a un Q3_K_M.

La relevancia de esta publicacion es doble. Por un lado, demuestra una tecnica de cuantizacion que mejora la relacion tamano-calidad respecto a la curva de K-quants de llama.cpp: con 4,16 bits por peso se obtiene una perplexity de 7,0890 en wikitext-2 a contexto 512, frente a los aproximadamente 7,29 que cabria esperar interpolando entre Q3_K_M y Q4_K_M. Por otro, introduce una dependencia fuerte de herramienta: NF4DQ es el tipo ggml 100 y no lo reconoce ninguna build upstream de llama.cpp, Ollama ni LM Studio, por lo que requiere la aplicacion CIU o una bifurcacion especifica de llama.cpp.

El modelo base cuenta con 27.320.697.856 parametros (27,3 mil millones) y esta orientado a generacion de texto conversacional. La model card no detalla la arquitectura interna del modelo original, la longitud de contexto nativa ni la composicion del dataset de entrenamiento, por lo que esos datos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; en las pruebas se ejecuta con 4096 y 8192 tokens |
| Tipos de cuantizacion | NF4DQ (4,1562 bits por peso; tipo ggml 100), 13,23 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero Qwen3.8-27B-NF4DQ.gguf) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de 27,3 mil millones de parametros desarrollado por Qwen (Alibaba). La model card de esta cuantizacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo. Tampoco se documentan innovaciones de arquitectura del modelo original.

La innovacion tecnica relevante en esta ficha es el esquema de cuantizacion NF4DQ, que no es una receta construida a partir de tipos ggml existentes. Cada bloque almacena 1024 pesos en 532 bytes con tres niveles: indices de 4 bits en formato NF4 sobre un codebook int8, un indice de escala de 4 bits por cada subbloque de 32 pesos y una super-escala fp16 por bloque. La segunda etapa de cuantizacion, que codifica la escala del subbloque como indice de 4 bits en lugar de un valor fp16, es lo que permite bajar de los 4,50 bits por peso de Q4_K. El autor documenta en el repositorio de la bifurcacion los datos de ajuste de cada constante y los enfoques medidos y descartados.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la model card lo describe como conversacional.
- Razonamiento y respuesta a instrucciones: heredado del modelo base Qwen3.8-27B, aunque la model card no detalla evaluaciones cualitativas.
- Decodificacion especulativa mediante multi-token prediction: la bifurcacion soporta `--spec-type draft-mtp --spec-draft-n-max 4`, que en una L4 eleva el decode de 16,84 a 30,13 t/s.
- Servicio con API compatible con OpenAI: a traves de CIU en `127.0.0.1:8674`, o mediante `llama-server` de la bifurcacion.
- Ejecucion en GPU NVIDIA (CUDA) y Apple Silicon (Metal); no hay backend Vulkan.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con API compatible con OpenAI: desplegando CIU o `llama-server` en una maquina con 24 GB de VRAM, el modelo atiende peticiones en `127.0.0.1:8674` y se integra en herramientas existentes que ya hablan el protocolo de OpenAI, sin enviar datos a la nube.
- Prototipado en estaciones de trabajo con GPU de 24 GB: el modelo completo ocupa unos 16,9 GB a contexto de 8k en una L4 de 23 GB, lo que deja margen para el cache KV y otras tareas de la GPU, algo que Q4_K_M no permite con tanta holgura.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan curvas tamano-calidad pueden reproducir las mediciones de perplexity en wikitext-2 a contexto 512 y contrastar NF4DQ con BF16, Q4_K_M y Q3_K_M sobre los mismos pesos y binario.
- Generacion de texto por lotes en A100: con 60,81 t/s de decode y 734,52 t/s de prefill en A100-80GB, es adecuado para tareas de sintesis y transformacion de texto donde el throughput de decode pesa mas que el de prefill.
- Despliegue en Apple Silicon con memoria unificada: CIU soporta macOS ARM64 con 24 GB o mas de memoria unificada, lo que permite ejecutar el modelo en un Mac sin GPU dedicada.
- Experimentacion en Google Colab con GPU A100 o L4: la model card incluye un flujo completo de compilacion de la bifurcacion y descarga del GGUF para probar el modelo en un runtime en la nube.
- Inferencia acelerada con decodificacion especulativa: en escenarios interactivos donde la latencia de decode es critica, el uso de multi-token prediction casi duplica el throughput en L4 (de 16,84 a 30,13 t/s).

## Benchmarks y rendimiento

Perplexity en wikitext-2, contexto 512, A100-80GB, fichero de test completo, mismos pesos de origen y mismo binario:

| Build | Tamano | PPL @512 |
|---|---|---|
| BF16 | 50,9 GiB | 6,9530 |
| Q4_K_M | 15,652 GiB | 6,9787 |
| NF4DQ | 13,230 GiB | 7,0890 |
| Q3_K_M | 12,643 GiB | 7,3362 |

Throughput con `llama-bench` en A100, comparado con Q4_K_M:

| Build | Prefill | Decode |
|---|---|---|
| NF4DQ | 734,52 t/s | 60,81 t/s |
| Q4_K_M | 1300,04 t/s | 48,67 t/s |

Rendimiento en NVIDIA L4 con 23 GB: el modelo completo ocupa unos 16,9 GB a contexto de 8k, con 16,84 t/s de decode; con multi-token prediction (`--spec-type draft-mtp --spec-draft-n-max 4`) alcanza 30,13 t/s.

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 16,9 GB para el modelo completo a contexto de 8k en una L4; el fichero en disco es de 13,23 GiB.
- GPU recomendadas: NVIDIA A100-80GB (mediciones de referencia), NVIDIA L4 de 23 GB (ejecucion completa con margen), y en general tarjetas NVIDIA de 24 GB.
- Consumer GPU: el autor indica que requiere una tarjeta NVIDIA de 24 GB o un Mac con 24 GB o mas de memoria unificada. Una T4 no es suficiente; existe una variante hermana de 9B (Qwen3.5-9B-NF4DQ) que si cabe en T4.
- Apple Silicon: soportado via CIU (macOS ARM64) y backend Metal de la bifurcacion. Los Mac Intel y Linux no estan soportados por CIU.
- Opciones de despliegue: aplicacion CIU con API compatible con OpenAI en `127.0.0.1:8674`; compilacion manual de la bifurcacion `nf4dq-rebase` de llama.cpp con `llama-server` o `llama-completion`. No funciona en llama.cpp upstream, Ollama ni LM Studio.
- Parametros de ejecucion relevantes: `-ngl 99 -c 8192 -fa on -np 1`. El flag `-np 1` es importante porque `-c` se aplica por slot y el valor por defecto de 4 slots multiplicaria por cuatro el cache asignado.
- Latencia y throughput: 60,81 t/s de decode y 734,52 t/s de prefill en A100; 16,84 t/s de decode en L4, o 30,13 t/s con decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL wikitext-2 @512) | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-NF4DQ | 27,3 B | no disponible | 7,0890 | 13,23 GiB | Apache 2.0 | GGUF solo con CIU o bifurcacion nf4dq-rebase |
| Qwen3.8-27B Q4_K_M | 27,3 B | no disponible | 6,9787 | 15,652 GiB | Apache 2.0 | GGUF estandar, funciona en llama.cpp, Ollama y LM Studio |
| Qwen3.8-27B Q3_K_M | 27,3 B | no disponible | 7,3362 | 12,643 GiB | Apache 2.0 | GGUF estandar, funciona en llama.cpp, Ollama y LM Studio |
| Qwen3.8-27B BF16 | 27,3 B | no disponible | 6,9530 | 50,9 GiB | Apache 2.0 | safetensors, requiere hardware de gama alta |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye datos de otros modelos de tamano similar.

## Limitaciones y advertencias

- Incompatibilidad con herramientas estandar: el fichero no carga en llama.cpp upstream, Ollama ni LM Studio. Sin CIU o sin compilar la bifurcacion `nf4dq-rebase`, el resultado es un fichero de 13,23 GiB que ninguna herramienta abre.
- Dependencia de una bifurcacion mantenida por un unico autor: la rama `nf4dq-rebase` y la aplicacion CIU son proyectos personales; su continuidad y soporte no estan garantizados.
- Prefill mas lento que Q4_K_M: 734,52 t/s frente a 1300,04 t/s en A100, porque la bifurcacion aun no incluye un cargador de tiles NF4DQ en `mmq.cu`. Esto penaliza cargas con prompts largos.
- Perdida de calidad medible: la perplexity sube de 6,9787 (Q4_K_M) a 7,0890 (NF4DQ), aunque sigue por debajo de Q3_K_M (7,3362).
- Backends limitados: solo CUDA y Metal; no hay soporte Vulkan. CIU no soporta Linux ni Mac Intel.
- Instalacion no firmada: los binarios de CIU no estan firmados, por lo que el primer arranque requiere un paso adicional descrito en `FIRST-RUN.txt`.
- Riesgo de alucinacion y sesgos: no documentados en la model card; son los heredados del modelo base Qwen3.8-27B y no se han evaluado de forma especifica para esta cuantizacion.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Contexto: la longitud de contexto nativa no se especifica; las pruebas se limitan a 4096 y 8192 tokens, y el consumo de cache crece por slot si no se fija `-np 1`.
- Licencia: Apache 2.0, igual que el modelo base; el autor sostiene que la cuantizacion no crea una obra nueva, pero conviene verificar los terminos del modelo original para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kayceesamuel/Qwen3.8-27B-NF4DQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante hermana de 9B: https://huggingface.co/kayceesamuel/Qwen3.5-9B-NF4DQ
- Bifurcacion de llama.cpp con soporte NF4DQ: https://github.com/runciu/llama.cpp/tree/nf4dq-rebase
- Documento de diseno de NF4DQ: https://github.com/runciu/llama.cpp/blob/nf4dq-rebase/docs/nf4dq-design.md
- Aplicacion CIU: https://github.com/runciu/ciu
- Incidencias de CIU: https://github.com/runciu/ciu/issues
- Descarga CIU para macOS ARM64: https://github.com/runciu/ciu/releases/latest/download/ciu-macos-arm64.zip
- Descarga CIU para Windows x64: https://github.com/runciu/ciu/releases/latest/download/ciu-windows-x64.zip
- Contacto del autor: hello@runciu.com
