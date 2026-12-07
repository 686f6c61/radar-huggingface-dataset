# Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-NVFP4-capy-flash es un artefacto listo para servir del modelo Qwen4-35B-A3B de Qwen (Alibaba), cuantizado a NVFP4 y empaquetado en el formato propietario `.ninfer` para el motor de inferencia capy-flash v0.17.0 o superior, desarrollado por el usuario Feyd89. No es un modelo nuevo: es una distribucion cuantizada del release BF16 oficial, pensada para ejecutar un modelo MoE de 35.000 millones de parametros (3.000 millones activos) en dos GPUs consumer de 16 GB en tensor paralelo, manteniendo todos los expertos enrutados en VRAM.

El artefacto integra decodificacion especulativa MTP, torre de vision y soporte de contexto de hasta 1.048.576 tokens con la KV cache en RAM (262.144 tokens en VRAM en el perfil por defecto). El peso total del repositorio es de 42,8 GB, distribuido en dos ficheros `.ninfer` mas un informe de conversion JSON.

Su relevancia practica es que demuestra que un MoE multimodal de esta escala puede desplegarse en hardware de gama alta consumer (dos RTX 5070 Ti) con una degradacion de calidad medida y acotada frente al BF16 original (KL media de 0,0245 y 95,3 % de coincidencia en el token top en texto generado), lo que lo convierte en una opcion atractiva para laboratorios y desarrolladores con presupuesto limitado de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet, hyper-connections, indexer y n-gram key/value projections), capa MTP y torre de vision |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 262.144 tokens en VRAM; hasta 1.048.576 tokens con KV cache en RAM |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos enrutados de texto), NVFP4 con activaciones de 4 bits (expertos MTP), Q8 grupos de 32 (atencion, DeltaNet, shared-expert, hyper-connection, indexer, n-gram KV, embeddings, torre de vision), Q6 grupos de 64 (cabeza de salida), FP8 E4M3 (tabla n-gram), BF16 (routers, gates, norms, convoluciones), FP32 (parametros de decay de DeltaNet) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto propietario de capy-flash), dos ficheros: `qwen4_35b_a3b_nvfp4_a16_vision.ninfer` y `.part-0001` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas de texto y 256 expertos enrutados por capa, complementado con una capa MTP (multi-token prediction) para decodificacion especulativa. Incorpora mecanismos hibridos poco habituales: Gated DeltaNet (una forma de atencion lineal con parametros de decay en FP32), hyper-connections, un indexer y proyecciones n-gram key/value, ademas de una torre de vision de profundidad 27 y anchura 1152 con merger a 2048 dimensiones. La tabla de embeddings n-gram contiene 160.003.584 filas de 128 dimensiones (20,8 GB en FP8 E4M3).

