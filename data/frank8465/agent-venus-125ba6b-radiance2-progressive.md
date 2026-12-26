# frank8465/Agent-Venus-125BA6B-radiance2-progressive

## Resumen

Agent-Venus-125BA6B-radiance2-progressive es un contenedor de cuantizacion progresiva por expertos enrutados del modelo multimodal inclusionAI/Agent-Venus-125BA6B (revision `bd86ac0f7238102bee291d7cc6e6057868b6cf92`), publicado por el usuario frank8465. El modelo base es un MoE de tipo image-text-to-text de 125B de parametros con arquitectura Mixture-of-Experts: el contenedor mantiene 49 capas MoE (48 de tronco mas MTP) con 512 expertos por capa, cuantizados de forma escalonada segun la frecuencia de enrutamiento en decodificacion.

La innovacion principal es la "escalera progresiva" de expertos: los 8 expertos mas usados por capa permanecen en BF16 (392 en total), los siguientes 8 pasan a IQ8R (int8 rotado), 16 a IQ7R, 96 a IQ6R, 128 a IQ5R y 256 a IQ4R, todo ello con GPTQ calibrado sobre 2,5 millones de tokens propios y trellis computado con `tcq=16` y transformada FWHT de 128. El resultado es un unico fichero `.rad` de 180,56 GiB (53,8 % del checkpoint BF16 de 335,28 GiB), propiedad del motor radiance 2.12.0.

