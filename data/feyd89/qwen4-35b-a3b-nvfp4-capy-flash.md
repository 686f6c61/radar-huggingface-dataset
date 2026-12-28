# Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-NVFP4-capy-flash es un artefacto cuantizado listo para servir del modelo Qwen/Qwen4-35B-A3B de Qwen, publicado por el usuario Feyd89 y empaquetado específicamente para el motor de inferencia capy-flash (v0.17.0 o superior) en su perfil 35b-a3b. Su objetivo es ejecutar un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos sobre dos tarjetas GPU de 16 GB en paralelo tensorial, manteniendo todos los expertos enrutados residentes en VRAM, con decodificación especulativa MTP, soporte de imagen y una ventana de contexto de hasta 1.048.576 tokens con la caché KV en RAM.

La relevancia del artefacto radica en la cuantización NVFP4 (W4A16 para los expertos enrutados, con activaciones en BF16), aplicada directamente desde la release BF16 del modelo base mediante la receta `qwen3_8_flash_next_nvfp4_a16`. El autor documenta que la degradación frente al modelo BF16 es mínima: divergencia KL media de 0,0245 ± 0,0021 sobre los tokens generados en 36 conversaciones, con un 95,3 % de coincidencia en el token top. El repositorio ocupa 85,6 GB y acumula 14.708 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (routed experts NVFP4 W4A16) con atencion, Gated DeltaNet, shared-expert, hyper-connections, indexer, capa MTP de decodificacion especulativa y torre de vision |
| Parametros totales | 35.000 millones (familia 35B-A3B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens con la caché KV en RAM; 449.280 tokens con dos GPU de 16 GB en paralelo tensorial y `--kv-capacity auto` (755.648 con `--kv-dtype nvfp4`) |
| Tipos de cuantizacion | Expertos enrutados: NVFP4 W4A16; expertos del MTP: NVFP4 con activaciones de 4 bits; atencion, DeltaNet, shared-expert, hyper-connections, indexer y proyecciones KV: Q8 (grupos de 32); head de salida: Q6 (grupos de 64); tabla de embeddings n-gram: FP8 E4M3 con escala BF16 por fila; torre de vision: Q8; routers, gates, normas y convoluciones: BF16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; menciona textos de prueba en ingles, italiano y code) |
| Licencia | apache-2.0 |
| Formato de pesos | Artefacto nativo `ninfer` (dos ficheros: `.ninfer` y `.ninfer.part-0001`, 42.810.509.056 bytes en total) acompanado del fichero `.conversion.json` y una shortlist del draft head |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Qwen con 40 capas de texto y 256 expertos enrutados por capa; el artefacto involucra en total 35.000 millones de parametros con 3.000 millones activos por token. Junto a los expertos enrutados, el modelo incorpora atencion (con cache KV), capas Gated DeltaNet con parametros de decaimiento en FP32, modulos shared-expert, hyper-connections, un indexer y una tabla de embeddings n-gram de 160.003.584 filas por 128 dimensiones (20,8 GB en FP8 E4M3). Ademas, dispone de una torre de vision con profundidad 27 y anchura 1152 que mapea sus特征的 a 2048 mediante un merger, y de una capa MTP (Multi-Token Prediction) que habilita decodificacion especulativa. El autor indica que Qwen reentreno esta capa MTP (commit `e45bb952`) sin modificar el resto de pesos.

La cuantizacion se aplico sobre la release BF16 con la receta `qwen3_8_flash_next_nvfp4_a16`, sin datos de calibracion (los expertos enrutados usan pesos NVFP4 con activaciones BF16; los del MTP son NVFP4 de 4 bits con escalas derivadas solo de los pesos). El proceso de conversion esta documentado en el informe `.conversion.json` del 7 de diciembre. No se describe en la informacion disponible la composicion del dataset de entrenamiento original ni si hubo etapas de RLHF o DPO. Una innovacion destacable es la shortlist del draft head: un fichero de 0,7 MB con 117.053 tokens que el componente MTP puntua en lugar de los 248.320 del vocabulario completo; cada borrador se sigue verificando contra el vocabulario completo para no alterar el texto.