El proceso de cuantizacion parte del release BF16 oficial y aplica la receta `qwen3_8_flash_next_nvfp4_a16`, sin datos de calibracion para los expertos enrutados de texto (escalas derivadas solo de los pesos). La conversion de capas de texto y MTP tardo 26 minutos en un Ryzen 9 9900X; la torre de vision se convirtio por separado con la misma receta (Q8) y se anadio con `tools/capy_flash/add_vision.py`, que verifica los 1.863 objetos por SHA-256 y copia byte a byte los objetos de texto y MTP. No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno, con modo de razonamiento (thinking) activable.
- Codigo y matematicas: evaluado en subconjuntos de GSM8K y MMLU-Pro con razonamiento activado.
- Vision: pipeline `image-text-to-text`, con torre de vision integrada y hasta 4.096 tokens de vision por peticion (`--max-vision-tokens 4096`).
- Decodificacion especulativa MTP con 3 tokens de borrador, que acelera la generacion.
- Contexto largo: 262.144 tokens en VRAM y hasta 1.048.576 tokens con la KV cache en RAM.
- Soporte de endpoints compatibles con OpenAI y Anthropic (chat completions en el puerto 8080), lo que facilita la integracion con clientes existentes.
- Capacidades multilingues: no disponible (la model card menciona textos en ingles, italiano, codigo y matematicas en la evaluacion, pero no se declara una lista de idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo de razonamiento y el contexto largo lo permiten.

## Casos de uso

- Despliegue de un MoE de 35B en dos GPUs consumer: el artefacto esta disenado para dos tarjetas `sm_120` de 16 GB (probado en dos RTX 5070 Ti) en tensor paralelo, con 13.329 MiB por tarjeta, lo que permite montar un servidor de inferencia de gama alta sin GPUs de datacenter.
- Asistente conversacional con contexto muy largo: con 262.144 tokens en VRAM y hasta 1.048.576 con KV cache en RAM, puede mantener conversaciones o procesar documentos extensos (contratos, informes, bases de codigo) sin truncar.
- Analisis de documentos con imagenes: la torre de vision integrada permite responder preguntas sobre capturas, diagramas o paginas escaneadas, con un limite de 4.096 tokens de vision por peticion.
- Generacion de codigo y resolucion de problemas matematicos: el modelo rinde en GSM8K (0,932 en el subconjunto evaluado) y MMLU-Pro (0,697), adecuado para asistentes de programacion y tutoria matematica con razonamiento activado.
- Serving compatible con OpenAI y Anthropic: al exponer endpoints estandar, se puede conectar a herramientas existentes (clientes de chat, orquestadores de agentes, frameworks de evaluacion) sin adaptadores propietarios.
- Prototipado e investigacion con presupuesto ajustado: la licencia Apache 2.0 y el formato abierto del artefacto permiten experimentar con cuantizacion NVFP4, decodificacion especulativa y arquitecturas hibridas en un entorno de laboratorio.
- Inferencia por lotes de una sola peticion: el perfil `35b-a3b` sirve una peticion a la vez, adecuado para tareas de generacion offline o pipelines donde la latencia por peticion importa mas que el throughput agregado.

## Benchmarks y rendimiento

| Metrica | Referencia | Resultado |
|---|---|---|
| KL divergencia media (texto generado, 36 conversaciones, 12.153 posiciones) | BF16 | 0,0245 ± 0,0021 |
| Coincidencia token top (texto generado) | BF16 | 95,3 % |
| Perplejidad relativa (texto generado) | BF16 | ×0,999 |
| KL divergencia (16 textos de 1.024 tokens, incluye texto leido) | FP32 | 0,095 (mediana 0,010) |
| Coincidencia token top (16 textos) | FP32 | 91,6 % |
| Perplejidad relativa (16 textos) | FP32 | ×1,011 |
| GSM8K (subconjunto de 161 preguntas, razonamiento activado) | — | 0,932 |
| MMLU-Pro (subconjunto de 228 preguntas, razonamiento activado) | — | 0,697 |

Nota: los subconjuntos de GSM8K y MMLU-Pro son los que usa capy-flash para comparar builds de Qwen3.8-Flash-Next, con preguntas elegidas donde los builds difieren, por lo que no representan las puntuaciones completas de los benchmarks. Basalt reporta 0,0230 ± 0,0028 de KL para su propio build NVFP4 de este modelo sobre 28 conversaciones distintas.

## Requisitos de hardware

- VRAM: 13.329 MiB por tarjeta en modo texto (perfil `35b-a3b`); 13.349 / 13.833 MiB por tarjeta con `--vision`.
- GPUs: dos tarjetas `sm_120` de 16 GB (probado en dos RTX 5070 Ti); no se requiere peer-to-peer. No se documenta soporte para A100, H100 ni RTX 4090.
- RAM: unos 28 GB libres durante el arranque del servidor, 10 GB una vez en marcha; RAM adicional mejora el page cache de la tabla n-gram.
- Disco: 47 GB, preferiblemente SSD (la tabla n-gram se lee in situ desde el fichero del artefacto).
- Sistema: Linux x86_64, driver NVIDIA con soporte CUDA 13.1 (R580 o superior).
- Despliegue: exclusivamente mediante capy-flash v0.17.0 o superior, con endpoints OpenAI y Anthropic en el puerto 8080. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en unos 8 s con el artefacto en page cache; una peticion a la vez; no se publican cifras de latencia por token ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-capy-flash (este) | 35B totales, 3B activos | 262.144 en VRAM; 1.048.576 con KV en RAM | NVFP4/Q8/Q6/FP8 | Apache 2.0 | capy-flash, dos GPUs de 16 GB |
| Qwen4-35B-A3B (BF16 oficial) | 35B totales, 3B activos | no disponible | BF16 | Apache 2.0 | transformers y motores compatibles |
| Build NVFP4 de Basalt (referencia) | 35B totales, 3B activos | no disponible | NVFP4 | no disponible | no disponible |

No se dispone de datos de benchmarks completos ni de otros artefactos comparables en la informacion proporcionada; la comparativa se limita al modelo base y al build NVFP4 de Basalt citado en la model card.

## Limitaciones y advertencias

- No es el modelo BF16: la cuantizacion introduce una divergencia medible (KL 0,0245 en texto generado, 0,095 en texto leido), con un 4,7 % de tokens top distintos en el primer caso.
- Dependencia de un motor propietario: el formato `.ninfer` solo se ejecuta con capy-flash v0.17.0 o superior; no hay pesos en safetensors ni GGUF en este repositorio.
- Requisitos de hardware estrictos: solo se documenta compatibilidad con GPUs `sm_120` (arquitectura Blackwell consumer); no se garantiza funcionamiento en A100, H100 ni RTX 4090.
- Una sola peticion simultanea en el perfil `35b-a3b`, lo que limita el throughput en produccion con concurrencia.
- La tabla n-gram se lee desde disco, por lo que un almacenamiento lento penaliza la latencia.
- Idioma: no se declara lista de idiomas soportados; la evaluacion cubre ingles, italiano, codigo y matematicas.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son inherentes a los modelos de lenguaje y deben evaluarse en el dominio de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor capy-flash pueden tener sus propias condiciones que conviene revisar.
- Los resultados de GSM8K y MMLU-Pro provienen de subconjuntos seleccionados donde los builds difieren, por lo que no deben citarse como puntuaciones oficiales de los benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor capy-flash: https://github.com/ValerioDolci/capy-flash
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
