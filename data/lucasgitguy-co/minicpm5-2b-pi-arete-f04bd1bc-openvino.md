# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO es una distribucion cuantizada en formato OpenVINO IR del modelo MiniCPM5-2B-Pi-Arete-f04bd1bc, un modelo de lenguaje de aproximadamente 2.000 millones de parametros derivado de la familia MiniCPM. La publica el usuario Lucasgitguy-co, que ha exportado los pesos originales mediante optimum-intel y los ha comprimido con NNCF (Neural Network Compression Framework) usando la herramienta lvw-calibrate. El resultado son dos carpetas de pesos: una en int8 (2.423 MiB) y otra en int4 (1.513 MiB) con cuantizacion AWQ y estimacion de escala calibrada sobre wikitext2.

La relevancia de esta ficha no reside en un modelo nuevo de proposito general, sino en el artefacto de despliegue: permite ejecutar un modelo de 2B en CPU, GPU y NPU de Intel, asi como en CPUs de Apple silicon, sin necesidad de GPU dedicada. Es un caso tipico de optimizacion para inferencia en el borde (edge) y en portatiles, donde el objetivo es reducir huella de memoria y mantener una fidelidad razonable respecto al modelo BF16 original.

La model card documenta explicitamente la perdida de calidad introducida por cada cuantizacion mediante divergencia KL frente al modelo BF16 de referencia, lo que permite decidir entre int8 (mayor fidelidad, mayor tamano) e int4 (menor huella, mayor degradacion) con datos medidos. No se proporcionan, en cambio, detalles sobre la arquitectura interna del modelo base, el dataset de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B; arquitectura interna no documentada en la informacion proporcionada) |
| Parametros totales | aproximadamente 2.000 millones (deducido del nombre "2B") |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8); int4 (pesos int4 con NNCF AWQ + estimacion de escala, calibrado sobre wikitext2) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar; consultar terminos del modelo base) |
| Formato de pesos | OpenVINO IR (carpetas `int8/` e `int4/`), exportado con optimum-intel; el modelo base esta en formato PyTorch/BF16 |

## Arquitectura y entrenamiento

La informacion disponible describe el proceso de exportacion y cuantizacion, no la arquitectura del modelo base. Se sabe que el modelo original MiniCPM5-2B-Pi-Arete-f04bd1bc se ejecuta en PyTorch en BF16 (commit `5f1df22` usado como referencia) y que esta distribucion lo convierte a OpenVINO IR con optimum-intel. La cuantizacion int4 emplea el algoritmo AWQ de NNCF junto con estimacion de escala, calibrada sobre el conjunto wikitext2; la variante int8 aplica cuantizacion de pesos a 8 bits. El repositorio incluye una carpeta `calibration/` con el conjunto de calibracion, el conjunto de validacion (held-out), resultados y comandos, y una carpeta `training/` que explica como se entreno el modelo base y como ajustarlo finamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones arquitectonicas del modelo base (atencion, decodificacion especulativa, etc.). Cualquier afirmacion al respecto seria especulativa.

## Capacidades

- Generacion de texto autoregresiva: el modelo base es un modelo de lenguaje causal; esta distribucion conserva esa capacidad en formato OpenVINO.
- Inferencia en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias al backend OpenVINO.
- Dos niveles de compresion seleccionables (int8 e int4) para ajustar el equilibrio entre calidad y memoria.
- Integracion con el ecosistema Hugging Face mediante `optimum.intel.OVModelForCausalLM` y `AutoTokenizer`.
- Capacidades especificas del modelo base (codigo, matematicas, tool calling, agentes, vision, modo thinking, multilingue) no estan documentadas en la informacion proporcionada y no pueden confirmarse.

## Casos de uso

