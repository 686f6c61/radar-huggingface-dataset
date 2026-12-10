# Lucasgitguy-co/wiki-model-OpenVINO

## Resumen

wiki-model-OpenVINO es la versión en formato OpenVINO IR del modelo wiki-model, desarrollado por el usuario Lucasgitguy-co. Se trata de una exportación cuantizada a int8 del modelo base, realizada con la librería optimum-intel y comprimida mediante NNCF (Neural Network Compression Framework) a través de la herramienta lvw-calibrate. El objetivo del artefacto es proporcionar una variante optimizada para inferencia en CPU, GPU y NPU de Intel, así como en CPUs de Apple silicon, manteniendo una fidelidad numérica alta respecto al modelo original en BF16.

El modelo base cuenta con aproximadamente 135 millones de parámetros, lo que lo sitúa en la categoría de modelos pequeños orientados a generación de texto. La versión OpenVINO ocupa 137 MiB en disco y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que documenta un caso de cuantización int8 con métricas de divergencia KL publicadas, lo que permite evaluar la pérdida de calidad de forma objetiva antes de desplegar el modelo en producción sobre hardware Intel.

No se dispone de información sobre el pipeline de la tarea, los idiomas soportados ni la composición del dataset de entrenamiento en la información proporcionada. El repositorio tiene un tamaño de 0,1 GB y registra 24 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 135M parámetros, presumiblemente transformer decoder-only) |
| Parametros totales | ~135 millones (según model card del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (carpeta `int8/`, 137 MiB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base wiki-model más allá de su tamaño (135M parámetros) y de la mención a un parámetro `rope_theta` de 100.000, lo que indica el uso de embeddings posicionales rotatorios (RoPE). El proceso de entrenamiento se describe de forma genérica en la carpeta `training/` del repositorio, pero no se especifican en la información proporcionada el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de este artefacto es el pipeline de cuantización: exportación a OpenVINO IR con optimum-intel, compresión de pesos a int8 mediante NNCF y calibración con lvw-calibrate. La model card reporta métricas de fidelidad frente al modelo BF16 original (commit `e3419ae`): divergencia KL media de 0,0060, percentil 99 de 0,033 y una coincidencia del 95,3% en el token más probable. Estas cifras se obtuvieron sobre 32 fragmentos de 512 tokens (8.160 tokens puntuados) del conjunto `calibration/heldout.txt`, siguiendo la metodología de llama-perplexity.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base wiki-model.
- Inferencia optimizada en CPU, GPU y NPU de Intel mediante OpenVINO.
- Ejecución en CPUs de Apple silicon a través del runtime de OpenVINO.
- Cuantización int8 con pérdida de calidad medida y documentada (KLD 0,0060).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.
- El soporte multilingüe no está especificado en la model card.

## Casos de uso

- Despliegue en equipos de escritorio con CPU Intel sin GPU dedicada: el modelo en int8 ocupa 137 MiB y se ejecuta vía OpenVINO, lo que permite generar texto en portátiles convencionales con un throughput medido de 118,1 tok/s en un Apple M4 (CPU).
- Prototipado rápido de aplicaciones de generación de texto: al ser un modelo de 135M parámetros, el tiempo de carga y la huella de memoria son mínimos, lo que acelera los ciclos de iteración en desarrollo.
- Inferencia en el borde (edge computing) sobre dispositivos con NPU Intel: la exportación a OpenVINO IR está pensada para aceleradores integrados, útil en escenarios con restricciones de consumo energético.
- Evaluación comparativa de técnicas de cuantización: las métricas de KLD y coincidencia de token publicadas permiten usar este repositorio como referencia para validar pipelines de cuantización propios con NNCF.
- Servicio de generación de texto de baja latencia en contenedores ligeros: el tamaño reducido del artefacto (0,1 GB) simplifica la distribución de imágenes Docker y el arranque en frío.
- Filtrado o clasificación de texto asistida por generación: para tareas donde la precisión extrema no es crítica, la variante int8 ofrece un equilibrio razonable entre calidad (95,3% de coincidencia de token) y coste computacional.
- Integración en aplicaciones de escritorio multiplataforma (Windows, Linux, macOS) que requieran un motor de texto local sin dependencia de la nube.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0041 | 0,021 | 96,6% | 302,6 |
| MLX 4bit | 0,4040 | 1,754 | 67,7% | 329,8 |
| OpenVINO int8 (CPU) (este repo) | 0,0060 | 0,033 | 95,3% | 118,1 |

Las velocidades se midieron con 128 tokens nuevos, decodificación greedy, en un Apple M4 con 16 GB (MLX sobre GPU, OpenVINO sobre CPU) el 8 de diciembre de 2026. Para comparar, la tabla GGUF del mismo autor, medida con llama.cpp sobre el mismo texto, reporta Q4_K_M con KLD 0,0509 en modo plano y 0,0154 en modo dinámico.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 137 MiB para los pesos int8; el consumo total en ejecución depende del runtime de OpenVINO y del contexto, pero es inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: no se especifican modelos concretos; OpenVINO soporta GPU integradas y discretas de Intel (iGPU, Arc) y NPU de Intel.
- CPU: procesadores Intel con soporte de instrucciones AVX2 o superiores; también CPUs de Apple silicon.
- Cabe holgadamente en cualquier GPU de consumo, aunque el artefacto está orientado a CPU/NPU más que a GPU dedicada.
- Opciones de despliegue: OpenVINO Runtime a través de `optimum.intel.OVModelForCausalLM`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Throughput medido: 118,1 tok/s en CPU de Apple M4 (16 GB) con decodificación greedy y 128 tokens generados. No se reportan datos de latencia para hardware Intel.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (135M parámetros) en la documentación proporcionada. La model card únicamente compara variantes de cuantización del mismo modelo base:

| Variante | Formato | Tamano | KLD media | Licencia |
|---|---|---:|---:|---|
| OpenVINO int8 (este repo) | OpenVINO IR | 137 MiB | 0,0060 | Apache 2.0 |
| MLX 8bit | MLX | no disponible | 0,0041 | Apache 2.0 |
| MLX 4bit | MLX | no disponible | 0,4040 | Apache 2.0 |
| GGUF Q4_K_M | GGUF | no disponible | 0,0509 | Apache 2.0 |

Comparativa con modelos alternativos de terceros: no disponible.

## Limitaciones y advertencias

- El modelo base es muy pequeño (135M parámetros), por lo que su capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es limitada en comparación con modelos de mayor tamaño.
- La cuantización int8 introduce una divergencia respecto al BF16 original (KLD media 0,0060, percentil 99 de 0,033); aunque baja, no es nula y puede acumularse en generaciones largas.
- La variante MLX 4bit del mismo modelo muestra una degradación severa (KLD 0,4040, coincidencia de token del 67,7%), lo que evidencia que este modelo es sensible a cuantizaciones agresivas; se recomienda int8 o superior.
- No se documentan los idiomas soportados ni la composición del dataset de entrenamiento, lo que impide evaluar sesgos lingüísticos o culturales.
- No hay información sobre sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de las dependencias (optimum-intel, NNCF, OpenVINO).
- El soporte de despliegue está limitado al ecosistema OpenVINO; no se documentan integraciones con vLLM, llama.cpp u otros servidores de inferencia.
- El repositorio tiene un historial muy corto (creado el 6 de diciembre de 2026, actualizado el 8 de diciembre de 2026) y solo 24 descargas, por lo que su madurez y mantenimiento a largo plazo no están contrastados.
- El autor corrigió un error de configuración de `rope_theta` en los repositorios MLX el 8 de diciembre de 2026; conviene verificar que las versiones descargadas correspondan a los archivos corregidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
