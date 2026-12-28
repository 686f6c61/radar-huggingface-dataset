# koolara/G4-MeroMero-26B-A4B-Hybrid-Global5-GGUF

## Resumen

G4-MeroMero-26B-A4B Hybrid-Global5 es una cuantización GGUF de precisión mixta del modelo zerofata/G4-MeroMero-26B-A4B, un merge de 25.233.142.046 parámetros (denominado 26B-A4B) construido sobre la base Gemma 4 26B-A4B de Google DeepMind. El modelo original está afinado para roleplay, escritura creativa, narrativa y conversación, con sesgo bajo de rechazo (low-refusal) y contenido no apto para todo público. koolara publica esta variante aplicando el método Hybrid-Global5 de Sunny, que empareja dos GGUF del mismo peso sin recuantizar.

La relevancia práctica está en el equilibrio entre huella y calidad: el archivo ocupa 14,71 GiB frente a 21,08 GiB del Q6_K y 25,02 GiB del Q8_0, manteniendo en 6/8 bits todo lo crítico (atención, embedding atado, FFN compartida, routers y expertos enrutados de las 5 capas globales) y bajando a 4 bits solo los expertos enrutados de las 25 capas de ventana deslizante. El autor reporta 62–64 tok/s de decodificación con contexto de 64K y caché KV en f16 sobre una RTX 3070 Laptop de 8 GB.

La ficha cubre solo lo documentado en la información disponible; los datos ausentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida derivada de Gemma 4 26B-A4B (25 capas de atención de ventana deslizante de 1.024 tokens + 5 capas globales de atención completa; 30 bloques) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (denominación A4B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | 64K (configuración recomendada por el autor) |
| Tipos de cuantizacion | Precisión mixta: Q6_K (181 tensores), Q8_0 (35), F32 (392), IQ4_XS (25, expertos gate_up de capas deslizantes), IQ4_NL (25, expertos down de capas deslizantes) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base es Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3, 658 tensores, alineación 32; 14,71 GiB (15.798.899.008 bytes); SHA-256 291c11c98078bc730918818688763573906cd4327403b624366194952b173e7a |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 26B-A4B con mezcla de expertos: 30 bloques, de los cuales 25 usan atención de ventana deslizante de 1.024 tokens y 5 son capas globales de atención completa (blk.5, 11, 17, 23 y 29), encargadas de la memoria de largo alcance. La FFN compartida, los routers, las normas y el embedding atado con la salida se conservan en 6/8 bits, igual que los expertos enrutados de las capas globales. El modelo base incorpora una fusión con ApocalypseParty/G4-26B-SFT-6, afinado con datos orientados a roleplay y escritura; los detalles de composición del dataset y de RLHF/DPO no están disponibles.

La innovación técnica de esta publicación es el empalme byte a byte de dos GGUF del mismo peso (zerofata Q6_K y zerofata IQ4_XS): no hay una segunda pasada de cuantización ni recálculo de escalas, por lo que el resultado es determinista y verificable por hash. Cada tensor se validó con SHA-256 de los 64 KiB iniciales y finales contra los bytes origen durante la construcción. La decodificación especulativa y las técnicas de atención lineal no están documentadas para este modelo.

## Capacidades

- Generación de texto conversacional y multi-turno, orientada a roleplay de personajes, narración y escritura creativa.
- Estilo de baja tasa de rechazo (low-refusal) y contenido NSFW/no apto para todo público, según los tags del autor.
- Contexto largo de hasta 64K tokens con caché KV en f16, útil para sesiones prolongadas de roleplay y documentos extensos.
- Soporte de plantilla de chat y tokenizador copiados literalmente del Q6_K de origen.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible) y con el ecosistema llama.cpp.
- Capacidad multimodal heredada de Gemma 4: el autor indica que la visión sigue funcionando si se adjunta el mmproj Q8_0 de Gemma 4 26B-A4B en CPU.
- Tool calling, function calling, agentes y modo thinking: no disponibles en la documentación proporcionada.

## Casos de uso

