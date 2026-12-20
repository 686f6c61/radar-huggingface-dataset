# g3ortega/Inkling-2-Mini-Abliterated-780M-GGUF

## Resumen

Inkling-2-Mini-Abliterated-780M-GGUF es un paquete de artefactos GGUF publicado por el usuario g3ortega sobre el modelo base thinkingmachines/Inkling-2-Mini (Apache 2.0), un MoE con bucle (looped MoE) de 26.4B parametros totales y 3.4B activos. El paquete incluye una LoRA de atencion de 53.5 MB que elimina los rechazos del modelo (abliterated/uncensored), dos borradores DFlash-2 para decodificacion especulativa (287 MiB en Q4_K_M y 513 MiB en Q8_0) y scripts de evaluacion reproducibles, todo optimizado y verificado sobre una Radeon 780M (RADV PHOENIX, 29 GiB de memoria unificada) con llama.cpp b13526 y backend Vulkan.

El problema que resuelve es doble: por un lado, permite ejecutar un MoE de 26.4B en un iGPU con memoria unificada manteniendo 256K e incluso 512K de contexto mediante KV cache q4_0; por otro, aplica la uncensoring solo a las proyecciones Q/K/V/O (BF16 sin comprimir) sin tocar los 128 expertos enrutados, lo que segun el autor acelera la generacion un 31.5% frente a LoRAs 3D sobre expertos MoE y mejora la aceptacion del drafter especulativo. El pipeline declarado es image-text-to-text, con soporte de vision mediante un mmproj Q8_0 de 330 MiB, y el idioma soportado es unicamente ingles.

Es relevante ahora porque demuestra un flujo completo de cuantizacion, uncensoring quirurgico y decodificacion especulativa on-policy para hardware consumer de gama integrada, con mediciones detalladas de throughput, RAM libre y tiempos de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), 128 expertos enrutados top-8, 4 capas de atencion global fisica (8 logicas en 3 pasadas de bucle sobre 48) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B |
| Longitud de contexto | Hasta 512K tokens (524,288) con KV cache q4_0; 256K verificado con 9,882 MB de RAM libre minima |
| Tipos de cuantizacion | GGUF: GSQ-RCO-IQ3_S (3.50 bpw), NVFP4/MXFP8 (expertos), IQ4_NL, Q8_0; drafter DFlash-2 en Q4_K_M y Q8_0; KV cache q4_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en F32 GGUF (rango 32, 192 tensores, alpha=21.76) |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle de Thinking Machines Lab: 26.4B parametros totales con 3.4B activos, 128 expertos enrutados con top-8 y solo 4 capas de atencion global fisica que se recorren en 3 pasadas de bucle (8 capas logicas globales sobre 48). Los expertos se almacenan en formatos ultracompactos NVFP4/MXFP8 o en la cuantizacion no uniforme GSQ-RCO-IQ3_S de ISTA-DASLab (3.50 bpp, 10.64 GiB, 99.2% de recuperacion de tarea), mientras que las 96 proyecciones lineales de atencion Q/K/V/O permanecen en BF16 sin comprimir y llaman nativamente a build_lora_mm() en llama.cpp.

Sobre esa base, el autor aplica una LoRA de atencion Zero-SFT Bounded-IPO convertida bit a bit desde benthecarman/Inkling-2-Mini-uncensored, con spellbreaker_mult = 0.68 fijado en adapter.lora_alpha = 21.76. Al no tocar los expertos MoE, la uncensoring no degrada el rendimiento del MoE y acelera la generacion frente a LoRAs 3D sobre expertos. Ademas, el paquete incluye un drafter DFlash-2 on-policy Direct-EAL (fine-tuned por benthecarman) convertido a GGUF para decodificacion especulativa con --spec-type draft-dflash2 --spec-draft-n-max 3. El autor indica que la decodificacion voraz (temperature=0.0) provoca bucles de razonamiento y recomienda el muestreo oficial de Thinking Machines Lab (temperature=1.0, top_p=1.0, top_k=0). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento (etiquetas think en el modelo base).
- Comprension de imagen y texto (pipeline image-text-to-text) mediante proyeccion multimodal mmproj Q8_0 de 330 MiB.
- Generacion de codigo y resolucion de tareas de programacion; el autor reporta pruebas locales de codigo (por ejemplo, code_dijkstra_coupons con 10/11).
- Tool calling y function calling: el autor reporta 16.85 t/s en tool calling con el drafter Q4_K_M.
- Razonamiento multi-paso y agentes: el modelo base soporta razonamiento iterativo con etiquetas think; el autor advierte de bucles en decodificacion voraz.
- Decodificacion especulativa con DFlash-2 (aceptacion reportada de 68.7% en una variante rechazada y +5.2% de aceptacion con la LoRA de atencion).
- Capacidades multilingues limitadas: solo ingles.
- Modo uncensored: la LoRA elimina los pivotes de finalizacion segura del modelo base (el autor reporta 4/5 a 5/5 en casos de doble uso).

## Casos de uso

