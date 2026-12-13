# devspak-s8/halo-fixer-qwen3-4b-lora

## Resumen

Halo Fixer es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por devspak-s8 para la competición White Circle Halo (track `ft-hf`) usando la herramienta Halo 1.3.0. Su función es reparar artefactos de Python roto a partir de la evidencia exacta de tests unitarios fallidos, generando parches verificados que pasan suites de `unittest` selladas que nunca forman parte del prompt en inferencia.

El adaptador está especializado en cuatro dominios de seguridad: verificación de JWT HS256 (incluyendo bugs como `alg=none`, firma omitida o expiración no comprobada), migración post-cuántica de RSA/ECDSA/Ed25519/X25519 a ML-DSA-65 (FIPS 204) y ML-KEM-768 (FIPS 203) usando el paquete `cryptography` 50.0.1, endurecimiento de seguridad (validación OAuth, rotación JWKS, DPoP, SBOM, device-code) y un conjunto de retos con módulos y fixtures renombrados para medir generalización.

Es relevante porque demuestra que un adaptador LoRA de rango 64 entrenado con 2.680 filas sobre un modelo de 4B parámetros puede igualar o superar al modelo base en tareas de reparación de código con restricciones de seguridad, pasando de 9/20 a 20/20 en el conjunto oficial de evaluación, y porque aborda explícitamente la migración a criptografía post-cuántica, un área de creciente demanda regulatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128) sobre transformer decoder-only Qwen3-4B-Instruct-2507; proyecciones de atención y MLP |
| Parametros totales | no disponible (adaptador LoRA; modelo base 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (packing de entrenamiento); contexto del base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); librería `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros. El entrenamiento se realizó con la receta `zyntry/train/qwen3-4b-fixer-hardened-v4.yaml` sobre una H100 en Modal con la imagen pública Halo 1.3.0, durante 3 épocas y 150 pasos de optimizador con packing de 4096 tokens, en 1142 segundos. La pérdida final de entrenamiento fue de 0,01519.

El dataset consta de 2.680 filas: 1.000 filas core, 1.440 filas de endurecimiento de seguridad y 240 filas de los conjuntos de retos A y B. Cada fila contiene un artefacto roto, la evidencia exacta del test fallido y un parche verificado. El prompt de inferencia sigue el formato de `zyntry/common.py`: un mensaje de sistema que solicita únicamente los ficheros corregidos, seguido del artefacto y la salida del test sellado; la respuesta debe usar bloques `### FILE: path` con código Python en vallas. No se menciona RLHF ni DPO en la información disponible. El SHA-256 del adaptador publicado es `5b92b5191c6809688004f48a82355ea001ce5d847e861a1351481d1c0d8f8583`.

## Capacidades

- Reparación de código Python roto contra suites de `unittest` selladas, devolviendo ficheros corregidos completos.
- Corrección de bugs de verificación JWT HS256: `alg=none`, firma omitida, expiración no comprobada, `iat` en el futuro.
- Migración de código criptográfico de RSA, ECDSA, Ed25519 y X25519 a ML-DSA-65 (FIPS 204) y ML-KEM-768 (FIPS 203) con `cryptography` 50.0.1.
- Endurecimiento de seguridad: validación y revocación de tokens OAuth, política de device-code, rotación de JWKS, binding DPoP, pinning de SBOM y evaluación de parches en el edge.
- Generalización a módulos, clases, funciones y fixtures renombrados dentro de las seis familias de casos de los conjuntos de retos.
- Manejo de fronteras multi-fichero en la generación de parches.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reparación automatizada de tests fallidos en CI: dado el artefacto roto y la salida de `unittest`, el adaptador genera el fichero corregido, integrándose en un pipeline que aplique el parche y reejecute la suite.
- Auditoría de verificación JWT en servicios backend: detecta y corrige patrones vulnerables como `alg=none` o expiración no comprobada en verificadores HS256 antes de desplegar.
- Migración post-cuántica de código criptográfico: transforma implementaciones RSA/ECDSA/Ed25519/X25519 en código compatible con ML-DSA-65 y ML-KEM-768 usando la API de `cryptography` 50.0.1.
- Endurecimiento de flujos OAuth: corrige validación de tokens, revocación, rotación de JWKS y binding DPoP en servicios de autenticación.
- Evaluación de parches en el edge: analiza y corrige código de dispositivos con políticas de device-code y pinning de SBOM.
- Formación y evaluación de pipelines de reparación de código: sirve como referencia reproducible (dataset y retos públicos) para medir generalización ante renombrado de módulos y fixtures.
- Corrección de rutas de descifrado autenticado: aunque con limitaciones documentadas (ver sección de limitaciones), el adaptador aborda casos de AEAD en flujos de desempaquetado.

