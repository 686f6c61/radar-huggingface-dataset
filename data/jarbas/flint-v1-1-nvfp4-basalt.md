# Jarbas/Flint-v1.1-NVFP4-Basalt

## Resumen

Flint-v1.1-NVFP4-Basalt es una conversion a formato Basalt del modelo Flint 1.1 de Recursive, un modelo de tipo Mixture of Experts (MoE) con pesos cuantizados en NVFP4. La ficha corresponde al repositorio de Jarbas, que empaqueta el modelo en un unico fichero `flint-v1.1-nvfp4.basalt` de 22,9 GB (21,4 GiB) pensado para el motor de inferencia Basalt, orientado a GPU NVIDIA Blackwell.

La relevancia de esta publicacion es de infraestructura mas que de modelado: el fichero solo se ejecuta con el fork `TigreGotico/dolerite` (rama `dev`), ya que ninguna release oficial de Basalt carga este formato. El autor documenta que el modelo se probo en una RTX 5090 con un limite de 600 W y una ventana de contexto de 262.144 tokens, y que todos los expertos caben en una tarjeta de 32 GB junto con ese contexto.

La licencia es Apache-2.0, heredada del modelo original. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es escasa: la model card se centra en el proceso de conversion, el rendimiento de inferencia y la fidelidad numerica frente a los pesos BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun las etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun la medicion en RTX 5090) |
| Tipos de cuantizacion | NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`, 22,9 GB / 21,4 GiB) |

## Arquitectura y entrenamiento

El repositorio identifica el modelo como MoE con pesos en NVFP4, derivado de `RecursiveSI/flint-v1.1-nvfp4` y del fichero `Flint-v1.1-NVFP4.gguf` de `ggml-org/Flint-v1.1-GGUF`. No se dispone de informacion sobre el numero de capas, dimensiones, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no aparecen en la model card.

La innovacion tecnica documentada es el reempaquetado de los pesos: los valores NVFP4 se reagrupan sin redondear de nuevo y, para cada experto enrutado, la escala de la proyeccion `up` se divide por 1.024 mientras que la escala de `down` se multiplica por 1.024. El producto se mantiene constante y los valores internos pasan a caber en 16 bits. Ademas, el fichero usa la incrustacion de tokens en BF16 procedente de `RecursiveSI/flint-v1.1-nvfp4`, lo que introduce una mezcla de precisiones entre capas.

La fidelidad frente a los pesos BF16 originales se midio con una suite de calidad de Basalt sobre 417 conversaciones y 266.380 tokens evaluados, comparando contra una referencia en vLLM: divergencia KL media de 0,0444 ± 0,0015, 93,14 ± 0,15 % de coincidencia en la primera eleccion y ratio de perplejidad de 1,0389 ± 0,0016. El propio autor advierte de que estas cifras miden la fidelidad numerica de la conversion, no la calidad de las respuestas del modelo.

## Capacidades

- Generacion de texto en modo conversacional, texto estructurado y prosa, con velocidades documentadas para cada modo.
- Razonamiento: el servidor declara exponer un bloque de razonamiento (etiquetas think) segun la plantilla de chat de la release.
- Tool calling y function calling mediante la API compatible con OpenAI y la API compatible con Anthropic del servidor.
- Procesamiento de prompts largos: se midio la lectura de un prompt de 16.384 tokens a 16.930 tokens por segundo.
- Ventana de contexto de 262.144 tokens con todos los expertos residentes en una GPU de 32 GB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el autor indica explicitamente que es un modelo solo de texto.
- Decodificacion especulativa: no disponible; el autor indica que la release no incluye drafter.

## Casos de uso

- Atencion al cliente automatizada multi-turno: los 262.144 tokens de contexto permiten mantener historiales extensos y documentacion de soporte en el mismo prompt sin truncado, con una velocidad de generacion de en torno a 391 tokens por segundo en RTX 5090.
- Despliegue en entornos con GPU de 32 GB: al caber todos los expertos en una sola tarjeta junto con el contexto maximo, es adecuado para equipos con una unica RTX 5090 que no pueden repartir el modelo entre varias GPU.
- Asistentes con acceso a herramientas: las APIs compatibles con OpenAI y Anthropic permiten conectar el modelo a agentes existentes que ya consumen function calling sin reescribir el cliente.
- Generacion de texto estructurado: el autor mide 376 tokens por segundo en modo estructurado, util para extraccion de campos, generacion de JSON y plantillas rellenables con esquema fijo.
- Investigacion sobre cuantizacion NVFP4 en Blackwell: la suite de fidelidad publicada (KL 0,0444, ratio de perplejidad 1,0389) sirve como referencia reproducible para validar conversiones a formato Basalt frente a vLLM con BF16.
- Analisis de documentos largos en una sola pasada: con 262.144 tokens de contexto y 16.930 tokens por segundo de lectura de prompt, es viable procesar informes o bases de codigo extensas en un unico envio.
- Evaluacion de motores de inferencia: el repositorio es un caso de prueba concreto para comparar el fork dolerite frente a vLLM, aunque requiere compilar el motor desde fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son de infraestructura y fidelidad de conversion:

| Medida | Resultado |
|---|---:|
| Lectura de prompt de 16.384 tokens (RTX 5090, 600 W) | 16.930 tokens/s |
| Escritura, conversacion | 391 tokens/s |
| Escritura, texto estructurado | 376 tokens/s |
| Escritura, prosa | 392 tokens/s |
| Divergencia KL media frente a BF16 | 0,0444 ± 0,0015 |
| Coincidencia en primera eleccion | 93,14 ± 0,15 % |
| Ratio de perplejidad | 1,0389 ± 0,0016 |

Las medidas de velocidad se obtenidas con `basalt-bench`, sobre una entrada de 16.384 tokens de prompt y una RTX 5090 limitada a 600 W. La suite de calidad cubre 417 conversaciones y 266.380 tokens evaluados frente a una referencia vLLM con pesos BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 22,9 GB de peso del fichero, mas la cache KV para techos de 261.144 tokens; el autor confirma que los expertos y el contexto completo caben en 32 GB.
- GPU recomendadas: NVIDIA Blackwell, con RTX 5090 probada y verificada por el autor. El motor Basalt esta descrito como motor para GPU NVIDIA Blackwell, por lo que no hay soporte documentado en arquitecturas anteriores.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) con limite de potencia de 600 W.
- Opciones de despliegue: servidor `basalt` del fork `TigreGotico/dolerite` (rama `dev`), compilado con CMake en preset `release`; requiere Linux x64. Ninguna release oficial de Basalt carga el fichero. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput: los valores medidos son los de la tabla de benchmarks (16.930 tokens/s de prefill y entre 376 y 392 tokens/s de decodificacion segun el modo). No se publican latencias por peticion ni valores de concurrencia.
- Docker y modelos: descarga con `hf download Jarbas/Flint-v1.1-NVFP4-Basalt flint-v1.1-nvfp4.basalt --local-dir .` y arranque con `bin/basalt serve flint-v1.1-nvfp4.basalt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Jarbas/Flint-v1.1-NVFP4-Basalt | no disponible (MoE) | 262.144 | Basalt, NVFP4 | Apache-2.0 | Publicado, solo con fork dolerite |
| RecursiveSI/flint-v1.1-nvfp4 | no disponible (MoE) | no disponible | pesos de referencia en vLLM | Apache-2.0 | Modelo base de la cuantizacion |
| ggml-org/Flint-v1.1-GGUF | no disponible (MoE) | no disponible | GGUF (incluye Flint-v1.1-NVFP4.gguf) | Apache-2.0 | Fuente del fichero convertido |
| RecursiveSI/flint-v1.1 | no disponible | no disponible | no disponible | Apache-2.0 | Modelo original de Recursive |

