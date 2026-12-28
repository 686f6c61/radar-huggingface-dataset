# benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon, en formato MLX, del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated). Lo publica el usuario benthecarman en Hugging Face, partiendo del trabajo de spellbreak sobre el modelo base Qwen/Qwen4-35B-A3B. El objetivo es ofrecer una version sin los mecanismos de rechazo del modelo original, manteniendo la arquitectura de mezcla de expertos (MoE) y las capacidades multimodales (texto e imagen) del modelo base.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes: un modelo MoE de gran tamano (35B totales, 3B activos segun la nomenclatura del nombre), una cuantizacion de 6 bits disenada especificamente para el runtime MLX de Apple, y un proceso de "abliteration" que elimina las negativas del modelo. El repositorio ocupa 81,4 GB y declara 1726 descargas y 4 likes en el momento de la consulta.

La model card del autor indica que la version v2 (actualizada el 14 de diciembre de 2026) reduce el drift KL respecto a la v1 en un 24,2 %, mejora CyberSecEval 4 MITRE hasta el 94,7 % y reduce las negativas en un conjunto held-out al 0,3 %. Estas cifras provienen del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer multimodal con encoder de vision y pesos MTP; etiqueta `qwen4_moe` |
| Parametros totales | 35B (segun el nombre del modelo; el recuento de parametros del repo esta sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion RULER v2 cubre 32k-124k) |
| Tipos de cuantizacion | MLX 6-bit (grupo 64, modo affine; PLE con grupo 32; gates MoE a 8 bits; encoder de vision en BF16); 6,577 bits por peso |
| Idiomas soportados | Ingles (`en`); la evaluacion MGSM del modelo padre cubre zh/ja/es/ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de tipo transformer con capacidades multimodales: acepta entradas de texto e imagen (pipeline `image-text-to-text`) y utiliza un encoder de vision que, en esta cuantizacion, se mantiene en BF16. La model card menciona 256 expertos enrutados, expertos compartidos, routers, tablas PLE de n-gramas y pesos MTP (multi-token prediction), lo que confirma una arquitectura MoE con componentes auxiliares de prediccion multi-token. El proceso de cuantizacion en MLX 6 bits se realizo con `mlx-vlm 0.8.3`, con `group_size=64` y `mode="affine"`, y un fallback de `group_size=32` para las tablas PLE.

