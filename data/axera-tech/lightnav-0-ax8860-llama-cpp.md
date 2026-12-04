# AXERA-TECH/LightNav-0-AX8860-llama.cpp

## Resumen

LightNav-0-AX8860-llama.cpp es un paquete de despliegue, publicado por AXERA-TECH, que permite ejecutar el modelo de navegación encarnada LightNav-0 sobre la NPU de cuatro núcleos del SoC Axera AX8860 mediante llama.cpp. LightNav-0 es un modelo visión-lenguaje construido sobre Qwen3-VL-4B (4.432.477.696 parámetros) que, dada una secuencia de imágenes en primera persona y una instrucción de navegación en lenguaje natural, emite un token de señalización y tres tokens de acción RVQ que un cliente auxiliar decodifica en diez waypoints.

El interés de este repositorio no reside en el modelo base, sino en el artefacto de inferencia: pesos en GGUF Q8_0 convertidos en carga a pesos de 8 bits (W8A16) para la NPU, un codificador visual compilado con pulsar2, kernels de prefill y decode, y un cliente de navegación que selecciona fotogramas con el esquema SlowFast oficial. Todo ello bajo licencia Apache 2.0 y con cifras de latencia medidas en placa real.

Es relevante ahora porque demuestra que un VLM de 4B con torre visual puede ejecutarse íntegramente en un SoC de borde con aceleración NPU, con latencias de 1,4 s en frío y 0,7 s con caché visual, lo que habilita robótica móvil de bajo consumo sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3-VL-4B (transformer denso con torre visual y deepstack en capas 5/11/17), empaquetado para llama.cpp sobre NPU AX8860 |
| Parametros totales | 4.432.477.696 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el benchmark usa `-c 512`; el servidor se lanza con `-np 1`) |
| Tipos de cuantizacion | GGUF Q8_0 en disco, convertido a pesos NPU de 8 bits (W8A16) en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`lightnav-0-q8_0.gguf`, `LightNav-0-MMPROJ-BF16.gguf`) más kernels `axmodel` propietarios del SDK |

## Arquitectura y entrenamiento

El modelo subyacente es LightNav-0, un VLM derivado de Qwen3-VL-4B orientado a navegación encarnada. La torre visual procesa tublets de dos fotogramas a resolución fija de 448×256 y expone salidas deepstack en las capas 5, 11 y 17, que se inyectan en el modelo lingüístico. La cabeza de salida produce un token de señalización (pointing token) y tres tokens de acción RVQ; un decodificador externo, con los codebooks incluidos en `action_tokenizer/`, los convierte en diez waypoints de navegación.

El paquete no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO): esa información no está disponible en el material proporcionado. La innovación técnica del repositorio es de despliegue: tres kernels `axmodel` de cuatro núcleos (codificador visual compilado con pulsar2, prefill y decode con cabeza de salida integrada), un servidor compatible con la API de OpenAI, caché visual para evitar recodificar tublets repetidos en bucles cerrados y un transporte por `/dev/shm` que reduce el cuerpo de la petición a unos 8 KB cuando cliente y servidor comparten host.

## Capacidades

- Navegación encarnada a partir de historial de fotogramas en primera persona y una instrucción en lenguaje natural, con salida de waypoints.
- Generación de tokens de acción RVQ decodificables a trayectorias de diez pasos.
- Descripción de imágenes y respuesta a preguntas visuales (el paquete incluye `llama-mtmd-cli` y el ejemplo `bus.jpg`).
- Finalización de texto y modo conversacional con plantilla de chat (`chat_template.jinja`).
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), lo que habilita integración con clientes existentes.
- Caché visual conmutable para acelerar peticiones repetidas en bucles de navegación cerrados.
- No se documentan en el material disponible capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Navegación de robots móviles en interiores: el modelo recibe 64 fotogramas de historia y una instrucción como "go to the doorway and stop in front of it", y devuelve diez waypoints que el cliente decodifica con los codebooks RVQ; encaja en plataformas de bajo consumo al ejecutarse en la NPU del AX8860.
- Bucle cerrado de navegación en tiempo real: al repetirse gran parte de los fotogramas entre pasos consecutivos, la caché visual reduce la latencia a unos 0,7 s por petición, suficiente para replanificación frecuente.
- Robótica de borde sin GPU: el paquete completo ocupa 8,9 GB y corre en un SoC con NPU de cuatro núcleos, lo que permite integrarlo en robots con presupuesto térmico y energético limitado.
- Descripción de escenas para asistencia: usando el servidor OpenAI-compatible con `llama-mtmd-cli`, se pueden enviar imágenes y obtener descripciones textuales para interfaces de accesibilidad o teleoperación.
- Prototipado de investigación en VLN: el cliente reproduce la selección de fotogramas oficial (SlowFast por niveles, tublets de dos fotogramas, marcas temporales relativas), lo que facilita comparar resultados con la inferencia de referencia en GPU.
- Validación de pipelines de cuantización en hardware propietario: con `bench.sh` y `llama-perplexity` se puede medir la degradación de Q8_0 frente a BF16 (perplejidad 11,72 ± 1,10 sobre `ppl_zh.txt`) antes de desplegar en producción.