- Inferencia en portatiles sin GPU dedicada: la variante int4 (1.513 MiB) cabe en equipos con 8 GB de RAM y permite ejecutar un modelo de 2B en CPU Intel con OpenVINO, util para asistentes locales o pruebas de concepto.
- Despliegue en NPU de Intel: al estar exportado a OpenVINO IR, el modelo puede ejecutarse en las NPU integradas de las plataformas Intel recientes, liberando CPU y GPU para otras tareas en sistemas embebidos o mini-PC.
- Prototipado rapido en Apple silicon: la model card reporta 13,4-13,7 tok/s en CPU de un Apple M4 con 16 GB, suficiente para demos interactivas y validacion de flujos sin depender de la GPU.
- Evaluacion de cuantizacion en pipelines de ML: la tabla de divergencia KL permite comparar int8 frente a int4 y frente a alternativas GGUF/MLX, lo que sirve para elegir el formato de despliegue en funcion de la tolerancia a la degradacion.
- Fine-tuning y calibracion reproducibles: las carpetas `calibration/` y `training/` documentan el proceso, lo que facilita re-calibrar sobre un dominio propio (por ejemplo, texto tecnico o legal) antes de desplegar.
- Servicio de generacion de texto de baja concurrencia en entornos con CPU: para cargas ligeras donde no se justifica una GPU, la variante int8 ofrece mayor fidelidad (KLD 0,0056) a costa de 2.423 MiB.

## Benchmarks y rendimiento

La model card proporciona una comparativa de divergencia KL frente al modelo BF16 de referencia, medida sobre 32 fragmentos de 512 tokens (8.160 tokens puntuados) del conjunto held-out, con velocidad medida en un Apple M4 de 16 GB (128 tokens nuevos, greedy; MLX en GPU, OpenVINO en CPU).

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 4bit | 0,1538 | 0,878 | 77,8% | 72,9 |
| OpenVINO int8 (CPU) (este repo) | 0,0056 | 0,028 | 94,6% | 13,4 |
| OpenVINO int4 (CPU) (este repo) | 0,1149 | 0,726 | 81,4% | 13,7 |

Como referencia, la model card cita la tabla GGUF medida sobre el mismo texto con llama.cpp: Q4_K_M 0,0548 en modo simple y 0,0373 en modo dinamico. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: int8 ocupa 2.423 MiB de pesos; int4 ocupa 1.513 MiB. A esto hay que sumar el overhead del runtime OpenVINO y la cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU, GPU integrada y NPU de Intel, y para CPU de Apple silicon.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM para int8 y alrededor de 2-3 GB para int4, aunque la model card no reporta mediciones en GPU dedicada.
- Opciones de despliegue: OpenVINO Runtime mediante `optimum.intel.OVModelForCausalLM`; el modelo base dispone de variantes GGUF (llama.cpp) y MLX segun los enlaces de la model card.
- Latencia y throughput: 13,4 tok/s (int8) y 13,7 tok/s (int4) en CPU de Apple M4 con 16 GB, generacion greedy de 128 tokens. No hay datos de throughput en GPU Intel ni en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad relativa |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO int8 | ~2B | no disponible | OpenVINO IR | other | KLD 0,0056 frente a BF16 |
| MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO int4 | ~2B | no disponible | OpenVINO IR | other | KLD 0,1149 frente a BF16 |
| MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF Q4_K_M | ~2B | no disponible | GGUF | other | KLD 0,0548 (simple) / 0,0373 (dinamico) |
| MiniCPM5-2B-Pi-Arete-f04bd1bc MLX 4bit | ~2B | no disponible | MLX | other | KLD 0,1538 |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye modelos alternativos de otros autores. No se dispone de datos de contexto ni de benchmarks de tareas para comparar con modelos de 2B de otras familias.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan sus terminos; es imprescindible revisar la licencia del modelo base antes de cualquier uso comercial.
- La cuantizacion int4 introduce una degradacion medible: KLD media de 0,1149 y solo un 81,4% de coincidencia en el token top frente al BF16. Para tareas sensibles a la fidelidad, usar int8.
- La variante int8, aunque mas fiel (KLD 0,0056), ocupa 2.423 MiB y puede no caber en dispositivos con memoria muy limitada.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue del modelo base; no se puede garantizar calidad fuera del idioma de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 2B; no se han publicado evaluaciones de factualidad.
- No hay datos de rendimiento en GPU Intel ni en NPU, solo en CPU de Apple M4; el throughput en otros hardware es desconocido.
- El repositorio tiene muy pocas descargas (15) y cero likes, por lo que no cuenta con validacion comunitaria amplia.
- La fecha de creacion indicada (2026-12-06) es posterior a la fecha habitual de referencia; verificar la vigencia de los artefactos antes de usarlos en produccion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Variante GGUF del modelo base: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
