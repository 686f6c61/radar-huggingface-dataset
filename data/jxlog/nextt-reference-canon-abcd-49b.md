# jxlog/nextt-reference-canon-abcd-49b

## Resumen

NextTransformer Standalone Canon layers A–D (`canon_abcd`) es un modelo de lenguaje de 1.357 millones de parametros (1,36B) desarrollado por el usuario jxlog dentro del proyecto NextTransformer. Se trata de una variante de referencia que aisla las capas Canon A–D sobre el armazon Dense de atencion completa de NextTransformer, entrenada bajo el protocolo congelado `nextt-reference-50b-v1` con 49.152 millones de tokens de entrada. El modelo emplea una arquitectura transformer causal con 23 capas, anchura de 1.536, 12 cabezas de atencion y FFN de 6.144.

La relevancia de este checkpoint es fundamentalmente experimental: sirve como referencia reproducible para medir el efecto de las capas Canon (convoluciones causales depthwise de 4 taps, cero inicializadas y sin sesgo) frente al ancla SSSL, con un incremento de FLOPs por token de solo el 0,225369%. El modelo reporta una BPB de validacion independiente de 0,661404 y un CORE-22 de 0,349347, lo que lo convierte en una pieza de comparacion util para investigadores que trabajen en arquitecturas hibridas con atencion y convoluciones locales.

No obstante, conviene subrayar que se trata de un modelo de investigacion con contexto limitado a 2.048 tokens, sin informacion publicada sobre idiomas soportados ni sobre pipeline de inferencia estandar, y con cero descargas en el momento de redactar esta ficha. Su valor esta en la trazabilidad del entrenamiento y en la reproducibilidad del protocolo, no en su uso como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (NextTransformer Dense shell) con atencion completa, value embeddings y capas Canon A–D (convoluciones causales depthwise de 4 taps) |
| Parametros totales | 1.357.082.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint en `model.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`) |

Otros datos tecnicos relevantes: 23 capas, anchura 1.536, 12 cabezas, FFN 6.144, vocabulario 32.768, 46.875 updates de entrenamiento, 49.152.000.000 tokens de entrenamiento, 4,682928 GFLOPs/token (+0,225369% frente al ancla SSSL), semilla 42, revision de ClimbMix fijada (`915333b4…`) y 138 convoluciones causales depthwise de 4 taps en posiciones Canon A–D.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NextTransformer en su variante Dense con atencion causal completa. La innovacion principal reside en las capas Canon A–D: 138 convoluciones causales depthwise de 4 taps, sin sesgo y con inicializacion a cero, intercaladas en cuatro posiciones del armazon. Esta combinacion de atencion global con convoluciones locales de corto alcance busca capturar dependencias locales sin renunciar al modelado de largo alcance, con un coste computacional adicional minimo (0,225369% de FLOPs por token respecto al ancla SSSL). El modelo incorpora tambien value embeddings, un mecanismo que en la literatura reciente se ha asociado a mejoras en el modelado de secuencias.

El entrenamiento se realizo bajo el protocolo congelado `nextt-reference-50b-v1`, con 49.152 millones de tokens, un vocabulario de 32.768 entradas y la revision de ClimbMix fijada por hash. Se ejecutaron 46.875 updates con semilla 42. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento; el checkpoint parece ser el resultado directo del preentrenamiento. La model card reporta BPB de validacion periodica (0,664166), BPB de validacion independiente (0,661404) y BPB de train independiente (0,663469), asi como CORE-22 con prompts completos (0,349347), lo que sugiere una evaluacion centrada en perplejidad y en el benchmark CORE-22 mas que en tareas generativas.

## Capacidades