Es relevante ahora porque demuestra una via de despliegue de modelos MoE de gran escala en hardware AMD Radeon (gfx1201, stack ROCm): el cuantizador se ejecuto en 2× Radeon AI PRO R9700 con tensor parallelism 2, y el formato `.rad` no es interoperable con GGUF ni safetensors. La tabla PLE de n-gramas (95,37 GiB en BF16) se mantiene intacta, de modo que puede residir en disco o en RAM segun configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text; 49 capas MoE (48 tronco + MTP), 512 expertos por capa |
| Parametros totales | 125B (segun nombre del checkpoint base; desglose oficial no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (8 expertos protegidos por capa, resto de tensores y tabla PLE), IQ8R (int8 rotado), IQ7R/IQ6R/IQ5R/IQ4R (trellis computado, 7/6/5/4 bits); `mtp.draft_head.weight` en 2 bits sintetico |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-community-1.0 (`license: other`, enlace a inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE) |
| Formato de pesos | `.rad` (radiance 2.12.0); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 512 expertos por capa en 49 capas MoE y una tabla PLE (n-gramas) de `320001536×160` en BF16 (`blk.1.ple_ngram.weight`, 95,37 GiB), lo que corresponde a 320.001.536 entradas de 160 dimensiones. El contenedor mantiene todos los tensores en BF16 salvo los expertos enrutados, que se cuantizan de forma escalonada: 8 expertos BF16 protegidos (los mas seleccionados en decodificacion), 8 en IQ8R, 16 en IQ7R (2 de ellos "seed" por encima de IQ8R), 96 en IQ6R, 128 en IQ5R y 256 en IQ4R, sumando 512 por capa. El total de expertos protegidos es 392. El contenedor agrupa 51.489 pesos.

La calibracion se hizo con una grabacion RADGRAM2 propia del checkpoint de 2,5 millones de tokens (24.768 ficheros, 42,94 GB, 2× R9700, TP=2) y un ranking de estadisticas de decodificacion con 346.080 selecciones. Los cuantizadores aplican GPTQ en cada tasa cuantizada con trellis computado `tcq=16`, `tcq_code=mad`, `block=1x`, `scale=f32` y `transform=fwht128`, con ganancias 1,12 / 1,16 / 1,24 segun el ancho. IQ8R usa int8 rotado (`i8*bf16[1x128]/fwht128`). El fichero resultante pesa 193.874.984.960 bytes (180,56 GiB): 85,19 GiB corresponden al bloque sin la tabla PLE y 95,37 GiB a la tabla PLE, que puede colocarse en disco o en RAM. El head de borrador MTP (`mtp.draft_head.weight`, 165,77 MiB) es una sombra sintetica de 2 bits de `lm_head` para decodificacion especulativa; el `lm_head` del tronco queda en BF16. No se ha cerrado un gate KL completo: hay un pase reducido de 10.194 posiciones KLD en curso sobre `kld-10k.jsonl` contra una referencia BF16 fresca.

## Capacidades

- Generacion de texto y comprension de imagen (pipeline image-text-to-text).
- Razonamiento multi-paso y comportamiento de agente, segun el linaje del checkpoint base Agent-Venus.
- Uso de herramientas y function calling: no confirmado en la informacion disponible.
- Multilingue: solo se declara ingles (en).
- Decodificacion especulativa mediante head MTP de 2 bits (`mtp.draft_head.weight`).
- Ahorro de memoria gestionado por el motor radiance mediante colocacion de la tabla PLE (`ngram-placement: disk` o `ram`).
- Formato propietario que solo carga el motor radiance; no hay exportacion a GGUF ni safetensors.

## Casos de uso

- Despliegue experimental de modelos MoE de 125B en infraestructura AMD ROCm: el cuantizador y el formato `.rad` estan pensados para GPUs gfx1201 (Radeon AI PRO R9700) con TP=2, un escenario poco cubierto en el ecosistema actual.
- Investigacion de escaleras de cuantizacion por frecuencia de enrutamiento: el artefacto permite reproducir el ranking guardado (346.080 selecciones de decodificacion) y comparar la perdida de fidelidad al sustituir BF16 protegidos por IQ8R/IQ7R/IQ4R.
- Servicio multimodal image-text-to-text en ingles: el pipeline declarado admite entradas de imagen y texto, util para tareas de descripcion, extraccion de informacion visual y analisis documental.
- Razonamiento agentico con contexto de n-gramas: la tabla PLE intacta en BF16 conserva la capacidad de modelar n-gramas largos sin cuantizar, relevante para tareas de recuperacion y copia precisa.
- Evaluacion de decodificacion especulativa con head sintetico: el head MTP de 2 bits permite medir velocidad de borrador frente a la perdida de aceptacion, siempre que el motor soporte MTP.
- Validacion de motores de inferencia: al ser un formato exclusivo de radiance 2.12.0, sirve como banco de pruebas de cobertura de kernels, memoria por capa y latencias con cuantizacion trellis.
- Escenarios con memoria limitada: con `ngram-placement: disk` solo hay que cargar 85,19 GiB de pesos, lo que permite operar con presupuestos de VRAM/RAM mas ajustados que el checkpoint BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el gate KL no esta cerrado y que se esta ejecutando un pase reducido de 10.194 posiciones KLD sobre `kld-10k.jsonl`; advierte de no citar la KL del corpus completo hasta que se cierre ese gate.

## Requisitos de hardware

- Tamano en disco: 180,56 GiB para el `.rad` completo (la tabla PLE va dentro del fichero).
- Memoria de pesos sin tabla PLE: 85,19 GiB, mas KV cache y buffers de trabajo, cuando se usa `ngram-placement: disk`.
- Memoria de pesos con la tabla PLE en RAM: 180,56 GiB adicionales, sumando 95,37 GiB de tabla fija.
- Hardware de referencia: 2× Radeon AI PRO R9700 (gfx1201) con TP=2 y ROCm, el mismo entorno usado para la calibracion RADGRAM2.
- No cabe en GPUs de consumo (24 GB o 48 GB) sin particionado extremo; no hay opcion GGUF/llama.cpp para descargar el modelo a memoria de sistema.
- Motores de despliegue: exclusivamente radiance 2.12.0 (`sha256:1e12dd642fd77d78cb56784ae38f92e11bd05b8183cfb952d9bcab87867dccf2`); no hay soporte en vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-radiance2-progressive (este) | 125B (MoE, 512 expertos/capa) | no disponible | `.rad` (radiance 2.12.0) | qwen-community-1.0 | 180,56 GiB en disco; cuantizacion progresiva por expertos; solo motor radiance |
| inclusionAI/Agent-Venus-125BA6B (base) | 125B (MoE) | no disponible | checkpoints del autor | qwen-community-1.0 | 335,28 GiB en BF16; descarga completa sin cuantizar |
| Alternativas de 100B+ en GGUF | no disponible | no disponible | GGUF | variable | No hay artefacto equivalente para este `base_model` en la informacion disponible |

No se dispone de datos de rendimiento comparativos para estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Tabla solo en ingles: no se declaran otros idiomas.
- El gate KL no esta cerrado; la fidelidad frente al BF16 base no esta cuantificada oficialmente.
- Formato exclusivo de radiance: sin exportacion a GGUF ni safetensors, la portabilidad a otros motores es nula.
- La cuantizacion se baso en relativamente pocos tokens de calibracion (2,5 millones) y en un ranking de decodificacion (346.080 selecciones) que puede no ser representativo de todos los dominios; los expertos menos enrutados quedan en 4 bits (trellis IQ4R).
- La tabla PLE permanece en BF16 (95,37 GiB), por lo que el ahorro de memoria es menor que el implicado por el 53,8 % de reduccion del fichero, y se agrava si se coloca en RAM.
- La decodificacion especulativa con head sintetico de 2 bits no tiene metricas de aceptacion publicadas.
- Licencia qwen-community-1.0 con `license: other`: verificar condiciones antes de uso comercial.
- Riesgo de alucinacion: no hay evaluacion publicada en la informacion disponible.
- Cero descargas y cero likes y fecha de creacion reciente (2026-12-25): sin validacion de terceros.
- Publicado en libresque `radiance`, un ecosistema reducido frente a vLLM o llama.cpp, con implicaciones de soporte y comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frank8465/Agent-Venus-125BA6B-radiance2-progressive
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- Receta de cuantizacion (referenciada en la model card): `scripts/agent-venus-125ba6b-progressive-rad.recipe`
- Censo de artefactos (referenciado en la model card): `artifacts/rad-info.txt`
- Motor radiance 2.12.0, `sha256:1e12dd642fd77d78cb56784ae38f92e11bd05b8183cfb952d9bcab87867dccf2` (repositorio no disponible)