## Capacidades

- Generacion de texto, razonamiento y modo thinking (la model card menciona que el modelo puede pensar largo tiempo y cierra su razonamiento 8.000 tokens antes de `max_tokens` con `--answer-reserve`).
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`), gracias a la torre de vision Q8 integrada.
- Razonamiento matematico y codigo con reasoning activado.
- Decodificacion especulativa mediante capa MTP y shortlist de vocabulario, con verificacion frente al vocabulario completo.
- Conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens con KV en RAM).
- Gestion de contexto con la cache KV repartida entre VRAM y RAM (`--kv-ram-active`) y precisiones de KV configurables (int8, bf16, nvfp4).
- Control de scripts CJK para evitar deriva de idioma (`--mask-scripts cjk`).
- No se menciona soporte de tool calling ni de uso de agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con Ventanas de decenas de miles de tokens gracias a la cache KV en RAM, mientras que los expertos enrutados permanecen en VRAM y mantienen la latencia de decodificacion controlada sobre dos tarjetas de 16 GB.
- Analisis de documentos y preguntas sobre imagenes: al soportar entrada de imagen y texto, se puede usar para extraer informacion de capturas, diagramas o paginas escaneadas dentro de un contexto muy amplio, sin cambiar de modelo ni de servidor.
- Asistentes de programacion con razonamiento: el modo thinking permite generar y revisar codigo en conversaciones largas; el preset `--profile 35b-a3b` optimiza el prefill en bloques de hasta 8192 tokens, lo que reduce la espera en prompts grandes.
- Procesamiento de codigo y matematicas con contexto extenso: el modelo obtiene 0,932 en el subconjunto de GSM8K y 0,697 en MMLU-Pro usado por capy-flash para comparar builds, lo que lo hace adecuado para experimentos reproducibles con reasoning activado.
- Servicio local de bajo coste en dos GPU consumer o profesionales de 16 GB: el artefacto esta pensado para ejecutarse en paralelo tensorial en dos tarjetas con todos los expertos en VRAM, evitando el offload tipico de moEs grandes a CPU.
- Generacion multilingue con control de deriva: con `--mask-scripts cjk` se puede forzar que las respuestas en italeario o ingles no contaminen el texto con caracteres chinos, japoneses o coreanos, util para productos cuyo idioma principal no es CJK.
- Investigacion en cuantizacion: el artefacto incluye mediciones KL, perplexity y coincidencia de token frente a BF16 y FP32, por lo que sirve como referencia directa para validar precision numerica de NVFP4 en pipeline de evaluacion reproducible.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| KL divergencia media (tokens escritos, 36 conversaciones, 12.153 posiciones) | 0,0245 ± 0,0021 | BF16, con cache KV int8 |
| Coincidencia de token top | 95,3 % | BF16 |
| Perplexity relativa | x0,999 | BF16 |
| KL divergencia media (16 textos de 1.024 tokens, ingles, italiano, codigo, matematicas y chats Qwen4) | 0,095 (mediana 0,010) | FP32 |
| Coincidencia de token top | 91,6 % | FP32 |
| Perplexity relativa | x1,011 | FP32 |
| GSM8K (subconjunto de capy-flash, reasoning activado) | 0,932 (de 161 preguntas) | BF16 |
| MMLU-Pro (subconjunto de capy-flash, reasoning activado) | 0,697 (de 228 preguntas) | BF16 |
| KL con cache KV en bf16 (misma medicion de conversaciones) | 0,0248 | BF16 |
| Basalt NVFP4 del mismo modelo (28 conversaciones, textos distintos) | 0,0230 ± 0,0028 | BF16 |

Los subconjuntos de GSM8K y MMLU-Pro usados por capy-flash seleccionan preguntas donde las builds difieren, segun advierte el autor, por lo que no representan los benchmarks completos.

## Requisitos de hardware

- VRAM: aproximadamente 16 GB por tarjeta en la configuracion de dos tarjetas de 16 GB en paralelo tensorial; con `--kv-capacity auto` se logran 449.280 tokens de contexto usando la cache KV en RAM y 755.648 con `--kv-dtype nvfp4`. El contexto de 262.144 tokens del lanzador ocupa 748 MiB menos por tarjeta que en versiones previas del motor.
- GPU recomendadas: dos GPU de 16 GB, en principio cualquier tarjeta con soporte NVFP4 y conectividad entre tarjetas, como RTX 4080/5080 o A4000. No se especifican otros modelos en la informacion disponible.
- GPU consumer: el artefacto esta disenado para caber en dos tarjetas consumer de 16 GB; no se detalla soporte en una sola tarjeta.
- Opciones de despliegue: capy-flash v0.17.0 o superior (v0.21.0 recomendada por la mejora de capacidad KV), con `--profile 35b-a3b`, `--kv-ram-active`, `--prefill-chunk auto` y `--mask-scripts cjk` opcional. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la decodificacion pasa de 362 a 421 tok/s tras renovar la capa MTP, y de 420 a 447 tok/s con la shortlist del draft head; el prefill es aproximadamente un 30 % mas rapido con v0.17.8 (31-39 % con `--kv-ram-active`) y una peticion decodifica aproximadamente un 3 % mas rapido en v0.21.0. El coste es de aproximadamente 0,8 GiB adicionales de VRAM por tarjeta al usar el chunk de prefill mas wide.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-capy-flash (este) | 35B totales / 3B activos | Hasta 1.048.576 con KV en RAM | apache-2.0 | ninfer / capy-flash | Cuantizacion NVFP4 verificada con KL 0,0245 frente a BF16 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | Segun configuracion del release | apache-2.0 | tokens/transformers | Referencia de precision y texto; no cabe en dos GPU de 16 GB |
| Build NVFP4 de Basalt | 35B totales / 3B activos | no disponible | no disponible | no disponible | KL 0,0230 ± 0,0028 sobre 28 conversaciones propias; textos distintos a los de este artefacto |
| Alternativas de otros motores (vLLM, llama.cpp) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos sobre builds comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de deriva de idioma: la model card advierte de que el modelo a veces inserta palabras chinas en respuestas en italiano o ingles; `--mask-scripts cjk` lo mitiga, pero no debe usarse si se escriben idiomas CJK.
- El modelo no es el BF16 original: la cuantizacion NVFP4 implica una divergencia no nula (KL 0,0245 ± 0,0021 en tokens generados y 0,095 en lectura de texto), aunque la coincidencia de token top es alta.
- Las puntuaciones de GSM8K y MMLU-Pro son sobre subconjuntos seleccionados donde las builds difieren y no deben citarse como resultados completos de benchmark.
- El modo thinking puede agotar `max_tokens` si no se activa `--answer-reserve`, que es el comportamiento por defecto pero conviene verificar en produccion.
- Requiere hardware con soporte NVFP4 y dos GPU de 16 GB; no se documenta funcionamiento en configuraciones mas pequenas ni en un solo dispositivo.
- La licencia apache-2.0 condiciona el uso comercial a las obligaciones estándar de atribución y conservación del aviso; no hay restricciones adicionales documentadas por el autor.
- La lista de idiomas soportados no se declara; los benchmarks citados cubren ingles, italiano, codigo y matematicas.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la capa MTP renovada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio del motor capy-flash: https://github.com/ValerioDolci/capy-flash
- Notas de la version v0.21.0: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.21.0
- Notas de la version v0.17.8: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.17.8
- Notas de la version v0.17.3: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.17.3
- Metodologia de evaluacion de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
