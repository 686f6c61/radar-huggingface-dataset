# Jugan1996/Qwen2.5-1.5B-Instruct-WarpBit-VaultV3-Challenge

## Resumen

`Jugan1996/Qwen2.5-1.5B-Instruct-WarpBit-VaultV3-Challenge` es un checkpoint cuantizado y cifrado en reposo del modelo `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba Qwen, publicado por el usuario Jugan1996 como parte de un reto publico de seguridad criptografica (CTF) de la herramienta WarpBit VaultKey v3.0. No es un modelo nuevo ni un fine-tuning: es el modelo base de 1.5B parametros en formato WarpBit `H4 4.125 b/w` con embeddings Q4, empaquetado en 30 ficheros `.wbv2` (0.864 GiB en disco) sin ningun `.safetensors` en claro.

El proposito del repositorio no es la inferencia abierta, sino servir de objetivo verificable para auditar la proteccion de pesos: las claves de descifrado se retienen deliberadamente y se publican compromisos criptograficos (SHA-256 de un flag oculto, MAC del bundle y key commitment) para que investigadores intenten romper la confidencialidad en reposo, la integridad anti-rollback o el parser. El modelo base subyacente es un transformer denso de 1.5B parametros con 32K tokens de contexto, licencia Apache-2.0 y capacidad de generacion de texto, codigo y tool calling.

Su relevancia actual es doble: por un lado, demuestra un esquema de cifrado AEAD por chunks (`STREAM + CTX CMT-4`) con envelope DEK/KEK de dos destinatarios aplicado a pesos de un LLM; por otro, permite evaluar el modelo Qwen2.5-1.5B-Instruct solo si se dispone de una clave autorizada, ya que sin ella no hay pesos legibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B-Instruct); empaquetado en formato WarpBit `H4 4.125 b/w` + embeddings Q4 |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32K tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | WarpBit H4 4.125 bits/peso + Cone-Decentered Zero-Copy Q4 Embeddings; cifrado AEAD `.wbv2` v3 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | 30 ficheros `.wbv2` cifrados (0.864 GiB); sin `.safetensors` en claro. Libreria: `warpbit` |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen2.5-1.5B-Instruct`, un transformer denso de 1.5B parametros de la familia Qwen2.5, ajustado con instrucciones por Alibaba Qwen. La model card de este repositorio no aporta datos propios de entrenamiento (tokens, composicion del dataset, RLHF/DPO): toda la informacion de entrenamiento corresponde al modelo base y no se detalla aqui.

La innovacion tecnica del repositorio es el esquema de proteccion de pesos WarpBit VaultKey v3.0: cifrado AEAD por chunks con `STREAM` (nonce deterministico de 96 bits) y `CTX CMT-4` de 32 bytes, cabecera `.wbv2` de 48 bytes, `file_salt` de 16 bytes por fichero y envelope DEK/KEK con dos destinatarios (`prod-gateway-01` y `offline-recovery`). El descifrado se realiza en RAM (sin ficheros temporales en disco) hacia VRAM de GPU. El runtime `warpbit` incluye soporte CUDA (`sm_75–sm_120`), ROCm/HIP (`gfx1100–gfx942`) y Hygon DCU (`gfx926/928/936`), con SDKs nativos comerciales para seis aceleradores domesticos. Segun el autor, con clave autorizada el modelo ejecuta decodificacion CUDA Graph completa a 216.4 tok/s con 3.52 GiB de VRAM pico en una RTX 3060 de 12 GB.

## Capacidades

- Generacion de texto conversacional en el modelo base Qwen2.5-1.5B-Instruct (no verificable en este repositorio sin clave de descifrado).
- Razonamiento, codigo y matematicas basicas heredados del modelo base.
- Soporte de tool calling / function calling y modo instructivo (heredado del base).
- Capacidades multilingues del modelo base (la model card de este repo no declara idiomas).
- Capacidad especifica del repositorio: sirve como objetivo de auditoria criptografica con tres condiciones de victoria verificables (ruptura de confidencialidad en reposo, ruptura de integridad/anti-rollback/anti-downgrade, y DoS/crash del parser).
- Tensor cifrado adicional `secret.bonus_challenge_flag_utf8` en `layers/layer_00.wbv2` con flag de formato `FLAG{warpbit_v30_live_qwen25_1p5b_<24_lowercase_hex>}`.

## Casos de uso

