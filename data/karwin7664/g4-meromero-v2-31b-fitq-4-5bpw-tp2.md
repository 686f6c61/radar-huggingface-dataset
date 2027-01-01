# karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2

## Resumen

G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2 es un checkpoint cuantizado del modelo zerofata/G4-MeroMero-v2-31B, un transformer denso de 31B parametros. Lo publica karwin7664 en el ecosistema Xceed/CUDAXceed mediante el formato propietario FITQ 1.0 ("Fewest-Instruction Trellis Quantization"), una cuantizacion en trellis orientada a portabilidad entre arquitecturas CUDA y Metal.

El modelo resuelve el problema de servir un modelo de 31B en un presupuesto de VRAM de 2x16 GiB (32 GiB en total) y preservar el contexto de 128k en formato `.fitq`. La cuantizacion se realiza a 4.50 bits por peso (bpw) y produce un peso de 19.94 GB en disco, de forma que el modelo cabe en dos GPUs de 16 GiB.

Es relevante ahora porque propone una alternativa al ecosistema GGUF para modelos de este tamano en GPUs consumer y de gama media: el formato declara compatibilidad con los numerosos kernels nativos de CUDAXceed (de Volta a Blackwell) y ejecuta el codigo de la cuantizacion de forma unificada. No obstante, el ecosistema y la licencia `apache-2.0` se han heredado del modelo base y no resuelven el hecho de que el runtime es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según el modelo base; no se detalla) |
| Parametros totales | 31B (según la denominación del modelo base y la denominación "31B") |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128k (objetivo de calidad de la conversión) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization, 4.50 bpw) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (FITQ 1.0) |

## Arquitectura y entrenamiento

El punto de partida es zerofata/G4-MeroMero-v2-31B, un modelo de 31.000 millones de parametros de arquitectura transformer densa. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similar.

La innovacion tecnica radica en la etapa de cuantizacion: FITQ 1.0 ("Fewest-Instruction Trellis Quantization") convierte los pesos en una representacion en trellis de 4.50 bpw y comprueba su integridad con el comando `fitq verify` (SHA-256 registrado en `SHA256SUMS.txt`). La cuantizacion se acompania de un presupuesto de KV cache en `q8`, con el objetivo de 128k de contexto y `--quality fast`. El formato es portable entre CUDA (`sm_70+`, `sm_80+`) y Metal. Xceed proporciona ejecucion nativa por arquitectura para GPUs de Volta, Turing, Ampere, Ada, Hopper y Blackwell.

## Capacidades

- Generacion de texto conversacional multi-turno (`pipeline_tag: text-generation`, orientacion "conversational" segun las etiquetas).
- Cuantizacion FITQ 1.0 a 4.50 bpw con un presupuesto de 2x16 GiB y contexto objetivo de 128k.
- Ejecucion portable en CUDA (Volta/Ampere/Turing/Ada/Hopper/Blackwell) y Metal mediante el ecosistema CUDAXceed y sus forks.
- Verificacion de integridad de pesos con `fitq verify` (SHA-256).
- Tool calling, function calling, razonamiento multi-paso, capacidades multilingues y capacidades especiales (por ejemplo, vision o audio): no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional autogestionado en dos GPUs de 16 GiB**: el formato de 19.94 GB a 4.50 bpw y los objetivos de KV `q8` y contexto de 128k encajan en un servidor de 2x16 GiB, lo que permite un chatbot de uso interno o privado sin alquiler de GPU de 80 GB.
- **Prototipado en Apple Silicon**: el formato FITQ declara soporte Metal, por lo que puede usarse para explorar el modelo en un portatil de investigacion antes de moverlo a un servidor CUDA.
- **Investigacion sobre cuantizacion en trellis**: el checkpoint sirve como caso de estudio reproducible de FITQ 1.0 frente a GGUF o AWQ en un modelo de 31B, con la verificacion SHA-256 incorporada.
- **Generacion de texto en entornos on-premise**: la licencia Apache 2.0 permite uso comercial, lo que resulta util para desplegar en una intranet de empresa sin depender de API de terceros.
- **Evaluacion de larga duracion con contexto amplio**: el objetivo de 128k con KV `q8` permite analisis de documentos largos, aunque la calidad debe validarse empiricamente.
- **Pipeline de desarrollo con CUDAXceed**: los usuarios con un stack CUDAXceed (Volta, Ampere, Hopper, etc.) pueden cargar el `.fitq` directamente y usar los kernels nativos para su arquitectura.
- **Pruebas de portabilidad cross-GPU**: el checkpoint es util para validar numericos de una misma cuantizacion en `sm_70` a `sm_121a` y comparar frente a otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19.94 GB de pesos; presupuesto objetivo de 2x16 GiB (32 GiB totales) con KV cache en `q8` y contexto de 128k.
- GPUs recomendadas: el vector `2x16gb` de la tarjeta de la etiqueta y del formato apunta a dos GPUs de 16 GiB; los kernels de la familia Xceed cubren Volta (V100), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50, DGX Spark).
- GPU de consumo: si, con un par de GPUs de 16 GiB (por ejemplo, RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB) o, en su defecto, con una GPU de 24-32 GiB en modo tp=1.
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks por arquitectura: VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed; tambien variantes `-Dense`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, ya que el formato es propietario `.fitq`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2 | 31B | 128k (objetivo) | FITQ 1.0, 4.50 bpw, 19.94 GB | Apache 2.0 | Hub de Hugging Face + CUDAXceed |
| zerofata/G4-MeroMero-v2-31B | 31B | no disponible | Pesos de precision completa | Apache 2.0 | Hugging Face |
| Otros modelos de 31-32B cuantizados en GGUF/AWQ/EXL2 | 27-32B | 32k-128k | GGUF Q4, AWQ, EXL2 | Variable | llama.cpp, vLLM, Ollama, LM Studio |

Los modelos de la ultima fila se agrupan porque la informacion proporcionada no identifica comparaciones concretas. La ventaja diferencial de esta cuantizacion es el presupuesto de 2x16 GiB con 128k de contexto y los kernels nativos del ecosistema Xceed; la desventaja es la falta de soporte de motores de inferencia mainstream.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo base.
- Riesgo de alucinacion propio de LLMs sin evaluacion publica de benchmarks.
- Contexto de 128k es un "objetivo de calidad" de la conversion; la calidad a 128k no esta documentada.
- Idiomas soportados no disponibles; no se garantiza un buen comportamiento en castellano.
- La licencia apache-2.0 heredada cubre los pesos, pero el runtime (`CUDAXceed`, `fitq-*`) es un proyecto independiente con su propio estado de mantenimiento; el formato `.fitq` no es compatible con llama.cpp, vLLM ni Ollama.
- El repo tiene 0 likes y 377 descargas, por lo que el soporte de la comunidad y la validacion independiente son limitados.
- La integridad verificada con SHA-256 cubre la cuantizacion, no la calidad numerica frente al modelo base.
- El README incluye enlaces promocionales a terceros (Vast.ai, RunPod) y un banner de patrocinio; conviene tratarlos como contenido del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks de la familia Xceed: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Forks Dense: https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantizacion: https://github.com/wjsghk7664/fitq-Volta
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Repositorio del paquete FITQ en Python: paquete `fitq` (librería indicada por el campo `library_name`)