- Roleplay de personajes en local: el modelo está afinado para character-rp con baja tasa de rechazo y dispone de 64K de contexto, suficiente para mantener historial, ficha de personaje y escenas largas sin truncar.
- Escritura creativa y narrativa interactiva: la cuantización conserva en 6/8 bits la atención y las capas globales, que sostienen la coherencia argumental y el seguimiento de personajes en relatos extensos.
- Sesiones de chat largas en portátiles con GPU de 8 GB: el archivo de 14,71 GiB con caché MoE configurable permite ejecutar el modelo con caché KV f16 a 64K, lo que lo hace viable en hardware de consumo como una RTX 3070 Laptop.
- Prototipado de bots conversacionales sin requisitos de censura: útil para equipos que necesitan explorar conversaciones abiertas en un entorno aislado, con la advertencia de licencia y contenido que se detalla abajo.
- Procesamiento de documentos largos con descripción de imágenes: al cargar el mmproj Q8_0 en CPU, el modelo puede combinar contexto de 64K con entrada visual para tareas de resumen o diálogo sobre capturas y figuras.
- Sustitución de Q6_K/Q8_0 en despliegues con RAM limitada: ahorra unos 6,4 GiB respecto al Q6_K y 10,3 GiB respecto al Q8_0, reduciendo la presión de memoria en sesiones largas sin recuantizar los pesos críticos.
- Evaluación comparativa de técnicas de cuantización híbrida: el empalme determinista y verificable por SHA-256 sirve como referencia reproducible para estudiar el impacto de bajar a 4 bits solo los expertos de capas deslizantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado por el autor es velocidad de decodificación: 62–64 tok/s en generaciones de 512 tokens con contexto de 64K sobre una RTX 3070 Laptop de 8 GB. No se aportan cifras de MMLU, HumanEval, GSM8K ni de perplejidad.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 14,71 GiB; en el ejemplo del autor se ejecuta con caché MoE (`--moe-cache-mib`) sobre 8 GB de VRAM, lo que implica que los pesos no residentes se sirven desde RAM del sistema.
- GPU recomendadas: RTX 3070 Laptop 8 GB (medido por el autor); para carga completa en VRAM se requiere hardware de 24 GB o más (RTX 4090, A100, H100), aunque no hay mediciones publicadas para esos casos.
- Cabe en GPU de consumo: sí, al menos en configuraciones de 8 GB con caché MoE parcial, según la medición del autor.
- Despliegue: llama.cpp y GGUF; el autor recomienda `--cache-type-k f16 --cache-type-v f16` para mantener calidad a 64K y advierte de que cuantizar la caché KV a q8_0 elimina la mayor parte de la ganancia de los pesos en 6 bits.
- Multimodal: opción de cargar el mmproj Q8_0 en CPU con `--mmproj` y `--no-mmproj-offload`.
- Latencia y throughput: ~62–64 tok/s de decodificación en el hardware citado; latencia de prefill y throughput con lotes no disponibles.
- vLLM, TGI y Ollama: no documentados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / tamano | Notas |
|---|---|---|---|---|---|
| koolara/G4-MeroMero-26B-A4B-Hybrid-Global5-GGUF | ~26B totales, ~4B activos | 64K | Apache 2.0 | GGUF, 14,71 GiB | Precisión mixta Q6/Q8/IQ4; 62–64 tok/s en RTX 3070 Laptop 8 GB |
| zerofata/G4-MeroMero-26B-A4B (Q6_K) | ~26B totales, ~4B activos | 64K (recomendado) | Apache 2.0 | GGUF, 21,08 GiB | Fuente de alta precisión; mayor huella de memoria |
| zerofata/G4-MeroMero-26B-A4B (Q8_0) | ~26B totales, ~4B activos | 64K (recomendado) | Apache 2.0 | GGUF, 25,02 GiB | Máxima precisión de los GGUF del autor original; requiere más VRAM/RAM |
| zerofata/G4-MeroMero-26B-A4B (IQ4_XS) | ~26B totales, ~4B activos | 64K (recomendado) | Apache 2.0 | GGUF, 12,96 GiB | Menor huella, pero degrada también atención y capas globales |
| Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF | ~26B (Gemma 4 26B-A4B) | No disponible | No disponible | GGUF híbrido | Referencia del método Hybrid-Global5 sobre otro modelo |

## Limitaciones y advertencias

- Contenido NSFW y no apto para todo público: el modelo está etiquetado como low-refusal y not-for-all-audiences; no es adecuado para productos dirigidos a menores ni para entornos con políticas de contenido estricto.
- Riesgo de alucinación: no hay benchmarks de fidelidad ni de razonamiento publicados; el ajuste orientado a roleplay puede aumentar la fabulación en tareas factuales.
- Idiomas: no se declaran idiomas soportados en la model card; el comportamiento multilingüe concreto no está verificado.
- Licencia: Apache 2.0 en esta publicación, pero conviene revisar las licencias de los modelos y datasets ascendentes (Gemma 4, ApocalypseParty/G4-26B-SFT-6 y los datasets de zerofata) antes de uso comercial.
- Es una aplicación no oficial del método de Sunny; el autor pide mantener la atribución y enlazar su repositorio al redistribuir.
- No es la variante `G4-MeroMero-26B-A4B-it-uncensored-heretic`; son modelos distintos.
- Calidad de cuantización: los expertos enrutados de las 25 capas deslizantes están en 4 bits (IQ4_XS/IQ4_NL); tareas muy sensibles a esos expertos pueden degradarse frente a Q6_K/Q8_0.
- Caché KV: usar q8_0 en la caché KV anula buena parte de la ventaja de los pesos en 6 bits, según el repositorio de Sunny citado por el autor.
- Cifras de rendimiento basadas en una única medición del autor (RTX 3070 Laptop 8 GB); no hay validación independiente.
- Compatibilidad de visión: depende de adjuntar el mmproj Q8_0 de Gemma 4 26B-A4B y de ejecutarlo en CPU; no está garantizada en todos los frontales de llama.cpp.

## Enlaces

- GGUF en Hugging Face: https://huggingface.co/koolara/G4-MeroMero-26B-A4B-Hybrid-Global5-GGUF
- Archivo principal: https://huggingface.co/koolara/G4-MeroMero-26B-A4B-Hybrid-Global5-GGUF/blob/main/G4-MeroMero-26B-A4B.Hybrid-Global5-Q6Dense-IQ4MoE.gguf
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B
- GGUF del modelo base: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B-gguf
- Q6_K de origen: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B-gguf/blob/main/G4-MeroMero-26B-A4B-Q6_K.gguf
- IQ4_XS de origen: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B-gguf/blob/main/G4-MeroMero-26B-A4B-IQ4_XS.gguf
- Repositorio del método Hybrid-Global5: https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil de Sunny en Hugging Face: https://huggingface.co/Sunny6938
- Híbridos de referencia de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