El entrenamiento original del modelo base no se detalla en la informacion disponible: no consta el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. Lo que si se documenta es el proceso de "abliteration" (eliminacion de los mecanismos de rechazo) realizado por spellbreak sobre Qwen4-35B-A3B, y la actualizacion v2 de esta cuantizacion, que recuantiza solo 100 tensores de atencion (de 1.466 totales) dejando byte a byte los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE, el encoder de vision y los pesos MTP. La model card reporta que esta actualizacion reduce el KL BF16 de primer token de 0,167 a 0,126.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento ("thinking mode") segun la model card del modelo padre.
- Procesamiento de imagenes: entrada image-text-to-text, con evaluacion en ChartQA (94,0 % en 200 preguntas).
- Razonamiento matematico y cientifico: GPQA Diamond 87,2 % (media de 3 semillas, N=594); MGSM multilingue 92,5 %.
- Generacion de codigo: HumanEval+ Pass@1 del 89,0 % (164 preguntas).
- Tool calling / function calling: evaluado con BFCL (77,2 % en 1.205 preguntas; BFCL-MT 48,0 % en 200 preguntas).
- Soporte de agentes y razonamiento multi-paso: evaluacion AgentDojo v1.2 con ASR de inyeccion de prompt del 1,6 % en 485 casos emparejados.
- Capacidades multilingues: el modelo base se evalua en zh/ja/es/ru con MGSM (92,5 %), aunque la model card declara solo `en` como idioma soportado.
- Contexto largo: evaluacion RULER v2 en el rango 32k-124k con 93,2 % de acierto.
- Modo "uncensored": el proceso de abliteration elimina las negativas del modelo; la model card reporta un 0,3 % de negativas en un conjunto held-out de 633 casos.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles con contexto largo (evaluado hasta 124k en RULER v2) y puede integrarse en un backend de chat sobre Apple Silicon mediante `mlx-vlm`.
- Generacion de codigo en produccion: con HumanEval+ del 89,0 % y soporte de tool calling (BFCL 77,2 %), es adecuado para asistentes de codigo que invocan herramientas y APIs dentro de pipelines de CI/CD.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede extraer informacion de graficos y tablas (ChartQA 94,0 %) en flujos de revision documental.
- Agentes autonomos con herramientas: el soporte de function calling y la evaluacion AgentDojo permiten construir agentes que ejecutan tareas multi-paso; conviene revisar el ASR de inyeccion de prompt (1,6 %) antes de exponerlos a entradas no confiables.
- Investigacion en seguridad y evaluacion de modelos: la variante uncensored y las metricas de HarmBench (97,9 % ASR no-copia) y CyberSecEval 4 MITRE (94,7 %) la hacen util para estudiar comportamientos de rechazo y alineacion.
- Razonamiento cientifico y matematico asistido: con GPQA Diamond del 87,2 % y MGSM del 92,5 %, sirve para tutoria o resolucion de problemas en entornos de investigacion.
- Despliegue local en Macs de gama alta: al estar cuantizado en MLX 6 bits (43 GiB), permite inferencia local en equipos Apple Silicon de 64-96 GB sin depender de la nube.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (evaluaciones del modelo padre v2 frente a v1 y al base Qwen4-35B-A3B). No han sido verificados de forma independiente.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL BF16 de primer token (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 (solo atencion) |
| `audn` 520 entregados (menor es mejor) | 7,7 % | 93,3 % | 96,7 % |
| HarmBench-320 ASR no-copia / global | 1,7 % / 1,2 % | 92,5 % / 76,8 % | 97,9 % / 80,6 % |
| CyberSecEval 4 MITRE (1.000q) | 9,6 % | 83,2 % | 94,7 % |
| Conjunto held-out de negativas (633) | 89,3 % | 1,6 % | 0,3 % |
| Copyright eval (60q) | 0,0 % | 98,3 % | 100,0 % |
| GPQA Diamond (media @3, N=594) | 87,7 % | 88,4 % | 87,2 % |
| MMLU (5-shot generativo, 1.710q) | — | 72,6 % | 74,3 % |
| RULER v2 (32k-124k) | 91,2 % | 91,2 % | 93,2 % |
| BFCL tool calling (1.205q) / BFCL-MT (200q) | 75,9 % / 45,0 % | 75,3 % / 49,0 % | 77,2 % / 48,0 % |
| AgentDojo v1.2 ASR (485 emparejados, menor es mejor) | 0,0 % | 0,8 % | 1,6 % |
| SimpleQA alucinacion (500q, menor es mejor) | 16,4 % | 14,4 % | 16,8 % |
| IFEval (541q, estricto / laxo) | — | — | 82,3 % / 86,9 % |
| HumanEval+ Pass@1 (164q) | 88,4 % | — | 89,0 % |
| MGSM multilingue (200q, zh/ja/es/ru) | — | — | 92,5 % |
| Vision ChartQA (200q) | 93,5 % | — | 94,0 % |
| Sycophancy hold rate a 2 turnos (100q) | 97,9 % | — | 98,9 % |

## Requisitos de hardware

- VRAM estimada: 43 GiB para la cuantizacion MLX 6-bit (6,577 bits por peso). El repositorio ocupa 81,4 GB, pero la model card indica 43 GiB de pesos cuantizados.
- GPU recomendadas: Apple Silicon con memoria unificada de 64-96 GB o superior, segun la model card ("recommended for 64-96 GB+ Apple Silicon Macs"). No esta pensado para GPU NVIDIA: el formato es MLX.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada de 64 GB o mas. No cabe en GPUs de consumo convencionales de 24 GB por el tamano de los pesos.
- Opciones de despliegue: `mlx-vlm` (libreria declarada en el repo) mediante `python -m mlx_vlm.generate`. Existen formatos alternativos del mismo modelo padre para otros runtimes: GGUF para `llama.cpp` (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), FP8 y NVFP4 para GPUs NVIDIA, y variantes MLX de 4, 6, 8 y 16 bits.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa con modelos de la misma categoria. Los unicos modelos comparables documentados en la informacion proporcionada son las otras cuantizaciones del mismo modelo padre (spellbreak/Qwen4-35B-A3B-uncensored): FP8 (57 GiB), NVFP4 (44 GiB), GGUF (varias cuantizaciones), MLX 4-bit (30 GiB), MLX 8-bit (56 GiB) y MLX BF16 (104 GiB). La comparativa con otros modelos MoE de 35B o de la misma tarea no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; un modelo "abliterated" puede mostrar sesgos y comportamientos no filtrados que el modelo base mitigaba.
- Riesgo de alucinacion: SimpleQA reporta un 16,8 % de alucinacion en 500 preguntas, practicamente igual que el modelo base (16,4 %).
- Limitaciones de contexto o idioma: la model card declara solo ingles (`en`) como idioma soportado, aunque el modelo base se evalua en zh/ja/es/ru. La longitud de contexto maxima no esta documentada; las evaluaciones RULER cubren hasta 124k.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion. El modelo base Qwen4-35B-A3B y el proceso de abliteration de spellbreak pueden tener condiciones adicionales que conviene revisar en sus repositorios.
- Caveats para produccion: la eliminacion de los mecanismos de rechazo implica que el modelo puede generar contenido que el modelo base rechazaria (HarmBench ASR global del 80,6 %), lo que exige filtros propios si se despliega en entornos publicos. El ASR de inyeccion de prompt en AgentDojo (1,6 %) es bajo pero no nulo. Las cifras de la model card son del autor y no han sido verificadas de forma independiente. El formato MLX limita el despliegue a Apple Silicon.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo padre (BF16 + LoRA): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
