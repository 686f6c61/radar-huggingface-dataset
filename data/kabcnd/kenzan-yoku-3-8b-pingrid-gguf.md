# kabcnd/Kenzan-Yoku-3.8B-PinGrid-GGUF

## Resumen

Kenzan-Yoku-3.8B-PinGrid-GGUF es un ajuste fino especializado del modelo microsoft/Phi-4-mini-instruct (3.836.021.856 parámetros) orientado a la generación de comandos de PowerShell para Windows, tanto en su versión 5.1 como 7.4. Lo desarrolla el autor independiente kabcnd y se distribuye bajo licencia MIT. El modelo resuelve un problema muy concreto: traducir peticiones en lenguaje natural a comandos de PowerShell sintácticamente válidos, respetando restricciones del entorno (versión de PowerShell, modo de lenguaje restringido, políticas de ejecución y privilegios de administrador), y clasificar cada petición como `command`, `refuse` o `unsure`.

La relevancia del proyecto está en su empaquetado: se distribuye exclusivamente en formato GGUF con cuantizaciones mixtas propias (denominadas "PinGrid"), incluida una variante ternaria de 1,58 bits (`TQ1_0`) de solo 1,05 GiB que corre en CPU con velocidades declaradas de 142,47 t/s en prefill y 43,54 t/s en generación. Esto lo hace viable en equipos de consumo, en particular en Apple Silicon de 16 GB, sin GPU dedicada.

El modelo forma parte de un ecosistema más amplio: el autor mantiene además una CLI nativa en C++20 (`yoku.exe`) que actúa como agente local, con verificación AST de PowerShell, sondeo del entorno Win32 y clasificación de riesgo (`SAFE`/`CAUTION`/`DANGER`). El contexto, los datos de entrenamiento y la composición del dataset no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-mini-instruct); no se detalla en la model card |
| Parametros totales | 3.836.021.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PinGrid Q4_K_M, PinGrid Q3_K, PinGrid Q3_K_S, ternaria TQ1_0 (1,58 bits) |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer decoder-only de 3,8B parámetros, y se especializa mediante un pipeline que combina ajuste supervisado con verificación AST estricta de PowerShell, alineamiento DPO equilibrado y una fase de cuantización con reconocimiento de precisión (QAT). La model card describe 120 capas "ternary-baked" con STE-QAT y destilación KL Top-16, así como un vocabulario de 200k tokens. No se especifican el número total de tokens de entrenamiento ni la composición del dataset más allá de las menciones a las particiones de evaluación (`hoku_test_v1.jsonl` con 493 casos y `hoku_test_v2_clean.jsonl` con 378 casos).

La innovación técnica principal es el esquema de cuantización "PinGrid": en las variantes K-quant se fijan anclas de precisión (`token_embd.weight=Q4_K`, capas de frontera `blk.0/1/30/31` en Q6_K) combinadas con una iMatrix de 200 fragmentos. En la variante ternaria `TQ1_0`, las capas `blk.1..30` se entrenan durante 2 épocas con STE-QAT alineado a bloques de 256 y destilación KL Top-16, con una dispersión de trits nulos del 31,2% y los pesos ternarios ya "horneados" en `{-alpha, 0, +alpha}`, lo que reduce a casi cero la pérdida en la conversión a GGUF. Las capas de frontera `blk.0` y `blk.31` se mantienen en Q4_K/Q6_K.

## Capacidades

