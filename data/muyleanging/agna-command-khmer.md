# muyleanging/Agna-Command-Khmer

## Resumen

Agna-Command-Khmer (អាជ្ញា) es un clasificador de intenciones de texto en formato ONNX, desarrollado por el usuario muyleanging, disenado para reconocer comandos de juego en tiempo real en khmer y en texto code-mixed khmer/ingles. Con solo 217 KB de tamano y una latencia declarada de 0,03 ms por comando en CPU mediante ONNX Runtime, esta pensado para ejecutarse en dispositivos moviles y entornos on-device donde el presupuesto de computo es minimo.

El modelo resuelve un problema muy concreto: mapear una frase corta del jugador (por voz, tras un ASR, o escrita) a una de 16 acciones de juego predefinidas como ATTACK, DEFEND, DODGE, HEAL, USE_SKILL, JUMP, INTERACT, OPEN_MAP, OPEN_INVENTORY, PAUSE, RUN, SNEAK, SUMMON, CAST_FIRE, CAST_SHIELD y RETREAT. Se posiciona como el componente de "reflejo" dentro de un stack mas amplio del mismo autor, junto a Citta-NPC-Khmer (componente conversacional/NPC) y Sota-ASR-Khmer-26M-ONNX (reconocimiento de voz en khmer).

Su relevancia actual radica en dos factores: por un lado, cubre el khmer, un idioma con muy poca representacion en herramientas de NLU para videojuegos; por otro, su formato ONNX y su tamano lo hacen desplegable en movil sin GPU. No se dispone de informacion publica sobre la arquitectura interna ni sobre el dataset de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye como modelo ONNX) |
| Idiomas soportados | khmer (km), ingles (en); incluye texto code-mixed km/en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 217 KB (modelo); 0,0 GB reportado en el repo |
| Tarea (pipeline) | text-classification |
| Numero de clases | 16 acciones de juego |
| Latencia declarada | 0,03 ms por comando en CPU (ONNX Runtime) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo (tipo de red, numero de capas, dimensiones de embedding ni tokenizador utilizado). Se trata de un clasificador de texto exportado a ONNX, optimizado para inferencia en CPU y en dispositivos moviles, lo que sugiere una red de muy baja capacidad ajustada especificamente a la tarea de clasificacion de intenciones sobre un vocabulario cerrado de comandos.

Tampoco se especifican los datos de entrenamiento: no se indica el numero de ejemplos, la composicion del dataset, si hubo aumento de datos, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco probables en un clasificador de este tipo). El unico dato de rendimiento reportado es una precision del 100,0% sobre un conjunto de test held-out en ONNX, cifra que debe interpretarse con cautela por la ausencia de detalles sobre el tamano y la diversidad de dicho conjunto.

## Capacidades

- Clasificacion de intenciones en texto para 16 acciones de juego: ATTACK, DEFEND, DODGE, HEAL, USE_SKILL, JUMP, INTERACT, OPEN_MAP, OPEN_INVENTORY, PAUSE, RUN, SNEAK, SUMMON, CAST_FIRE, CAST_SHIELD y RETREAT.
- Procesamiento de khmer nativo y de texto code-mixed khmer/ingles, habitual en jugadores que mezclan terminos en ingles dentro de frases en khmer.
- Inferencia on-device en CPU con ONNX Runtime, con latencia declarada inferior a 1 ms por comando (0,03 ms medido).
- Integracion prevista con un pipeline de voz: el ASR Sota-ASR-Khmer-26M-ONNX transcribe la orden y este modelo la clasifica.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es exclusivamente un clasificador.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso

