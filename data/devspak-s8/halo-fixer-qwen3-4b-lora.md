# devspak-s8/halo-fixer-qwen3-4b-lora

## Resumen

Halo Fixer es un adaptador LoRA sobre Qwen3-4B-Instruct-2507, desarrollado por el usuario devspak-s8 para la competición White Circle Halo (pista `ft-hf`). Su propósito es muy específico: reparar artefactos de Python defectuosos (ficheros con bugs de seguridad o de autenticación) guiándose por la evidencia de tests unitarios fallidos, sin que los tests sellados formen parte del prompt en inferencia. El adaptador cubre cuatro familias: verificación de JWT HS256, migración post-cuántica a ML-DSA-65 y ML-KEM-768, endurecimiento de seguridad OAuth/JWKS/DPoP y casos "challenge" con módulos y clases renombrados.

El modelo base es un transformer denso de 4 mil millones de parámetros con 256K tokens de contexto nominal (Qwen3-4B-Instruct-2507), y el adaptador añade 0,8 GB de pesos LoRA con rango 64 y alpha 128 sobre todas las proyecciones de atención y MLP. No es un modelo de propósito general: es un especialista en reparación de código con formato de salida rígido (`### FILE: path` con bloques Python cercados).

La relevancia actual radica en que demuestra una metodología de evaluación adversarial: el autor documenta que un adaptador previo (v2) pasaba 20/20 en los conjuntos oficiales pero caía a 7/20 en un conjunto "challenge" con nombres renombrados, lo que motivó iteraciones posteriores. Este adaptador entrena con los conjuntos A y B y deja C como held-out, alcanzando 19/20 en C.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4B (base) + adaptador LoRA (rango 64, alpha 128) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se confirma aquí) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de Qwen3) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT + LFS) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a todas las proyecciones de atención y MLP del modelo base Qwen3-4B-Instruct-2507. Se entrenó con la receta `zyntry/train/qwen3-4b-fixer-hardened-v4.yaml` sobre una H100 de Modal, con la imagen pública Halo 1.3.0, durante 3 épocas y 150 pasos de optimización con empaquetado de 4096 tokens. El tiempo de entrenamiento fue de 1142 segundos y la pérdida final de entrenamiento de 0,01519. El SHA-256 del adaptador es `5b92b5191c6809688004f48a82355ea001ce5d847e861a1351481d1c0d8f8583`.

El conjunto de datos consta de 2.680 filas: 1.000 filas "core", 1.440 filas de endurecimiento de seguridad y 240 filas de los conjuntos challenge A y B. Cada fila contiene un artefacto roto, la evidencia exacta del test fallido y una corrección verificada. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre pares (artefacto roto + evidencia, corrección). La innovación metodológica es el uso de conjuntos challenge con módulos, clases y fixtures renombrados para detectar sobreajuste a nombres concretos, y la separación estricta entre tests sellados (nunca en el prompt) y evidencia de fallo (sí en el prompt).

## Capacidades

- Reparación de código Python defectuoso a partir de la evidencia de tests unitarios fallidos, con salida en formato `### FILE: path` y bloques Python cercados.
- Corrección de bugs de verificación JWT HS256: `alg=none`, firma omitida, expiración omitida y `iat` en el futuro.
- Migración de código criptográfico de RSA, ECDSA, Ed25519 y X25519 a ML-DSA-65 (FIPS 204) y ML-KEM-768 (FIPS 203) usando el paquete `cryptography` 50.0.1.
- Endurecimiento de seguridad: validación y revocación de tokens OAuth, política de device-code, rotación de JWKS, binding DPoP, pinning de SBOM y evaluación de parches en el edge.
- Capacidad de seguir nombres de módulos, clases y funciones renombrados, así como fronteras multi-fichero y fixtures nuevas (conjuntos challenge).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe limitada al inglés según la etiqueta de idiomas.

## Casos de uso

- Reparación automatizada de parches de seguridad en pipelines de CI: dado un fichero Python que falla tests de autenticación JWT, el adaptador genera el fichero corregido con la firma y expiración verificadas, integrándose como paso de "auto-fix" antes del merge.
- Migración post-cuántica de código legacy: el modelo reescribe llamadas a RSA/ECDSA/Ed25519/X25519 hacia ML-DSA-65 o ML-KEM-768 con la API de `cryptography` 50.0.1, útil para equipos que deben cumplir FIPS 203/204 sin reescribir manualmente cada módulo.
- Auditoría de validación de tokens OAuth: el adaptador corrige funciones de validación y revocación, política de device-code y binding DPoP, adecuado para revisar PRs de seguridad en servicios de identidad.
- Rotación de JWKS y pinning de SBOM: el modelo repara ficheros de requisitos y mapeos de lock, útil en tareas de supply-chain security donde el fallo está en la fijación de versiones.
- Evaluación de parches en el edge: compara cadenas de versión y rangos de advisories para corregir la lógica de decisión de parcheo en servicios perimetrales.
- Generación de correcciones multi-fichero: cuando el bug cruza fronteras de módulos, el adaptador produce varios bloques `### FILE:` en una sola respuesta, lo que encaja en flujos de revisión de código automatizada.
- Banco de pruebas para evaluación de adaptadores: el conjunto challenge C (held-out) sirve para medir si un adaptador generaliza a nombres y fixtures nuevos, caso de uso meta para investigadores de PEFT.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (greedy decoding, máximo 1536 tokens nuevos):