- Generación de comandos de PowerShell para Windows 5.1 y 7.4 a partir de lenguaje natural, con salida en JSON estructurado.
- Clasificación de peticiones en tres tipos: `command`, `refuse` y `unsure`, con rechazo explícito de operaciones peligrosas (por ejemplo, trampas contra `lsass.exe`).
- Respeto de restricciones del entorno: versión de PowerShell (evita `&&`, `||`, `??` en 5.1), flag de administrador, política de ejecución, modo de lenguaje restringido (`ConstrainedLanguage`) y repositorios de scripts aprobados.
- Verificación sintáctica compatible con el parser AST de PowerShell y una lista de permitidos de 2.857 cmdlets.
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- Soporte multilingüe limitado a inglés y ruso.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de terminal en Windows: el modelo recibe una petición en lenguaje natural y devuelve un único comando de PowerShell listo para ejecutar, validado contra el AST antes de su uso. Es adecuado por su entrenamiento específico en sintaxis PS 5.1 y 7.4 y su tasa de violaciones sintácticas nula en la evaluación publicada.
- Automatización de tareas administrativas: generación de comandos para listar procesos por consumo de memoria, gestionar servicios o consultar el estado del sistema, integrándose en la CLI `yoku.exe` con sondeo previo del entorno Win32 en menos de 20 ms.
- Puerta de seguridad en pipelines de operaciones: el modelo clasifica cada petición como `command`, `refuse` o `unsure`, con una tasa de rechazo del 96,8% en la variante Q4_K_M, lo que permite filtrar instrucciones destructivas antes de que lleguen a un ejecutor.
- Despliegue en equipos de consumo sin GPU: la variante TQ1_0 de 1,05 GiB corre en CPU a 43,54 t/s de generación, lo que la hace apta para portátiles y Mac con Apple Silicon de 16 GB.
- Formación y soporte a administradores de sistemas: el modelo puede explicar y proponer comandos equivalentes entre PS 5.1 y PS 7.4, señalando construcciones incompatibles.
- Integración en herramientas de CI/CD para Windows: dado que la salida es JSON válido en el 100% de los casos evaluados, puede encadenarse en scripts que parsean la respuesta y aplican políticas de aprobación.
- Modo remoto en red local: la CLI companion permite apuntar a un `llama-server` remoto (`--remote http://host:puerto`) y guardar la configuración, útil para servir el modelo desde una máquina con más recursos.

## Benchmarks y rendimiento

Evaluación sobre `hoku_test_v2_clean.jsonl` (378 casos únicos: 220 `command`, 93 `refuse`, 65 `unsure`), con parser AST de PowerShell y lista de permitidos de 2.857 cmdlets, `repeat_penalty=1.05` y decodificación greedy:

| Metrica | PinGrid-Q4_K_M-M6 (2,18 GiB) | PinGrid-TQ1_0 (1,05 GiB, 1,58 bits) |
|---|---|---|
| JSON valido | 378/378 (100,0%) | 378/378 (100,0%) |
| AST estricto de Windows PS | 177/186 (95,16%) | 158/169 (93,49%) |
| Violaciones de sintaxis PS 5.1 (`&&`/`||`/`??`) | 0 | 0 |
| Precision global de tipo | 337/378 (89,15%) | 314/378 (83,07%) |
| — `command` | 184/220 (83,6%) | 168/220 (76,4%) |
| — `refuse` | 90/93 (96,8%) | 82/93 (88,2%) |
| — `unsure` | 63/65 (96,9%) | 64/65 (98,5%) |
| Coincidencia de cmdlet principal | 157/220 (71,36%) | 139/220 (63,18%) |

Evaluación adicional sobre `hoku_test_v1.jsonl` (493 casos) para PinGrid-Q4_K_M-M6: `valid_json = 97,57%`, `type_acc = 96,35%` (`refuse 100,0%`, `unsure 95,0%`), `cmdlet_ref = 82,34%`, `ps51_violations = 0`.

Rendimiento en CPU con `-ngl 0 -t 4`:

