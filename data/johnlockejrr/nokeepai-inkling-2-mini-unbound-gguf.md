# johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-GGUF

## Resumen

nokeepai-Inkling-2-Mini-Unbound-GGUF es una cuantizacion en formato GGUF del modelo nokeepai/Inkling-2-Mini-Unbound, un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts) y vision integrada. El trabajo de cuantizacion lo publica el usuario johnlockejrr, que mantiene un catalogo de mas de 100 modelos gratuitos para la comunidad, y esta orientado especificamente al ecosistema AMD Loom sobre hardware Strix Halo (gfx1151) de AMD. El modelo base procede de thinkingmachines/Inkling-2-Mini y la variante Unbound anade un ajuste orientado a reducir el filtrado (uncensored).

El modelo cuenta con 26.070.390.272 parametros totales (aproximadamente 26 mil millones) y una ventana de contexto que no se detalla en la informacion disponible. La publicacion incluye un checkpoint de texto MoE de unos 16,4 GiB en cuantizacion UD-Q4_K_XL mas un proyector de vision F16 de unos 610 MiB, lo que permite ejecutar tanto generacion de texto como tareas de imagen-texto en el mismo paquete.

Su relevancia actual radica en que demuestra el despliegue de un MoE multimodal de ~26B en hardware consumer de AMD mediante el runtime Loom, con una mezcla de cuantizaciones (NVFP4 en expertos, Q8_0 en atencion y capas superiores, F32/BF16 en routers y tensores de control de bucle). La licencia Apache 2.0 facilita su uso comercial, si bien el etiquetado "uncensored" exige precauciones adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision integrada; metadatos de arquitectura `inkling2_loop` |
| Parametros totales | 26.070.390.272 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Q8_0 en atencion/embeddings/salida, NVFP4 en expertos de capas 0-19, Q8_0 en expertos de capas 20-23, F32/BF16 en normas, routers y controladores de bucle); proyector de vision en F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint de texto + `mmproj-F16.gguf` para vision) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `inkling2_loop`, exportada mediante el `convert_hf_to_gguf` de Strix. Se trata de un transformer con mezcla de expertos (MoE) y vision integrada, dado que el pipeline es image-text-to-text y el paquete incluye un proyector de vision compartido en F16. El diseno de cuantizacion refleja una estructura por capas: los expertos de las capas 0 a 19 se almacenan en NVFP4 con escalas en F32 (escalas a uno, de modo que las escalas de bloque portan la magnitud), mientras que los expertos de las capas 20 a 23 se mantienen en Q8_0, replicando la division del tensor set UD de referencia. Las normas, routers, controladores de bucle y queries se conservan en F32/BF16 para preservar estabilidad numerica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La variante Unbound sugiere un ajuste posterior orientado a reducir el rechazo de peticiones, pero los detalles de ese proceso no estan documentados en la informacion proporcionada. Los tensores de vision y MTP del repositorio HF no se incluyen en el GGUF de texto; para vision debe usarse el `mmproj-F16.gguf` junto con la tarjeta Loom de vision complementaria.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector de vision F16.
- Razonamiento de tipo MoE con enrutamiento por expertos.
- Soporte de cuantizacion NVFP4 y Q8_0 para despliegue en hardware AMD.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- Variante "uncensored" (Unbound) que reduce el filtrado de respuestas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el modelo esta empaquetado especificamente para el runtime Loom en gfx1151, de modo que un equipo con APU Strix Halo puede servir un MoE multimodal de ~26B sin GPU dedicada, usando `loom-serve` con `--pool_backing=fixed`.
- Analisis de imagenes en local: con el proyector `mmproj-F16.gguf` y la tarjeta Loom de vision, se pueden procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas textuales sin salir del equipo.
- Prototipado de asistentes conversacionales: la naturaleza conversacional y el contexto multi-turno permiten construir chatbots de uso interno que se ejecutan en hardware consumer AMD, con coste marginal cero por token.
- Investigacion sobre cuantizacion NVFP4: el layout mixto (NVFP4 + Q8_0 + F32) sirve como banco de pruebas para medir el impacto de la cuantizacion en capas de expertos frente a capas de atencion.
- Evaluacion de modelos "uncensored": util para estudiar el comportamiento de modelos con filtrado reducido en entornos controlados de investigacion, comparandolo con el modelo base alineado.
- Despliegue de endpoints compatibles: el tag `endpoints_compatible` permite integrar el modelo en infraestructuras de serving que hablen el protocolo estandar, util para pruebas de integracion en pipelines internos.
- Generacion de codigo y matematicas: no hay evidencia en la informacion disponible de que el modelo destaque en estas tareas; se recomienda validar antes de usarlo en produccion para esos fines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de texto ocupa unos 16,4 GiB y el proyector de vision unos 610 MiB; se necesita al menos ~17 GiB de memoria unificada o VRAM para cargar ambos, mas overhead del runtime.
- Hardware objetivo: AMD Strix Halo (gfx1151), es decir, APUs con memoria unificada; el paquete esta disenado y validado para ese entorno.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 o RTX 4090; el formato NVFP4 y el runtime Loom son especificos del ecosistema AMD descrito.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo con memoria unificada suficiente; no se confirma en GPUs consumer NVIDIA.
- Opciones de despliegue: runtime Loom (`loom-fetch`, `loom-serve`) con `--device=amdgpu://` y `--pool_backing=fixed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokeepai-Inkling-2-Mini-Unbound-GGUF (este) | ~26B | no disponible | Si (mmproj F16) | Apache 2.0 | GGUF para Loom/AMD |
| nokeepai/Inkling-2-Mini-Unbound (base) | ~26B | no disponible | Si | Apache 2.0 | Pesos HF originales |
| thinkingmachines/Inkling-2-Mini (upstream) | no disponible | no disponible | Si | no disponible | HF |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- La variante "Unbound/uncensored" reduce el filtrado, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o danino; requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- La cuantizacion NVFP4 en expertos puede degradar la calidad respecto al modelo base en precision completa; no se han publicado metricas de degradacion.
- El paquete esta optimizado para AMD Strix Halo y el runtime Loom; no se garantiza su funcionamiento en otros backends o GPUs.
- Los tensores de vision no estan integrados en el GGUF de texto: es imprescindible descargar y usar el `mmproj-F16.gguf` y la tarjeta Loom de vision complementaria para tareas multimodales.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo "uncensored" puede conllevar riesgos reputacionales y legales que conviene evaluar con asesoria juridica.
- No hay informacion sobre la longitud de contexto, lo que impide planificar cargas con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tarjeta Loom de vision: https://huggingface.co/johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-vision-loom
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
