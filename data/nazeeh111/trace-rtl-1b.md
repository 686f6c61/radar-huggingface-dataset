# nazeeh111/Trace-RTL-1B

## Resumen

Trace-RTL-1B es un modelo de investigación publicado por el usuario nazeeh111 en Hugging Face, orientado a la generación y optimización de lógica booleana y RTL combinacional (Verilog). Su variante V2 es un Transformer disperso que "escribe programas booleanos locales": decide qué puertas lógicas añadir en cada paso de una síntesis incremental, guiado por un árbol aprendido que enruta cada estado hacia uno de 1.216 caminos entrenados a través de cuatro bloques feed-forward.

El modelo cuenta con 1.000.509.889 parámetros neuronales totales, pero solo 1.293.889 se utilizan por decisión, lo que lo hace extremadamente ligero en cómputo por inferencia pese a su tamaño nominal. Fue preentrenado desde cero sobre lógica sintética y se distribuye con pesos cuantizados (INT8) en formato safetensors, con un tamaño de repositorio de 2,3 GB.

Su relevancia es experimental: explora si una política neuronal dispersa puede superar o complementar búsqueda analítica clásica en optimización de área mapeada de circuitos. Los resultados publicados son mixtos y limitados a entornos de desarrollo, sin evidencia establecida de ventajas sobre CPUs no vistas ni de una ventaja del enrutamiento disperso frente al modelo compacto por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso con enrutamiento por árbol aprendido (1.216 caminos, 4 bloques feed-forward) |
| Parametros totales | 1.000.509.889 |
| Parametros activos | 1.293.889 por decisión |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoints int8 publicados); pesos cuantizados según tags |
| Idiomas soportados | no disponible (dominio específico: lógica booleana / RTL) |
| Licencia | MIT |
| Formato de pesos | safetensors (p. ej. `forge/weights/operand-early-int8.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer disperso ("sparse Transformer") con un árbol de enrutamiento aprendido que asigna cada estado a uno de 1.216 caminos entrenados mediante cuatro bloques feed-forward. El modelo total roza los 1.000 millones de parámetros, pero la inferencia solo activa ~1,29 millones por decisión. Se preentrenó desde cero sobre lógica sintética para resolver tareas de síntesis y reescritura de circuitos combinacionales (factorización, selección de operandos, construcción de redes de control).

El entrenamiento incluyó fases de supervisión local (el modelo aprende qué puertas habilitan salidas futuras con menos cables), un decodificador contrafactual entrenado con 300.666 decisiones forzadas y sus consecuencias, y experimentos de "precio" (supervisión por coste de la acción). Se menciona también un adaptador de rango 12 sobre el backbone TinyLlama 1.1B que rindió peor que el decodificador compacto. No se documenta RLHF ni DPO; el foco está en supervisión local y búsqueda guiada.

## Capacidades

- Generación de programas booleanos locales y decisiones de síntesis lógica incremental.
- Selección de acciones de reescritura (mantener operandos, añadir cables vivos, factorizar expresiones).
- Construcción de redes de control (steering networks) mediante política neuronal INT8 o clásica.
- Factorización exacta de lógica compartida: mejoró de 6.438 a 7.166 de 7.349 problemas sintéticos.
- Resolución de problemas de transferencia de operandos: 420 de 512 en un solo pase (frente a 284 de una búsqueda congelada más amplia).
- Generación de celdas con INT8 y replay independiente como optimizador experimental.
- Verificación posterior obligatoria: el optimizador solo conserva una reescritura tras verificación de módulo completo y comprobaciones de implementación.
- Soporte de tool calling / agentes: no disponible.
- Capacidades multilingües: no disponibles (dominio específico).
- Capacidades especiales: enrutamiento disperso aprendido, decodificador contrafactual, estudios de feedback con tres semillas.

## Casos de uso

- Optimización de área mapeada en circuitos combinacionales: el modelo propone reescrituras locales y, tras verificación completa del módulo, sustituye un mapeo por defecto; en un ejemplo int8 redujo el área de 370,538 a 264,138 µm² con 0,705 ns de setup slack.
- Síntesis de lógica de control (steering): construcción y verificación de una red completa; en un shifter de procesador previamente examinado, dos variantes (INT8 y política clásica) produjeron el mismo circuito, con 70,35 % de ahorro de área enrutada frente al mapeo por defecto.
- Factorización y compartición de lógica: resolución de problemas sintéticos de extracción de factores comunes, útil como paso previo a mapeo físico cuando el objetivo es reducir recuento de puertas.
- Exploración de sustitución de operandos: construcción conjunta de dos funciones de reemplazo en problemas de transferencia sintéticos (420/512 resueltos en un pase).
- Investigación en optimización guiada por aprendizaje: reproducción de experimentos con pesos y trazas publicadas (carpetas `forge/results`, `studies/expert/results`), útil para investigadores que comparan políticas neuronales frente a búsqueda analítica.
- Benchmarking de técnicas de decodificación contrafactual: uso del ledger de 300.666 decisiones forzadas para estudiar cómo elegir continuaiciones baratas y auditar fallos.
- Prototipado en flujo RTL de I+D: experimentos sobre ALU RISC-V de desarrollo (descenso de área de 1.213,758 a 797,202 µm² con 0,722 ns de slack) como banco de pruebas, sin garantías en diseños no vistos.

## Benchmarks y rendimiento

| Experimento | Resultado Trace-RTL-1B | Comparador / Referencia |
|---|---|---|
| Completado de problemas en un pase (512) | 420 | 385 imitación; 284 búsqueda congelada (versión operand Transformer) |
| Completado con reintentos (512) | 489 | 491 imitación |
| Factorización exacta (7.349 problemas) | 7.166 | 6.438 línea base |
| Hits de acción más barata (2.507 estados dev) | 2.252 | 2.213 antes de continuación |
| Mejor primera acción más barata (2.964 estados dev) | 2.297 | 2.246 antes de entrenamiento con precios |
| RTL-OPT OpenROAD, 40 originales, fallos=0, media de ganancia | 0,8115 % (política dispersa) | 1,097 % (modelo compacto) |
| Diseños con ganancia estricta (política dispersa congelada) | 3 | no disponible |
| ALU RISC-V de desarrollo, área (gate policy compacta) | 890,834 µm², +0,484 ns slack (2,05 % menor que el compilador independiente) | compilador independiente |
| Shifter de procesador, ahorro de área enrutada | 70,35 % | mapeo por defecto |

No se han publicado resultados de benchmarks en la informacion disponible para métricas estándar tipo MMLU, HumanEval o GSM8K; los datos arriba corresponden a experimentos sintéticos y de síntesis lógica del propio proyecto.

## Requisitos de hardware

- VRAM estimada: dado que solo se activan ~1,29 millones de parámetros por decisión, el coste computacional por inferencia es bajo; el repositorio ocupa 2,3 GB, lo que sugiere inferencia cómoda en GPUs de consumo con cuantización INT8.
- GPU recomendadas: no disponibles de forma explícita. Para entrenamiento o preentrenamiento completo no se especifican requisitos; para inferencia, una GPU de consumo con al menos ~4 GB de VRAM debería bastar con los checkpoints int8.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores con los pesos cuantizados.
- Opciones de despliegue: el modelo se distribuye como safetensors para uso offline con scripts propios (`forge/README.md`, `studies/expert/SPARSE2.md#use`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el modelo no es de propósito general y no encaja en servidores de texto estándar.
- Latencia y throughput: no disponibles. La cifra relevante es de 1.293.889 parámetros activos por decisión, lo que reduce el coste por paso de síntesis.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trace-RTL-1B (V2) | 1,0005 B totales / 1,29 M activos | no disponible | 420/512 en un pase; 0,81 % ganancia media en RTL-OPT | MIT | Hugging Face |
| Adaptador rango-12 sobre TinyLlama 1.1B mencionado en la model card | ~1,1 B base | no disponible | Rindió peor que el decodificador compacto | MIT (según model card) | Referenciado internamente |
| Modelo compacto "default" del proyecto | no disponible | no disponible | 1,097 % ganancia media en RTL-OPT; lideró la media frente a la política dispersa | MIT | Referenciado en `studies/PUBLIC.md` |
| Búsqueda analítica clásica / compilador independiente | no aplica | no aplica | En la ALU de desarrollo la política compacta fue 2,05 % menor; en trayectoria no hubo ventaja clara frente a búsqueda clásica | no disponible | no disponible |

No hay en la información disponible modelos comparables de terceros en la misma categoría (generación de RTL booleano con Transformer disperso), por lo que la comparación se limita a las variantes internas y a las líneas base clásicas del propio proyecto.

## Limitaciones y advertencias

- Resultados no concluyentes: las ganancias se miden en entornos de desarrollo; no hay evidencia establecida de ventaja en CPUs no vistas ni en diseños RTL reales no vistos.
- Optimización local frente a global: la model card advierte explícitamente de que "una mejor decisión local puede perder después del mapeo".
- El modelo compacto por defecto sigue liderando la media en el panel de 40 diseños (1,097 % frente a 0,8115 % del disperso).
- El experimento de especialización de expertos no muestra atribución clara: permutar las asignaciones de expertos mantuvo el resultado en el ejemplo aritmético.
- El test piloto de recuperación con 16 expertos cayó por debajo del checkpoint sin modificar en precisión de siguiente acción.
- Experimentos de trayectoria no muestran ventaja clara frente a búsqueda clásica fuerte en tres familias de desarrollo.
- No hay evidencia de que un preentrenamiento denso de 1B hubiese sido mejor ni peor; no se ha llevado a cabo.
- El modelo está restringido a RTL combinacional; no cubre secuencial, temporización global ni casos con restricciones de reloj arbitrarias.
- Requiere verificación de módulo completo y comprobaciones de implementación tras cada reescritura; incluso el mejor caso local puede empeorar el resultado final.
- La licencia es MIT, lo que permite uso comercial, pero el autor lo etiqueta como "experimental" y orientado a investigación.
- El modelo se etiqueta como cuantizado; se desconoce el impacto exacto de la cuantización INT8 en los resultados publicados.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto libre), pero puede proponer reescrituras incorrectas que deben descartarse mediante verificación formal.
- No hay idiomas declarados ni pipeline estándar (text-generation, etc.), lo que complica su integración en stacks convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/nazeeh111/Trace-RTL-1B
- Pesos y estudios: https://huggingface.co/nazeeh111/Trace-RTL-1B/tree/main/studies/expert/results/sparse2
- Instrucciones de ejecución local: `forge/README.md` (en el repositorio)
- Checkpoint int8 independiente de operand Transformer: https://huggingface.co/nazeeh111/Trace-RTL-1B/blob/main/forge/weights/operand-early-int8.safetensors
- Documentación de entrenamiento: `studies/expert/SPARSE2.md` (en el repositorio)
- Resultados y evidencias: `forge/RESULTS.md` y `forge/results` (en el repositorio)
- Model card: `MODEL.md` (en el repositorio)
- Version original V1: `forge/SPARSE.md` (en el repositorio)
- Decodificador contrafactual: `studies/continuation/README.md` (en el repositorio)
- Estudio de procesador independiente: `studies/independent/PROTOCOL.md` (en el repositorio)
- Estudio de trayectoria: `studies/steering/results/paired.json` (en el repositorio)
- Experimentos de factorización: `forge/EXTENSION.md` (en el repositorio)
- Operand Transformer: `forge/JOINT.md` (en el repositorio)
