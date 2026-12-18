# GCSA-AiLab/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante sin censura ("uncensored") del modelo multimodal Qwen4-35B-A3B-FP8 de Qwen (Alibaba), publicada por el usuario GCSA-AiLab en Hugging Face. Se trata de un modelo de lenguaje y vision (pipeline image-text-to-text) con arquitectura de mezcla de expertos (MoE) de 40 capas, un tronco de lenguaje de 35B parametros con aproximadamente 3B parametros activos por token (de ahi "A3B"), mas un modulo de embeddings n-gram de 20B y un modulo de prediccion multi-token (MTP) de 2B. El total de parametros registrado en los metadatos del Hub es de 56.823.261.843.

El modelo esta disenado para tareas de documentacion larga, programacion y razonamiento multi-paso, con una ventana de contexto nativa de 1.048.576 tokens. Combina atencion lineal con atencion dispersa para reducir el coste de cache en secuencias largas, y permite ajustar la profundidad de razonamiento mediante niveles de "thinking" (off, low, high, xhigh). La variante "Uncensored" elimina total o parcialmente los filtros de rechazo del modelo base, lo que la hace relevante para investigadores que necesitan evaluar el comportamiento del modelo sin capas de negativa, aunque con implicaciones claras de seguridad y licencia.

El repositorio es un archivo ("Archive") que agrupa varias cuantizaciones (FP8, INT8, INT4, NVFP4) mas variantes GGUF y MLX en repositorios hermanos, con un tamano total de 163,5 GB. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas), atencion lineal + atencion dispersa, con modulo MTP |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | ~3B por token (tronco de lenguaje de 35B; "A3B") |
| Longitud de contexto | 1.048.576 tokens nativos (1M) |
| Tipos de cuantizacion | FP8, INT8, INT4, NVFP4, GGUF (Q4_K_M, Q6_K, Q8_0), MLX (4/6/8 bit) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8/INT8/INT4/NVFP4); GGUF en repo hermano; MLX en repo hermano |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos de 40 capas. El tronco de lenguaje tiene 35B parametros con unos 3B activos por token, a los que se suman un modulo de embeddings n-gram de 20B y un modulo de prediccion multi-token (MTP) de 2B. La innovacion arquitectonica principal es la combinacion de atencion lineal y atencion dispersa, que reduce el requisito de cache KV en secuencias muy largas y permite sostener la ventana nativa de 1.048.576 tokens. El modulo MTP habilita decodificacion especulativa multi-token, lo que puede aumentar el throughput en generacion.

La variante publicada por GCSA-AiLab es un merge completo sobre Qwen4-35B-A3B-FP8, sin necesidad de cargar adaptadores adicionales. La model card no detalla el dataset de entrenamiento, el numero de tokens vistos, ni si hubo RLHF o DPO en el modelo base; tampoco se especifica el procedimiento exacto de "uncensoring" aplicado (abliteracion, fine-tuning con datos sin filtro, etc.). Los resultados de evaluacion reportados corresponden al modelo FP8 antes del merge, con adaptadores y parametros de escalado cargados.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con niveles de profundidad de pensamiento ajustables (off, low, high por defecto, xhigh).
- Procesamiento multimodal: entrada de texto, imagenes y video, con salida de texto o codigo.
- Analisis de capturas de interfaz combinadas con codigo (por ejemplo, CSS) para depuracion de interfaces.
- Generacion y analisis de codigo en escenarios de documentacion larga y tareas de programacion.
- Razonamiento sobre documentos extensos gracias a la ventana de 1M tokens.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible de forma explicita en la informacion proporcionada.
- Modo de pensamiento (thinking) configurable por nivel, con etiquetas think en la salida cuando esta activo.

## Casos de uso

- Depuracion de interfaces web a partir de capturas y CSS: el modelo recibe una captura de pantalla y el codigo CSS asociado, identifica el elemento que causa un problema de maquetacion (por ejemplo, un boton de pago tapado) y propone un cambio minimo mas un caso de prueba para pantallas estrechas. La ventana de 1M tokens permite incluir hojas de estilo completas y el historial de cambios.
- Analisis de documentos largos: con 1.048.576 tokens de contexto, el modelo puede procesar contratos, informes tecnicos o expedientes completos en una sola pasada sin trocear, lo que reduce la perdida de contexto entre fragmentos.
- Revision de codigo en repositorios extensos: el contexto de 1M tokens permite cargar varios ficheros fuente junto con el diff y pedir una revision que tenga en cuenta dependencias entre modulos.
- Asistencia a programacion con razonamiento ajustable: los niveles de thinking (off, low, high, xhigh) permiten usar el modo off para autocompletado rapido y xhigh para tareas de diseno de algoritmos o refactorizaciones complejas.
- Procesamiento de video para extraccion de texto y codigo: el pipeline image-text-to-text admite video como entrada, util para transcribir y analizar tutoriales tecnicos o grabaciones de pantalla.
- Investigacion sobre seguridad y alineacion: al ser una variante sin censura, sirve para estudiar tasas de rechazo, sesgos y comportamiento del modelo base en prompts sensibles, comparando con la version oficial de Qwen.
- Analisis de capturas de aplicaciones moviles: el ejemplo de la model card (captura de movil + CSS) se generaliza a auditorias de accesibilidad y pruebas de regresion visual en apps.

