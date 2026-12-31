# mradermacher/Phos-M3-14B-base-GGUF

## Resumen

Phos-M3-14B-base-GGUF es la version cuantizada en formato GGUF del modelo PharosAIFactory/Phos-M3-14B-base, un modelo de lenguaje de aproximadamente 13.500 millones de parametros derivado de la familia Mistral y orientado a cobertura multilingue europea, con especial enfasis en griego moderno y griego antiguo. El trabajo de conversion y cuantizacion corre a cargo de mradermacher, que publica una bateria estatica de cuantizaciones GGUF disenadas para inferencia local mediante llama.cpp, Ollama y otros motores compatibles.

El modelo original ha sido entrenado mediante preentrenamiento continuado sobre decenas de lenguas europeas, lo que lo hace interesante para aplicaciones que necesitan cubrir idiomas infrarrepresentados en los modelos generalistas. Incluye una libreria de adaptador multimodal (`mmproj`) en formato GGUF, por lo que la version cuantizada tambien puede aprovechar el soporte de vision del modelo base cuando el runtime lo permita.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de escala 14B con modificador de contexto largo y cobertura de mas de 30 idiomas en hardware consumer, algo poco habitual en la familia de modelos multilingues abiertos. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales respecto al modelo base. No obstante, se trata de una version *base* sin instrucciones ni fine-tuning de alineacion, pensada como punto de partida para ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Mistral (decoder-only) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; supplements multimodales mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en, el, grc, bg, cs, da, de, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, be, ca, eu, gl, hy, hyw, is, la, mk, nb, nn, ru, sq, sr, tr, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones listas para llama.cpp); el modelo base original no se distribuye en este repositorio |

## Arquitectura y entrenamiento

La model card del modelo cuantizado no aporta detalles especificos sobre el entrenamiento del modelo base, pero las etiquetas indican que se trata de un transformer denso derivado de la familia Mistral, con un proceso de preentrenamiento continuado (continued-pretraining) sobre un corpus multilingue europeo que incluye variantes antiguas del griego. El numero de tokens de entrenamiento, la composicion exacta del corpus y si hubo etapas de RLHF, DPO o SFT no estan disponibles en la informacion proporcionada.

Esta cuantizacion concreta ha sido generada con cuantizacion estatica (quant_version: 2, output_tensor_quantised: 1) sobre los pesos convertidos directamente desde el checkpoint HF. Se incluyen dos ficheros `mmproj` (multi-modal projection) en Q8_0 y f16 para permitir el uso del modulo de vision del modelo base en runtimes compatibles como llama.cpp. No se han publicado cuantizaciones ponderadas con imatrix en el momento de redactar esta ficha, aunque el autor indica que pueden solicitarse via Community Discussion.

## Capacidades

- Generacion de texto autoregresiva en mas de 30 lenguas europeas, con cobertura especifica de griego moderno (el), griego antiguo (grc) y latin (la).
- Preentrenamiento base sin alignment: adecuado para completado de texto, escaneo y como base para fine-tuning.
- Soporte multimodal en potencia a traves del archivo `mmproj`, que permite procesar imagenes con runtimes compatibles (llama.cpp reciente, mmproj loader).
- Capacidad de continuacion de documentos largos (la longitud de contexto exacta no se documenta en la informacion disponible).
- Rendimiento esperado en tareas de generacion multilingue; el soporte de tool calling, agentes y modo razonamiento no puede confirmarse porque el modelo es de tipo base.
- Compatible con endpoints inference-style: etiqueta `endpoints_compatible` presente en el repositorio.

## Casos de uso

