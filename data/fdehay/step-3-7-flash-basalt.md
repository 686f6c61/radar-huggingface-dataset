# fdehay/Step-3.7-Flash-Basalt

## Resumen

Step-3.7-Flash-Basalt es un empaquetado en formato Basalt del modelo Step-3.7-Flash de StepFun, publicado por el usuario fdehay. Se trata de una conversión del GGUF oficial Q3_K_M (cuantización K-quant de 3 bits) a un contenedor propietario del motor Basalt, que conserva los blobs K-quant nativos: 42 capas MoE con expertos enrutados en Q3_K/Q4_K y el resto de componentes no-expertos en sus cuantizaciones originales. El objetivo es ofrecer una ruta de inferencia alternativa para el modelo base sobre hardware de consumo, en concreto una tarjeta Blackwell (sm_120) o un reparto de capas entre dos GPUs.

El modelo subyacente es un transformer de 45 capas con mezcla de expertos: 288 expertos enrutados con 8 activos por token más un experto compartido, 12 capas de atención completa y 33 de ventana deslizante, y una ventana de contexto entrenada de 262.144 tokens. El pack incluye además los sidecars MTP/NextN y Step3VL, aunque el autor advierte que no se ejecutan: no hay decodificación especulativa ni entrada de imagen en tiempo de ejecución.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización agresiva (Q3_K_M) con una evaluación de calidad frente al BF16 de referencia, publicada con intervalos de confianza bootstrap; por otro, ilustra un ecosistema incipiente de motores alternativos (Basalt) que compiten con llama.cpp para servir modelos MoE grandes con expertos en RAM del host y una caché LRU en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 45 capas (12 de atencion completa, 33 de ventana deslizante) |
| Parametros totales | no disponible (repo de 6,6 GB en Q3_K_M) |
| Parametros activos | 288 expertos enrutados, 8 activos por token + 1 experto compartido |
| Longitud de contexto | 262.144 tokens (contexto entrenado del modelo base) |
| Tipos de cuantizacion | Q3_K_M (expertos enrutados Q3_K/Q4_K; no-expertos en K-quant segun original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (pack propietario con blobs GGUF K-quant); referencia BF16 en `.kld` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Step-3.7-Flash de StepFun: un transformer de 45 capas que combina 12 capas de atención completa con 33 capas de ventana deslizante, y una capa MoE con 288 expertos enrutados de los que se activan 8 por token, más un experto compartido. El contexto entrenado es de 262.144 tokens. Esta ficha no dispone de información sobre el número total de parámetros, el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original; esos datos deben consultarse en la model card de stepfun-ai/Step-3.7-Flash.

La contribución de este repositorio no es el entrenamiento sino la conversión y el empaquetado: se parte del GGUF oficial Q3_K_M de tres shards y del sidecar mmproj F16, y se genera un pack Basalt que conserva los blobs K-quant sin recuantizar. El pack incluye los sidecars MTP (Q8_0) y de visión almacenados íntegros como `mtp/gguf` y `vision/mmproj`, pero el motor no los ejecuta, por lo que no hay decodificación especulativa ni procesamiento de imágenes. El motor Basalt implementa un renderizador ChatML con controles de razonamiento y tool calling en streaming, y una ruta de matvec con cuantización de activaciones que forma parte de la diferencia medida frente al BF16.

## Capacidades

- Generación de texto y razonamiento: el modelo base está etiquetado como `reasoning` y el renderizador ChatML de Basalt expone controles de razonamiento.
- Tool calling / function calling: soportado por el motor con llamadas en streaming.
- Razonamiento multi-paso y uso como agente: la etiqueta `tool-calling` y el contexto de 262.144 tokens permiten cadenas de herramientas y contexto largo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el sidecar Step3VL está presente en el pack pero no se ejecuta; no hay entrada de imagen en runtime.
- Decodificación especulativa: el sidecar MTP/NextN está almacenado pero no se ejecuta.
- Modo thinking: no se detalla en la información disponible más allá de los controles de razonamiento del renderizador.

## Casos de uso

- Evaluación de cuantizaciones agresivas: el repositorio incluye una puerta de calidad reproducible (`tools/ppl_gate.py`) con PPL y KLD frente a BF16, útil para investigadores que quieran medir el coste de Q3_K_M antes de adoptarlo en producción.
- Servicio de un MoE grande en hardware de consumo: con los expertos enrutados (84 GiB) en RAM del host y una caché LRU en VRAM, el pack permite ejecutar el modelo en una tarjeta Blackwell de 16 GB o en un reparto de dos tarjetas, un escenario inviable con carga completa en VRAM.
- Asistentes con contexto largo: la ventana de 262.144 tokens permite resumir o consultar documentos extensos y conversaciones multi-turno sin truncar.
- Pipelines de agentes con herramientas: el tool calling en streaming del renderizador ChatML encaja en orquestadores que necesitan invocar APIs externas y encadenar pasos de razonamiento.
- Experimentación con motores alternativos: sirve para comparar el rendimiento de Basalt frente a llama.cpp (fork step3.7) sobre el mismo modelo y cuantización.
- Reproducción de benchmarks de cuantización: los artefactos `quality/` (filas, log del motor, intervalos bootstrap) permiten auditar la metodología y replicar la medición en otro hardware.
- Despliegue en entornos con licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin las restricciones de licencias copyleft.

## Benchmarks y rendimiento

Los únicos datos publicados son la puerta de calidad frente al BF16 de referencia (Wikitext-2, 100 chunks de 512 tokens, posiciones 256-510, ventanas teacher-forced de tres, RTX 5070 Ti a 300 W, 25.500 filas puntuadas):

| Metrica | Valor |
|---|---|
| PPL del pack | 2,0004 +/- 0,0184 |
| PPL del BF16 base | 1,6432 +/- 0,0129 |
| Ratio de PPL | 1,2174, IC 95% bootstrap [1,1974, 1,2387] |
| KLD media (base a pack) | 0,22872, IC 95% [0,21224, 0,24523] |
| KLD mediana / p99 / max | 0,02205 / 2,4961 / 10,4256 |
| Coincidencia top-1 | 87,10%, IC 95% [86,16%, 88,02%] |
| Cambio absoluto medio del log-prob top-1 base | 0,28826 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que la diferencia incluye tanto la cuantización Q3_K_M como la ruta de matvec con activaciones cuantizadas de Basalt, y no constituye una afirmación de equivalencia con BF16.

## Requisitos de hardware

- VRAM: el pack ocupa 6,6 GB en el repositorio, pero la sección de expertos enrutados (84 GiB) reside en RAM del host con caché LRU en VRAM; se midió con una tarjeta de 16 GB.
- GPU recomendadas: una tarjeta Blackwell (sm_120) o un reparto de capas entre dos GPUs; la medición de calidad se hizo en una RTX 5070 Ti a 300 W.
- GPU de consumo: sí cabe en una tarjeta de 16 GB gracias al offload de expertos a RAM; se requiere RAM del host suficiente para los 84 GiB de expertos enrutados.
- Opciones de despliegue: motor Basalt (rama `step35` del repositorio jesdga95/basalt); la referencia BF16 se generó con el fork step3.7 de llama.cpp (commit `8f34864`). No se documenta soporte en vLLM, TGI, Ollama ni llama.cpp para el pack Basalt.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Step-3.7-Flash-Basalt (este) | MoE 288 expertos, 8 activos | 262.144 | Q3_K_M | Apache-2.0 | Basalt |
| stepfun-ai/Step-3.7-Flash (base) | MoE 288 expertos, 8 activos | 262.144 | BF16 | Apache-2.0 | safetensors/GGUF |
| stepfun-ai/Step-3.7-Flash-GGUF (oficial) | MoE 288 expertos, 8 activos | 262.144 | Q3_K_M y otras | Apache-2.0 | GGUF |
| llama.cpp step3.7 fork (referencia) | mismo modelo base | 262.144 | BF16 | Apache-2.0 (motor) | GGUF |

La comparativa relevante es frente al GGUF oficial Q3_K_M y al BF16: el pack Basalt ofrece la misma cuantización con un motor distinto y una calidad medida (ratio de PPL 1,2174, top-1 87,10%). No se dispone de datos para comparar con modelos de otros fabricantes de tamaño o categoría similares.

## Limitaciones y advertencias

- El pack `.basalt` se sube por separado; el repositorio contiene actualmente la referencia BF16 en KLD y los resultados de la puerta de calidad, no necesariamente el artefacto listo para ejecutar.
- La cuantización Q3_K_M introduce una degradación medible: ratio de PPL 1,2174 y coincidencia top-1 del 87,10% frente a BF16; el p99 de KLD (2,4961) y el máximo (10,4256) indican colas de divergencia en algunos tokens.
- La diferencia de calidad incluye la ruta de matvec con activaciones cuantizadas del motor Basalt, no solo la cuantización de pesos; no debe interpretarse como equivalencia con BF16.
- Los sidecars MTP y de visión están almacenados pero no se ejecutan: sin decodificación especulativa y sin entrada de imagen.
- Requiere RAM del host para los 84 GiB de expertos enrutados; no es un despliegue puramente en VRAM.
- El motor Basalt es un proyecto incipiente (rama `step35`); no hay evidencia de soporte en vLLM, TGI u Ollama.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse sobre el modelo base.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de producción.
- Licencia Apache-2.0 heredada del modelo fuente; el pack se deriva de los GGUF publicados por StepFun.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fdehay/Step-3.7-Flash-Basalt
- Modelo base: https://huggingface.co/stepfun-ai/Step-3.7-Flash
- GGUF oficial: https://huggingface.co/stepfun-ai/Step-3.7-Flash-GGUF
- Motor Basalt (rama `step35`): https://github.com/jesdga95/basalt
- Artefactos de calidad: carpeta `quality/` del repositorio
- Referencia BF16 KLD: `step35-bf16-base.kld` (6.574.104.820 bytes, sha256 `35e570748aeda3c8253353dda8d5596616bde1c532905873781afd03f08a085f`)
- SHA-256 del pack: `4108fd2f751f37c1d418001ea50925548b86ebc8568ae338d00ed65a8b5856e3`
