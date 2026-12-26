# mobilint/Tri-7B-aries-rc

## Resumen

Tri-7B-aries-rc es la compilación del modelo Tri-7B de Trillion Labs (checkpoint `94e2cc88`) para la NPU aries-rc de Mobilint, junto con los ficheros que carga su runtime. No es un modelo nuevo en sentido estricto: es una release de cuantización y despliegue hardware-specific publicada por Mobilint con licencia Apache 2.0, que conserva la licencia y atribución del modelo upstream.

El modelo resuelve el problema de ejecutar un LLM de aproximadamente 7 000 millones de parámetros en el acelerador aries-rc con pesos cuantizados a 4 y 8 bits y un grafo compilado (`decoder.mxq`) que el runtime qb de Mobilint consume directamente. Los metadatos del Hub reportan 525 336 576 parámetros en los pesos safetensors empaquetados, cifra que no refleja el tamaño real del modelo original sino el resultado de la cuantización.

Es relevante ahora porque muestra el patrón creciente de releases "vendor-compiled": el mismo checkpoint upstream se redistribuye en formatos propietarios optimizados para NPUs concretas, lo que obliga a los equipos de evaluación a distinguir entre capacidades del modelo y capacidades del runtime. La longitud máxima de secuencia configurada en esta compilación es de 1 024 tokens, con caché de hasta 16 384.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`mobilint-llama`, derivado de `trillionlabs/Tri-7B`) |
| Parámetros totales | No disponible en la model card; los metadatos del Hub reportan 525 336 576 en los tensores safetensors (tras cuantización). El modelo upstream se denomina Tri-7B (aproximadamente 7 000 millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | `maxSequenceLength`: 1 024; `maxCacheLength`: 16 384; `maxCoreDataLength`: 256 |
| Tipos de cuantización | Pesos: 4 bits en `ffn.down`, `ffn.gate`, `ffn.up`, `head`, `key`, `output`, `query`; 8 bits en `router` y `value`. Activaciones: 16 bits en `ffn.down`, `ffn.gate`, `ffn.up`, `output`; 8 bits en `head`, `key`, `query`, `router`, `value`. Sin overrides por capa |
| Idiomas soportados | Inglés (en), coreano (ko), japonés (ja) |
| Licencia | Apache 2.0 (heredada del modelo upstream, sin derechos adicionales) |
| Formato de pesos | Safetensors (`model.safetensors`) y artefacto compilado `decoder.mxq` para la NPU aries-rc |
| Variante de compilación | `aries-rc-all-nopair-rk` |
| Runtime | `transformers-mblt` 0.8.0, `vllm-mblt`, qb Runtime y driver compatibles con aries-rc |
| Modos de núcleo | `single`, `global4`, `global8` (por defecto `global8`) |
| Tamaño de chunk de prefill | `single`: 128; `global4`: 256; `global8`: 512 |
| Batch en runtime | 1 |
| Tamaño del repositorio | 7,5 GB |

## Arquitectura y entrenamiento

La model card de esta release no documenta el entrenamiento del modelo: no indica número de tokens, composición del dataset ni si hubo RLHF, DPO o ajuste por instrucciones. Lo único que se declara es la procedencia: el checkpoint upstream `trillionlabs/Tri-7B` en el commit `94e2cc881102428ab9be3df2366a09ac928c2c82`, del proveedor Trillion Labs.

El contenedor técnico sí está descrito con detalle. El fichero `proxy_llama.py` y la etiqueta `mobilint-llama` indican una implementación tipo Llama ejecutada mediante código remoto (`trust_remote_code=True`). Sobre el grafo original se aplica una cuantización asimétrica por proyección con anchos de 4 y 8 bits para pesos y de 8 y 16 bits para activaciones, y se compila en el binario `decoder.mxq` (5 438 225 555 bytes) para tres modos de núcleo. El modo de núcleo se selecciona en `config.json` al cargar y determina el tamaño de chunk de prefill, de 128 a 512 tokens. No hay información sobre innovaciones del modelo base como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, con plantilla de chat propia (`chat_template.jinja`) y tokens especiales definidos.
- Razonamiento y generación de código no documentados explícitamente en la model card; cabe esperar lo que ofrezca el modelo upstream, pero esta release no lo declara.
- Multilingüe limitado a inglés, coreano y japonés.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No hay capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) mencionadas.
- Ejecución restringida: solo funciona en una NPU Mobilint aries-rc con qb Runtime y driver compatibles.

## Casos de uso

