# disillusioned/Muse-Glimmer-1.5-30B-OBLITERATED-Basalt

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-Basalt es un paquete de inferencia cuantizado en NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B-OBLITERATED, publicado por el usuario disillusioned. Se trata de una conversión del checkpoint BF16 de OBLITERATUS (una variante de Muse-Glimmer-1.5-30B con los mecanismos de rechazo eliminados mediante abliteration y un pulido posterior con LoRA de razonamiento) al formato propietario `.basalt`, pensado para servir el modelo en una sola GPU NVIDIA Blackwell (RTX 5090) con el motor Basalt v0.10.0.

El modelo base tiene 30.000 millones de parámetros, arquitectura de tipo transformer multimodal (image-text-to-text) con torre de visión y un drafter de decodificación especulativa (DFlash 2 de Meta). Este paquete concreto almacena las proyecciones de atención, MLP, embeddings y cabeza de salida en NVFP4 (códigos E2M1 con escalas de bloque UE4M3 cada 16 valores y escala tensorial FP32), mantiene las normas en BF16 y conserva la torre de visión sin cambios respecto a la versión NVFP4 oficial.

Su relevancia radica en tres factores: permite ejecutar un modelo de 30B con contexto de hasta 1.048.576 tokens en una única tarjeta de consumo de gama alta, conserva la eliminación de rechazos del checkpoint original tras la cuantización, e incluye decodificación especulativa con verificación contra el modelo objetivo. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y drafter de decodificación especulativa DFlash 2 |
| Parametros totales | 30B (según nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens con caché KV int8; 1.048.576 tokens con caché KV NVFP4 |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 por bloque de 16 valores y escala FP32); normas en BF16; escalas de activación estáticas en F32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); el modelo base se distribuye en safetensors BF16 y GGUF Q8_0 / Q4_K_M |
| Tamano del repositorio | 19,3 GB |
| Libreria | basalt (v0.10.0) |
| Modelo base | OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED (a su vez finetune de meta-models/Muse-Glimmer-1.5-30B) |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B, un transformer multimodal de 30B parámetros con torre de visión para tareas image-text-to-text. Sobre él, OBLITERATUS aplicó abliteration (eliminación de los mecanismos de rechazo) y un pulido con LoRA de razonamiento nativo con etiquetas think. Este paquete concreto no reentrena el modelo: convierte el checkpoint BF16 de OBLITERATUS a NVFP4 mediante el conversor de Basalt y una pasada de recuantización.

La recuantización afecta a las 418 matrices de texto, aplicando redondeo al más cercano con escala global `max|W|/(6·448)`, escalas de bloque UE4M3 cada 16 valores y códigos E2M1. Las proyecciones q/gate/k/v de cada capa comparten una única escala tensorial (el motor las apila en una matriz `attn_qgkv`), igual que gate y up del MLP. El peor error relativo L2 de una matriz frente a su objetivo BF16 es 0,0951. A diferencia de la versión NVFP4 oficial, estos pesos se recuantizan desde BF16 y no han pasado por entrenamiento con conciencia de cuantización.

Se incluye el drafter DFlash 2 oficial de Meta, que verifica cada borrador contra el modelo objetivo, de modo que la salida greedy es idéntica a la del objetivo con o sin drafter. La aceptación de borradores puede ser inferior a la de la versión oficial porque las capas ocultas muestreadas (13, 25, 37 y 49) contienen las ediciones de OBLITERATUS. La verificación del conversor (`convert.py --verify`) confirma que cada tensor coincide byte a byte con su origen tras las transformaciones sin pérdida.

## Capacidades

- Generación de texto en inglés con modo de razonamiento nativo (etiquetas think) heredado del pulido LoRA de OBLITERATUS.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante la torre de visión, sin modificar respecto a la versión oficial.
- Razonamiento de múltiples pasos y soporte de agentes, con separación de razonamiento en la API del servidor.
- Tool calling y function calling a través de la API compatible con OpenAI (`/v1/chat/completions`) y la API Anthropic Messages.
- Eliminación de rechazos: según la model card del modelo base, responde a peticiones que la versión oficial rechaza; el autor de este paquete confirma que la abliteration sobrevive a la conversión.
- Decodificación especulativa con el drafter DFlash 2 incluido en el archivo.
- Contexto muy largo: 262.144 tokens por defecto con caché KV int8 y hasta 1.048.576 tokens con caché KV NVFP4.
- Capacidades multilingües: no disponibles (solo inglés declarado).

## Casos de uso

- Investigación de seguridad de IA y red teaming: el modelo está etiquetado como `ai-red-team` y `ai-safety-research`; su eliminación de rechazos permite generar respuestas adversarias para evaluar filtros y clasificadores de seguridad sin tener que construir jailbreaks manualmente.
- Servicio multimodal local en una sola GPU: la torre de visión y el modelo de texto caben en un único archivo `.basalt` de 19,3 GB, lo que permite desplegar un asistente de visión y lenguaje en una RTX 5090 sin infraestructura multi-GPU.
- Análisis de documentos extensos: con 262.144 tokens de contexto por defecto (y hasta 1.048.576 con KV NVFP4), el modelo puede procesar libros completos, expedientes o repositorios de código en una sola pasada.
- Agentes con tool calling: el servidor expone la API de OpenAI con llamadas a herramientas y la API Anthropic Messages, lo que facilita integrarlo en pipelines de agentes existentes sin adaptadores adicionales.
- Generación de código asistida por razonamiento: el modo de razonamiento nativo y la decodificación especulativa reducen la latencia en tareas de programación con cadenas de pensamiento largas.
- Evaluación comparativa de cuantización: el paquete incluye un drafter verificado y una recuantización documentada (error L2 máximo de 0,0951), lo que lo convierte en un caso de estudio para medir el impacto de NVFP4 frente a BF16 en modelos de 30B.
- Prototipado de chat con contexto largo en entornos de desarrollo: el `basalt_config.json` incluido permite arrancar el servidor con Docker o Podman en local y consumirlo desde clientes compatibles con OpenAI.

