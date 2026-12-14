# jamescaden/Kestrel

## Resumen

Kestrel es un ajuste fino (finetune) del modelo Qwen4-35B-A3B, desarrollado por el autor independiente DudZ y publicado bajo el identificador `jamescaden/Kestrel` en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, derivado directamente del modelo base de Alibaba Qwen. El modelo se distribuye cuantizado y empaquetado en un formato propietario denominado KZ22 (extensión `.kz`), junto con un runtime de inferencia local específico para Windows, Linux y Docker con CUDA.

La propuesta de Kestrel no es tanto el modelo en sí como el ecosistema de despliegue: el autor proporciona binarios precompilados con las bibliotecas CUDA de NVIDIA fijadas, scripts de verificación con firmas SHA-256, y un runtime que permite ejecutar el modelo en local sin instalación de Python, sin cuenta en la nube y sin claves de API. El modelo se presenta en dos variantes de peso (Fast, de 13,673 GB, y Compact, de 13,227 GB) que contienen los mismos pesos y se diferencian únicamente en la forma de almacenamiento y carga. Según las mediciones del autor en una RTX 5090, alcanza velocidades de decodificación de entre 266 y 308 tokens por segundo.

Es relevante ahora porque ejemplifica una tendencia creciente de empaquetado "todo en uno" para inferencia local de modelos MoE de tamaño medio, con especial atención a la reproducibilidad (verificación criptográfica de descargas) y a la portabilidad entre Windows, Linux y contenedores Docker. No obstante, el formato propietario rompe la compatibilidad con el ecosistema estándar (llama.cpp, Ollama, Transformers), lo que limita su adopción fuera del runtime del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (aproximado, segun el modelo base) |
| Parametros activos | 3 000 millones (aproximado, segun el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion propietaria empaquetada en formato KZ22 (Fast y Compact); no se especifica el esquema numerico |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | KZ22 propietario (`.kz`); no compatible con GGUF, safetensors ni Transformers |

## Arquitectura y entrenamiento

Kestrel es un finetune del modelo Qwen4-35B-A3B, que emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El autor no documenta en la model card el proceso de entrenamiento del finetune: no se especifica el numero de tokens adicionales, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se detalla la innovacion tecnica del ajuste, mas alla de que los pesos resultantes se empaquetan en el formato KZ22.

La innovacion mas destacable del proyecto es el propio runtime y el formato de empaquetado. El formato KZ22 requiere el runtime incluido y no puede renombrarse a GGUF para usarse con llama.cpp, Ollama o Transformers. El runtime incorpora una cabeza de borrador (draft head) para decodificacion especulativa, lo que explica las velocidades de decodificacion reportadas de hasta 308 tokens por segundo en una RTX 5090. El paquete incluye verificacion de integridad mediante SHA-256 y firmas, y las bibliotecas CUDA de NVIDIA se obtienen fijadas desde una release de llama.cpp en el primer arranque.

## Capacidades

- Generacion de texto: el modelo se publica con `pipeline_tag: text-generation` y esta orientado a generacion de texto local.
- Razonamiento y codigo: al derivar de Qwen4-35B-A3B, se espera que herede las capacidades del modelo base en razonamiento, codigo y matematicas, aunque el autor no las documenta explicitamente en la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; el campo de idiomas aparece como no disponible.
- Modo de razonamiento (thinking): no documentado en la informacion disponible.
- Vision o audio: no documentado en la informacion disponible.
- Decodificacion especulativa: el runtime incluye una cabeza de borrador que acelera la generacion.
- Inferencia local sin dependencias: no requiere Python, cuenta en la nube ni clave de API.

## Casos de uso

- Generacion de texto local en estaciones de trabajo con GPU NVIDIA: el modelo se ejecuta en Windows 11 x64, Linux x64 y Docker con CUDA, con un unico archivo de modelo y sin conexion tras la instalacion. Es adecuado para entornos con requisitos de privacidad donde no se desea enviar datos a la nube.
- Prototipado rapido de aplicaciones de chat: el runtime incluye una interfaz de chat local en `http://127.0.0.1:8080/`, lo que permite probar el modelo de forma inmediata sin montar infraestructura adicional.
- Desarrollo en entornos aislados o air-gapped: al soportar instalacion offline y verificacion de integridad con SHA-256, el modelo puede desplegarse en redes sin acceso a Internet.
- Evaluacion de modelos MoE de tamano medio: con 3.000 millones de parametros activos y 35.000 millones totales, permite experimentar con arquitecturas MoE en una sola GPU consumer de gama alta (RTX 5090), con un consumo de VRAM medido de aproximadamente 10,77 GiB.
- Integracion en pipelines de CI/CD para pruebas de generacion: el cliente Python del hub y el runtime permiten automatizar la generacion de texto en scripts, aunque el formato propietario limita la portabilidad.
- Despliegue en contenedores Docker sobre NVIDIA: el autor proporciona una imagen Docker guardada, lo que facilita la replicacion del entorno en servidores con GPU NVIDIA y CUDA 13.5.
- Uso educativo y de investigacion sobre empaquetado de modelos: el proyecto documenta el formato KZ22 y los scripts de verificacion, lo que lo hace util para estudiar tecnicas de distribucion reproducible de pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de rendimiento de inferencia local en una RTX 5090 con Windows 11:

| Variante | Tamano | Arranque con cache | Decodificacion corta | Decodificacion larga |
|---|---:|---:|---:|---:|
| Fast | 13,673 GB | 2,42 s | 268,2 tokens/s | 307,2 tokens/s |
| Compact | 13,227 GB | 6,04 s | 266,2 tokens/s | 308,5 tokens/s |
| Kestrel 1.8 GGUF (comparacion) | 13,843 GB | 3,16 s | 272,1 tokens/s | 314,9 tokens/s |

Estas cifras corresponden al runtime original de Windows 2.2; el autor remite a los resultados del runtime 2.3 en `PORTABLE.md` para los paquetes nuevos. No se dispone de comparaciones de calidad frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: los buffers de pesos en GPU midieron 9,89 GiB; el incremento muestreado de uso total de GPU fue de aproximadamente 10,77 GiB. Se recomienda dejar margen para Windows y otras aplicaciones.
- GPU probada: NVIDIA RTX 5090 (backend CUDA orientado a SM120a).
- Otras GPU: no verificadas. El autor indica que otras GPU, sistemas operativos y la inferencia solo con CPU no estan verificadas.
- Cabe en GPU consumer: si, al menos en RTX 5090; no hay datos para otras GPU consumer.
- Sistemas operativos: Windows 11 x64, Ubuntu 24.04 en WSL2 y Docker x64 con NVIDIA CUDA 13.5. Los paquetes son solo x64.
- Plataformas excluidas: DGX Spark, Apple Silicon y GPU AMD quedan como experimentales y no se incluyen.
- Opciones de despliegue: runtime propio de Kestrel (Windows ZIP, archivo Linux `.tar.gz`, imagen Docker guardada). No es compatible con vLLM, llama.cpp estandar, Ollama ni Transformers.
- Almacenamiento: unos 16 GB de espacio libre en disco para un modelo, runtime y descargas de instalacion; se recomienda SSD.
- Latencia y throughput: arranque con cache de 2,42 a 6,04 s segun variante; decodificacion de 266 a 308 tokens/s en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Rendimiento reportado |
|---|---|---|---|---|---|
| Kestrel (DudZ) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | KZ22 propietario, runtime propio | 266-308 tokens/s en RTX 5090 |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible en la informacion | Estandar (safetensors, etc.) | no disponible |
| Kestrel Osmium 1.5B (mismo autor) | 1.5B | no disponible | no disponible | KZ22 / DOSM, runtime Windows NVIDIA | no disponible |

No se dispone de datos de benchmarks de calidad ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria. La comparacion con el modelo base es estructural (misma arquitectura MoE), pero el finetune no documenta mejoras medibles.

## Limitaciones y advertencias

- Formato propietario: los pesos en formato KZ22 solo funcionan con el runtime incluido. Renombrar el archivo a GGUF no lo hace compatible con llama.cpp, Ollama ni Transformers, lo que impide usar el ecosistema estandar de inferencia.
- Inferencia alojada no soportada: el widget de inferencia de Hugging Face no es compatible con este modelo.
- Hardware verificado limitado: solo se ha probado en RTX 5090 con Windows 11 y Ubuntu 24.04 en WSL2. Otras GPU, sistemas operativos y la inferencia solo con CPU no estan verificadas.
- Plataformas excluidas: DGX Spark, Apple Silicon y GPU AMD no estan soportadas en los paquetes publicados.
- Idiomas no documentados: el campo de idiomas aparece como no disponible, por lo que no se puede garantizar un rendimiento multilingue concreto.
- Contexto no documentado: no se especifica la longitud de contexto soportada.
- Entrenamiento no documentado: no se detalla el dataset, el numero de tokens de finetune ni si se aplicaron RLHF o DPO, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un finetune de un modelo de lenguaje, mantiene el riesgo inherente de generar contenido incorrecto.
- Sesgos conocidos: no documentados.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, cuyos terminos no se detallan en la informacion proporcionada.
- Madurez del proyecto: el modelo tiene 27 descargas y 0 likes en el momento de la consulta, y el autor mantiene multiples versiones de runtime (2.2 y 2.3) con cambios en el formato de almacenamiento, lo que implica riesgo de fragmentacion.
- Dependencia externa en el primer arranque: el runtime descarga bibliotecas CUDA fijadas desde una release de llama.cpp, lo que requiere conectividad en la primera ejecucion salvo instalacion offline documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/Kestrel
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo menor Kestrel Osmium 1.5B: https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B
- Repositorio del proyecto (cliente Python e integracion): https://github.com/skidneydudz/Kestrel/tree/main/integration
- Documentacion del formato KZ y DOSM: https://github.com/skidneydudz/Kestrel/blob/main/integration/FORMAT.md
- Hilo de feedback en Hugging Face: https://huggingface.co/jamescaden/Kestrel/discussions/2
- Guia de runtime portable (referenciada como `./PORTABLE.md`): https://huggingface.co/jamescaden/Kestrel/blob/main/PORTABLE.md
- Mediciones y limitaciones (referenciado como `./BENCHMARKS.md`): https://huggingface.co/jamescaden/Kestrel/blob/main/BENCHMARKS.md
- Instrucciones de instalacion (referenciado como `./SETUP.md`): https://huggingface.co/jamescaden/Kestrel/blob/main/SETUP.md
