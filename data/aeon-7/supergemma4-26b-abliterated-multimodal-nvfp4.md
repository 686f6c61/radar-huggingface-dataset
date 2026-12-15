# AEON-7/supergemma4-26b-abliterated-multimodal-nvfp4

## Resumen

SuperGemma4 26B Abliterated Multimodal NVFP4 es una version cuantizada en NVFP4 del modelo multimodal Jiunsong/supergemma4-26b-abliterated-multimodal, publicado por el usuario AEON-7. Se trata de un Gemma 4 de 26.000 millones de parametros con arquitectura Mixture-of-Experts (MoE) dispersa, de los cuales unos 4.000 millones estan activos por token, con capacidad de vision-lenguaje, razonamiento con modo thinking y soporte de tool calling. El modelo base ha sido sometido a un proceso de abliteration (eliminacion de mecanismos de rechazo), lo que da lugar a una variante sin censura.

La cuantizacion se ha realizado con NVIDIA ModelOpt 0.43 usando la configuracion NVFP4_DEFAULT_CFG sobre una GPU Blackwell nativa, preservando el codificador visual en BF16 completo. El autor reporta un rendimiento agregado pico de 1.890 tokens por segundo con 256 peticiones concurrentes sobre DGX Spark (GB10). El checkpoint esta pensado para despliegue en produccion con vLLM sobre hardware Blackwell (SM 10.0+), e incluye requisitos de servicio muy especificos (imagen de contenedor concreta, variables de entorno, parches de codigo) sin los cuales el modelo produce salidas corruptas.

