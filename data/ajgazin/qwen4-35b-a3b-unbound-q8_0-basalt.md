# ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Q8_0-Basalt es un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B-Unbound v1.2 desarrollado por nokeep, una variante "uncensored" del Qwen4-35B-A3B de Qwen que elimina la capa de seguridad del modelo original. Este paquete concreto lo publica el usuario ajgazin como conversión no oficial, orientada al motor de inferencia Basalt sobre GPUs NVIDIA Blackwell.

El modelo es un transformer de tipo MoE (mixture of experts) con 35 mil millones de parámetros totales y 3 mil millones activos por token, lo que explica el sufijo A3B. Incluye capacidades multimodales (image-text-to-text) mediante una torre de visión en BF16, y en este empaquetado se incorpora el drafter DFlash 2 para decodificación especulativa, además de una tabla n-gram de 20,3 GiB asociada a mecanismos de engram.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización Q8_0 de un MoE grande con soporte de visión y decodificación especulativa en una sola GPU de consumo (RTX 5090, 32 GB); por otro, advierte de que el modelo base ha sido deliberadamente descensurado, lo que tiene implicaciones directas para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión; hyper-connections; tabla n-gram (engram); drafter DFlash 2 |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | 81.920 tokens configurados en el ejemplo de ejecución (`--max-context 81920`) |
| Tipos de cuantizacion | Q8_0 en expertos enrutados, proyecciones densas y tabla n-gram; BF16 en torre de visión y proyecciones de hyper-connection (con copias de 8 bits); Q8_0 en proyecciones del drafter |
| Idiomas soportados | Inglés (`en`) declarado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (61.719.010.853 bytes, 57,48 GiB); origen GGUF Q8_0 + mmproj BF16 |
| Tamano del repo | 61,7 GB |
| Hardware requerido | NVIDIA Blackwell (`sm_120`), Basalt 0.7.2 o superior |
| Checksum | sha256 `690fa9e787bb9bd50e425760dbb93b620c4f780c91f93c7832e82cebaea7444f` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE): 35B parámetros totales con 3B activos por token. La model card del empaquetado no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, ni confirma si hubo fases de RLHF o DPO. Lo que sí documenta es la estructura del pack: secciones separadas para texto (expertos, denso, tabla n-gram), hyper-connections, visión, drafter DFlash 2, tokenizer y plantilla de chat.

La innovación técnica más destacable de este empaquetado es la integración de tres mecanismos: (1) una tabla n-gram (engram) de 20,3 GiB en Q8_0 que se lee bajo demanda desde disco o se carga entera en RAM con `--ple-io ram`; (2) hyper-connections con 303 proyecciones ensanchadas de Q8_0 a BF16 mediante `--compat-bf16`; y (3) decodificación especulativa con el drafter DFlash 2, incluido en el pack. La verificación `convert.py --verify` reporta 1.022 tensores sin diferencias respecto al GGUF de origen. No se incluye la capa MTP del GGUF original, por lo que `--drafter mtp` no está disponible.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con torre de visión en BF16.
- Decodificación especulativa mediante drafter DFlash 2 integrado.
- Contexto largo: verificado con un prompt de 68k tokens en una RTX 5090.
- Modo "uncensored": el modelo sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.
- Soporte de tool calling: no probado según la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; solo se declara inglés.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE descensurado frente a su versión original, útil para analizar qué instrucciones acepta y cómo varía la distribución de respuestas.
- Evaluación de motores de inferencia: sirve como banco de pruebas para Basalt 0.7.2+ en Blackwell, midiendo el rendimiento de la decodificación especulativa con DFlash 2 y la gestión de expertos entre VRAM y RAM.
- Procesamiento de documentos con imagen y texto: la torre de visión permite extraer información de capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales, dentro de un contexto de hasta 80k tokens.
- Análisis de corpus largos en inglés: con 81.920 tokens de contexto configurados y verificación a 68k, es adecuado para resumir o extraer información de documentos extensos en una sola pasada.
- Desarrollo de prototipos de asistentes sin restricciones editoriales: en entornos controlados de investigación creativa o generación de contenido donde se requiere que el modelo no rechace peticiones por defecto.
- Despliegue en una sola GPU de consumo: con aproximadamente el 75 % de los expertos en la RTX 5090 y el resto en CPU desde RAM paginada, permite ejecutar un MoE de 35B en hardware de escritorio.
- Experimentación con cuantización Q8_0: útil para comparar la fidelidad de Q8_0 frente a BF16 en un MoE con visión, dado que el pack conserva los bytes del GGUF sin recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 57,48 GiB en disco; en una RTX 5090 (32 GB) caben aproximadamente el 75 % de los expertos, y el resto se ejecuta en CPU desde RAM paginada.
- GPU recomendadas: NVIDIA Blackwell con `sm_120`; probado únicamente en RTX 5090. No se ha probado en otras GPUs ni en configuraciones multi-GPU.
- RAM: 64 GB comprobados en Windows 11; con `--ple-io ram` la tabla n-gram de 20,3 GiB se carga entera en RAM y deja poco margen en una máquina de 64 GB.
- Cabe en GPU de consumo: sí, en RTX 5090 con descarga parcial de expertos a CPU; no se documenta su funcionamiento en GPUs de menor VRAM.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.2 o superior (`basalt serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput: no disponibles. Se advierte de que la salida greedy no se repite exactamente entre peticiones cuando algunos expertos se ejecutan en CPU, porque el motor mueve expertos entre tarjeta y RAM y los kernels de CPU redondean de forma distinta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Q8_0-Basalt (este) | 35B totales / 3B activos | 81.920 configurado | Sí | Apache 2.0 | `.basalt`, Basalt 0.7.2+, Blackwell | Descensurado, drafter DFlash 2, Q8_0 |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | no disponible | Sí | Apache 2.0 | GGUF / safetensors (no disponible) | Mismo modelo sin empaquetar; incluye capa MTP |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Sí | Apache 2.0 | no disponible | Con capa de seguridad; rechaza instrucciones dañinas |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Apache 2.0 | no disponible | Origen del drafter DFlash 2 incluido en este pack |

## Limitaciones y advertencias

- Modelo descensurado: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no incorpora capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Tool calling no probado; no se garantiza su funcionamiento en este empaquetado.
- No probado en más de una GPU ni en GPUs distintas de la RTX 5090.
- Sin drafter MTP: el conversor de GGUF de Basalt omite la capa next-n, por lo que `--drafter mtp` no está disponible.
- Determinismo limitado: cuando parte de los expertos se ejecuta en CPU, la salida greedy no se repite exactamente entre peticiones.
- Requiere hardware Blackwell (`sm_120`) y Basalt 0.7.2+; no es portable a otros motores sin reconversión.
- El archivo debe pasarse por ruta real, no por symlink, porque la caché de Hugging Face almacena los ficheros como enlaces simbólicos.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada al integrador toda la responsabilidad legal y ética sobre el contenido generado.
- Conversión no oficial, no afiliada a nokeep ni a Qwen; los cambios respecto al original se limitan a los descritos en las secciones de precisión y notas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUF de origen: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