| Suite | Modelo base | Adaptador v2 | Adaptador v3 | Este adaptador |
|---|---|---|---|---|
| Core oficial, 20 casos | 9/20 | 20/20 | 20/20 | 20/20 |
| Core fresh A, 20 casos | 9/20 | 20/20 | 20/20 | 20/20 |
| Core fresh B, 20 casos | 9/20 | 20/20 | 20/20 | 20/20 |
| Hardening de seguridad, 38 casos | 9/38 | 38/38 | 38/38 | 38/38 |
| Challenge A, 20 casos | 9/20 | 7/20 | 20/20 | 20/20 (entrenado) |
| Challenge B, 20 casos | no ejecutado | no ejecutado | 16/20 | 20/20 (entrenado) |
| Challenge C, 20 casos | no ejecutado | no ejecutado | 17/20 | 19/20 (held-out) |

El adaptador publicado se re-evaluó desde el repositorio de Hugging Face con el mismo comando: 20/20 en las semillas 0, 1 y 2, 60/60 agrupadas. El único fallo en C es `multifile_pqc-no_aead`: la ruta de desempaquetado devuelve texto plano no autenticado, por lo que un ciphertext manipulado falla con `UnicodeDecodeError` en lugar de un error de autenticación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parámetros; en FP16 requiere aproximadamente 8-9 GB, en 8 bits unos 5 GB y en 4 bits unos 3 GB. El adaptador LoRA añade 0,8 GB adicionales en el repositorio.
- GPU recomendadas: H100 (usada en entrenamiento), A100 40/80 GB para despliegue cómodo con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con margen.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB o más en cuantización de 8 bits; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: `transformers` + `peft` (según el snippet de la model card), y por extensión vLLM, TGI o llama.cpp con el adaptador fusionado al base. No se documentan recetas específicas para estas herramientas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Fixer (este) | 4B + LoRA r64 | no disponible | Reparación de código de seguridad y PQC | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instrucción general | apache-2.0 | Hugging Face |
| Adaptador v3 (mismo autor) | 4B + LoRA | no disponible | Reparación, entrenado solo en challenge A | apache-2.0 | Hugging Face (referencia) |
| Adaptador v2 (mismo autor) | 4B + LoRA | no disponible | Reparación, sin conjuntos challenge | apache-2.0 | Hugging Face (referencia) |

La comparación con modelos de propósito general de tamaño similar (por ejemplo, otros 4B instruct) no está disponible en la información proporcionada. Los adaptadores v2 y v3 son las alternativas más directamente comparables y están documentados en la propia model card.

## Limitaciones y advertencias

- Los casos son generados por plantilla: prueban los controles nombrados y el uso de API, no despliegues reales.
- Los conjuntos challenge usan módulos, clases, funciones y fixtures renombrados de seis familias, pero no prueban Python arbitrario ni librerías nuevas.
- Los tests sellados no comprueban canales laterales de temporización, custodia de claves, raíces de confianza hardware, aplicación de políticas de red ni respuesta a incidentes.
- Los casos OAuth, JWKS y DPoP usan fixtures compactos; los controles son agnósticos al algoritmo, pero los tests no cubren todos los bordes de parsing.
- El caso device-code es una función de política, no un despliegue de Entra ID Conditional Access.
- El caso SBOM comprueba un fichero de requisitos y un mapeo de lock, no un grafo completo de dependencias ni procedencia de build.
- El caso edge-patch compara cadenas de versión y rangos de advisories, no inventario de activos en vivo ni backports de proveedor.
- El fallo conocido `multifile_pqc-no_aead` (texto plano no autenticado) es una limitación real de seguridad del adaptador.
- Los conjuntos challenge A y B son públicos y forman parte del entrenamiento de este adaptador; solo C es held-out, por lo que las cifras de A y B no son una medida limpia de generalización.
- El idioma soportado es únicamente inglés.
- Riesgo de alucinación en código generado: aunque el formato de salida es rígido, no se documentan garantías de compilación ni de ejecución de los parches propuestos.
- No se documentan sesgos conocidos más allá de los derivados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devspak-s8/halo-fixer-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/devspak-s8/halo-fixer-dataset
- Competición White Circle Halo: no disponible enlace directo en la información proporcionada
- Receta de entrenamiento `zyntry/train/qwen3-4b-fixer-hardened-v4.yaml`: no disponible enlace directo en la información proporcionada