- Control por voz en videojuegos moviles en khmer: el ASR transcribe la orden del jugador y Agna-Command-Khmer la clasifica en una de las 16 acciones; su latencia de 0,03 ms y sus 217 KB permiten ejecutarlo en el mismo dispositivo sin afectar a los fotogramas por segundo.
- Asistencia a la accesibilidad: jugadores con movilidad reducida pueden emitir comandos verbales en khmer que se traducen en acciones de juego, con un modelo que cabe en el almacenamiento de cualquier telefono.
- Prototipado rapido de interfaces de voz para juegos indie: al ser un ONNX pequeno y con licencia Apache 2.0, se puede integrar en un motor como Unity o Godot mediante ONNX Runtime sin infraestructura de servidor.
- Modulo de "reflejo" en un sistema de NPC conversacional: combinado con Citta-NPC-Khmer, permite separar la conversacion libre (NPC) de las ordenes directas del jugador (acciones), reduciendo la carga del modelo grande.
- Filtrado y enrutado de comandos en un backend de juego: clasificar en servidor las ordenes recibidas por texto para validarlas o enrutarlas a la logica de juego correspondiente, con coste de computo despreciable.
- Investigacion en NLU de bajos recursos: servir como punto de partida o baseline para clasificacion de intenciones en khmer, un idioma con escasisimos recursos publicos en esta tarea.
- Pruebas de concepto de interfaces code-mixed: evaluar como se comporta un clasificador entrenado para mezcla khmer/ingles en entornos donde los jugadores alternan idiomas.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Precision en test held-out (ONNX) | 100,0% | Conjunto de test no detallado en la model card |
| Latencia por comando (CPU, ONNX Runtime) | 0,03 ms | Inferencia on-device en CPU |
| Tamano del modelo | 217 KB | Formato ONNX |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La cifra de precision del 100% corresponde unicamente al conjunto de test del autor y no permite extraer conclusiones sobre generalizacion.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU. Con 217 KB de pesos, la huella en memoria es del orden de megabytes incluyendo el runtime.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU de movil, Raspberry Pi o cualquier dispositivo con ONNX Runtime.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.), pero no es su escenario de uso previsto.
- Opciones de despliegue: ONNX Runtime (principal), ONNX Runtime Mobile, integracion en Unity/Godot mediante plugins ONNX, o conversion a otros runtimes compatibles con ONNX si fuera necesario.
- Latencia y throughput: 0,03 ms por comando en CPU segun el autor; el throughput depende del hardware y del preprocesado de texto, no del modelo en si.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (clasificacion de intenciones de comandos de juego en khmer, en formato ONNX y on-device) dentro de la informacion proporcionada. Los modelos del mismo autor (Citta-NPC-Khmer y Sota-ASR-Khmer-26M-ONNX) son complementarios, no alternativas: el primero cubre conversacion con NPC y el segundo reconocimiento de voz.

| Modelo | Tarea | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Agna-Command-Khmer | Clasificacion de intenciones (16 clases) | no disponible | no disponible | Apache 2.0 | ONNX |
| Citta-NPC-Khmer | Conversacion con NPC | no disponible | no disponible | no disponible | no disponible |
| Sota-ASR-Khmer-26M-ONNX | ASR en khmer | 26M (segun nombre) | no disponible | no disponible | ONNX |

## Limitaciones y advertencias

- La precision del 100% en test held-out procede de un unico conjunto no documentado; es probable que no refleje el rendimiento en produccion con lenguaje natural variado, ruido de ASR o frases ambiguas.
- El modelo solo reconoce 16 acciones cerradas; cualquier orden fuera de ese conjunto se clasificara erroneamente en una de las clases existentes.
- No se detalla el vocabulario ni el dominio de entrenamiento, por lo que se desconoce su robustez ante jerga de jugadores, abreviaturas o errores tipograficos.
- El soporte de khmer es el foco principal; el rendimiento en frases exclusivamente en ingles no esta documentado.
- Al ser un clasificador, no genera explicaciones ni justifica sus predicciones, lo que dificulta la depuracion en produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea silenciosa con alta confianza.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia por parte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion sobre mantenimiento o soporte.
- Para un uso en produccion se recomienda validar el modelo con un conjunto propio representativo del dominio real (audio transcrito, variantes dialectales, code-mixing) antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Agna-Command-Khmer
- Modelo complementario Citta-NPC-Khmer: https://huggingface.co/muyleanging/Citta-NPC-Khmer
- Modelo complementario Sota-ASR-Khmer-26M-ONNX: https://huggingface.co/muyleanging/Sota-ASR-Khmer-26M-ONNX
- ONNX Runtime: https://onnxruntime.ai/
