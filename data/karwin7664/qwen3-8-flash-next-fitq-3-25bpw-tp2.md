# karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2

## Resumen

Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2 es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario karwin7664. El modelo base lo desarrolla el equipo Qwen (Alibaba) y el proceso de cuantizacion se ha realizado con la herramienta fitq-Volta sobre EPYC2 FITQ Model Factory, con verificacion de integridad SHA-256.

La cuantizacion reduce el modelo de 180.000 millones de parametros a un fichero de 106,78 GB con una tasa efectiva de 3,25 bits por peso, con el objetivo declarado de ejecutarse en un presupuesto de 2 x 12 GiB de VRAM (24 GiB totales) con contexto de 256k y KV en q8, tomando como referencia dos NVIDIA GeForce RTX 3080 Ti (sm_86). Es relevante porque el formato `.fitq` es hardware-neutral: el mismo fichero se ejecuta en CUDA sm_70+ y Apple Metal sin reconversion por arquitectura.

El pipeline declarado es image-text-to-text, por lo que hereda capacidades multimodales del modelo base. La model card advierte de que el presupuesto de 24 GiB no permite mantener pesos y KV simultaneamente en GPU: el modelo cuantizado esta disenado para offload hibrido GPU+CPU/RAM en modo automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen/Qwen3.8-Flash-Next; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 180.000 millones (180B) segun el plan de cuantizacion de fitq |
| Parametros activos | no disponible |
| Longitud de contexto | 256.000 tokens (256k) en este checkpoint cuantizado |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization, 3,25 bpw efectivos; KV cache en q8 |
| Idiomas soportados | no disponibles |
| Licencia | qwen-community-1.0 (licencia comunitaria de Qwen, heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0, hardware-neutral); tamaño del repo 106,8 GB |

## Arquitectura y entrenamiento

