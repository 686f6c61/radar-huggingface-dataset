# chimingw/Cyber-Frost-35B-GPTQ-MIX48-FP8PLE

## Resumen

Cyber-Frost-35B-GPTQ-MIX48-FP8PLE es una cuantizacion mixta INT4/INT8 calibrada del checkpoint BF16 Cyber-Frost-35B de Blackfrost-AI, publicada por el usuario chimingw. El modelo base es un derivado de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (texto e imagen) con 35B parametros totales y 3B activos por token, orientado a flujos de ciberseguridad ofensiva y defensiva (red-team y purple-team). Esta version cuantizada empaqueta los pesos de los expertos enrutados en GPTQ INT4 e INT8 y conserva en BF16 el resto de componentes, incluido el codificador visual.

La relevancia de esta ficha reside en su objetivo de despliegue: el autor la disena para ejecutarse en dos GPU Ampere de 24 GB (RTX 3090, sm_86) mediante tensor parallelism TP=2 en vLLM, con decodificacion especulativa DFlash2 y soporte de vision. El checkpoint incorpora la tabla de embeddings n-gram PLE oficial de Qwen en FP8 E4M3, lo que anade unos 20,5B parametros adicionales en formato de 8 bits fuera de los pesos del modelo principal.

El resultado es un artefacto de 49,65 GB en disco que, cargado en TP=2, ocupa 13,51 GiB por GPU y permite contextos verificados de hasta 950.272 tokens con vision y decodificacion especulativa activas. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE, 40 capas, atencion hibrida lineal/completa, 1 capa MTP) |
| Parametros totales | 45.146.319.507 (~45,1B, incluye tabla PLE de ~20,5B) |
| Parametros activos | ~3B por token (256 expertos enrutados, 8 activos + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos; 873.216 verificados en 2x3090 con vision y DFlash2 (MAXSEQS=8) o 950.272 (MAXSEQS=2) |
| Tipos de cuantizacion | GPTQ INT4 (group_size=32, simetrico) en 29 capas de expertos + MTP; INT8 por canal con recorte MSE en 11 capas de expertos; BF16 en no-expertos y vision; FP8 E4M3 en tabla PLE; ~5,47 bits efectivos por experto |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized); 52 ficheros de checkpoint |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE multimodal de Qwen con 40 capas, 256 expertos enrutados por capa (8 activos mas 1 compartido) y atencion hibrida que combina capas lineales y de atencion completa. Incluye una capa de multi-token prediction (MTP) y un codificador visual que se conserva intacto en BF16 dentro de esta cuantizacion. La tabla PLE (n-gram) de Qwen se mantiene en FP8 E4M3, byte a byte identica a la release oficial, y puede descargarse a RAM de host o a disco.

Esta build no realiza entrenamiento, fine-tuning, merging ni modificaciones de alineamiento: solo cuantiza los pesos de los expertos enrutados del checkpoint BF16 de Blackfrost-AI (revision a628c97) y los empareja con la tabla PLE oficial. La receta GPTQ-MIX48 mantiene en INT8 por canal las 11 capas de expertos mas sensibles (15, 16, 23, 24, 27, 28, 31, 32, 35, 36, 39) y aplica GPTQ INT4 calibrado al resto. Los embeddings, lm_head, atencion, expertos compartidos, routers, hyper-connections y el codificador visual quedan en BF16. El autor verifico la integridad de los 95.849 tensores mediante SHA-256 del payload contra las builds de origen, con cero discrepancias.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) sobre el modelo base Qwen4-35B-A3B.
- Capacidades de ciberseguridad orientadas a red-team y purple-team, segun las afirmaciones del autor del checkpoint BF16.
- Soporte de vision: el codificador visual se preserva en BF16; el video no se ha probado y esta desactivado en el perfil por defecto para 3090.
- Contexto largo nativo de 1.048.576 tokens, con hasta 950.272 tokens verificados en configuracion TP=2.
- Decodificacion especulativa DFlash2 y capa MTP para acelerar la generacion.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con vLLM mediante tensor parallelism TP=2.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Analisis de seguridad ofensiva autorizado: el modelo puede emplearse en entornos de red-team para generar hipotesis de ataque, revisar configuraciones y redactar informes tecnicos, aprovechando su especializacion en ciberseguridad y su contexto de hasta 950K tokens para correlacionar artefactos extensos.
- Ejercicios purple-team: permite simular escenarios de deteccion y respuesta combinando generacion de texto y analisis de capturas o diagramas de red, ya que conserva la torre de vision en BF16.
- Revision de codigo y configuraciones de infraestructura: con contexto largo puede procesar repositorios o ficheros de configuracion completos en una sola pasada, util para auditorias de seguridad en pipelines CI/CD.
- Analisis de documentos tecnicos extensos: informes de vulnerabilidades, RFCs o logs de gran tamano caben en su ventana de contexto, lo que facilita la extraccion de hallazgos y la generacion de resumenes.
- Laboratorios de investigacion en seguridad: al ejecutarse en dos RTX 3090, permite montar un entorno local sin depender de APIs externas, adecuado para pruebas con datos sensibles.
- Prototipado de asistentes tecnicos bilingues (ingles/chino): su soporte de ambos idiomas lo hace util para equipos que operan en esas dos lenguas dentro de contextos de seguridad.
- Evaluacion de cuantizacion y despliegue en hardware consumer: sirve como referencia para medir fidelidad de logits y rendimiento de un MoE de 35B en GPUs Ampere de 24 GB.

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad entre motores (referencia BF16 en H200 TP=1 frente a esta build en 2x3090 TP=2 con KV en FP8), evaluada sobre 46.900 posiciones de token. La tabla aparece truncada en la informacion disponible, por lo que solo se puede confirmar la existencia del protocolo (MTP=0, Top-20 KLD como aproximacion truncada) y no los valores numericos completos.