No se dispone de datos de rendimiento del modelo original ni de los ficheros GGUF, por lo que la comparativa se limita a formato, licencia y disponibilidad. No hay modelos de otra familia en la informacion proporcionada que permitan una comparacion de calidad.

## Limitaciones y advertencias

- Solo texto: el autor indica explicitamente que el modelo es text-only y que no hay modalidades adicionales.
- Inferencia mono-GPU: sin reparto entre varias tarjetas documentado; el soporte se limita a una tarjeta.
- Entorno sin validar: solo se ha probado en Linux x64 con una RTX 5090; no hay verificacion en H100, A100 ni en configuraciones multi-GPU.
- Motor no oficial: ninguna release de Basalt carga el fichero; es obligatorio compilar el fork `TigreGotico/dolerite` en la rama `dev`, lo que implica riesgo de API inestable y ausencia de soporte mantenido.
- Sin decodificacion especulativa: la release no incluye drafter, por lo que no se aprovechan las ganancias de la decodificacion especulativa.
- Fidelidad limitada frente a BF16: la divergencia KL media de 0,0444 y un ratio de perplejidad de 1,0389 implican una degradacion medible, pequena pero no nula, en la distribucion de salida.
- Riesgo de alucinacion: no hay datos publicados sobre este aspecto; el modelo no ha pasado benchmarks de calidad ni evaluaciones de veracidad en la informacion disponible.
- Sesgos: no se han publicado evaluaciones de sesgo; al desconocerse la composicion del dataset de entrenamiento no se puede acotar su origen.
- Idiomas: no disponibles en la informacion proporcionada; no se puede garantizar un rendimiento multilingue.
- Regeneracion de errores: la model card y el conversor fueron generados por un asistente de IA (Claude Opus 5.6, segun la propia pagina) sin revision humana del texto ni del codigo, aunque el modelo se ejecuto manualmente en una RTX 5090.
- Uso comercial: la licencia Apache-2.0 lo permite en principio, sin restricciones adicionales declaradas, pero la dependencia de un fork no liberado del motor condiciona el soporte en produccion.
- Trazabilidad del fichero: se publican sumas SHA-256 tanto del `.basalt` generado como del GGUF de origen, recomendables para verificar la integridad de la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jarbas/Flint-v1.1-NVFP4-Basalt
- Modelo original Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Modelo base de la cuantizacion: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Ficheros GGUF de origen: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Motor Basalt original: https://github.com/jesdga95/basalt
- Fork TigreGotico/dolerite (rama dev): https://github.com/TigreGotico/dolerite
- Requisitos del fork: https://github.com/TigreGotico/dolerite#requirements
- SHA-256 del fichero Basalt: `110e1eb7590f59d2defcf031f5fee82fc8baea3f4f28aee56bb54ee428b7a950`
- SHA-256 de Flint-v1.1-NVFP4.gguf: `f4a6e31e25ceb96a9b774d3981242e9fc702cb85003290d355cc917e94ed8529`