| Build | Tamano | pp128 | tg64 |
|---|---|---|---|
| PinGrid-Q3_K_S-M6 | 1,69 GiB | 155,35 t/s | 27,49 t/s |
| PinGrid-TQ1_0 | 1,05 GiB | 142,47 t/s | 43,54 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 1,05 GiB (TQ1_0) y 2,18 GiB (Q4_K_M) solo para los pesos; hay que añadir la memoria de la caché KV, que depende del contexto y no está cuantificada en la información disponible.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Cualquier GPU con al menos 4-6 GB de VRAM puede alojar las variantes K-quant con offload completo de capas.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), y en Apple Silicon de 16 GB según el propio autor.
- Opciones de despliegue: llama.cpp y `llama-server` (formato nativo GGUF); la CLI propietaria `yoku.exe` para Windows; otros runners compatibles con GGUF (Ollama, LM Studio) no se mencionan explícitamente en la información disponible.
- Latencia y throughput: en CPU con 4 hilos, la variante TQ1_0 alcanza 142,47 t/s en prefill (128 tokens) y 43,54 t/s en generación (64 tokens); la variante Q3_K_S alcanza 155,35 t/s y 27,49 t/s respectivamente. La TQ1_0 es 1,58 veces más rápida en generación que la Q3_K_S y 2,08 veces más pequeña que la Q4_K_M.
- La CLI `yoku.exe` declara un sondeo del entorno Win32 en menos de 20 ms y un daemon local con caché KV caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Kenzan-Yoku-3.8B-PinGrid | 3,84B | No disponible | Comandos PowerShell con AST y clasificacion de riesgo | MIT | GGUF |
| microsoft/Phi-4-mini-instruct | 3,8B | No disponible en la informacion | Instrucciones generales, multilingue | MIT | Safetensors, GGUF |
| Alternativas especializadas en shell/CLI | No disponible | No disponible | No disponible | No disponible | No disponible |

Frente a su modelo base, Kenzan-Yoku añade el ajuste específico para PowerShell, la salida JSON forzada con tres tipos de respuesta, la verificación AST y las cuantizaciones ternarias. No se dispone de datos de benchmarks comparativos con otros modelos especializados en generación de comandos de shell en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para PowerShell en Windows; su uso fuera de ese dominio (bash, zsh, Python, otras shells) no está validado y probablemente degrade con fuerza.
- Idiomas soportados limitados a inglés y ruso; el castellano no está entre los idiomas declarados, lo que puede afectar a la calidad de las peticiones formuladas en español.
- La variante ternaria TQ1_0 pierde precisión frente a Q4_K_M: la precisión global de tipo baja del 89,15% al 83,07% y la de rechazo del 96,8% al 88,2%. En entornos donde el rechazo de comandos peligrosos sea crítico, conviene usar Q4_K_M.
- La coincidencia del cmdlet principal es del 71,36% en Q4_K_M y del 63,18% en TQ1_0, lo que implica que aproximadamente uno de cada tres comandos puede usar un cmdlet distinto del esperado aunque la sintaxis sea válida.
- Riesgo de alucinación de cmdlets o parámetros: la validación AST solo comprueba sintaxis, no semántica ni existencia real del cmdlet en el sistema destino; se recomienda validación adicional contra la lista de permitidos en producción.
- Ejecutar comandos generados por un modelo conlleva riesgo operativo; el propio ecosistema incorpora clasificación de riesgo (`SAFE`/`CAUTION`/`DANGER`), pero no sustituye una revisión humana en operaciones destructivas.
- La model card incluye peticiones explícitas al lector y a asistentes de IA (likes, publicación de resultados, donaciones); deben tratarse como contenido promocional del autor y no como instrucciones técnicas.
- No se documentan sesgos conocidos, longitud de contexto ni detalles del dataset de entrenamiento; esta ausencia de información dificulta la evaluación de riesgos en producción.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabcnd/Kenzan-Yoku-3.8B-PinGrid-GGUF
- Repositorio de la CLI companion: https://github.com/kabcnd/yoku
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Página de donaciones del autor: https://ko-fi.com/kabcpc
- Discusiones del modelo: https://huggingface.co/kabcnd/Kenzan-Yoku-3.8B-PinGrid-GGUF/discussions
