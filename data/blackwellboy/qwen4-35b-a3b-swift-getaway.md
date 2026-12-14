# BlackwellBoy/Qwen4-35B-A3B-Swift-Getaway

## Resumen

Swift Getaway es un overlay de atención de 2,56 GB publicado por BlackwellBoy que combina los pesos de atención de "shorter-thinking" de Swift (ukisai/Swift-Qwen4-35B-A3B) con la edición "Spellbreaker" de Ben Carman (benthecarman/Qwen4-35B-A3B-uncensored), ambos derivados del modelo base Qwen/Qwen4-35B-A3B. El paquete sustituye 130 tensores en BF16 y está pensado para ejecutarse en una única NVIDIA DGX Spark (GB10) sobre el runtime ALDRISE.

No es un modelo autónomo: el overlay no puede ejecutarse por sí solo y requiere el bundle de expertos QTIP de ALDRISE, el drafter DSpark16 y, para prefill en NVFP4, la misma edición aplicada al pack de prefill de RadixArk. Su relevancia radica en que documenta una receta reproducible (con SHA256 verificado e instalador) para modificar el comportamiento de atención y de rechazo de un modelo Qwen4-35B-A3B en hardware de escritorio con memoria unificada.

La model card reporta mediciones del runtime RC1 (no incluido en la release pública) sobre perfiles GB10 a 2.000 MHz: 45/45 tareas interactivas en 56,2 s, 776 tokens/s agregados en 32 streams y recuperación de valores en 1.008.059 tokens de entrada. El modelo es solo texto y la edición altera el comportamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de atención (130 tensores BF16) sobre Qwen4-35B-A3B; arquitectura del base no detallada en la información disponible |
| Parametros totales | 35B (según nomenclatura del modelo base); parámetros del overlay: no disponible |
| Parametros activos | A3B (3B activos, según nomenclatura MoE del base) |
| Longitud de contexto | Hasta 1.008.059 tokens de entrada medidos en una prueba sintética; 128K y 64K en configuraciones de benchmark |
| Tipos de cuantizacion | BF16 (tensores del overlay); NVFP4 para prefill (pack separado de RadixArk); QTIP para expertos (bundle ALDRISE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (swiftsb-attn.safetensors, 2,56 GB) |

## Arquitectura y entrenamiento

Swift Getaway no es un entrenamiento desde cero, sino un repack de pesos de atención. Toma los pesos de atención "shorter-thinking" de Swift y la edición Spellbreaker de Ben Carman, y los aplica como overlay de 130 tensores BF16 sobre el modelo base Qwen4-35B-A3B. Los tensores fueron comparados byte a byte con el pack denso editado y con el pack de prefill NVFP4 editado. El modelo base es un MoE de 35B parámetros totales con 3B activos según su nomenclatura.

El despliegue requiere el runtime ALDRISE V5.9.2 con el perfil original, el bundle de expertos QTIP de ALDRISE y el drafter DSpark16. Para prefill en NVFP4 hay que aplicar la misma edición al pack de RadixArk. La model card no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo solo texto (la model card indica explícitamente "Text only").
- Razonamiento con modo "thinking" desactivable; los benchmarks se midieron con thinking off.
- Recuperación en contexto largo: se reportan pruebas a 128K, 64K y hasta 1.008.059 tokens de entrada.
- Ejecución de tareas interactivas: 45/45 tareas completadas en el suite interactivo del runtime RC1.
- Throughput concurrente: 776 tokens/s agregados en 32 streams con 64K de contexto configurado.
- Comportamiento de rechazo modificado por la edición Spellbreaker (la model card advierte que "the edit changes refusal behaviour").
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible; el modelo es solo texto.

## Casos de uso

- Inferencia local en DGX Spark: el overlay está diseñado específicamente para una única GB10 con el runtime ALDRISE, lo que permite ejecutar un MoE de 35B/3B activos en memoria unificada de escritorio sin GPU de datacenter.
- Procesamiento de documentos largos: con recuperación verificada a 1.008.059 tokens de entrada y 15,0 s hasta el primer token en frío para un documento de 128K, es adecuado para preguntas sobre corpus extensos con reutilización de caché (0,20 s por pregunta nueva tras reutilizar contexto).
- Servicio de alto throughput concurrente: la configuración de throughput alcanzó 776 tokens/s agregados en 32 streams a 64K de contexto, útil para servir muchas peticiones simultáneas en un solo nodo.
- Sesiones de programación concurrentes: evaluado en ocho repositorios distintos con seis turnos cada uno (48/48 turnos superados), con TTFT mediano de primer turno de 10,32 s, adecuado para agentes de código que operan sobre varios repos.
- Evaluación de ediciones de atención y refusal: al ser un overlay reproducible con SHA256 verificado, sirve para comparar el efecto de los pesos de atención de Swift frente a otras variantes sobre el mismo base.
- Investigación sobre contextos ultra-largos: la escalera de contexto mixto (22/24 comprobaciones superadas) y las pruebas de recuperación sintética lo hacen útil como banco de pruebas para estudiar degradación de atención a escala de millones de tokens.
- Despliegue experimental con cuantización NVFP4: aplicando la edición al pack de RadixArk se puede usar prefill en NVFP4 en hardware Blackwell, relevante para prototipos de inferencia de baja precisión.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Suite interactivo | 45/45 tareas en 56,2 s | Runtime RC1 parcheado, greedy, thinking off, GB10 a 2.000 MHz |
| Documento 128K, primer token en frío | 15,0 s | Configuración de contexto largo |
| Documento 128K, pregunta nueva con reutilización | 0,20 s | Reutilización de caché |
| Throughput agregado | 776 tokens/s en 32 streams | 64K de contexto configurado |
| Recuperación a 1.008.059 tokens de entrada | 3 valores sintéticos recuperados en orden | Prueba sintética |
| Escalera de contexto mixto | 22/24 comprobaciones | Configuración de contexto largo |
| Sesiones de código concurrentes (8 repos, 6 turnos) | 48/48 turnos; TTFT mediano primer turno 10,32 s; sesión completa 121,32 s | Swift RC1 24 slots; Basalt BE: 48/48, TTFT 27,96 s, sesión 41,49 s |
| Tokens en caché en seguimientos de código | 0/40 (Swift) frente a 40/40 (Basalt) | Mismo experimento de sesiones concurrentes |

Los resultados RC1 provienen de un motor parcheado privadamente que no forma parte de la release pública, por lo que el lanzador público no los reproduce. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el overlay pesa 2,56 GB en BF16; el modelo base de 35B parámetros y el bundle QTIP de expertos son dependencias separadas cuyo tamaño no se detalla. El objetivo declarado es una única NVIDIA DGX Spark (GB10) con memoria unificada.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el hardware de referencia; para prefill en NVFP4 se requiere hardware Blackwell compatible con el pack de RadixArk.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el modelo no puede ejecutarse de forma independiente sin el runtime ALDRISE y sus dependencias.
- Opciones de despliegue: runtime ALDRISE V5.9.2 (servidor compatible con API OpenAI) con el lanzador incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 15,0 s en frío para 128K, 0,20 s con caché reutilizada, 776 tokens/s agregados en 32 streams a 64K, TTFT mediano de 10,32 s en el primer turno de sesiones de código.
- Limitaciones del servidor: el parámetro `stop` y `response_format` de la API OpenAI se ignoran; más de unas 32 conexiones simultáneas pueden devolver respuestas vacías (backlog de socket de 32); tras un reinicio, el chat puede devolver HTTP 500 durante unos 100 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Getaway (este) | 35B totales / 3B activos (base) | Hasta 1.008.059 tokens de entrada en prueba sintética; 64K/128K en benchmarks | 45/45 interactivo, 776 tokens/s en 32 streams, 48/48 turnos de código | Apache 2.0 | Overlay de 2,56 GB; requiere ALDRISE y packs separados |
| Swift-Qwen4-35B-A3B (ukisai) | 35B / 3B activos (base) | No disponible | No disponible | No disponible | Modelo base de la edición de atención |
| Qwen4-35B-A3B-uncensored (benthecarman) | 35B / 3B activos (base) | No disponible | No disponible | No disponible | Modelo base de la edición Spellbreaker |
| Basalt BE (comparado en la model card) | No disponible | No disponible | 48/48 turnos, sesión 41,49 s, 40/40 seguimientos con tokens en caché | No disponible | No disponible |
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | No disponible | Apache 2.0 (según base) | Pesos completos en Hugging Face |

## Limitaciones y advertencias

- El overlay no puede ejecutarse de forma independiente: requiere el runtime ALDRISE, el bundle QTIP de expertos y el drafter DSpark16, además de la edición aplicada al pack de prefill NVFP4 para ese modo.
- Los resultados RC1 provienen de un motor parcheado que no se distribuye; el lanzador público no reproduce esas cifras.
- Los resultados dependen del runtime, el estado de la caché y la carga de trabajo; la recuperación de un único prompt no demuestra fiabilidad general en contexto largo.
- En algunas respuestas se filtraron códigos de acceso sintéticos pese a las instrucciones de omitirlos; se recomienda usar datos sintéticos para evaluar.
- La edición cambia el comportamiento de rechazo, lo que puede afectar a políticas de seguridad en producción.
- El servidor ALDRISE V5.9.2 ignora los parámetros `stop` y `response_format` de la API OpenAI.
- Más de unas 32 conexiones simultáneas pueden devolver respuestas vacías; tras un reinicio hay una ventana de unos 100 segundos con errores HTTP 500.
- En sesiones de código concurrentes sobre repositorios distintos, Swift no reportó tokens en caché en los seguimientos (0/40) y tardó más en completar las sesiones que Basalt BE (121,32 s frente a 41,49 s).
- Modelo solo texto; no se documentan capacidades multimodales ni multilingües.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones de NOTICE y las licencias de los modelos base y packs de terceros.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Swift-Getaway
- Repositorio de release e instrucciones: https://github.com/Blackwellboy/qwen4-swift-getaway-release
- Benchmarks: https://github.com/Blackwellboy/qwen4-swift-getaway-release/blob/main/BENCHMARKS.md
- Known issues: https://github.com/Blackwellboy/qwen4-swift-getaway-release#known-issues
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B-uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- ALDRISE SM121: https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121
- RadixArk NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