## Benchmarks y rendimiento

Cifras medidas por el autor con `sh bench.sh` en una AX8860 (SDK V0.6.0), petición de 975 tokens, decodificación greedy y `cache_prompt:false`:

| Metrica | Valor |
|---|---|
| Petición de navegación de 64 fotogramas, en frío (sin caché visual) | 1,52 / 1,41 / 1,37 s |
| Misma petición repetida (caché visual activa) | 0,71 / 0,70 / 0,69 s |
| Salida de navegación (6 tokens) | ~31 tok/s |
| Decode de texto | ~34 tok/s |
| Carga del modelo (servidor con codificador visual) | ~21 s |
| Perplejidad (`ppl_zh.txt`, `-c 512`, 3 segmentos) | 11,72 ± 1,10 |
| Concordancia de tokens de acción con GPU BF16 (24 segmentos MuJoCo, 72 tokens) | 68/72 (94,4 %) |
| Similitud coseno del codificador visual frente a referencia BF16 | 0,9992 |

Los benchmarks oficiales de VLN-CE, ObjectNav y seguimiento no se han ejecutado sobre este paquete, según indica el propio autor.

## Requisitos de hardware

- Placa Axera AX8860 con runtime del SDK en `/opt/lib` (SDK V0.6.0); no es ejecutable en GPU ni CPU convencionales tal como se distribuye.
- NPU de cuatro núcleos ocupada al completo; el servidor se lanza con `-np 1`.
- Espacio en disco: 8,9 GB para el repositorio; pesos lingüísticos Q8_0 de 4,0 GB y grafo visual de 0,8 GB.
- Memoria: no se especifica el consumo de RAM del sistema; no disponible.
- Despliegue mediante los binarios incluidos (`llama-server`, `llama-completion`, `llama-mtmd-cli`, `llama-cli`, `llama-perplexity`, `llama-bench`) y los scripts `run.sh` y `bench.sh`.
- Cliente de navegación: requiere Python 3 y NumPy; `bench.sh` solo necesita `wget`.
- Throughput estimado: ~34 tok/s en decode de texto y ~31 tok/s en salida de navegación; latencia por petición de 64 fotogramas entre 0,69 s y 1,52 s según caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| LightNav-0-AX8860-llama.cpp | 4,43 B | no disponible | NPU AX8860 vía llama.cpp | Apache 2.0 | Paquete específico de hardware; 94,4 % de concordancia con BF16 en GPU |
| LightNav-0 (base, LightOriginsHQ) | 4,43 B (derivado de Qwen3-VL-4B) | no disponible | GPU (referencia BF16) | no disponible en la informacion | Modelo original de navegación encarnada |
| Qwen3-VL-4B | ~4 B | no disponible en la informacion | GPU, llama.cpp, vLLM | no disponible en la informacion | Modelo generalista del que deriva LightNav-0; sin cabeza de acciones RVQ |

No se dispone de datos de rendimiento comparables de otras alternativas de navegación encarnada en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware: requiere placa AX8860 y SDK V0.6.0; los binarios no son portables a otras plataformas.
- Los benchmarks oficiales de navegación (VLN-CE, ObjectNav, seguimiento) no se han ejecutado sobre este paquete, por lo que el rendimiento real en tareas estándar está sin validar.
- La torre visual trabaja a resolución fija de 448×256 en tublets de dos fotogramas; otras resoluciones se reescalan y las imágenes sueltas se duplican, lo que puede degradar la percepción en escenas de detalle fino.
- El modelo base no documenta composición del dataset ni proceso de alineación, lo que impide evaluar sesgos conocidos; no disponible.
- Riesgo de alucinación inherente a los VLM de 4B, especialmente en instrucciones ambiguas o escenas fuera de distribución; no hay métricas publicadas de fiabilidad en abierto.
- Idiomas soportados no documentados; la plantilla de chat y los ejemplos están en inglés y chino.
- La licencia Apache 2.0 cubre el paquete, pero los kernels `axmodel` dependen del SDK propietario de Axera, cuya redistribución y uso comercial se rigen por los términos del fabricante.
- El servidor ocupa los cuatro núcleos NPU con `-np 1`, lo que impide atender peticiones concurrentes en el mismo SoC.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/LightNav-0-AX8860-llama.cpp
- Modelo base: https://huggingface.co/LightOriginsHQ/LightNav-0
- Axera Semiconductor (sitio corporativo): https://axera-tech.com/en
- Producto Axera M57: https://www.axera-tech.com/en/product/2826.html