- Auditoria de seguridad de pesos de LLM: investigadores pueden clonar el repositorio y el harness de pruebas (`tests/test_vault_v2_security.py`) para intentar romper la confidencialidad AEAD, la integridad del bundle o el parser, con compromisos SHA-256 publicados para verificar victorias.
- Evaluacion de esquemas de proteccion comercial de modelos: permite comparar el coste y la resistencia de un envelope DEK/KEK de dos destinatarios frente a alternativas como cifrado de disco o TEE, en un caso real de 1.5B parametros.
- Pruebas de despliegue en aceleradores heterogeneos: el runtime `warpbit` cubre CUDA, ROCm/HIP y Hygon DCU, por lo que el bundle sirve para validar pipelines de descifrado en RAM hacia VRAM en distintas plataformas.
- Formacion en criptografia aplicada a IA: el repositorio documenta cabeceras `.wbv2`, nonces STREAM, `file_salt` y MAC de bundle, util como material didactico para desarrolladores que disenan proteccion de pesos.
- Validacion de inferencia end-to-end con clave autorizada: con una clave de destinatario valida, el modelo puede ejecutarse en una RTX 3060 de 12 GB a 216.4 tok/s para tareas de generacion de texto y chat instructivo.
- Referencia para politicas anti-rollback en distribucion de modelos: los compromisos `bundle_mac_hmac_sha256` y `key_commitment_hmac_sha256` permiten verificar que un bundle no ha sido sustituido o degradado antes de cargarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento declarada por el autor es de inferencia con clave autorizada: 216.4 tok/s y 3.52 GiB de VRAM pico en una RTX 3060 de 12 GB con decodificacion CUDA Graph.

## Requisitos de hardware

- VRAM estimada para inferencia: 3.52 GiB pico segun el autor (formato WarpBit H4 4.125 b/w + embeddings Q4, con clave autorizada).
- GPU recomendadas: RTX 3060 12 GB verificada por el autor; el runtime soporta CUDA `sm_75–sm_120` (desde Turing hasta Blackwell), ROCm/HIP `gfx1100–gfx942` y Hygon DCU `gfx926/928/936`.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM efectiva; el caso verificado es RTX 3060 12 GB.
- Opciones de despliegue: runtime `warpbit` (libreria `warpbit`, descifrado en RAM hacia VRAM). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato cifrado.
- Latencia y throughput: 216.4 tok/s con CUDA Graph decode en RTX 3060 12 GB (dato del autor, con clave autorizada).
- Almacenamiento: 0.9 GB de repo, 0.864 GiB en 30 ficheros `.wbv2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32K (segun documentacion del base) | safetensors, Apache-2.0 | Abierto en Hugging Face |
| Jugan1996/Qwen2.5-1.5B-Instruct-WarpBit-VaultV3-Challenge | 1.5B | No disponible | `.wbv2` cifrado, Apache-2.0 | Pesos cifrados; claves retenidas |
| Otros modelos de ~1.5B instruct (p. ej. familias Llama 3.2 1B, Gemma 2 2B) | 1–2B | Variable | safetensors, licencias diversas | Abiertos |

La comparativa relevante es contra el propio modelo base: el checkpoint de este repositorio no anade capacidad al base, solo una capa de cifrado en reposo. Frente a otros modelos de ~1.5B, la diferencia no es de rendimiento sino de disponibilidad: aqui no hay pesos legibles sin clave.

## Limitaciones y advertencias

- Las claves de descifrado se retienen deliberadamente: el modelo no es utilizable para inferencia sin una clave autorizada de uno de los dos destinatarios (`prod-gateway-01` u `offline-recovery`).
- La licencia Apache-2.0 corresponde al modelo base; el uso del formato cifrado y del runtime `warpbit` puede estar sujeto a condiciones comerciales del proveedor (se mencionan SDKs comerciales y despliegue multi-GPU).
- El propio autor acota el alcance: una vez descifrados los pesos en VRAM, la extraccion desde memoria host o por DMA queda fuera del modelo de amenaza de software puro (requiere TEE o computacion confidencial).
- La rotacion `Rand-Sign H_128` solo ofrece ofuscacion de dominio; toda la confidencialidad e integridad recae en el AEAD `STREAM+CTX`.
- Riesgo de alucinacion y sesgos: no evaluados en esta model card; corresponden al modelo base Qwen2.5-1.5B-Instruct y no se documentan aqui.
- La model card no declara idiomas soportados ni longitud de contexto del checkpoint empaquetado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia independiente de uso en produccion.
- Los datos de rendimiento (216.4 tok/s, 3.52 GiB) son afirmaciones del autor, no verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen2.5-1.5B-Instruct-WarpBit-VaultV3-Challenge
- Dataset del reto: https://huggingface.co/datasets/Jugan1996/WarpBit-VaultKey-Security-Challenge
- GitHub del reto: https://github.com/Lishu-Technologies/WarpBit-VaultKey-Security-Challenge
- Gitee del reto: https://gitee.com/ma-chengyu/WarpBit-VaultKey-Security-Challenge
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
