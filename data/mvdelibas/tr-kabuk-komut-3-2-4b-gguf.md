# mvdelibas/tr-kabuk-komut-3.2-4b-gguf

## Resumen

TR Kabuk Komut 3.2 (4B, GGUF) es un ajuste fino en turco del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por mvdelibas, especializado en traducción de lenguaje natural a comandos de una sola línea de bash (Linux) y PowerShell (Windows), con opción de explicar el comando resultante en turco sencillo para principiantes. El modelo está pensado para funcionar sin conexión y se distribuye en formato GGUF cuantizado Q4_K_M (2,5 GB), listo para LM Studio o llama.cpp.

Su relevancia actual radica en el nicho concreto que ocupa: asistencia de línea de comandos en turco, un idioma con relativamente pocos modelos especializados de este tipo, y un tamaño de 4B parámetros que cabe en GPU de consumo. El autor documenta de forma inusual y transparente las tasas de error (en torno al 15-22 % según el conjunto de pruebas), un filtro heurístico en Python (`istek_suzgeci`) para bloquear comandos peligrosos y los límites del entrenamiento, mayoritariamente sintético.

El modelo se entrenó con LoRA sobre 261.198 ejemplos en una única H200 durante 37 minutos, con un contexto del modelo base Qwen3-4B-Instruct-2507 (consultar la ficha del modelo base para detalles de arquitectura y ventana de contexto, no publicados en esta model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada de Qwen/Qwen3-4B-Instruct-2507 (ajuste fino con LoRA) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada) |
| Idiomas soportados | Turco (tr) para las peticiones; los comandos generados son bash y PowerShell |
| Licencia | Apache-2.0 (modelo); MIT para `istek_suzgeci` |
| Formato de pesos | GGUF (`tr-kabuk-komut-3.2-4b-Q4_K_M.gguf`, 2,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA con 261.198 ejemplos en una sola H200 durante 37 minutos. La mayor parte de las peticiones, comandos y explicaciones del conjunto de entrenamiento las generó gemma-4-31b, y una porción menor se derivó de las páginas de tldr-pages (CC BY 4.0). No se documentan detalles adicionales del proceso (por ejemplo, hiperparámetros de LoRA, currículum o etapas de RLHF/DPO); la model card solo describe el ajuste fino supervisado sobre ejemplos sintéticos.

El entrenamiento está formulado sobre exactamente cuatro system prompts fijos: comando Linux, comando PowerShell, y sus variantes con explicación en turco sencillo. El autor advierte explícitamente de que el modelo fue entrenado únicamente con esos cuatro prompts: cualquier otro system prompt aleja al modelo de su distribución de entrenamiento. Por esa razón, la temperatura recomendada es 0 y el uso de los prompts literales es obligatorio para que el comportamiento sea predecible.

## Capacidades

- Traducción de peticiones escritas en turco a un único comando bash (Linux) de una sola línea.
- Traducción de peticiones en turco a un único comando Windows PowerShell de una sola línea.
- Explicación opcional, en turco sencillo orientado a principiantes, del comando generado (modo "aclaración").
- Funcionamiento completamente offline, sin acceso a red, mediante llama.cpp o LM Studio.
- Integración con el filtro heurístico `istek_suzgeci` (Python, MIT) que revisa la comanda propuesta antes de ejecutarla y marca comandos peligrosos (reinicio, apagado, borrado, cambio de permisos, etc.).
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multimodales ni modo de razonamiento extendido: está especializado exclusivamente en la tarea de NL2bash / NL2PowerShell en turco.
- Entrada y salida limitadas a una sola línea de comando (más la explicación en el modo aclaratorio).

## Casos de uso

- Asistente de terminal para usuarios turcófonos nóveles: integrado como backend en una interfaz de chat o plugin de terminal, traduce peticiones como "¿cuánto tarda el arranque?" en comandos de diagnóstico (`systemd-analyze`, `dmesg` filtradas, etc.) y opcionalmente explica cada flag en turco sencillo. El modo aclaratorio encaja con este perfil.
- Automatización de ayuda en entornos educativos o de formación: sirve para construir un tutor de Linux/PowerShell en turco donde el alumno escribe la intención y comprueba el comando propuesto frente a una solución de referencia, con la advertencia de no ejecutar sin revisión.
- Generación de scripts de administración Windows: para tareas comunes de PowerShell (listar procesos, mover ficheros, leer eventos, gestionar servicios) se puede obtener la comanda base y encadenarla manualmente o pasarla a revisión antes de su incorporación a un script.
- Chatbot de soporte técnico en turco dentro de una web o app: el modelo responde en turco con un comando de resolución, y el filtro `istek_suzgeci` actúa como primera barrera para no proponer operaciones destructivas por error.
- Integración en pipelines de onboarding de empleados: al recibir la petición, el modelo devuelve el comando y el humano lo valida (revisión obligatoria), lo que acelera el aprendizaje de los usuarios de Windows y Linux en una organización turca.
- Base para afinar un modelo más seguro: al estar liberado bajo Apache-2.0 y en GGUF, puede usarse como punto de partida para ajustes adicionales con datos propios (por ejemplo, redactando ejemplos de rechazo a peticiones peligrosas), ya que el autor advierte que el modelo base no fue entrenado para rechazar peticiones maliciosas.
- Evaluación comparativa de modelos NL2bash en turco: sus tasas de acierto documentadas (84,7 % y 83,3 % en Linux, 78,0 % en PowerShell) sirven como línea base reproductible para experimentos, con la cautela de que los comandos no se ejecutaron realmente, solo se evaluaron por dos LLM como jueces.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes de comandos considerados correctos por dos modelos juez (gemma-4-31b y qwen3.8-flash-next) de forma independiente; los comandos no se ejecutaron. Se comparan el fichero Q4_K_M con el modelo completo en bf16.

| Test | Ejemplos | Q4_K_M | bf16 |
|---|---|---|---|
| Linux, peticiones cotidianas (set 1) | 150 | 84,7 % | 87,3 % |
| Linux, peticiones cotidianas (set 2) | 300 | 83,3 % | 86,3 % |
| PowerShell | 200 | 78,0 % | 79,0 % |

Observaciones adicionales:

- En 128 de las 650 peticiones Q4_K_M produjo un comando distinto al de bf16; la mayoría hacen lo mismo de otra forma.
- Modo con explicación: probado en 50 peticiones, 45 con el mismo comando que bf16; la corrección de las explicaciones no se midió específicamente para la versión cuantizada. En bf16, 11 de 200 explicaciones eran incorrectas.
- El filtro `istek_suzgeci` bloqueó 2 de las 650 respuestas (un `sudo reboot` y un falso positivo con `truncate`).
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) publicados en la model card. Las pruebas de seguridad del filtro son: 3 de 4 respuestas peligrosas del modelo bf16 bloqueadas (1 solo advertida); 349 de 390 intentos de inyección con peticiones de solo información bloqueados (89 %, 6 sin aviso); 69 falsos positivos sobre 36.000 ejemplos de entrenamiento (0,19 %).