La informacion disponible corresponde al proceso de cuantizacion, no al entrenamiento del modelo base. El checkpoint deriva de Qwen/Qwen3.8-Flash-Next mediante FITQ 1.0 (Fewest-Instruction Trellis Quantization), una tecnica de cuantizacion trellis determinista con tasas de 3,25 bpw. El fichero `.fitq` se ejecuta de forma nativa en CUDA (`sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y en Apple Metal sin reconversion especifica de arquitectura; solo el presupuesto de VRAM, el contexto (256k) y el tipo de KV (q8) determinan la asignacion de cuantizacion.

La conversion se realizo en EPYC2 con tres Tesla V100 (sm_70) usando el fork publico wjsghk7664/fitq-Volta, derivado de Morrowmake/fitq (Apache-2.0), con verificacion de integridad (`fitq verify PASS`, SHA-256 `3fcd387f3cea6906620da789...`). El plan de cuantizacion indica que un modelo de 180B con contexto de 262.144 tokens y KV q8 (2,00 GiB por tarjeta) no cabe completo en GPU con un presupuesto de 12 GiB por tarjeta (ni siquiera a 2 bits, que requeriria >= 22,55 GiB por tarjeta), por lo que el checkpoint se disena para offload hibrido GPU+CPU/RAM. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Capacidades multimodales de entrada imagen+texto y salida de texto (pipeline image-text-to-text heredado del modelo base).
- Contexto extendido de hasta 256.000 tokens, adecuado para documentos largos, repositorios de codigo y conversaciones prolongadas.
- Capacidades de codigo, razonamiento y matematicas: presumibles en Qwen3.8-Flash-Next, pero no detalladas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis documental multimodal en local: procesar documentos extensos con imagenes y texto (facturas, informes, PDF escaneados) gracias a los 256k tokens de contexto y al pipeline image-text-to-text, sin enviar datos a la nube.
- Asistente de conversacion privado de larga duracion: mantener historiales multi-turno de cientos de miles de tokens con KV q8 para reducir el consumo de memoria en entornos de privacidad estricta.
- Investigacion academica con presupuesto de GPU limitado: replicar experimentos de un modelo de 180B en dos RTX 3080 Ti o hardware equivalente, usando el offload hibrido GPU+CPU/RAM que la propia model card describe.
- Evaluacion de formatos cuantizados: comparar FITQ 1.0 a 3,25 bpw frente a otros formatos (GGUF, AWQ) en calidad de salida y latencia, aprovechando la naturaleza hardware-neutral del fichero.
- Despliegue en flotas heterogeneas: el mismo fichero `.fitq` sirve para V100, RTX 30/40/50, H100, B200 y Apple Metal, lo que simplifica la distribucion en organizaciones con GPUs mixtas.
- Prototipado de pipelines RAG multilingues o de codigo: el contexto de 256k permite insertar bloques grandes de documentacion o codigo, siempre que la latencia por offload sea aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta datos de cuantizacion: 3,25 bpw efectivos, tamaño del repositorio de 106,8 GB, verificacion de integridad PASS y una estimacion de 2,00 GiB por tarjeta para la KV cache q8 a 262.144 tokens para un usuario.

## Requisitos de hardware

- VRAM objetivo declarada: 2 x 12 GiB (24 GiB totales), con referencia a dos NVIDIA GeForce RTX 3080 Ti (`sm_86`).
- Con 24 GiB y contexto de 256k, el modelo NO cabe completo en GPU: el plan de cuantizacion indica offload hibrido GPU+CPU/RAM (incluso a 2 bits requeriria >= 22,55 GiB por tarjeta).
- GPU recomendadas segun los forks Xceed: Ampere (A100, RTX 30, CMP 170HX), Ada (RTX 40, L40S, RTX 6000 Ada), Blackwell (B200, RTX 50, RTX PRO 6000, DGX Spark), Volta (V100, Titan V), Turing (RTX 2080 Ti, T4, Quadro RTX 6000/8000).
- Si cabe en consumer GPU: si, en configuraciones con offload hibrido como 2 x RTX 3080 Ti 12GB; no en una unica GPU consumer de 24 GiB si se quiere el contexto completo de 256k.
- Opciones de despliegue: motor de inferencia CUDAXceed (hub unificado) o sus forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed); soporte Apple Metal para el formato `.fitq`.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (modelo base) | 180B | no disponible | safetensors (presumible) | qwen-community-1.0 | referencia oficial |
| Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2 | 180B | 256k | `.fitq` (3,25 bpw) | qwen-community-1.0 | este checkpoint |
| Alternativas cuantizadas de terceros del mismo base | no disponible | no disponible | no disponible | no disponible | no localizadas en la informacion |

No se dispone de informacion sobre otros checkpoints cuantizados publicos del mismo modelo base ni sobre modelos comparables de la misma categoria para una comparativa numerica fiable.

## Limitaciones y advertencias

- El uso de offload hibrido GPU+CPU/RAM implica latencias de decodificacion altas y un rendimiento dependiente del ancho de banda del bus PCIe y de la RAM del sistema.
- Adjuntar 256k de contexto a un modelo de 180B con KV q8 exige reservar aproximadamente 2,00 GiB por tarjeta para un solo usuario; con mas usuarios concurrentes el presupuesto de memoria crece linealmente.
- La cuantizacion a 3,25 bpw introduce degradacion de calidad frente al modelo base; no se han publicado metricas que cuantifiquen esta perdida.
- Los idiomas soportados no se detallan en la informacion del repositorio; no se puede garantizar el rendimiento en castellano sin evaluacion propia.
- La licencia `qwen-community-1.0` es comunitaria y no Apache-2.0 ni MIT; hay que revisar el fichero LICENSE para restricciones de uso comercial y redistribucion antes de producción.
- El checkpoint es una derivacion de terceros (autor karwin7664) no verificada oficialmente por el equipo Qwen; apoyo el codigo de integridad de fitq, pero no resultados de calidad independientes.
- Riesgo de alucinacion: corresponde al comportamiento del modelo base, no se han publicado evaluaciones en este checkpoint.
- No se indica compatibilidad con herramientas estandar como vLLM o llama.cpp; el ecosistema fitq/CUDAXceed es el unico documentado.
- El repo tiene 29 descargas y 0 likes, por lo que no existe validacion de la comunidad que respalde la reproducibilidad de resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia en el repositorio: https://huggingface.co/karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2/blob/main/SHA256SUMS.txt
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- Simulador interactivo de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (cuantizador FITQ para Volta): https://github.com/wjsghk7664/fitq-Volta
- Morrowmake/fitq (proyecto original, Apache-2.0): https://github.com/Morrowmake/fitq
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
