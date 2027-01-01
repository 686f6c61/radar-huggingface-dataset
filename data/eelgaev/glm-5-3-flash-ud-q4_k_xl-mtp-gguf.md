# eelgaev/GLM-5.3-Flash-UD-Q4_K_XL-MTP-GGUF

## Resumen

GLM-5.3-Flash-UD-Q4_K_XL-MTP-GGUF es un repositorio derivado que extrae únicamente la capa de predicción multitoken (MTP, multi-token prediction) del GGUF UD-Q4_K_XL de Unsloth del modelo GLM-5.3-Flash (desarrollado por Z.ai), empaquetada como un archivo GGUF independiente de 4,59 GB. No es un modelo generativo completo: funciona como capa borrador (draft model) para decodificación especulativa en motores de inferencia capaces de cargar una capa MTP desde un archivo externo junto al modelo principal.

El repositorio lo publica el usuario eelgaev y no entrena ni recuantiza nada: copia los 29 tensores `blk.45.*` del archivo original de Unsloth y conserva su metadata (incluido el tokenizador, sin las claves `split.*`). El interés de la pieza está en su tamaño: 4,6 GB frente a los aproximadamente 200 GB del modelo GGUF completo, lo que permite experimentar con decodificación especulativa sin cargar el modelo entero en el mismo archivo.

No dispone de embeddings de tokens ni de cabeza de salida; el motor debe usar los del modelo principal. En la fecha de creación (1 de enero de 2027) no había métricas de velocidad publicadas y el soporte solo estaba en desarrollo en el motor Legion, con el resto de motores sin probar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa MTP (multi-token prediction) de un transformer; 29 tensores `blk.45.*` |
| Parametros totales | No disponible (el recuento no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la metadata declara `block_count` 46, correspondiente al modelo completo) |
| Tipos de cuantizacion | Q4_K y Q5_K en expertos; Q8_0 en atención, experto compartido y `nextn.eh_proj`; F32 en normas, router y partes de hyper-connection |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`mtp-GLM-5.3-Flash-UD-Q4_K_XL.gguf`) |

Datos adicionales: tamaño del repositorio 4,6 GB; archivo único de 4,59 GB; SHA-256 `12e4672f8099f97bba47fae23ac9f2f72f2e262e81dc33cc681e59f1001d9236`; pipeline `text-generation`; etiquetas `gguf`, `mtp`, `speculative-decoding`, `draft-model`, `unsloth`, `imatrix`, `conversational`.

## Arquitectura y entrenamiento

El archivo contiene exclusivamente la capa MTP, correspondiente al bloque 45 (`blk.45.*`) del GLM-5.3-Flash original en su cuantización UD-Q4_K_XL de Unsloth. La cuantización emplea un esquema mixto: los pesos de expertos usan Q4_K para gate y up y Q5_K para down; la atención, el experto compartido y la proyección `nextn.eh_proj` se mantienen en Q8_0; las normas, el router y las partes de hyper-connection quedan en F32. La metadata se copió del archivo de Unsloth manteniendo el tokenizador, pero eliminando las claves `split.*`.

No hay entrenamiento ni ajuste adicional en este repositorio: tras la copia, los 29 tensores se compararon con el archivo de Unsloth mediante SHA-256 y resultaron idénticos. Todas las capas que se conservan son las necesarias para que un motor de decodificación especulativa use esta capa como borrador y verifique las propuestas con el modelo principal; la capa no funciona de forma autónoma.

## Capacidades

- Decodificación especulativa: actúa como draft layer para proponer tokens que el modelo principal verifica.
- Predicción multitoken (MTP): la capa está diseñada para predecir varios tokens por paso.
- Integración con modelos principales: requiere GLM-5.3-Flash cargado en el motor; hereda de él tokenizador, embeddings y cabeza de salida.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` está presente en el repositorio, pero la generación de texto depende del modelo principal.
- No genera texto por sí sola, no tiene embeddings ni output head propios y no dispone de soporte multilingual declarado.

## Casos de uso

- Aceleración de inferencia de GLM-5.3-Flash en motores compatibles: cargar esta capa junto al GGUF principal para activar decodificación especulativa y reducir la latencia por token en entornos donde el cuello de botella es la generación autoregresiva.
- Experimentación con decodificación especulativa en local: al ocupar 4,59 GB en lugar de unos 200 GB, permite evaluar el comportamiento de la capa MTP en máquinas con VRAM limitada antes de desplegar el modelo completo.
- Desarrollo de motores de inferencia: servir como archivo de prueba para implementar la carga de una capa MTP separada en motores como Legion, validando que el motor usa los embeddings y la cabeza de salida del modelo principal.
- Evaluación de cuantizaciones mixtas: analizar el impacto de Q4_K/Q5_K en expertos y Q8_0 en atención frente a otras cuantizaciones del mismo bloque MTP.
- Benchmarking de latencia y throughput: medir la mejora de velocidad de decodificación con y sin la capa MTP en un mismo hardware, siempre que el motor soporte la funcionalidad.
- Reproducibilidad de cuantizaciones: verificar la integridad de la capa mediante el SHA-256 publicado y comparar los tensores con el archivo original de Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay cifras de velocidad todavía y que el soporte en Legion está en desarrollo; otros motores no han sido probados.

## Requisitos de hardware

- El archivo ocupa 4,59 GB en disco; la VRAM necesaria para cargarlo es de al menos ese tamaño más el overhead del motor.
- Para inferencia real se necesita además cargar GLM-5.3-Flash completo en el motor, por lo que la VRAM total depende del modelo principal y de su cuantización (no disponible en la información proporcionada).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: el archivo de la capa MTP cabe en GPUs con 8 GB o más de VRAM, pero la inferencia completa depende del modelo principal.
- Opciones de despliegue: motores capaces de cargar una capa MTP desde un archivo separado junto a GLM-5.3-Flash; Legion está en desarrollo y el resto no ha sido probado. llama.cpp, Ollama, vLLM y TGI no están confirmados como compatibles en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| eelgaev/GLM-5.3-Flash-UD-Q4_K_XL-MTP-GGUF | Capa MTP (draft) | 4,59 GB (archivo) | No disponible | MIT | Publicado, sin métricas |
| unsloth/GLM-5.3-Flash-GGUF | GGUF completo | ~200 GB (según el autor) | No disponible | MIT (según el autor) | Publicado |
| zai-org/GLM-5.3-Flash | Modelo base | No disponible | No disponible | No disponible | Publicado |

No hay otros modelos comparables de capas MTP aisladas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: no puede generar texto por sí solo, no tiene token embeddings ni cabeza de salida y el motor debe usar los del modelo principal.
- La metadata sigue describiendo el modelo completo (`block_count` 46), por lo que un loader que espere todas las capas rechazará el archivo.
- Compatibilidad limitada: solo Legion está en desarrollo; otros motores no han sido probados.
- Sin cifras de rendimiento publicadas: no hay datos de latencia ni de throughput que confirmen la mejora de la decodificación especulativa.
- Licencia MIT, sin restricciones comerciales conocidas en la información disponible, pero sujeta a las condiciones del modelo base y de la cuantización original.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no disponible en la información proporcionada para este archivo; dependen del modelo principal GLM-5.3-Flash.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eelgaev/GLM-5.3-Flash-UD-Q4_K_XL-MTP-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF original de Unsloth: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Motor Legion: https://github.com/eelgaev/Legion
- Perfil de Unsloth en Hugging Face: https://huggingface.co/unsloth
