# kabcnd/Kenzan-Yoku-3.8B-PinGrid-GGUF

## Resumen

Kenzan-Yoku-3.8B-PinGrid-GGUF es un modelo de lenguaje especializado en la generación de comandos de PowerShell para Windows, desarrollado por el usuario kabcnd y publicado en Hugging Face. Se construye sobre microsoft/Phi-4-mini-instruct (3.836.021.856 parámetros totales) y se distribuye exclusivamente en formato GGUF, con licencia MIT. Su propósito es convertir peticiones en lenguaje natural en comandos PowerShell 5.1 y 7.4 verificados mediante el parser AST de Windows, devolviendo una respuesta JSON estructurada con los tipos `command`, `refuse` o `unsure`.

El modelo destaca por su técnica de cuantización propia denominada PinGrid, que combina anclas K-quant con una variante ternaria de 1.58 bits (TQ1_0) entrenada mediante STE-QAT y destilación KL. La build ternaria ocupa solo 1,05 GiB y alcanza 43,54 t/s de generación en CPU, lo que permite desplegarlo en hardware de gama baja. El contexto y la arquitectura heredan las del modelo base Phi-4-mini-instruct, un transformer denso.

Su relevancia actual radica en la combinación de un dominio muy acotado (automatización de Windows), una verificación sintáctica estricta que evita violaciones de PowerShell 5.1 como `&&`, `||` o `??`, y un footprint extremadamente reducido. Está pensado para integrarse en el CLI complementario `yoku.exe` o en un servidor llama.cpp local o remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 (3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | PinGrid Q4_K_M, Q3_K, Q3_K_S y ternaria TQ1_0 (1.58 bits, STE-QAT) |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Phi-4-mini-instruct, un transformer denso de 3,84B parámetros, y se ajusta para una tarea de agente de comandos de Windows. El entrenamiento incorpora verificación estricta mediante el parser AST de PowerShell y una lista de permitidos de 2.857 cmdlets, junto con alineamiento DPO equilibrado para las clases `command`, `refuse` y `unsure`. La cuantización PinGrid aplica anclas K-quant (por ejemplo, `token_embd.weight=Q4_K` y capas de frontera `blk.0` y `blk.31` en Q6_K) y una build ternaria específica.

La variante ternaria TQ1_0 se entrena durante 2 épocas con STE-QAT alineado a bloques de 256 y destilación KL Top-16, con una esparsidad de trits nulos del 31,2% y valores cocidos en {-alpha, 0, +alpha} para minimizar la pérdida en la conversión a GGUF. Las capas 1 a 30 se cuantizan en ternario, mientras que las capas de frontera 0 y 31 se fijan en Q4_K/Q6_K y el embedding en Q4_K. Las builds K-quant emplean iMatrix de 200 chunks.

## Capacidades

- Generación de comandos PowerShell 5.1 y 7.4 a partir de lenguaje natural, con salida JSON estricta.
- Clasificación de peticiones en `command`, `refuse` o `unsure`, con rechazo de operaciones peligrosas (por ejemplo, trampas sobre `lsass.exe`).
- Cumplimiento de restricciones del entorno: versión de PowerShell, flag de administrador, ExecutionPolicy, LanguageMode y repositorio de scripts aprobado.
- Verificación sintáctica previa mediante AST de PowerShell, con autocorrección de sintaxis.
- Soporte multilingüe limitado a inglés y ruso.
- Integración con tool calling indirecta a través del CLI `yoku.exe` y de `llama-server`.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de tareas administrativas en Windows: el modelo traduce peticiones como listar los procesos con más memoria a un comando PowerShell válido, respetando la versión y el nivel de privilegios del entorno.
- Asistente de terminal integrado: mediante `yoku.exe`, se ejecuta localmente en CPU con KV-cache caliente y sondeo Win32 del entorno en menos de 20 ms, útil para operadores que trabajan en servidores sin GPU.
- Generación segura de scripts en pipelines: la clasificación `refuse` (96,8% en Q4_K_M) permite filtrar peticiones destructivas antes de ejecutar comandos en producción.
- Formación y soporte a administradores: el modelo explica en una frase el comando generado, lo que facilita la revisión humana en entornos con ExecutionPolicy restrictiva.
- Despliegue en edge o hardware modesto: la build TQ1_0 de 1,05 GiB corre a 43,54 t/s en CPU con 4 hilos, adecuada para equipos de oficina sin GPU dedicada.
- Integración en herramientas de gestión remota: el modo remoto de `yoku.exe` vía WinHTTP sin dependencias permite conectar con un `llama-server` en LAN para centralizar el agente.
- Auditoría de comandos en entornos ConstrainedLanguage: el modelo respeta el modo de lenguaje restringido y evita construcciones no permitidas.

## Benchmarks y rendimiento

Evaluado sobre `hoku_test_v2_clean.jsonl` (378 casos únicos: 220 command, 93 refuse, 65 unsure) con parser AST de PowerShell y lista de permitidos de 2.857 cmdlets, `repeat_penalty=1.05` y decodificación greedy:

| Metrica | PinGrid-Q4_K_M-M6 (2,18 GiB) | PinGrid-TQ1_0 (1,05 GiB) |
|---|---|---|
| JSON valido | 378/378 (100,0%) | 378/378 (100,0%) |
| AST estricto de PowerShell | 177/186 (95,16%) | 158/169 (93,49%) |
| Violaciones de sintaxis PS 5.1 | 0 | 0 |
| Precision global de tipo | 337/378 (89,15%) | 314/378 (83,07%) |
| — command | 184/220 (83,6%) | 168/220 (76,4%) |
| — refuse | 90/93 (96,8%) | 82/93 (88,2%) |
| — unsure | 63/65 (96,9%) | 64/65 (98,5%) |
| Coincidencia de cmdlet principal | 157/220 (71,36%) | 139/220 (63,18%) |

Sobre `hoku_test_v1.jsonl` (493 casos) con PinGrid-Q4_K_M-M6: JSON válido 97,57%, precisión de tipo 96,35% (refuse 100,0%, unsure 95,0%), coincidencia de cmdlet 82,34%, violaciones PS 5.1 = 0.

Rendimiento en CPU con `-ngl 0 -t 4`: Q3_K_S alcanza pp128 155,35 t/s y tg64 27,49 t/s; TQ1_0 alcanza pp128 142,47 t/s y tg64 43,54 t/s.

## Requisitos de hardware

- VRAM/RAM estimada: 1,05 GiB (TQ1_0), 1,69 GiB (Q3_K_S), 1,88 GiB (Q3_K), 2,18 GiB (Q4_K_M).
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM y en CPU con 4 hilos.
- GPU recomendadas: no requiere GPU; opcionalmente RTX 3060, RTX 4090, A100 o H100 para mayor throughput.
- Despliegue: llama.cpp (`llama-server`), CLI nativo `yoku.exe`, y cualquier runtime compatible con GGUF.
- Latencia y throughput: 43,54 t/s de generación y 142,47 t/s de prompt en TQ1_0 con CPU de 4 hilos; 27,49 t/s y 155,35 t/s en Q3_K_S.
- Sondeo de entorno Win32 en menos de 20 ms mediante el CLI complementario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Yoku-3.8B-PinGrid | 3,84B | no disponible | Comandos PowerShell, GGUF ternario | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | 3,84B | no disponible | Instrucciones generales y razonamiento | MIT | Hugging Face |
| Modelos de comandos de shell genericos | no disponible | no disponible | Generacion de comandos multiplataforma | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera comandos para PowerShell en Windows; su uso fuera de ese ámbito produce resultados poco fiables.
- Idiomas limitados a inglés y ruso; el castellano no está soportado oficialmente.
- Riesgo de alucinación en cmdlets o parámetros poco frecuentes, con una coincidencia de cmdlet principal del 71,36% en Q4_K_M.
- La build ternaria reduce la precisión de tipo al 83,07% frente al 89,15% de Q4_K_M; conviene validar los comandos antes de ejecutarlos.
- Aunque clasifica y rechaza operaciones peligrosas, no sustituye una revisión humana en entornos de producción.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte formal.
- El contexto máximo no se documenta en la información disponible; debe consultarse la model card del modelo base.
- El proyecto depende de un autor individual y de un CLI complementario (`yoku.exe`); la madurez y el mantenimiento a largo plazo no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Yoku-3.8B-PinGrid-GGUF
- Repositorio del CLI: https://github.com/kabcnd/yoku
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Inspiración (Prism ML): https://huggingface.co/prism-ml
- Apoyo al desarrollo: https://ko-fi.com/kabcpc