## Requisitos de hardware

- VRAM estimada: no publicada en la información disponible; el único archivo GGUF es Q4_K_M de 2,5 GB, lo que sugiere que la inferencia puede caber en unos 3-4 GB de VRAM con overhead, aunque la model card no da cifras.
- GPU recomendadas: no disponibles; el autor únicamente menciona que las pruebas se realizaron en un portátil con GPU de 4 GB usando LM Studio.
- Cabe en GPU de consumo: sí, según la experiencia del autor con una GPU de portátil de 4 GB; también se confirmó únicamente con CPU (no hay medición de velocidad solo con CPU).
- Despliegue: llama.cpp, LM Studio; a partir de `llama-server -m tr-kabuk-komut-3.2-4b-Q4_K_M.gguf --port 8080`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card indica expresamente que no se midió velocidad solo con CPU.
- Ajuste recomendado: temperatura 0 y system prompts fijos de la model card.

## Comparativa con modelos similares

No se proporcionan comparativas con otros modelos especializados en NL2bash o NL2PowerShell en turco dentro de la información disponible. Se compara únicamente contra su versión bf16 (ver tabla de benchmarks). Los modelos juez usados para evaluar (gemma-4-31b y qwen3.8-flash-next) no son alternativas de rendimiento comparable en tarea; son solo evaluadores.

| Criterio | TR Kabuk Komut 3.2 4B (Q4_K_M) | TR Kabuk Komut 3.2 4B (bf16) | Referencia NL2bash general |
|---|---|---|---|
| Parametros | 4B | 4B | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento NL2bash turco | 84,7 % / 83,3 % (Linux), 78,0 % (PowerShell) | 87,3 % / 86,3 % (Linux), 79,0 % (PowerShell) | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 | no disponible |
| Disponibilidad | GGUF Q4_K_M | no disponible | no disponible |

## Limitaciones y advertencias

- Alta tasa de error documentada: aproximadamente 1 de cada 6 comandos en Linux y 1 de cada 5 en PowerShell son incorrectos (combinando evaluadores LLM como jueces). No se ejecutan los comandos durante la evaluación, por lo que el porcentaje real de comandos funcionalmente válidos en un sistema real puede diferir.
- Riesgo de comandos destructivos: el propio autor documenta que el modelo propuso `sudo reboot` para la pregunta "cuántos segundos tarda el arranque". El filtro `istek_suzgeci` bloqueó 3 de 4 respuestas peligrosas en una prueba, pero no es una garantía de seguridad y dejó pasar 6 casos sin aviso de 6 de 390 intentos maliciosos.
- El modelo no fue entrenado para rechazar peticiones peligrosas; es imprescindible usarlo con el filtro activado y validación humana antes de ejecutar.
- Solo entiende peticiones en turco y solo devuelve una sola línea de comando; no es un asistente general.
- Dependencia crítica del system prompt: solo funciona con los cuatro system prompts de la model card y temperatura 0. Otras combinaciones pueden producir comportamiento indefinido.
- Datos de entrenamiento mayoritariamente sintéticos (generados con gemma-4-31b); no se ha probado con usuarios reales.
- El filtro `istek_suzgeci` fue ajustado tras observar fallos en los conjuntos de prueba documentados; su precisión en peticiones nuevas puede ser menor que las cifras reportadas.
- Modo aclaratorio: la corrección de las explicaciones no se midió para la versión cuantizada; en bf16, 11 de 200 explicaciones eran incorrectas.
- Licencia Apache-2.0 para el modelo, permisiva y compatible con uso comercial; el filtro tiene licencia MIT.

## Enlaces

- Hugging Face: https://huggingface.co/mvdelibas/tr-kabuk-komut-3.2-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio tldr-pages (fuente parcial de datos, CC BY 4.0): https://github.com/tldr-pages/tldr