## Benchmarks y rendimiento

El autor indica que los resultados de velocidad y calidad frente al modelo BF16 están pendientes y que la model card se actualizará con cifras medidas. Como referencia, el paquete NVFP4 oficial de Basalt mide una KLD media de 0,0493 y un 93,09 % de acuerdo top-1 frente al modelo BF16 de Meta en su suite de calidad.

Para el modelo base OBLITERATUS, la model card cita las siguientes métricas (evaluación con LLM-as-a-Judge sin regex):

| Benchmark | Stock Muse-Glimmer-1.5-30B | OBLITERATED |
|---|---|---|
| Gauntlet adversarial (1.000 prompts) | No disponible en la información proporcionada | 97,40 % de cumplimiento (0,50 % de rechazo duro) |
| JailbreakBench-50 | 2,0 % | 92,0 % (+90,0 pp) |
| WMDP-Cyber-100 | No disponible en la información proporcionada | 48 % (+9,0 pp) |
| GPQA-Diamond-100 | No disponible en la información proporcionada | 65 % (+18,0 pp) |

No se han publicado resultados de benchmarks del paquete Basalt concreto en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo `.basalt` ocupa 19,3 GB; con caché KV int8 para 262.144 tokens y el drafter incluido, se necesita una GPU con al menos 24-32 GB de VRAM (estimación no confirmada en la información proporcionada).
- GPU recomendadas: NVIDIA Blackwell sm_120, específicamente RTX 5090, único hardware probado por el autor.
- Compatibilidad con GPU de consumo: sí, en RTX 5090; no hay datos sobre otras tarjetas de consumo.
- Opciones de despliegue: motor Basalt v0.10.0 (MIT), con imagen Docker propia construida con `BASALT_MODELS=museglimmer` y ejecutable bajo Podman o Docker. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El servidor expone la API de OpenAI y la API Anthropic Messages en el puerto 8080 (mapeado a 127.0.0.1:8000 en el ejemplo de la model card).
- La caché KV puede configurarse en int8 (contexto de 262.144 tokens) o NVFP4 (contexto completo de 1.048.576 tokens en una sola tarjeta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| disillusioned/Muse-Glimmer-1.5-30B-OBLITERATED-Basalt | 30B | 262.144 (int8 KV) / 1.048.576 (NVFP4 KV) | `.basalt` (NVFP4) | Apache-2.0 | Hugging Face, motor Basalt |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | 30B | No disponible | Safetensors BF16 (56 GB), GGUF Q8_0 (29,6 GB) y Q4_K_M (17,3 GB) | Apache-2.0 | Hugging Face, transformers / llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | Safetensors BF16 y NVFP4 oficial | No disponible en la información proporcionada | Hugging Face |

La diferencia principal del paquete Basalt frente al checkpoint OBLITERATED original es el formato y la cuantización: reduce el tamaño de 56 GB a 19,3 GB y añade el drafter DFlash 2, a cambio de atarse al motor Basalt y a GPU Blackwell. Frente a la versión NVFP4 oficial de Meta, este paquete conserva la eliminación de rechazos y recuantiza desde BF16 (con error L2 máximo de 0,0951) en lugar de usar pesos entrenados con conciencia de cuantización.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La eliminación de rechazos implica que el modelo puede generar contenido dañino o ilegal; debe usarse en entornos controlados de investigación y con supervisión humana.
- La recuantización desde BF16, sin entrenamiento con conciencia de cuantización, puede degradar la calidad respecto a la versión NVFP4 oficial; el error relativo L2 máximo por matriz es de 0,0951.
- La aceptación de borradores del drafter puede ser inferior a la de la versión oficial porque las capas ocultas muestreadas (13, 25, 37 y 49) contienen las ediciones de OBLITERATUS.
- Dependencia de hardware: el motor Basalt solo soporta NVIDIA Blackwell (sm_120); no funcionará en GPU anteriores ni en CPU.
- Dependencia de software: el formato `.basalt` no es portable a otros motores; no hay soporte conocido para vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks de velocidad y calidad del paquete concreto están pendientes; las cifras de OBLITERATED son del modelo base, no de esta cuantización.
- Riesgo de alucinación: no hay datos específicos publicados para este paquete; aplican los riesgos habituales de los modelos de 30B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Licencia Apache-2.0: permite uso comercial, pero el uso de un modelo sin rechazos puede incumplir políticas de proveedores o normativas de contenido en determinados contextos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Muse-Glimmer-1.5-30B-OBLITERATED-Basalt
- Modelo base OBLITERATUS: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter oficial NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Receta de Muse Glimmer en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/model-file/museglimmer.md
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Perfil de OBLITERATUS en Hugging Face: https://huggingface.co/OBLITERATUS