Su relevancia actual radica en que demuestra un flujo completo de cuantizacion FP4 nativa para un MoE multimodal de gran tamano, con decodificacion especulativa descartada por incompatibilidad y con cache KV en FP8, orientado a despliegues de alto throughput en hardware ARM64/Blackwell como DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) disperso con sliding-window attention; vision-language (image-text-to-text) |
| Parametros totales | 26B (segun nombre del modelo y tags; recuento de parametros sin verificar por el autor) |
| Parametros activos | 4B (segun tag `4b-active`; sin verificar) |
| Longitud de contexto | 65.536 tokens (configurado como `--max-model-len 65536` en el ejemplo de servicio verificado) |
| Tipos de cuantizacion | NVFP4 (pesos, formato nativo de 4 bits), cache KV en FP8 (`fp8_e4m3`); codificador visual en BF16 completo; tag adicional `8-bit` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma |
| Formato de pesos | safetensors (formato modelopt NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts disperso de 26B con aproximadamente 4B de parametros activos por token, derivado de la familia Gemma 4 de Google. Incorpora atencion de ventana deslizante (sliding-window attention), chunked prefill y prefix caching en el servidor, y un codificador visual integrado que lo habilita como modelo vision-lenguaje. La cuantizacion NVFP4 se aplica a los pesos del transformer con escalas descompuestas por experto, mientras que el codificador visual se mantiene integro en BF16.

El modelo base procede de Jiunsong/supergemma4-26b-abliterated-multimodal, una variante abliterated (sin mecanismos de rechazo) del Gemma 4 multimodal. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; tampoco documenta innovaciones de entrenamiento especificas. La cuantizacion se llevo a cabo con NVIDIA ModelOpt 0.43 en una GPU Blackwell nativa, con un flujo verificado de calibracion, exportacion, servicio en DGX Spark y benchmark de concurrencia de 1 a 256. Un detalle tecnico relevante es que la decodificacion especulativa EAGLE3 de Gemma 4 no esta soportada en upstream, por lo que el despliegue debe omitirla.

## Capacidades

- Generacion de texto conversacional e instructiva en ingles.
- Razonamiento con modo thinking (etiquetas think) y parser de razonamiento `gemma4` en vLLM.
- Generacion de codigo y escritura creativa.
- Capacidades multimodales de vision-lenguaje (image-text-to-text).
- Tool calling y function calling, con parser `gemma4` y `--enable-auto-tool-choice`.
- Flujos agenticos y razonamiento multi-paso.
- Contexto largo de hasta 65.536 tokens con chunked prefill y prefix caching.
- Variante abliterated: comportamiento sin rechazos (refusal-removed), orientada a contenido sin filtro.
- Compatibilidad con API compatible con OpenAI mediante vLLM.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles con hasta 65.536 tokens de contexto, usando prefix caching para reutilizar el historial y tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: al soportar function calling y parser de herramientas en vLLM, puede integrarse en pipelines de CI/CD para autocompletado, revision o generacion de tests, siempre que el despliegue cumpla los requisitos de hardware Blackwell.
- Analisis de documentos con imagenes: su codificador visual en BF16 permite describir, resumir o extraer informacion de capturas, diagramas o paginas escaneadas dentro de un flujo de texto.
- Agentes autonomos multi-paso: el modo thinking y el soporte de tool calling habilitan agentes que planifican, invocan herramientas y razonan sobre resultados intermedios.
- Despliegue de alto throughput en DGX Spark: el autor reporta 1.890 tok/s agregados con 256 peticiones concurrentes, adecuado para servir muchos usuarios sobre un unico GB10.
- Escritura creativa sin filtros: la variante abliterated esta orientada a generacion de ficcion o contenido que otros modelos rechazarian, con las advertencias legales y eticas correspondientes.
- Evaluacion de tecnicas de cuantizacion FP4: sirve como referencia practica de un flujo ModelOpt NVFP4 con MoE y cache KV FP8 para investigadores que estudien perdida de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado por el autor es de throughput de servicio:

| Metrica | Valor |
|---|---|
| Throughput agregado pico | 1.890 tok/s |
| Concurrencia | 256 peticiones concurrentes |
| Hardware | DGX Spark (GB10, SM 12.0) |
| Configuracion | vLLM con NVFP4, cache KV FP8, Marlin MoE forzado |

## Requisitos de hardware

- GPU Blackwell nativa obligatoria (SM 10.0 o superior): verificado en GB10 (SM 12.0, DGX Spark) y RTX PRO 6000 Blackwell (SM 12.1); deberia funcionar en B200/GB200 (SM 10.0). Las GPU Ampere y Ada no tienen ruta de computo FP4 nativa.
- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 98,9 GB y el ejemplo de servicio usa `--gpu-memory-utilization 0.70` con tensor-parallel-size 1, lo que sugiere un despliegue de un solo nodo con memoria unificada amplia (tipo DGX Spark).
- No cabe en GPU de consumo convencionales sin ruta FP4 nativa; el requisito de SM 10.0+ excluye las RTX 40 y anteriores.
- Opciones de despliegue: vLLM 0.19.1rc1.dev110 o posterior con kernels FP4 compilados para Blackwell, usando la imagen `ghcr.io/aeon-7/vllm-spark-gemma4-nvfp4-awq:latest`; requiere `--quantization modelopt`, `VLLM_TEST_FORCE_FP8_MARLIN=1`, `VLLM_MARLIN_USE_ATOMIC_ADD=1` y dos parches de codigo montados (`gemma4_patched.py` y `serving_chat_patched.py`). No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Latencia: no disponible; solo se reporta throughput agregado pico de 1.890 tok/s a 256 concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SuperGemma4 26B Abliterated Multimodal NVFP4 (este) | 26B totales / ~4B activos | 65.536 | Gemma | Hugging Face, vLLM con imagen especifica | Cuantizado NVFP4, multimodal, abliterated, solo ingles |
| Jiunsong/supergemma4-26b-abliterated-multimodal | 26B totales / ~4B activos | no disponible | Gemma | Hugging Face | Modelo base sin cuantizar del que deriva este checkpoint |
| Gemma 4 26B multimodal (familia original de Google) | 26B totales / ~4B activos | no disponible | Gemma | Hugging Face / Google | Version no abliterated ni cuantizada en NVFP4; datos exactos no disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Modelo abliterated: se han eliminado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado y complica el cumplimiento normativo en produccion.
- Riesgo de alucinacion propio de modelos de lenguaje; el modo thinking no elimina este riesgo.
- Restricciones de licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma, que imponen obligaciones adicionales de uso aceptable.
- Requisitos de despliegue fragiles: usar la imagen equivocada, omitir variables de entorno, montar `modelopt_patched.py` o usar `compressed-tensors` provoca crashes o salidas corruptas (por ejemplo, `"-Hello-Hello-"` o contenido vacio).
- Hardware muy restringido: requiere GPU Blackwell nativa (SM 10.0+); no funciona en Ampere, Ada ni GPU de consumo habituales.
- Decodificacion especulativa EAGLE3 no soportada en upstream para Gemma 4; montar `eagle_patched.py` produce `AttributeError: image_token_index`.
- El recuento de parametros (26B totales, 4B activos) no esta verificado por el autor segun la propia metadata.
- El tamano del repositorio (98,9 GB) es elevado para un modelo cuantizado a 4 bits, lo que conviene tener en cuenta al planificar almacenamiento y transferencia.
- No se han publicado benchmarks de calidad, por lo que no hay evidencia objetiva del impacto de la cuantizacion NVFP4 ni de la abliteration en el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEON-7/supergemma4-26b-abliterated-multimodal-nvfp4
- Modelo base: https://huggingface.co/Jiunsong/supergemma4-26b-abliterated-multimodal
- Imagen de contenedor vLLM: ghcr.io/aeon-7/vllm-spark-gemma4-nvfp4-awq:latest
- Enlaces de soporte del autor (LotusMake): https://lotusmake.com/support
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs o repositorios adicionales.
