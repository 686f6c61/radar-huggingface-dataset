# liruilong/qwen38-flash-next-open-weights

## Resumen

Qwen3.8-Flash-Next-open-weights es una redistribución comunitaria de los pesos abliterated (sin filtros de rechazo) del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario liruilong en Hugging Face y ModelScope. No es un lanzamiento oficial de Qwen: se trata de un volcado en BF16 de los pesos de huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated, sin cuantización, destilación ni conversión de formato, acompañado de un parche de compatibilidad para vLLM-Ascend y un script de despliegue.

El modelo subyacente es un transformer MoE multimodal (texto e imagen) de 125.000 millones de parámetros totales con 6.000 millones activos por token, 48 capas y 512 expertos (10 activados por token), más 51.000 millones de parámetros de n-gram PLE (Engram). Su contexto nativo es de 262.144 tokens, aunque la única configuración verificada por el autor limita el despliegue a 131.072 tokens sobre 8 aceleradores Ascend 910B2.

Su relevancia es acotada pero específica: cubre el nicho de despliegue de un MoE multimodal de gran escala en hardware Ascend con vLLM-Ascend, y sirve como referencia para investigación en alineación y seguridad, dado que el proceso de abliteration reduce drásticamente los filtros de rechazo. El repositorio pesa 25,7 GB en disco, pero los safetensors declarados suman 359.999.963.128 bytes (aproximadamente 335,28 GiB) en 131 shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (MoE multimodal texto + vision) |
| Parametros totales | 125B (125.000 millones); 51B adicionales de n-gram PLE (Engram) |
| Parametros activos | 6B (10 de 512 expertos por token) |
| Longitud de contexto | 262.144 tokens nativos; 131.072 tokens verificados en despliegue |
| Tipos de cuantizacion | No disponible (solo BF16; el autor no publica versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | safetensors (131 shards, BF16), con config.json, tokenizer, chat template y preprocesadores multimodales |

Datos adicionales de estructura: 48 capas, 512 expertos con 10 activos por token, 1.658 entradas en el weight_map, 131/131 shards presentes y sin truncar, y coincidencia exacta entre bytes declarados en el índice y bytes reales de los tensores (359.999.963.128 B).

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal de la familia Qwen4Exp (`Qwen4ExpForConditionalGeneration`), con 48 capas, 512 expertos y enrutamiento que activa 10 expertos por token, lo que da una ratio de activación de 6B sobre 125B. Incorpora un módulo Engram de n-gram PLE con 51B de parámetros, que en el despliegue verificado se descarga a CPU mediante `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`. El pipeline declarado es `image-text-to-text`, es decir, acepta entradas de texto e imagen y genera texto.

No hay información sobre el entrenamiento del modelo base en la documentación proporcionada: no se indican número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. Lo único documentado es el proceso de derivación: los pesos provienen de `huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated` y se republican tal cual, mediante hardlink al directorio fuente del servidor, sin cuantización, destilación, conversión de formato ni reescritura de pesos. La única adición son dos archivos de despliegue: `deploy/qsa.py` (parche de compatibilidad QSA para Ascend) y `deploy/serve-example.sh` (ejemplo de arranque en 8 tarjetas), que no modifican los pesos.

Como innovaciones técnicas destacables del stack de despliegue: soporte de expert parallel (`--enable-expert-parallel`) junto a tensor parallel, modo de compilación con `cudagraph_mode: FULL_DECODE_ONLY`, parser de tool calling `qwen3_xml` y parser de razonamiento `qwen3`. El autor advierte que la configuración de rotary del modelo no cumple el umbral ABI del kernel fusionado QSA incluido en la imagen de vLLM-Ascend, por lo que el parche `deploy/qsa.py` es obligatorio; sin él, las peticiones fallan con `ValueError`.

## Capacidades

- Generación de texto multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Razonamiento multi-paso con modo de pensamiento: el servidor verificado habilita `--reasoning-parser qwen3`, lo que implica separación de contenido de razonamiento en la respuesta.
- Tool calling / function calling: soportado mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen3_xml`.
- Capacidades de agente: la combinación de tool calling, parser de razonamiento y contexto de 131K tokens verificados permite flujos multi-paso con historial largo.
- Contexto largo: 262.144 tokens nativos; 131.072 tokens verificados con 14 slots de concurrencia (1.835.008 tokens en vuelo, por debajo del límite de KV pool de aproximadamente 1,92M tokens de ese despliegue).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Eficiencia MoE: 6B parámetros activos por token sobre 125B totales, más 51B de Engram con offload a CPU.
- Comportamiento sin filtros de rechazo: los pesos son abliterated/uncensored, con la seguridad reducida de forma significativa según el propio autor.

## Casos de uso

- Investigación en alineación y seguridad: el modelo permite estudiar el efecto de la abliteration sobre tasas de rechazo, calidad de respuesta y comportamiento en dominios sensibles en entornos controlados. Es adecuado porque los pesos son un volcado directo de una versión abliterated, lo que facilita comparaciones reproducibles frente al modelo base.
- Despliegue en infraestructura Ascend: organizaciones con clústeres de 8× Ascend 910B2 pueden servir el modelo con vLLM-Ascend v0.32.0rc1 y el parche QSA incluido. Es el caso de uso mejor documentado, con comandos de arranque verificados y una configuración de concurrencia concreta (`--max-num-seqs 14`).
- Análisis de documentos e imágenes con contexto largo: con 131K tokens verificados y entrada multimodal, el modelo puede procesar lotes de imágenes y texto extenso en una sola petición, útil para extracción de información de informes, capturas o diagramas.
- Agentes con tool calling en pipelines internos: la combinación de `qwen3_xml` para tool calls y parser de razonamiento permite construir agentes que consultan APIs o bases de datos en varios pasos, con el historial completo dentro de la ventana de contexto.
- Generación de código asistida en entornos aislados: el modelo puede integrarse en flujos de revisión o generación de código en redes internas sin exposición pública, aprovechando el tool calling para invocar linters o ejecutores.
- Evaluación comparativa de MoE de gran escala: investigadores que necesiten medir rendimiento de un MoE 125B/6B activo con Engram y offload a CPU pueden usar esta release para estudiar latencia, throughput y consumo de memoria en hardware no NVIDIA.
- Prototipado de asistentes conversacionales sin censura en entornos de prueba: para experimentos de diálogo donde se requiera estudiar respuestas sin filtros, siempre en entornos autorizados y sin servicio público por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se realizaron evaluaciones independientes de rechazo con 200/800 prompts, ni mediciones de KL, perplejidad, precisión en conjuntos de negocio o calidad multi-turno. Tampoco se aportan cifras de MMLU, HumanEval, GSM8K ni similares.

El único dato de rendimiento publicado es de despliegue: sin `--enforce-eager`, el modo eager rinde aproximadamente 2,6 tok/s y el modo grafo aproximadamente 42 tok/s en la configuración verificada de 8× Ascend 910B2. El autor advierte que estos números provienen de registros de despliegue locales y no representan todos los hardware ni cargas.

## Requisitos de hardware

- VRAM/HBM para inferencia: los pesos en BF16 suman aproximadamente 335,28 GiB (359.999.963.128 bytes en 131 safetensors). Con tensor parallel de 8 sobre Ascend 910B2 de 64 GB HBM por tarjeta, el reparto de pesos es de aproximadamente 42 GiB por tarjeta, más KV cache y activaciones.
- GPU/acelerador recomendado: la única configuración verificada es 8× Ascend 910B2 (64 GB HBM cada una) con vLLM-Ascend v0.32.0rc1 y CANN 9.2.1.
- Cabe en GPU consumer: no. El tamaño en BF16 (aproximadamente 335 GiB) excede cualquier GPU consumer; no se publican versiones cuantizadas que pudieran reducir el requisito.
- Opciones de despliegue: vLLM-Ascend (verificado); el repositorio declara `library_name: vllm`. No hay documentación de despliegue con llama.cpp, Ollama, TGI ni vLLM sobre CUDA en la información proporcionada.
- Memoria de host: el Engram de 51B PLE se descarga a CPU con `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`, por lo que se requiere una cantidad considerable de RAM de host; el autor indica que no registró el pico exacto.
- Latencia y throughput: aproximadamente 42 tok/s en modo grafo y 2,6 tok/s en modo eager, en la configuración verificada de 8× 910B2.
- Concurrencia: `--max-num-seqs 14` con `--max-model-len 131072` y `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.95`.
- Requisito obligatorio: aplicar el parche `deploy/qsa.py` sobre `/vllm-workspace/vllm-ascend/vllm_ascend/models/qwen4_exp/qsa.py`; sin él, las peticiones fallan con `ValueError`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| liruilong/qwen38-flash-next-open-weights | 125B totales / 6B activos + 51B Engram | 262.144 nativos; 131.072 verificados | Qwen Community License 1.0 | Hugging Face y ModelScope; 0 descargas, 0 likes | Volcado BF16 de pesos abliterated; despliegue verificado solo en Ascend |
| Qwen/Qwen3.8-Flash-Next | 125B totales / 6B activos (según el autor) | 262.144 (según el autor) | Qwen Community License 1.0 | Modelo base referenciado; datos de descargas no disponibles | Modelo oficial con filtros de rechazo intactos |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | 125B totales / 6B activos (según el autor) | No disponible | No disponible | Origen de los pesos de esta release | Versión abliterated de referencia; sin cifras de rechazo verificables |

La comparativa se limita a estas tres entradas porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. No hay cifras de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al tratarse de pesos abliterated es esperable una reducción de la cautela en temas sensibles; el autor no aporta mediciones.
- Riesgo de alucinación: no se han publicado evaluaciones de precisión, perplejidad ni calidad multi-turno, por lo que el riesgo de alucinación no está cuantificado.
- Limitaciones de contexto: el contexto nativo es de 262.144 tokens, pero solo se ha verificado 131.072; el despliegue a 262K no se ha probado y el pico de memoria de host del offload de Engram no está registrado.
- Limitaciones de idioma: los idiomas soportados figuran como no disponibles; no hay evaluación multilingüe.
- Restricciones de licencia: Qwen Community License 1.0 permite uso, copia, modificación, distribución y despliegue, pero impone cláusulas separadas para uso comercial a gran escala, Model-as-a-Service y escenarios de AI Work Assistant. Es obligatorio revisar el archivo `LICENSE` del repositorio antes de cualquier uso comercial.
- Caveat de producción: el parche `deploy/qsa.py` es obligatorio y su compatibilidad con otras versiones de vLLM-Ascend debe confirmarse por separado; sin el parche, el servicio falla con `ValueError`.
- Caveat de producción: no hay versiones cuantizadas; el despliegue en BF16 exige aproximadamente 335 GiB de pesos más KV cache y RAM de host para el offload de Engram.
- Caveat de producción: el autor no realizó evaluación independiente de rechazo con 200/800 prompts y prohíbe explícitamente declarar porcentajes de rechazo o niveles de seguridad; solo puede afirmarse que los pesos son abliterated.
- Caveat de producción: no es un lanzamiento oficial de Qwen; es una redistribución comunitaria con 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción.
- Caveat de producción: el modelo puede generar contenido sensible, controvertido o inapropiado; el autor lo restringe a investigación autorizada de seguridad y alineación y a entornos experimentales controlados, y prohíbe su uso como servicio público por defecto o para fines ilegales.

## Enlaces

- Hugging Face: https://huggingface.co/liruilong/qwen38-flash-next-open-weights
- ModelScope: https://modelscope.cn/models/liruilongs/qwen38-flash-next-open-weights
- Modelo base: Qwen/Qwen3.8-Flash-Next (referenciado en el campo `base_model`; no se proporciona URL directa en la información disponible)
- Origen abliterated: huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Imagen de contenedor para despliegue: quay.nju.edu.cn/ascend/vllm-ascend:v0.32.0rc1 (referenciada en el comando de arranque)
- No se proporcionan enlaces a papers, blogs ni demos en la información disponible.