- Generacion de texto autoregresiva basica, derivada del preentrenamiento sobre 49.152 millones de tokens.
- Modelado de lenguaje causal con ventana de contexto de 2.048 tokens.
- Razonamiento de corto alcance y completado de texto dentro de la ventana de contexto.
- Capacidad potencial de modelado local mejorado gracias a las convoluciones Canon en posiciones A–D.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en arquitecturas hibridas: el checkpoint sirve como referencia reproducible para medir el impacto de las capas Canon frente al ancla SSSL, gracias a la trazabilidad completa del protocolo y a los hashes SHA-256 publicados.
- Reproduccion de experimentos: investigadores pueden reentrenar o comparar variantes partiendo de la configuracion calibrada (`configs/others/canon_abcd.json`) y del checkpoint final en el update 46.875.
- Evaluacion de eficiencia computacional: el modelo permite cuantificar el coste real de anadir convoluciones locales en terminos de FLOPs por token (+0,225369%) y de BPB resultante.
- Estudio de tecnicas de inicializacion: las 138 convoluciones cero inicializadas permiten analizar el efecto de esta estrategia en el entrenamiento de modelos con atencion completa.
- Benchmarking de perplejidad y CORE-22: util para comparar recetas de entrenamiento sobre ClimbMix con vocabulario de 32.768.
- Base para fine-tuning experimental: al estar bajo licencia MIT y en formato PyTorch estandar, puede adaptarse a tareas concretas de investigacion, aunque su contexto de 2.048 tokens limita aplicaciones de documento largo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB validacion periodica final | 0,664166 |
| BPB validacion independiente final | 0,661404 |
| BPB train independiente final | 0,663469 |
| CORE-22 (prompts completos) | 0,349347 |
| FLOPs por token | 4,682928 GFLOPs (+0,225369% vs SSSL) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a metricas de perplejidad y al benchmark CORE-22 reportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,36B parametros, en FP16 se requieren aproximadamente 2,7 GB solo para pesos; en FP32, unos 5,4 GB. El repo ocupa 4,1 GB, coherente con un checkpoint en precision mixta o FP32.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas.
- Opciones de despliegue: al distribuirse solo como `model.pt` de PyTorch, requiere cargar el checkpoint con el codigo del proyecto NextTransformer (repositorio en GitHub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NextTransformer canon_abcd | 1,36B | 2.048 | MIT | PyTorch (`model.pt`) | Referencia experimental con capas Canon |
| Modelos de ~1,3B tipo GPT-2 XL / OPT-1.3B | ~1,3B | 1.024–2.048 | MIT / otras | safetensors, GGUF | Alternativas generalistas con ecosistema de despliegue amplio |
| Modelos de ~1,5B tipo Qwen2.5-1.5B | ~1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Contexto mucho mayor y soporte multilingue |

La comparacion directa con modelos de produccion de tamano similar es limitada: `canon_abcd` no reporta benchmarks estandar ni idiomas, y su ecosistema de despliegue es minimo. Su interes es experimental, no competitivo.

## Limitaciones y advertencias

- Modelo de investigacion sin pipeline de inferencia declarado; requiere el codigo del proyecto NextTransformer para cargar `model.pt`.
- Contexto muy limitado (2.048 tokens), insuficiente para la mayoria de aplicaciones de produccion con documentos largos o conversaciones extensas.
- No se especifican idiomas soportados; no hay evidencia de capacidades multilingues.
- No se documentan tecnicas de alineacion (RLHF/DPO); es esperable un comportamiento de completado de texto sin instrucciones.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Cero descargas y cero likes en el momento de la ficha: no hay comunidad ni validacion externa.
- Aunque la licencia MIT permite uso comercial, la ausencia de benchmarks estandar y de garantias de calidad desaconseja su uso en produccion sin evaluacion previa.
- El checkpoint esta atado a una revision concreta de ClimbMix y a un protocolo congelado; cambios en el entorno de entrenamiento pueden alterar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/jxlog/nextt-reference-canon-abcd-49b
- Repositorio NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Registro de la ejecucion: `results/runs/canon_abcd.json` (en el repositorio)
- Auditoria: `evidence/audits/canon_abcd.json` (en el repositorio)
- Prueba de coste: `evidence/costs/canon-abcd-20261122/` (en el repositorio)
- Notas de la ejecucion: `docs/src/content/docs/results/runs/canon_abcd.md` (en el repositorio)
