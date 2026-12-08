# mradermacher/Qwopus3.5-9B-Coder-Flash-v2-i1-GGUF

## Resumen

Qwopus3.5-9B-Coder-Flash-v2-i1-GGUF es una distribucion de cuantizaciones GGUF (con y sin imatrix) del modelo Jackrong/Qwopus3.5-9B-Coder-Flash-v2, un modelo de ~9.200 millones de parametros orientado a generacion de codigo, razonamiento y uso de herramientas, construido sobre la familia Qwen 3.5 y publicado bajo licencia Apache 2.0. El trabajo de cuantizacion lo realiza mradermacher, un perfil habitual en la comunidad de modelos GGUF, que ofrece variantes desde IQ1_S (3,3 GB) hasta Q6_K (7,7 GB) para facilitar la inferencia local en hardware modesto.

El modelo base incorpora etiquetas que indican capacidades multimodales (vision), modo de razonamiento, soporte de tool calling y de agentes, ademas de un proceso de RL y tecnicas como MTP (multi-token prediction). Segun la model card, el modelo base deriva de un merge de LoRA sobre la arquitectura Qwen 3.5, lo que sugiere un ajuste fino orientado a tareas de codigo y flujos agenticos.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 9B con capacidades de codigo, razonamiento y vision en GPUs de consumo, gracias a las cuantizaciones de 4 a 6 bits que caben en tarjetas de 8-12 GB de VRAM. El repositorio acumula mas de 7.400 descargas, lo que refleja interes practico en la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag `qwen3_5`); multimodal con vision |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_0, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien hay cuantizaciones estaticas en el repo hermano |
| Idiomas soportados | en, zh, ko, ja, ru, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de la familia Qwen 3.5, un transformer denso de aproximadamente 9,2B parametros. Las etiquetas de la model card indican que se ha construido mediante `merged-lora` sobre un modelo Qwen 3.5, y que incorpora tecnicas de `rl` (reinforcement learning) y `mtp` (multi-token prediction). Tambien se etiqueta como `vision` y `multimodal`, lo que implica que el modelo base incluye un codificador visual y es capaz de procesar imagenes ademas de texto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso exacto de alineacion (RLHF/DPO). La model card del repositorio de cuantizacion no incluye estos datos; habria que consultar el repositorio del modelo base (Jackrong/Qwopus3.5-9B-Coder-Flash-v2) para obtenerlos. El autor de las cuantizaciones, mradermacher, ha generado los ficheros con imatrix (importancia matrix) para mejorar la calidad de las cuantizaciones de baja precision, siguiendo su flujo habitual de conversion a GGUF.

## Capacidades

- Generacion de codigo: el modelo esta etiquetado como `code-generation` y ajustado especificamente para tareas de programacion.
- Razonamiento: soporta modo de razonamiento (etiquetas think), segun la etiqueta `reasoning`.
- Uso de herramientas (tool calling / function calling): etiqueta `tool-use`.
- Flujos agenticos: etiqueta `agent`, orientado a razonamiento multi-paso.
- Vision y multimodalidad: etiqueta `vision` y `multimodal`; los ficheros mmproj (si existen) estarian en el repositorio de cuantizaciones estaticas.
- Multilingue: soporta en, zh, ko, ja, ru y es.
- Inferencia local: optimizado para despliegue en hardware de consumo mediante GGUF.

## Casos de uso

- Asistente de programacion en local: con cuantizaciones Q4_K_M (6,0 GB) o Q5_K_M (6,9 GB), el modelo cabe en GPUs de 8-12 GB y puede usarse como autocompletado y generacion de codigo en editores como VS Code mediante extensiones compatibles con llama.cpp u Ollama.
- Revision de codigo automatizada: el modo de razonamiento y el soporte de tool calling permiten integrar el modelo en pipelines de CI/CD para analizar diffs, detectar patrones problematicos y sugerir correcciones.
- Agentes de desarrollo multi-paso: la etiqueta `agent` y el soporte de function calling lo hacen adecuado para orquestar tareas como ejecutar tests, leer ficheros y proponer parches en un bucle controlado.
- Analisis de capturas y diagramas: gracias a la capacidad de vision, puede interpretar mockups de interfaz o diagramas de arquitectura y generar codigo o documentacion a partir de ellos.
- Atencion al cliente tecnica multilingue: con soporte para es, en, zh, ko, ja y ru, puede gestionar consultas en varios idiomas en un mismo despliegue.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ2/IQ3 (3,6-4,8 GB) permiten ejecutar el modelo en CPU con llama.cpp, util para pruebas de concepto y entornos de desarrollo con recursos limitados.
- Generacion de documentacion tecnica: puede redactar docstrings, READMEs y explicaciones de codigo a partir del contexto del repositorio, aprovechando su entrenamiento en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - i1-IQ1_S: ~3,3 GB
  - i1-IQ2_M: ~4,1 GB
  - i1-IQ3_S: ~4,8 GB
  - i1-Q4_K_M: ~6,0 GB (recomendado por el autor como "fast, recommended")
  - i1-Q4_K_S: ~5,6 GB (descrito como "optimal size/speed/quality")
  - i1-Q5_K_M: ~6,9 GB
  - i1-Q6_K: ~7,7 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; en el segmento profesional, A100 o H100 para mayor throughput y contexto.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ2/IQ3, y con holgura en 12 GB con Q4_K_M o Q5_K_M. Para vision hay que sumar los ficheros mmproj del repositorio estatico.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwopus3.5-9B-Coder-Flash-v2-i1-GGUF (este) | ~9,2B | no disponible | Apache 2.0 | GGUF | Cuantizaciones imatrix, vision, tool use |
| Qwen2.5-Coder-7B (referencia de categoria) | 7,6B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo de codigo ampliamente usado; datos de contexto segun variante |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2,4B activos) | 128K | DeepSeek License | safetensors, GGUF | Mayor tamano, requiere mas VRAM |
| Codestral-22B | 22B | 32K | MNPL (no comercial) | safetensors, GGUF | Licencia restrictiva para uso comercial |

La comparacion con Qwen2.5-Coder-7B y DeepSeek-Coder-V2-Lite es orientativa: no se dispone de benchmarks del modelo Qwopus para establecer una comparacion cuantitativa fiable. La principal ventaja de este modelo frente a alternativas de mayor tamano es su equilibrio entre parametros (~9B) y capacidad multimodal, con licencia Apache 2.0 permisiva para uso comercial.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks que permitan validar el rendimiento real frente a modelos de referencia; la calidad debe evaluarse empiricamente antes de usarlo en produccion.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "very low quality".
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede inventar APIs o funciones inexistentes.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificarla en el repositorio del modelo base antes de disenar flujos con contexto largo.
- El soporte de vision depende de disponer de los ficheros mmproj del repositorio estatico; no estan incluidos en este repositorio de cuantizaciones imatrix.
- Aunque la licencia Apache 2.0 permite uso comercial, deben respetarse las condiciones del modelo base y de los datos de entrenamiento originales.
- El modelo base es un merge de LoRA sobre Qwen 3.5; la calidad final depende de la del ajuste y del proceso de merge, que no esta documentado en detalle.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-Flash-v2-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-Flash-v2-GGUF
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwopus3.5-9B-Coder-Flash-v2-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
