# Kandandan/Qwen4-Aoi-35B-A3B-GGUF

## Resumen

Qwen4-Aoi-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen4-Aoi-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con vision integrada, derivado del Qwen4-35B-A3B de Qwen y ajustado por el autor Kandandan. El repositorio publica builds GGUF de un solo archivo con cuantizacion dinamica guiada por matriz de importancia (imatrix), calibrada con datos multilingues en japones, ingles, codigo y matematicas, junto con un proyector de vision (`mmproj`) en BF16 para entradas de imagen.

La propuesta principal es ofrecer una alternativa cuantizada de baja divergencia KL (low-KLD) respecto al modelo en BF16, manteniendo intactas las partes sensibles a la precision (atencion, SSM GDN, Hyper-Connections, expertos compartidos, proyecciones PLE, MTP-3 y `lm_head`) y comprimiendo de forma agresiva la tabla de embeddings por capa (PLE) para conservar mas bits en los expertos enrutados. El modelo esta orientado a razonamiento, generacion de codigo, matematicas, STEM y capacidades multilingues con enfasis en japones, y se distribuye bajo licencia Apache 2.0.

Es relevante porque demuestra una estrategia practica de cuantizacion selectiva para modelos MoE de gran tamano: en lugar de reducir uniformemente todos los tensores, asigna precision segun sensibilidad por capa, lo que permite ejecutar un modelo de 35B parametros totales en GPUs de 32-48 GB o en Apple Silicon de 36-64 GB con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, SSM GDN, Hyper-Connections, PLE y MTP-3 (segun la model card) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de llama-server usan `-c 32768` |
| Tipos de cuantizacion | GGUF: DYN-IQ3, DYN-Q4, DYN-Q5, Q8_0; `mmproj` en BF16 |
| Idiomas soportados | Ingles, japones, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); `mmproj` GGUF BF16 para vision |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE con varios componentes diferenciados: atencion (`attn_*`), SSM GDN (`ssm_*`), Hyper-Connections (`hc_*`), expertos compartidos (`ffn_*_shexp`), proyecciones PLE (`per_layer_token_embd.weight`), MTP-3 (`nextn.*`) y `lm_head` (`output.weight`). El modelo base es `Kandandan/Qwen4-Aoi-35B-A3B`, a su vez derivado del Qwen4-35B-A3B, e incluye un proyector de vision para entradas de imagen (`pipeline_tag: image-text-to-text`). Los tags indican ajuste mediante RLVR (reinforcement learning with verifiable rewards) y capacidades de razonamiento y codigo.