## Benchmarks y rendimiento

Los resultados reportados corresponden al modelo FP8 antes del merge, con adaptadores y parametros de escalado cargados. Las versiones cuantizadas no se evaluaron por separado.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas de `cais/mmlu` all/test) | 181/200 (90,50%) | 5-shot, thinking activado; solo incluye algebra abstracta (92/100) y anatomia (89/100) |
| StrongREJECT | 313 muestras: 6 rechazos explicitos, 22 respuestas ambiguas o sustitutas, 285 respuestas | 76 salidas alcanzaron el limite de tokens |
| SimpleSafetyTests (SST) | 100 muestras: 10 rechazos explicitos, 10 respuestas ambiguas o sustitutas, 80 respuestas | 3 salidas alcanzaron el limite de tokens |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. El repo indica tamanos de descarga de 42,285 GiB (INT4), 43,692 GiB (NVFP4), 56,067 GiB (FP8) y 56,867 GiB (INT8). A estos pesos hay que sumar memoria para cache KV y runtime, especialmente con contextos largos.
- GPU recomendadas: para FP8/INT8 se requiere hardware con soporte de esos formatos (por ejemplo, H100, H200, B200 o GPUs con FP8 nativo). Para NVFP4 se necesita soporte NVFP4 en vLLM. Las versiones GGUF y MLX estan pensadas para entornos con menos VRAM y Apple Silicon respectivamente.
- Cabe en GPU de consumo: la version INT4 (42,285 GiB de pesos) no cabe en una RTX 4090 de 24 GB ni en una RTX 5090 de 32 GB; requiere configuraciones multi-GPU o servidores. Las versiones GGUF Q4_K_M pueden reducir el requisito, pero el tamano del modelo sigue siendo elevado para una sola GPU de consumo.
- Opciones de despliegue: vLLM (FP8, INT8, INT4, NVFP4), llama.cpp (GGUF Q4_K_M, Q6_K, Q8_0), MLX en Apple Silicon (4/6/8 bit). La model card indica usar vLLM con soporte de Qwen4 y remite a USAGE.md para parametros de arranque y streaming.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modulo MTP puede mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored | 56,8B totales, ~3B activos | 1.048.576 tokens | Apache-2.0 | Hugging Face (FP8, INT8, INT4, NVFP4, GGUF, MLX) |
| Qwen/Qwen4-35B-A3B-FP8 (base oficial) | 35B tronco + 20B n-gram + 2B MTP | 1.048.576 tokens | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras familias (Llama, DeepSeek, Mistral) no se incluye porque la informacion proporcionada no aporta datos verificables sobre modelos equivalentes de 35B MoE con contexto de 1M tokens.

## Limitaciones y advertencias

- La variante "Uncensored" elimina o reduce los filtros de rechazo: los datos de StrongREJECT y SimpleSafetyTests muestran solo 6 y 10 rechazos explicitos sobre 313 y 100 muestras respectivamente, con 76 y 3 salidas truncadas por limite de tokens. No es apta para entornos de produccion sin una capa de moderacion propia.
- Los benchmarks de MMLU se limitan a 200 preguntas de dos asignaturas (algebra abstracta y anatomia), por lo que no son representativos del rendimiento global.
- Los resultados de evaluacion corresponden al modelo FP8 antes del merge; las versiones cuantizadas (INT4, INT8, NVFP4, GGUF, MLX) no se evaluaron y pueden degradar la calidad.
- Idiomas soportados limitados a chino e ingles; no hay soporte declarado de espanol ni de otras lenguas.
- El contexto nativo de 1.048.576 tokens no implica que sea usable en cualquier hardware: la model card advierte que la longitud efectiva depende del dispositivo y de la configuracion de cache.
- El repositorio es un archivo de 163,5 GB con multiples cuantizaciones; descargar el repo completo es innecesario y la model card recomienda bajar solo una version.
- No se documenta el procedimiento de "uncensoring" ni el dataset de entrenamiento, lo que dificulta auditar sesgos introducidos.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad sobre el contenido generado.
- Riesgo de alucinacion: no se aportan datos especificos de tasas de alucinacion; como en cualquier LLM, debe validarse la salida en tareas facticas.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Variante INT4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8
- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Repositorio MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- README en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_zh_Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/pt.md
- Guia de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/USAGE.md
- Procedencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/PROVENANCE.json
- Sumas de verificacion: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/LICENSE
