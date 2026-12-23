# LocalSoul/Melody1437-26B-A4B-v2.0-Basalt

## Resumen

Melody1437-26B-A4B-v2.0-Basalt es un paquete cuantizado y convertido del modelo ReadyArt/Melody1437-26B-A4B-v2.0, un ajuste fino de roleplay erotico sobre Gemma 4 26B A4B de Google DeepMind. Lo publica LocalSoul y su unica aportacion es la conversion de pesos al formato propietario de Basalt, sin entrenamiento, fusion ni abliteracion adicional sobre los pesos de ReadyArt. La arquitectura es de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun indica el sufijo A4B.

El archivo resultante emplea cuantizacion NVFP4 para los expertos enrutados y FP8 para atencion, MLP y cabeza de salida, con la torre de vision en BF16. Incluye un drafter FP8 de google/gemma-4-26B-A4B-it-assistant para decodificacion especulativa. El peso total del repositorio es de 18,4 GB y el archivo principal ocupa 17,16 GiB.

Su relevancia es acotada: es un modelo de nicho (roleplay explicito para adultos) y su utilidad practica depende de disponer de GPU NVIDIA Blackwell (sm_120), ya que no carga en llama.cpp ni en herramientas derivadas. Para GGUF existe un repositorio alternativo de ReadyArt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B A4B) con torre de vision |
| Parametros totales | 26B (segun denominacion del modelo) |
| Parametros activos | 4B (segun sufijo A4B) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de ejecucion con `--max-context 32768`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, MLP, cabeza de salida y drafter), BF16 (torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 con terminos adicionales de ReadyArt (18+, uso personal, sin uso comercial) |
| Formato de pesos | `.basalt` (formato propietario de Basalt); GGUF disponible en repositorio separado de ReadyArt |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B A4B, un transformer de mezcla de expertos con 26.000 millones de parametros totales y unos 4.000 millones activos por token. ReadyArt realizo un ajuste fino orientado a roleplay erotico sobre este base, entrenando unicamente las capas de texto; la torre de vision se conserva del checkpoint original en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es la conversion a Basalt mediante el conversor del proyecto (commit `f2d533c78`), que produce un unico archivo con cuantizacion mixta: NVFP4 para expertos enrutados, FP8 para el resto de capas de texto y BF16 para vision. Se incluye un drafter FP8 de google/gemma-4-26B-A4B-it-assistant para decodificacion especulativa, aunque no esta ajustado al modelo de ReadyArt. El motor Basalt permite razonamiento configurable (`--reasoning-effort none`), KV cache en FP8 y vision dinamica.

## Capacidades

- Generacion de texto y roleplay conversacional multi-turno, con enfasis en contenido explicito para adultos (18+).
- Entrada multimodal de imagen y texto (`image-text-to-text`), con torre de vision incluida en BF16.
- Decodificacion especulativa mediante drafter FP8 incluido en el paquete.
- Razonamiento configurable mediante el parametro `--reasoning-effort` del motor Basalt.
- KV cache en FP8 y gestion dinamica de vision para reducir huella de memoria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional para adultos: el modelo esta ajustado especificamente para este fin y requiere un system prompt estructurado de roleplay, segun indica ReadyArt. La ventana de 32.768 tokens permite mantener conversaciones largas con historial extenso.
- Generacion de narrativa erotica interactiva: con temperatura 0.8, top_p 0.95 y min_p 0.03, el modelo produce texto creativo coherente en sesiones de escritura asistida, siempre en contexto personal y no comercial.
- Experimentacion con cuantizacion NVFP4 en GPU Blackwell: el paquete sirve como caso practico de despliegue de un MoE de 26B en 16 GB de VRAM mediante cuantizacion mixta NVFP4/FP8, con decodificacion especulativa.
- Evaluacion de motores alternativos a llama.cpp: permite probar el motor Basalt 0.9.0 con entrada de texto e imagen en GPUs sm_120, comparando latencia y calidad frente a la ruta GGUF.
- Investigacion sobre ajustes finos de nicho: util para estudiar como un tune de roleplay sobre un MoE multimodal conserva la torre de vision original y como afecta la cuantizacion a la coherencia narrativa.
- Desarrollo de interfaces de chat personalizadas: el tokenizer y la plantilla de chat provienen del checkpoint fuente, lo que facilita integrar el modelo en frontends conversacionales propios en entornos personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 17,16 GiB; se ha probado con exito en una RTX 5060 Ti de 16 GB con KV cache en FP8 y contexto de 32.768 tokens, lo que indica que cabe en 16 GB con cuantizacion NVFP4/FP8.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como la RTX 5060 Ti 16 GB empleada en las pruebas. No se indica compatibilidad con A100, H100 ni RTX 4090, y el formato `.basalt` esta orientado a sm_120.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB (Blackwell). En GPUs no Blackwell no hay soporte documentado para este formato.
- Opciones de despliegue: motor Basalt 0.9.0 con el comando `basalt serve`; no carga en llama.cpp ni en herramientas derivadas. Para GGUF existe el repositorio ReadyArt/Melody1437-26B-A4B-v2.0-GGUF.
- Latencia y throughput estimados: no disponible. Se menciona decodificacion especulativa con drafter FP8, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Melody1437-26B-A4B-v2.0-Basalt | 26B totales / 4B activos | 32.768 | `.basalt` (NVFP4/FP8) | Apache 2.0 + terminos ReadyArt | Solo Blackwell sm_120, roleplay 18+ |
| ReadyArt/Melody1437-26B-A4B-v2.0 | 26B totales / 4B activos | No disponible | safetensors BF16 | Apache 2.0 + terminos ReadyArt | Checkpoint fuente sin cuantizar |
| ReadyArt/Melody1437-26B-A4B-v2.0-GGUF | 26B totales / 4B activos | No disponible | GGUF | Apache 2.0 + terminos ReadyArt | Compatible con llama.cpp |
| Gemma 4 26B A4B (base) | 26B totales / 4B activos | No disponible | safetensors | Licencia de Google (no disponible en detalle) | Modelo base multimodal de Google DeepMind |

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para producir contenido sexual explicito y su uso esta restringido a mayores de 18 anos.
- Restricciones de licencia: aunque la licencia base es Apache 2.0, ReadyArt anade terminos propios que exigen mayoria de edad, responsabilidad total del usuario sobre lo generado y uso exclusivamente personal, sin animo de lucro ni uso comercial en la medida en que la licencia original lo permita.
- Compatibilidad de hardware muy restringida: el archivo `.basalt` solo se ejecuta en GPUs NVIDIA Blackwell (sm_120) con el motor Basalt; no carga en llama.cpp ni en herramientas derivadas.
- Drafter no ajustado: el modelo de decodificacion especulativa es el asistente oficial de Google, no afinado para este tune, por lo que la aceleracion puede no ser optima.
- Dependencia de prompt estructurado: ReadyArt indica que el modelo necesita un system prompt de roleplay estructurado para funcionar correctamente.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de sesgo ni de fiabilidad; al tratarse de un tune de roleplay sin benchmarks, el riesgo de contenido inconsistente o inapropiado en produccion es alto.
- Sin datos de benchmarks: no existen metricas publicadas que permitan comparar su calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte y comunidad muy limitado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/LocalSoul/Melody1437-26B-A4B-v2.0-Basalt
- Modelo base (ReadyArt): https://huggingface.co/ReadyArt/Melody1437-26B-A4B-v2.0
- Version GGUF de ReadyArt: https://huggingface.co/ReadyArt/Melody1437-26B-A4B-v2.0-GGUF
- Drafter (Google): https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Motor y conversor Basalt: https://github.com/jesdga95/basalt