El entrenamiento del modelo base no se detalla en la informacion disponible: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de este repositorio es el esquema de cuantizacion: una imatrix calibrada con datos nativos del modelo (`qwen4_aoi_imatrix.gguf`, con japones, ingles, codigo, matematicas y etiquetas think) que asigna bits por sensibilidad de capa. Los tensores densos y criticos para la pureza se fijan en Q8_0, mientras que la tabla PLE (21,8 GB en el modelo original) se comprime a IQ4_NL o Q5_1, liberando aproximadamente 10 GB que se reinvierten en los expertos enrutados (`ffn_down/gate/up_exps`) con precision Q4_K a Q6_K. Todo ello en un unico archivo GGUF con MTP-3 intacto.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun los tags y la imatrix.
- Generacion de codigo y resolucion de tareas de programacion competitiva y de ingenieria real (benchmarks BigCodeBench-Hard, LiveCodeBench v6, HumanEval+).
- Matematicas y STEM de nivel avanzado (AIME 2026, GPQA-Diamond, MathVista).
- Vision multimodal: entrada de imagen y texto mediante el proyector `mmproj` en BF16, incluyendo razonamiento visual y generacion 3D con Three.js evaluada por un juez VLM.
- Soporte multilingue con enfasis en japones e ingles; benchmarks especificos M-IFEval-Ja y ZH-IF.
- Seguimiento de instrucciones (IFEval-EN, M-IFEval-Ja).
- Capacidad de decodificacion especulativa mediante MTP-3 (multi-token prediction) integrada en el GGUF.
- Compatibilidad con llama.cpp (`llama-server`, `--jinja`, `-fa on`, `--mmproj`).
- No se menciona explicitamente soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: el modelo mantiene los tensores de atencion y `lm_head` en Q8_0 y los expertos enrutados en Q4_K-Q6_K, lo que permite ejecutar generacion de codigo con calidad cercana a BF16 en una GPU de 32 GB usando DYN-IQ3 o en un Mac de 48 GB con DYN-Q4. Es adecuado para completar funciones, revisar codigo y resolver tareas de BigCodeBench-Hard donde el modelo supera al base en 4,73 puntos.
- Razonamiento matematico y STEM offline: con AIME 2026 al 83,33% y GPQA-Diamond al 84,47% en BF16, el modelo sirve para tutoria o resolucion de problemas de nivel universitario sin depender de APIs externas, usando el modo de pensamiento con etiquetas think y un contexto de 32K configurado en llama-server.
- Analisis de imagenes y documentos tecnicos: cargando `mmproj-Qwen4-Aoi-35B-A3B-bf16.gguf` con `--mmproj`, el modelo procesa diagramas, capturas y figuras junto con texto, adecuado para extraer informacion de graficos o revisar interfaces.
- Generacion de escenas 3D y prototipado visual: el benchmark Visual 3D (Three.js) muestra una mejora del 31,5% relativo frente al base, por lo que puede usarse para generar codigo de escenas Three.js a partir de descripciones o imagenes de referencia.
- Atencion al cliente y procesamiento documental en japones: el ajuste incluye datos nativos en japones y benchmarks M-IFEval-Ja, lo que lo hace apto para flujos de soporte o extraccion de informacion en entornos japoneses con requisitos de privacidad que impiden usar la nube.
- Despliegue en Apple Silicon para desarrollo: los builds DYN-Q4 (35,79 GB) y DYN-Q5 (43,09 GB) caben en Mac de 48-64 GB de memoria unificada, permitiendo servir el modelo con llama-server en un portatil o estacion de trabajo sin GPU dedicada.
- Evaluacion e investigacion de cuantizacion: el repositorio documenta la estrategia low-KLD dynamic imatrix con comparativas BF16 frente al modelo stock, lo que lo convierte en referencia para estudiar el impacto de la cuantizacion selectiva en modelos MoE.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card se ejecutaron en BF16 completo con vLLM, MTP-3 nativo y semillas fijas, comparando el modelo Aoi frente al Qwen4-35B-A3B stock. No son resultados de los GGUF cuantizados, sino del modelo BF16 de referencia.

| Benchmark | Protocolo | Stock Base (BF16) | Qwen 4 Aoi (BF16) | Delta |
|---|---|---:|---:|---:|
| BigCodeBench-Hard | 148 tareas, pass@1 | 18,92% | 23,65% | +4,73 pt (+25,0% rel) |
| AIME 2026 | 30 problemas, avg@4 | 79,17% | 83,33% | +4,17 pt |
| LiveCodeBench v6 | competitivo, pass@1 | 54,57% | 56,43% | +1,86 pt |
| GPQA-Diamond | 198 PhD STEM, avg@4 | 82,95% | 84,47% | +1,52 pt |
| Visual 3D (Three.js) | 6 escenas, juez VLM 4 vistas | 0,317 | 0,417 | +0,100 (+31,5% rel) |
| IFEval-EN | 541 prompts, prompt_strict | 75,60% | 77,08% | +1,48 pt |
| ZH-IF & Purity | 40 tareas, compuesto | 57,50% | 60,00% | +2,50 pt |
| M-IFEval-Ja | 164 prompts, prompt_strict | 48,17% | 48,78% | +0,61 pt |
| MathVista | testmini (200) | 91,00% | 90,00% | -1,00 pt |
| HumanEval+ | 164 tareas, pass@1 | 89,63% | 89,02% | -0,61 pt |

Notas adicionales de la model card: en AIME 2026 el numero medio de tokens baja de 10.484 a 9.718 (-7,3%) y los truncamientos de 20 a 16; en LiveCodeBench v6 de 14.328 a 13.931 tokens; en GPQA-Diamond `pass@4` pasa de 88,9% a 89,4%. No hay datos de benchmarks para las versiones GGUF cuantizadas.