- Evaluación comparativa de cuantización: ejecutar `mobilint/Tri-7B-aries-rc` frente al checkpoint original de Trillion Labs para medir la pérdida de calidad introducida por la cuantización mixta 4/8 bits en las mismas tareas.
- Asistente conversacional en coreano, japonés e inglés: el modelo cubre los tres idiomas y ofrece una plantilla de chat lista para usar, adecuado para turnos cortos dentro del límite de 1 024 tokens por secuencia.
- Clasificación y extracción de información en lotes de documentos cortos: con batch de 1 y secuencias de hasta 1 024 tokens, encaja en pipelines donde cada documento se procesa de forma secuencial en el dispositivo.
- Prototipado sobre hardware dedicado: validar la integración de `transformers-mblt` y `vllm-mblt` antes de pasar a producción en NPUs aries-rc, usando los modos `single`, `global4` y `global8` para ajustar equilibrio entre paralelismo y uso de memoria.
- Despliegue en el borde con requisitos de consumo: al ser una compilación para NPU, sirve para escenarios donde no hay GPU y se dispone de un acelerador aries-rc.
- Generación de texto asistida en aplicaciones de terceros que ya dependen de `trust_remote_code`, mediante la API estándar de `AutoModelForCausalLM` de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Tampoco se publican latencias ni throughput medidos para los modos `single`, `global4` o `global8`.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint aries-rc. No se indica compatibilidad con GPU, CPU ni Apple Silicon.
- VRAM estimada: no aplica; el artefacto principal es `decoder.mxq` (5,06 GiB) y se ejecuta en la memoria de la NPU, cuya capacidad no se especifica.
- GPU recomendadas: no disponible; el modelo no está pensado para ejecutarse en GPU.
- Cabe en GPU de consumo: no, según la documentación disponible el runtime exige la NPU aries-rc.
- Despliegue: `transformers-mblt` 0.8.0 con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`, o `vllm-mblt` con `LLM(model=..., trust_remote_code=True)`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato operativo es el batch size en runtime de 1 y los tamaños de chunk de prefill (128, 256 o 512 tokens según el modo de núcleo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución | Rendimiento publicado |
|---|---|---|---|---|---|
| mobilint/Tri-7B-aries-rc | No declarados en la model card (Hub: 525 336 576 tensores cuantizados) | 1 024 tokens de secuencia, 16 384 de caché | Apache 2.0 | Solo NPU Mobilint aries-rc | No disponible |
| trillionlabs/Tri-7B (upstream) | Aproximadamente 7 000 millones (por el nombre; no detallado aquí) | No disponible | Apache 2.0 | No disponible | No disponible |
| Otros modelos basados en Llama de 7 000 millones cuantizados a 4 bits | No disponible | No disponible | Variable | GPU consumer y servidor | No disponible en esta información |

La comparación es limitada porque la información disponible solo detalla este repositorio y la referencia al checkpoint upstream. No se dispone de las especificaciones del modelo base ni de terceros comparables en los datos proporcionados.

## Limitaciones y advertencias

- Acoplamiento total al hardware: el modelo solo se ejecuta en una NPU Mobilint aries-rc con qb Runtime y driver compatibles. No es portable a GPU sin volver al checkpoint upstream.
- Requiere `trust_remote_code=True` y código propio del repositorio (`proxy_llama.py`), lo que implica ejecutar código de terceros.
- La longitud máxima de secuencia configurada es de 1 024 tokens, muy inferior a la de modelos de 7 000 millones contemporáneos; la caché de 16 384 no debe interpretarse como ventana de contexto efectiva sin verificación.
- Batch en runtime de 1: el throughput agregado estará limitado salvo que el servidor exponga paralelismo a nivel de petición.
- Idiomas limitados a inglés, coreano y japonés. No se documenta soporte de español.
- Riesgo de alucinación y sesgos no evaluados: no hay benchmarks ni sección de limitaciones en la model card.
- Cuantización agresiva (4 bits en la mayoría de proyecciones, incluidas `query`, `key` y `head`, y 8 bits en `router` y `value`): no se documenta la degradación que produce frente al modelo original.
- Licencia Apache 2.0 heredada del modelo base, sin derechos adicionales; hay que revisar la model card upstream para condiciones de uso y atribución completas.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta: no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Tri-7B-aries-rc
- Modelo upstream: https://huggingface.co/trillionlabs/Tri-7B
- Commit exacto del checkpoint base: https://huggingface.co/trillionlabs/Tri-7B/tree/94e2cc881102428ab9be3df2366a09ac928c2c82
- Licencia Apache 2.0: https://apache.org/licenses/LICENSE-2.0
- Ficheros destacados del repositorio: `decoder.mxq`, `model.safetensors`, `proxy_llama.py`, `chat_template.jinja`, `HF_RUNTIME_MANIFEST.json`, `config.json`
