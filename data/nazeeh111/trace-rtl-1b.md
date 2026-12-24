# nazeeh111/Trace-RTL-1B

## Resumen
Trace-RTL-1B es un modelo experimental de Transformer disperso (sparse) desarrollado por nazeeh111 y publicado en Hugging Face bajo licencia MIT. Su objetivo es la escritura de programas booleanos locales para síntesis lógica y optimización de RTL combinatorio, es decir, buscar reescrituras de circuitos digitales que reduzcan área y respeten restricciones de temporización tras verificación de equivalencia completa.

El modelo declara 1.000.503.121 parámetros neuronales totales, pero solo 1.287.121 se usan por decisión: un árbol aprendido enruta cada estado hacia una de 1.216 rutas entrenadas a través de cuatro bloques feed-forward. El Transformer compartido se preentrenó desde cero con lógica sintética. El repositorio ocupa aproximadamente 1,2 GB e incluye pesos cuantizados, scripts de entrenamiento, resultados y artefactos de verificación.

Su relevancia es doble: por un lado, propone una arquitectura dispersa con enrutamiento aprendido aplicada a un dominio formal (RTL), donde las propuestas solo se aceptan tras comprobaciones SAT, EQY, simulación Icarus y temporización OpenROAD; por otro, el autor es explícito sobre las limitaciones: los experimentos son pilotos, las ganancias medias son pequeñas y sensibles al grafo, y no se ha demostrado ventaja sobre CPU no vistas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso con árbol de enrutamiento aprendido hacia 1.216 rutas y cuatro bloques feed-forward |
| Parametros totales | 1.000.503.121 |
| Parametros activos | 1.287.121 por decisión |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (checkpoint int8 independiente en `forge/weights/operand-early-int8.safetensors`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Trace-RTL-1B es un Transformer disperso: un árbol aprendido selecciona, para cada estado, una de 1.216 rutas entrenadas que recorren cuatro bloques feed-forward, de modo que solo 1.287.121 parámetros participan en cada decisión frente a los 1.000.503.121 totales. El Transformer compartido se preentrenó desde cero sobre lógica sintética. El autor documenta además un adaptador de rango 12 sobre un backbone TinyLlama 1.1B preentrenado que rindió peor que el decodificador compacto, y no se ha realizado un preentrenamiento denso de 1B.

El flujo de optimización es *fail-closed*: una reescritura solo se conserva tras verificación de módulo completo y comprobaciones de implementación (Yosys SAT, EQY independiente, equivalencia mapeada, simulación con Icarus y temporización con OpenROAD); las semánticas no soportadas, restricciones ausentes o mejoras no concluyentes mantienen los bytes originales. El contrato por defecto es Nangate45 con reloj de 2 ns. También hay un "operand Transformer" entrenado desde cero que construye dos funciones de reemplazo conjuntamente (420 de 512 problemas sintéticos de transferencia resueltos frente a 284 de una búsqueda congelada más ancha) y un modelo de paridad de memoria de 4.225 parámetros (export cuantizado, semilla 11) que puntúa pares de operandos reutilizables sin fine-tuning en tiempo de ejecución.

## Capacidades
- Generación de reescrituras RTL combinatorio en Verilog para optimización de área bajo restricciones de temporización.
- Verificación formal integrada en el bucle: SAT, EQY, equivalencia mapeada y simulación.
- Factorización exacta de lógica: 7.166 de 7.349 problemas sintéticos resueltos frente a 6.438 antes de la extensión de "learning to share logic".
- Construcción conjunta de funciones de reemplazo mediante el operand Transformer.
- Puntuación del coste downstream de crear una puerta a partir de conjuntos de ecuaciones de salida no resueltas (modelo de paridad de memoria).
- Enrutamiento disperso por árbol aprendido con 1.216 rutas entrenadas.
- Exportación cuantizada int8 con checkpoint independiente verificado en replay de decodificador de procesador.
- CLI y API de Python documentadas con contrato explícito Nangate45 a 2 ns.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso
- Optimización de decodificadores RISC-V: el modelo redujo el decodificador tinyriscv de 365.484 a 339.948 µm² (6,99 %) con 1,015 ns de holgura tras resíntesis RTL ordinaria, verificando equivalencia y temporización pre-layout.
- Comparadores de rama en CPU: en el comparador de rama de Hazard3 logró 2,78 % de ahorro (143.640 → 139.650 µm²) con 1,297 ns de holgura, como caso de reescritura de lógica de control.
- Rutas de registro a memoria: en OR1200 redujo de 71.022 a 70.756 µm² (0,37 %), un caso de ganancia marginal que ilustra cuándo merece la pena aplicar el optimizador.
- Codificadores OpenTitan: el modelo de paridad de memoria obtuvo un 17,39 % de reducción media de área mapeada sobre once codificadores frente a síntesis ordinaria, y 3,38 % frente a búsqueda rollout no aprendida.
- Bloques de síndrome de muchas entradas: en el bloque de síndrome A2O de 72 entradas logró 348 µm² de celdas enrutadas con 1,351 ns de holgura, frente a 358 µm² de búsqueda con reinicios y 377 µm² de lógica nativa.
- Explotación de factoring lógico en diseños sintéticos: para 7.349 problemas de extracción con una gramática concreta, el optimizador encuentra el óptimo en 7.166 casos, útil como baseline en investigación de síntesis.
- Integración en pipeline de CI de hardware: la CLI y la API de Python con contrato Nangate45 permiten ejecutar propuestas de reescritura como paso automatizado que solo aplica cambios si pasan todas las comprobaciones de equivalencia y temporización.

## Benchmarks y rendimiento

| Experimento | Resultado |
|---|---|
| Factorización exacta (7.349 problemas sintéticos) | 7.166 óptimos frente a 6.438 antes de la extensión |
| Operand Transformer (512 problemas sintéticos de transferencia) | 420 resueltos frente a 284 de búsqueda congelada más ancha |
| Replay de mapeo aislado | 0,758 % de ahorro local frente a 0,712 % al restaurar propuestas perdedoras; diferencia no concluyente |
| Ejemplo int8 (word-discovery) | 370,538 → 264,138 µm² con 0,705 ns de holgura |
| RISC-V ALU de desarrollo | 1.213,758 → 797,202 µm² con 0,722 ns de holgura |
| Recuperación con alternativas probadas (512 funciones) | 313 frente a 297 con la misma anchura de búsqueda |
| Ahorro medio en funciones resueltas conjuntamente | 0,04 % |
| Nueve bloques CPU fijados | 1,13 % medio frente a síntesis por defecto; 0,58 % frente al mejor control ABC verificado |
| Pesos a cero (ablación) | 0,91 % frente a defecto, igual que dos semillas de entrenamiento adicionales |
| Experimental de 16 expertos (switch-replay) | precisión de siguiente acción por debajo del checkpoint sin modificar |
| Estudio aritmético (14 casos) | un ensamblado de cinco redes ganó 1 de 14; perdió de media frente a topología de prefijo fija |
| Experimento de paridad física (RISC-V ALU de desarrollo) | 890,834 µm² y +0,484 ns de holgura, 2,05 % menor que compilador independiente |
| Cinco bloques no duplicados | 1,62 % más pequeños de media que 2.048 reinicios greedy aleatorizados |

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente. Con 1.000.503.121 parámetros totales y checkpoint int8, una inferencia completa cabría en torno a 1 GB en int8 más overhead, pero el modelo es disperso por decisión (1.287.121 parámetros activos), por lo que la huella efectiva de cálculo es mucho menor; las cifras exactas no se documentan.
- GPU recomendadas: no disponibles. El autor describe el lanzamiento como orientado a CPU y ejecución local offline con shards verificados (`forge/SPARSE.md`).
- ¿Cabe en GPU consumer? No se especifica, pero por tamaño de repositorio (1,2 GB) y cuantización int8 es compatible con tarjetas de 4-8 GB si se carga el checkpoint completo; el uso de rutas dispersas reduce aún más el coste por decisión.
- Opciones de despliegue: CLI y API de Python propias del repositorio (`forge/README.md`); instalación de shards verificados para uso offline. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trace-RTL-1B | 1.000.503.121 totales / 1.287.121 activos | no disponible | Transformer disperso para RTL combinatorio | MIT | Hugging Face (nazeeh111/Trace-RTL-1B) |
| TinyLlama 1.1B (adaptación rango 12 en el propio repo) | 1,1 B | no disponible | LLM denso; rindió peor que el decodificador compacto según el autor | Apache-2.0 (upstream) | Hugging Face / GitHub |
| ABC (control de síntesis lógico) | no aplica | no aplica | Búsqueda y reescritura de lógica determinista | BSD-like | Repositorio académico |
| Búsqueda rollout no aprendida (control del autor) | no aplica | no aplica | Búsqueda heurística de reescrituras | no disponible | Incluida en artefactos del repo |

No se han identificado otros modelos públicos de características equivalentes en la información disponible; la comparativa con modelos de lenguaje generales de ~1B no es significativa porque la tarea (reescritura RTL formal) es específica.

## Limitaciones y advertencias
- Modelo experimental, no un producto listo para producción: el propio autor indica que las ganancias medias son pequeñas y sensibles al grafo.
- No se ha establecido ventaja sobre CPU no vistas; tampoco existe un preentrenamiento denso de 1B de referencia.
- En nueve bloques CPU solo tres obtuvieron ganancia; ALU y unidad de ejecución incumplieron temporización incluso en el flujo por defecto.
- La ablación con pesos a cero alcanzó un 0,91 % de ahorro, similar a dos semillas de entrenamiento; el beneficio atribuible al aprendizaje es reducido.
- El experimento de 16 expertos empeoró la precisión de siguiente acción respecto al checkpoint original.
- En diseños Verilog independientes el ahorro en OR1200 desaparece; en el estudio aritmético el ensamblado de cinco redes perdió de media frente a topología de prefijo fija.
- El enrutamiento (routing) es opcional y se informa por separado; en bloques de desarrollo CPU el enrutado detallado revirtió varias ganancias mapeadas.
- El óptimo de factorización está limitado a una gramática de extracción concreta.
- Los experimentos físicos son sobre bloques de desarrollo, no sobre silicio en producción.
- Riesgo de alucinación: no aplica en la forma habitual de un LLM generativo, pero sí hay riesgo de propuestas no verificables; el contrato *fail-closed* rechaza semánticas no soportadas, restricciones ausentes, pruebas incompletas y mejoras no concluyentes.
- Idiomas soportados no documentados: el modelo no es un modelo conversacional multilingüe.
- Licencia MIT: permite uso comercial, pero conviene revisar la procedencia de los datasets sintéticos y de los pesos del backbone TinyLlama usados en la adaptación de rango 12.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nazeeh111/Trace-RTL-1B
- Pesos entrenados: https://huggingface.co/nazeeh111/Trace-RTL-1B/tree/main/forge/weights
- Pesos CPU anteriores: https://huggingface.co/nazeeh111/Trace-RTL-1B/tree/main/cover
- Repositorio GitHub: https://github.com/nazeeh111/Trace-RTL-1B
- Demo CPU (vídeo): https://github.com/nazeeh111/Trace-RTL-1B/blob/main/cover/walkthrough.mp4
- Walkthrough de paridad (36 s): https://github.com/nazeeh111/Trace-RTL-1B/blob/main/parity/walkthrough.mp4
- Paper CPU: paper/cpu.pdf (en el repositorio)
- Paper de compartición de lógica: paper/sharing.pdf (en el repositorio)
- Documentación interna citada: `forge/README.md`, `forge/TRAINING.md`, `forge/RESULTS.md`, `forge/SPARSE.md`, `forge/EXTENSION.md`, `forge/JOINT.md`, `MODEL.md`, `parity/README.md`, `prefix/README.md`, `cover/README.md`, `cover/clean.json`, `forge/results/stage2/word-discovery.json`, `forge/results/development-riscv.json`, `forge/results/stage4/training/switch-replay.json`