- Aplicaciones multilingues europeas: el modelo cubre practicamente todo el espectro linguistico europeo (incluyendo ca, eu, gl, ga, mt e idiomas balticos y eslavos), lo que lo hace util como base para plataformas de generacion de contenido en mercados que los modelos generalistas tratan mal.
- Procesamiento de textos clasicos griegos y latinos: la inclusion explicita de `grc` y `la` permite construir asistentes de traduccion, anotacion o generacion de glosas para fondos bibliograficos antiguos con un modelo autohospedado.
- Ajuste fino supervisado (SFT) en dominios especificos: al ser un modelo base, sirve como cimiento limpio sobre el que aplicar instrucciones o adaptadores LoRA para tareas concretas (por ejemplo, atencion al cliente en rumano o polaco).
- Investigacion en preentrenamiento continuado: util como referencia reproducible para estudiar el efecto de continuar el preentrenamiento de un 14B sobre lenguas infrarrepresentadas.
- Inferencia en local: las cuantizaciones Q4_K_M (8,3 GB) y Q5_K_M (9,7 GB) permiten ejecutar el modelo en un portatil con 12-16 GB de VRAM o RAM unificada, lo que encaja en escenarios de prototipado o educacion.
- Generacion de corpus sinteticos multilingues: el modelo puede producir datos de entrenamiento para modelos mas pequenos en idiomas como el griego moderno o el maltes.
- Integracion multimodal experimental: con el archivo `mmproj` es posible construir prototipos de descripcion de imagen en el idioma local del usuario sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo cuantizado no reporta metricas (MMLU, HumanEval, GSM8K, MMLU multilingue, etc.) y no aporta comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: los ficheros GGUF ocupados en disco van desde 5,3 GB (Q2_K) hasta 14,5 GB (Q8_0); a esos tamanos hay que sumar el buffer de KV cache, que crece con la longitud de contexto.
- Recomendacion orientativa por tamano:
  - Q2_K / Q3_K_M (5-7 GB): cabe en GTX 1660/3060 6-8 GB o Apple Silicon con 8-16 GB de RAM unificada.
  - Q4_K_S / Q4_K_M (8-9 GB): RTX 4060 Ti 16 GB, RTX 3080 10 GB, RTX 4090, o Mac M2/M3 con 16 GB o mas.
  - Q5_K_M / Q6_K (10-11 GB): RTX 4080/4090, A10, L4.
  - Q8_0 (14,5 GB) y f16: A100 40/80 GB, H100, RTX 4090 24 GB con margen.
- Cabe en GPU consumer: si, en tarjetas con 10-24 GB segun cuantizacion (ver fila anterior).
- Opciones de despliegue compatibles: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (importando GGUF via plugins o convirtiendo a otro formato), y la libreria original `transformers` para los pesos no cuantizados del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Aviso adicional: los ficheros `mmproj` (0,6-1,0 GB) solo son necesarios si se quiere la funcionalidad multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phos-M3-14B-base-GGUF | 13,5 B | no disponible | Apache 2.0 | GGUF (esta repo) | Multilingue europeo, incluye grc y la |
| Mistral-7B-v0.3 (referencia de la familia) | 7,2 B | 32 k | Apache 2.0 | GGUF, safetensors | Menor tamano, sin cobertura especifica de griego antiguo |
| Qwen2.5-14B (multilingue general) | 14,7 B | 128 k | Apache 2.0 | GGUF, safetensors | Cobertura asiatica, no europea antigua |
| EuroLLM-9B | ~9 B | 4 k | Apache 2.0 | safetensors, GGUF | Multilingue europeo, sin griego antiguo |

Nota: los datos de contexto y cobertura de los modelos comparativos no provienen de la informacion proporcionada y pueden variar con actualizaciones del autor; consultar las model cards originales.

## Limitaciones y advertencias

- Modelo base sin alineacion: produce texto plausible, pero puede desviarse en instrucciones; no es adecuado para use cases instructivos sin fine-tuning posterior.
- Riesgo de alucinacion elevado en generacion libre, especialmente en lenguas con menos datos de entrenamiento (por ejemplo, maltés, georgiano antiguo o armenio occidental).
- La longitud de contexto no se documenta en la informacion disponible; asumir los 32 k habituales de la familia Mistral sin confirmacion puede provocar errores en despliegues de contexto largo.
- Sesgos linguisticos probables hacia los idiomas con mas corpus en el preentrenamiento continuado (ingles, aleman, frances) frente a los de menor peso (catalan, euskera, gallego, maltés, greco antiguo).
- Aunque la licencia es Apache 2.0, la responsabilidad sobre el uso de los pesos queda del lado del usuario; verificar cumplimiento del modelo base original.
- Las cuantizaciones Q2_K y Q3_K_S sacrifican calidad; para produccion se recomienda Q4_K_M o superior, y validar con muestras propias antes de desplegar.
- El repositorio no incluye cuantizaciones ponderadas con imatrix (peso ajustado por importancia); el autor sugiere solicitarlas via discusion comunitaria.
- No se dispone de informacion sobre soporte oficial de tool calling, function calling ni modo razonamiento; no asumirlos sin validacion empirica.

## Enlaces

- Repositorio principal: https://huggingface.co/mradermacher/Phos-M3-14B-base-GGUF
- Modelo base: https://huggingface.co/PharosAIFactory/Phos-M3-14B-base
- Pagina de overview con lista de descargas: https://hf.tst.eu/model#Phos-M3-14B-base-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Discusion sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa responsable de la cuantizacion: https://www.nethype.de/