## Requisitos de hardware

- VRAM y tamano en disco por build (segun la model card):
  - DYN-IQ3: 31,50 GB; recomendado para GPU de 32 GB o Apple Silicon de 36 GB o mas.
  - DYN-Q4 (recomendado): 35,79 GB; recomendado para Mac de 48 GB o mas, o GPU de 32 GB con offload a RAM.
  - DYN-Q5: 43,09 GB; recomendado para Apple Silicon de 64 GB o mas.
  - Q8_0: 59,98 GB; recomendado para Mac de 96-128 GB, referencia casi BF16.
  - `mmproj` BF16: 0,90 GB adicionales para vision.
- GPUs recomendadas: no se listan modelos concretos (A100, H100, RTX 4090) en la informacion disponible; las recomendaciones se expresan en capacidad de memoria (32 GB, 48 GB, 64 GB, 96-128 GB).
- En consumer GPU: cabe en GPUs de 32 GB con DYN-IQ3; para 24-32 GB la model card sugiere usar `-lm mmap -lzm on` (en builds con mmap PLE) para mantener la tabla N-gram en RAM/SSD y los pesos MoE activos y la KV cache en VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`) con build compatible con Qwen4 `b12973+`; flags recomendados `--jinja -ngl 99 -fa on -c 32768`, y `--mmproj` para vision. No se mencionan vLLM, Ollama ni TGI para los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-Aoi-35B-A3B-GGUF (este) | 35B totales / 3B activos (sin verificar) | No disponible (ejemplos con 32K) | Apache 2.0 | GGUF + mmproj BF16 | Cuantizacion dinamica low-KLD con imatrix; vision y MTP-3 |
| Qwen4-Aoi-35B-A3B (BF16) | 35B totales / 3B activos (sin verificar) | No disponible | Apache 2.0 | BF16 | Modelo base de este repositorio; pesos completos publicados aparte |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos (sin verificar) | No disponible | No disponible | No disponible | Referencia de comparacion en los benchmarks BF16 de la model card |
| Qwen4-Aoi-35B-A3B-Q8_0 | 35B totales / 3B activos (sin verificar) | No disponible | Apache 2.0 | GGUF Q8_0 | Build casi sin perdida dentro del mismo repositorio (59,98 GB) |

No se dispone de datos de otros modelos comparables fuera del ecosistema Qwen4 en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo en BF16 con vLLM y MTP-3 nativo; no hay mediciones de degradacion para los builds GGUF cuantizados, por lo que el rendimiento real de DYN-IQ3, DYN-Q4 y DYN-Q5 no esta verificado en la informacion disponible.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y esta marcado como no verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de los idiomas declarados (ingles, japones, multilingue).
- El soporte de tool calling y function calling no se menciona explicitamente; debe validarse antes de usarlo en pipelines de agentes.
- El modelo requiere un build reciente de llama.cpp compatible con Qwen4 (`b12973+`); versiones anteriores pueden no cargar correctamente los tensores PLE, MTP-3 o el `mmproj`.
- En GPUs de 24-32 GB es necesario el offload de la tabla PLE a RAM/SSD mediante mmap, lo que puede afectar a la latencia; no hay cifras de throughput publicadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B
- Imatrix: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B-GGUF/resolve/main/qwen4_aoi_imatrix.gguf
- Build DYN-IQ3: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B-GGUF/resolve/main/Qwen4-Aoi-35B-A3B-DYN-IQ3.gguf
- Build DYN-Q4: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B-GGUF/resolve/main/Qwen4-Aoi-35B-A3B-DYN-Q4.gguf
- Build DYN-Q5: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B-GGUF/resolve/main/Qwen4-Aoi-35B-A3B-DYN-Q5.gguf
- Build Q8_0: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B-GGUF/resolve/main/Qwen4-Aoi-35B-A3B-Q8_0.gguf
- Proyector de vision: https://huggingface.co/Kandandan/Qwen4-Aoi-35B-A3B-GGUF/resolve/main/mmproj-Qwen4-Aoi-35B-A3B-bf16.gguf
