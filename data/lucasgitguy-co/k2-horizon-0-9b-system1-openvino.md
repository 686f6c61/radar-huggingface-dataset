# Lucasgitguy-co/K2-Horizon-0.9B-System1-OpenVINO

## Resumen

K2-Horizon-0.9B-System1-OpenVINO es la distribucion en formato OpenVINO IR del modelo K2-Horizon-0.9B-System1, un transformer denso de aproximadamente 0.9 mil millones de parametros desarrollado por el usuario Lucasgitguy-co. El repositorio no contiene pesos nuevos: es una exportacion realizada con optimum-intel y comprimida con NNCF mediante la herramienta lvw-calibrate, pensada para ejecutar el modelo en CPUs, GPUs y NPUs de Intel, asi como en CPUs de Apple silicon.

El interes de esta ficha reside en que documenta un caso de cuantizacion reproducible con mediciones de divergencia KL frente al modelo BF16 original, algo poco habitual en repositorios de este tamano. Se ofrecen dos variantes: int8 (1041 MiB, pesos int8) e int4 (636 MiB, NNCF awq con estimacion de escala y calibracion sobre wikitext2). El modelo base es de tipo denso y, segun el autor, equivalente tensor a tensor a la arquitectura Llama, lo que permitio exportarlo forzando `model_type: llama` en la configuracion.

La relevancia practica es la de un modelo pequeno (menos de 1B) desplegable en hardware de consumo y en equipos Intel sin GPU dedicada, con licencia Apache 2.0 y una huella en disco inferior a 1,1 GB en int8. No hay informacion publicada sobre el pipeline, los idiomas soportados ni los datos de entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo Llama, equivalente tensor a tensor segun el autor) |
| Parametros totales | 0.9B (aproximadamente 900 millones, segun el nombre del modelo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8) e int4 (NNCF awq + estimacion de escala, calibrado con wikitext2) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (carpetas `int8/` e `int4/`); modelo base en BF16 |
| Tamano del repositorio | 1.7 GB |
| Libreria | openvino (optimum-intel, NNCF) |
| Modelo base | Lucasgitguy-co/K2-Horizon-0.9B-System1 |
| Descargas | 21 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 0.9B parametros. La model card afirma que la implementacion original de K2-Horizon es identica tensor a tensor a Llama: tanto el codigo original como la vista Llama produjeron logits identicos, lo que justifico la exportacion con `model_type: llama` al no reconocer optimum-intel el tipo `k2_horizon`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card remite a la carpeta `training/` del repositorio para explicar el entrenamiento y el fine-tuning, pero su contenido no se ha proporcionado.

La innovacion tecnica documentada esta en la cadena de cuantizacion, no en la arquitectura: exportacion con optimum-intel y compresion con NNCF a traves de lvw-calibrate, con un conjunto de calibracion y un conjunto de validacion reservado (`calibration/heldout.txt`) sobre el que se mide la divergencia KL. La variante int4 emplea awq junto con estimacion de escala. El resultado son artefactos que se ejecutan en CPU, GPU y NPU de Intel y en CPU de Apple silicon, sin necesidad de GPU dedicada.

## Capacidades

- Generacion de texto autoregresiva mediante `OVModelForCausalLM` de optimum-intel, con tokenizador propio del repositorio.
- Inferencia en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias al backend OpenVINO.
- Ejecucion en dos precisiones: int8 (mayor fidelidad) e int4 (menor huella, 636 MiB).
- Compatibilidad con el ecosistema Transformers a traves de optimum-intel (carga con `from_pretrained` y subcarpeta `int8` o `int4`).
- No hay informacion disponible sobre tool calling, function calling, razonamiento multi-paso, modo thinking, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Despliegue en equipos de sobremesa y portatiles Intel sin GPU dedicada: la variante int8 (1041 MiB) se ejecuta en CPU mediante OpenVINO, lo que permite servir generacion de texto en entornos corporativos con hardware estandar.
- Inferencia en NPU de portatiles Intel Core Ultra: el formato OpenVINO IR esta pensado para aceleradores integrados, de modo que el modelo puede ejecutarse en segundo plano con bajo consumo energetico.
- Prototipado rapido en Apple silicon: la model card reporta 20.8 tok/s en int8 y 17.4 tok/s en int4 sobre CPU de un M4 con 16 GB, suficiente para pruebas interactivas y demos.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye las metricas de divergencia KL, el conjunto de calibracion y los scripts, por lo que sirve como referencia reproducible para comparar int8, int4, MLX y GGUF sobre el mismo texto.
- Fine-tuning ligero del modelo base y posterior reexportacion: la carpeta `training/` documenta como entrenar y ajustar el modelo, y la cadena optimum-intel + NNCF permite volver a cuantizar el resultado.
- Tareas de generacion de texto de baja latencia en local para asistentes de escritorio, autocompletado o resumen de documentos cortos, donde un modelo de 0.9B con licencia Apache 2.0 evita dependencias de API externas.
- Integracion en pipelines de CI o tests automatizados que necesiten un modelo pequeno y determinista para validar infraestructura de inferencia sin consumir GPU.