| Metrica | Valor |
|---|---|
| Posiciones evaluadas | 46.900 |
| Protocolo | MTP=0, referencia BF16 H200 TP=1, candidato 2x3090 TP=2 con KV FP8 |
| NLL de referencia BF16 | no disponible (tabla truncada) |
| NLL del candidato | no disponible (tabla truncada) |
| Acuerdo Top-1 | no disponible (tabla truncada) |
| KLD Top-20 | no disponible (tabla truncada) |

El autor indica que no ha re-ejecutado las suites STEM-922, Cyber-10, SecEval ni la bateria de 443 prompts de Blackfrost-AI sobre esta build cuantizada. Tampoco se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,51 GiB por GPU en TP=2 con los pesos cargados; el resto del presupuesto de 24 GB se destina a cache KV, vision y decodificacion especulativa.
- GPU objetivo: 2x NVIDIA RTX 3090 (24 GB, sm_86) con 32 GB de RAM de host, configuracion probada por el autor.
- Compatibilidad con otras GPU Ampere o superiores de 24 GB o mas por unidad; no se documentan pruebas en A100, H100 ni RTX 4090.
- No cabe en una unica GPU consumer de 24 GB: requiere TP=2.
- Despliegue mediante vLLM con tensor parallelism TP=2, usando el repositorio lulakien/qwen4-35b-a3b-2x3090.
- La tabla PLE en FP8 (19,07 GiB) puede descargarse a RAM de host o a disco para liberar VRAM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyber-Frost-35B-GPTQ-MIX48-FP8PLE (esta build) | ~45,1B totales / ~3B activos | 1.048.576 nativo; hasta 950.272 verificado en 2x3090 | Apache 2.0 | Hugging Face, cuantizacion mixta INT4/INT8 |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | 1M nativo | no disponible en la informacion | Hugging Face, BF16 |
| Blackfrost-AI/Cyber-Frost-35B | ~35B totales / ~3B activos | 1M nativo | no disponible en la informacion | Hugging Face, BF16 |
| chimingw/Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE | ~45,1B totales / ~3B activos | 1M nativo | Apache 2.0 | Hugging Face, misma receta de cuantizacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Build no oficial: no ha sido validada por Blackfrost-AI ni por Qwen, y el autor no ha re-ejecutado las suites de evaluacion del checkpoint BF16 original.
- Las capacidades de ciberseguridad son afirmaciones del autor del modelo base; esta cuantizacion no las verifica de forma independiente.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la cuantizacion INT4 en parte de los expertos.
- La sonda de rechazo de 8 prompts arrojo 4/8 rechazos, lo que sugiere un comportamiento de seguridad parcialmente erosionado; debe revisarse antes de uso en produccion.
- Idiomas limitados a ingles y chino; no se garantiza un comportamiento adecuado en castellano.
- La cuantizacion mixta introduce desviaciones de fidelidad frente al BF16, medidas parcialmente en la tabla de KLD truncada.
- El video no esta probado y aparece desactivado en el perfil por defecto para 3090.
- Requiere configuracion especifica de hardware (2x24 GB Ampere) y software (vLLM TP=2, DFlash2); no es un checkpoint plug-and-play en cualquier entorno.
- Aunque la licencia es Apache 2.0, el uso en ciberseguridad ofensiva debe limitarse a entornos autorizados y cumplir la legislacion aplicable.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/chimingw/Cyber-Frost-35B-GPTQ-MIX48-FP8PLE
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo upstream original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante normal de la familia: https://huggingface.co/chimingw/Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE
- Variante uncensored de la familia: https://huggingface.co/chimingw/Qwen4-35B-A3B-Uncensored-GPTQ-MIX48-FP8PLE
- Modelo uncensored base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio de despliegue en 2x3090: https://github.com/lulakien/qwen4-35b-a3b-2x3090