- Asistente de codigo local en portatil con iGPU: con 3.4B parametros activos y el drafter Q4_K_M de 287 MiB, el modelo alcanza 15.51 t/s en codigo nuevo y 6.8-9.5 s de carga sobre una Radeon 780M con 29 GiB de memoria unificada, lo que permite usarlo como copiloto offline sin GPU discreta.
- Atencion al cliente y chat multi-turno en ingles: la ventana de 256K con KV q4_0 (9,882 MB de RAM libre minima) permite mantener conversaciones largas con historial extenso en hardware de gama integrada.
- Procesamiento de documentos largos con vision: el pipeline image-text-to-text con mmproj Q8_0 permite extraer informacion de capturas, diagramas o paginas escaneadas junto con texto en un unico flujo, con 7/7 tareas de vision superadas en la evaluacion local del autor.
- Agentes con tool calling en produccion ligera: el rendimiento de 16.85 t/s en tool calling y la compatibilidad con endpoints permiten integrar el modelo en pipelines de automatizacion donde cada llamada a herramienta requiere baja latencia.
- Evaluacion de seguridad y red-teaming: la variante abliterated con LoRA de atencion permite estudiar comportamientos sin rechazo y medir sesgos o riesgos de alucinacion en entornos controlados, sin modificar los expertos MoE.
- Despliegue en servidores con GPU discreta: el drafter Q8_0 de 513 MiB y el modelo en GSQ-RCO-IQ3_S o NVFP4 estan pensados para A100, H100, RTX 4090 o 5090, donde la decodificacion especulativa gana mas aceptacion.
- Prototipado de decodificacion especulativa: los scripts convert_dflash2_to_gguf.py y eval_local_780m.py permiten reproducir el barrido de 28 puntos y las 6 iteraciones de la puerta de hardware para comparar configuraciones de drafter y KV cache.

## Benchmarks y rendimiento

El autor publica mediciones locales de throughput e infraestructura sobre AMD Ryzen 9 8945HS + Radeon 780M (RADV PHOENIX, 29 GiB UMA) con llama.cpp b13526 Vulkan y el drafter DFlash-2 Q4_K_M a --spec-draft-n-max 3:

| Metrica | Valor reportado |
|---|---|
| Codigo nuevo (pico) | 15.51 t/s |
| Tool calling | 16.85 t/s |
| Decodificacion en contexto largo | 14.34 t/s (+15.1% frente a DFlash-2 stock) |
| Tiempo de carga | 6.8-9.5 s |
| RAM libre minima a 256K | 9,882 MB (11,751 MB al cargar, 0 MB de swap) |
| RAM libre minima a 512K | 5,434 MB (0 MB de swap) |
| Ganancia de la LoRA de atencion frente a LoRA 3D de expertos | +31.5% en codigo (14.72 vs 11.19 t/s) |
| Aceptacion DFlash-2 con LoRA de atencion | +5.2% |
| Vision local (7 tareas) | 7/7 estricto y semantico |
| Recuperacion de tarea GSQ-RCO-IQ3_S | 99.2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo completo en GSQ-RCO-IQ3_S ocupa 10.64 GiB; con KV cache q4_0 a 256K el autor reporta 11,751 MB al cargar y 9,882 MB libres minimos sobre 29 GiB de memoria unificada. A 512K quedan 5,434 MB libres minimos.
- GPU recomendadas: el autor verifico en Radeon 780M (RADV PHOENIX) con Vulkan; para el drafter Q8_0 de 513 MiB recomienda GPU discretas como A100, H100, RTX 4090 o 5090.
- Cabe en GPU consumer: si, en iGPU con memoria unificada de 29 GiB y en GPU discretas con al menos ~12 GiB para el modelo completo mas KV cache; no se especifican requisitos para tarjetas de 8 GiB.
- Opciones de despliegue: llama.cpp b13526 con backend Vulkan (verificado), con --spec-type draft-dflash2 --spec-draft-n-max 3 para decodificacion especulativa y --no-mmproj-offload en CPU para el proyector multimodal. El autor menciona compatibilidad con endpoints, pero no detalla vLLM, TGI ni Ollama.
- Latencia y throughput: 15.51 t/s en codigo, 16.85 t/s en tool calling, 14.34 t/s en contexto largo; 6.8-9.5 s de carga; DSpark reportado en 6.0-9.9 t/s con +1.14 GiB de RAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-780M-GGUF (este) | 26.4B totales / 3.4B activos | Hasta 512K con KV q4_0 | 15.51 t/s codigo, 16.85 t/s tool calling en Radeon 780M | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B / 3.4B activos | No disponible en la informacion | Referencia del autor; la LoRA reporta +31.5% en codigo frente a LoRA 3D | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26.4B / 3.4B activos | No disponible | 99.2% de recuperacion de tarea con cuantizacion 3.50 bpp, 10.64 GiB | No disponible en la informacion | Hugging Face |
| benthecarman/Inkling-2-Mini-uncensored | 26.4B / 3.4B activos | No disponible | Origen de la LoRA y del drafter on-policy | No disponible en la informacion | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | 26.4B / 3.4B activos | No disponible | Drafter base; el autor reporta +15.1% en contexto largo con su variante | No disponible en la informacion | Hugging Face |

No se dispone de datos de modelos comparables de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La variante abliterated elimina los rechazos de seguridad del modelo base, lo que aumenta el riesgo de generar contenido danino o inapropiado; no es adecuada para despliegues publicos sin filtros adicionales.
- La decodificacion voraz (temperature=0.0) provoca bucles de razonamiento segun el autor; es obligatorio usar temperature=1.0, top_p=1.0 y top_k=0.
- Riesgo de alucinacion inherente a modelos de 3.4B parametros activos; no se han publicado evaluaciones de factualidad.
- El modelo esta optimizado y verificado especificamente para Radeon 780M con llama.cpp b13526 Vulkan; el rendimiento en otras configuraciones no esta documentado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero las variantes base y adaptadores derivados deben respetar sus propias licencias, no disponibles en la informacion.
- El alcance del recuento de parametros aparece sin verificar en la informacion de Hugging Face; los datos de tamano de pesos no deben inferirse de el.
- El autor rechazo la variante Abiray/Ortho por una regresion de sintaxis Python en code_dijkstra_coupons (9/11 frente a 10/11), lo que indica sensibilidad del stack a fusiones de atencion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/g3ortega/Inkling-2-Mini-Abliterated-780M-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base GGUF GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Base uncensored: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Base DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