## Benchmarks y rendimiento

La model card publica una comparativa de divergencia KL frente al modelo BF16 (commit `ad93c2b`, ejecutado en PyTorch) sobre el texto reservado `calibration/heldout.txt`, medida al estilo de llama-perplexity para GGUF: 32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno (8.160 tokens). Menor es mejor. La velocidad se midio generando 128 tokens en modo greedy en un Apple M4 con 16 GB (MLX sobre GPU, OpenVINO sobre CPU).

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0.0020 | 0.012 | 98.1% | 84.9 |
| MLX 4bit | 0.1586 | 1.142 | 82.5% | 133.4 |
| OpenVINO int8 (CPU) (este repo) | 0.0049 | 0.027 | 96.0% | 20.8 |
| OpenVINO int4 (CPU) (este repo) | 0.0929 | 0.726 | 86.1% | 17.4 |

Como referencia, la tabla GGUF del mismo autor, medida sobre el mismo texto con llama.cpp, reporta Q4_K_M con 0.0802 en modo plano y 0.0161 en modo dinamico. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: int8 ocupa 1041 MiB de pesos e int4 636 MiB; el consumo total en ejecucion depende de la longitud de contexto y del backend, pero cabe holgadamente en equipos con 8 GB de RAM.
- GPU recomendadas: no se especifican; el formato esta orientado a CPU, GPU integrada y NPU de Intel. En Apple silicon se ha medido sobre CPU de un M4 con 16 GB.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de memoria libre para la variante int8, aunque la via documentada es CPU/NPU.
- Opciones de despliegue: OpenVINO Runtime a traves de optimum-intel (`OVModelForCausalLM`), con soporte para CPU, GPU y NPU de Intel. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: 20.8 tok/s en int8 y 17.4 tok/s en int4 sobre CPU de Apple M4 con 16 GB, generando 128 tokens en modo greedy. No hay datos de throughput en hardware Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-OpenVINO | 0.9B | no disponible | OpenVINO IR (int8, int4) | Apache 2.0 | Optimizado para CPU/NPU Intel; KLD int8 0.0049 |
| K2-Horizon-0.9B-System1 (BF16) | 0.9B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo de referencia; requiere PyTorch |
| K2-Horizon-0.9B-System1-GGUF | 0.9B | no disponible | GGUF (Q4_K_M, dinamico) | Apache 2.0 | KLD Q4_K_M 0.0802 plano, 0.0161 dinamico; ejecutable con llama.cpp |
| Variantes MLX del mismo modelo | 0.9B | no disponible | MLX (8bit, 4bit) | Apache 2.0 | 84.9 tok/s en 8bit y 133.4 tok/s en 4bit sobre M4 |

No se dispone de informacion sobre modelos de terceros comparables (mismo tamano o misma tarea) en la documentacion proporcionada.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a un modelo de 0.9B; no se han publicado evaluaciones de factualidad.
- La cuantizacion int4 introduce una divergencia notable frente a BF16 (KLD media 0.0929, percentil 99 de 0.726, mismo token top 86.1%), superior a la de int8 (0.0049). Para tareas sensibles a la fidelidad conviene usar int8.
- El modelo base no declara idiomas soportados; no debe asumirse un rendimiento multilingue sin evaluacion previa.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- La exportacion fuerza `model_type: llama` en la configuracion porque optimum-intel no reconoce `k2_horizon`; aunque el autor verifica equivalencia tensor a tensor, conviene validar los logits tras cualquier actualizacion de optimum-intel o NNCF.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye garantias ni evaluaciones de produccion; el modelo tiene 21 descargas y 1 like, por lo que su madurez y soporte comunitario son muy limitados.
- No se documenta compatibilidad con motores de inferencia distintos de OpenVINO para este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