## Benchmarks y rendimiento

Evaluación oficial: 20 casos held-out (seeds 9000-9019), decodificación greedy, máximo 1536 tokens nuevos, tres repeticiones. Hardening: 38 casos held-out (seeds 60000-605xx), una semilla. Retos: 20 casos por conjunto, una semilla.

| Suite | Modelo base | Adaptador v2 | Adaptador v3 | Este adaptador |
|---|---|---|---|---|
| Core oficial, 20 casos | 9/20 | 20/20 | 20/20 | 20/20 |
| Core fresco A, 20 casos | 9/20 | 20/20 | 20/20 | 20/20 |
| Core fresco B, 20 casos | 9/20 | 20/20 | 20/20 | 20/20 |
| Hardening de seguridad, 38 casos | 9/38 | 38/38 | 38/38 | 38/38 |
| Reto A, 20 casos | 9/20 | 7/20 | 20/20 | 20/20 (entrenado) |
| Reto B, 20 casos | no ejecutado | no ejecutado | 16/20 | 20/20 (entrenado) |
| Reto C, 20 casos | no ejecutado | no ejecutado | 17/20 | 19/20 (held out) |

El adaptador publicado fue re-evaluado desde el repositorio de Hugging Face con el mismo comando: 20/20 en semillas 0, 1 y 2, 60/60 agrupado. El único fallo en el reto C es `multifile_pqc-no_aead`: la ruta de desempaquetado devuelve texto plano no autenticado, por lo que un ciphertext manipulado falla con `UnicodeDecodeError` en lugar de un error de autenticación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,8 GB en el repositorio y se suma al modelo base de 4B parámetros.
- GPU de entrenamiento: una H100 (Modal), 1142 segundos para 150 pasos.
- GPU recomendadas: no disponibles en la información; por tamaño del base (4B) cabe previsiblemente en GPUs de consumo con cuantización, aunque no se documenta.
- Opciones de despliegue: `peft` + `transformers` con `device_map="auto"`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Fixer (este) | LoRA sobre 4B | 4096 (entrenamiento) | Reparación de código de seguridad y PQC | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instrucción general | no disponible en la información | Hugging Face |
| Adaptador v3 (mismo autor) | LoRA sobre 4B | 4096 | Reparación con retos A | apache-2.0 | Hugging Face |
| Adaptador v2 (mismo autor) | LoRA sobre 4B | 4096 | Reparación core y hardening | apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de reparación de código de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los casos son generados por plantillas: prueban controles y uso de API nombrados, no despliegues reales.
- Los conjuntos de retos usan módulos, clases, funciones y fixtures renombrados de seis familias; no prueban Python arbitrario ni librerías nuevas.
- Los tests sellados no comprueban canales laterales de temporización, custodia de claves ni endurecimiento completo.
- El reto C (held out) falla en `multifile_pqc-no_aead`: la ruta de desempaquetado no verifica autenticación AEAD, limitación real del adaptador.
- Los conjuntos de retos A y B son públicos y forman parte del entrenamiento de este adaptador; solo C es held out, por lo que A y B no son benchmarks secretos.
- Idioma limitado a inglés.
- Riesgo de alucinación en código fuera de las familias cubiertas no cuantificado en la información disponible.
- Uso comercial permitido por licencia apache-2.0, sujeta a las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Requiere el formato de prompt específico de `zyntry/common.py`; desviarse de él puede degradar los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/devspak-s8/halo-fixer-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/devspak-s8/halo-fixer-dataset
- Writeup: https://huggingface.co/spaces/devspak-s8/halo-fixer-writeup
- Informe completo (PDF): https://huggingface.co/spaces/devspak-s8/halo-fixer-writeup/resolve/main/halo-fixer-full-report.pdf
- Vídeo demo: https://www.youtube.com/shorts/62cwl7m41WM
- Código: https://github.com/devspak-s8/halo/tree/work
