# jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2

## Resumen

Microduck-tug-cup5-g20p2-6d2f13e2 es una politica de control para el entorno de simulacion Microduck Arena Tug of War, publicada por el usuario jrubiosainz en Hugging Face. No es un modelo de lenguaje: se trata de una red neuronal de politica (policy network) exportada en formato ONNX y empaquetada para la libreria `microduck`, orientada a robótica y competicion en simulacion. El artefacto pesa 1.045.628 bytes (aproximadamente 1 MB) y su identidad exacta queda fijada por el hash SHA-256 `6d2f13e20c9cbb6dd5c0e6e425be0dd122e55386f708e96113f45818129004b8`.

La entrada es un merge derivado de cinco modelos base: la red de respaldo (fallback) procede de suraj-phanindra/microduck-tug-hc10-aifund, que a su vez es un finetune de SSH111111/microduck-tug-p10. Sobre esa red se han aplicado once terminos de ruido gaussiano relativo con semilla (el primero, hijo sembrado H-020-53, con sigma 0.02 sobre pesos y sesgos y desviacion normalizer de 0.02 sobre la media de entrada, semilla 11629738896694812701), generados mediante una busqueda de estrategia evolutiva propia (lane f6b). El grafo, la desviacion del normalizador y todas las tablas de consulta (lookup tables) provienen de la variante CY11 (tug-cup4-c3r11-35e2163d, nunca publicada, conservada como `CY11-*`).

Su relevancia es acotada pero concreta: sirve como entrada reproducible y verificable en la competicion Tug of War de Microduck Arena, con resultados de replay x86 documentados bit a bit. No declara licencia, no declara idiomas y no es un modelo de proposito general. Cualquier uso fuera de la simulacion Microduck carece de soporte documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control en simulacion (grafo ONNX heredado de CY11); arquitectura interna detallada no disponible |
| Parametros totales | No disponible (peso del artefacto: 1.045.628 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible (artefacto distribuido como policy ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | No disponible; el autor indica explicitamente que no se afirma ninguna licencia global ("No blanket licence is asserted") |
| Formato de pesos | ONNX (libreria `microduck`); artefacto de 1.045.628 bytes con SHA-256 `6d2f13e2...9004b8` |
| Pipeline | robotics |
| Entorno de ejecucion | Microduck Arena Tug of War (simulacion); replay verificado en runner-5 local x86 |

## Arquitectura y entrenamiento

El modelo es una politica de control para el juego Tug of War de Microduck Arena, construida por transplante de red sobre una base preexistente. La receta documentada es la siguiente: se parte de CY11 (tug-cup4-c3r11-35e2163d), cuya red de respaldo se sustituye por g20p2. g20p2 es la red de suraj-phanindra/microduck-tug-hc10-aifund con once terminos de ruido gaussiano relativo sembrado aplicados sobre pesos y sesgos (el primero con sigma 0.02 y semilla 11629738896694812701; los otros diez son pasos de una busqueda de estrategia evolutiva propia). El ruido resultante oscila entre el 9,9 % y el 12,0 % rms por tensor.

El grafo, la desviacion del normalizador y todas las lookup tables se conservan de CY11. Esto implica que, sobre las cinco semillas de tablero evaluadas, la politica reproduce las trayectorias de CY11 y obtiene sus mismos resultados bit a bit; la red g20p2 solo actua cuando ninguna fila de tabla coincide. La seleccion de g20p2 se realizo mediante enfrentamientos directos (head-to-head) contra tug-hc10-aifund y contra entradas publicas fijadas de Tug. El autor documenta la receta, las comprobaciones de transplante y las pruebas x86 en `G20P2-lineage.json` y `NOTICE`. No se documentan datos de entrenamiento en terminos de tokens ni de composicion de dataset, ya que no es un modelo linguistico; el proceso es de busqueda evolutiva sobre una red donante.

## Capacidades

- Control de politica en el entorno Microduck Arena Tug of War: genera acciones de agente para el juego de tirar de la cuerda en simulacion.
- Reproducibilidad bit a bit verificada: replay x86 local con el evaluador oficial, ejecutado dos veces en procesos separados, con resultado identico `168.98172974586487` (`0x1.51f6a54800000p+7`) y cinco `pit_won`.
- Comportamiento determinista sobre las cinco semillas de tablero documentadas (1 a 5), con puntuaciones que coinciden exactamente con los replays x86 de tug-cup4-c3r11-35e2163d, tug-cup4-dy11-986b1f1c y el rung 11 de la escalera tn1.
- Fallback activo: cuando ninguna fila de lookup table coincide, entra en juego la red g20p2 (derivada de tug-hc10-aifund con ruido evolutivo).
- No soporta tool calling, function calling, agentes multi-paso fuera del entorno Tug, capacidades multilingues, vision, audio ni modo thinking. Estas capacidades no aplican a una policy de control en simulacion.

## Casos de uso

- Competicion en Microduck Arena Tug of War: la politica se carga como entrada en el evaluador oficial de la arena y compite en el juego de tirar de la cuerda. Es adecuada porque su comportamiento esta verificado bit a bit sobre cinco semillas.
- Verificacion de reproducibilidad en pipelines de evaluacion: el hash SHA-256 del artefacto y los resultados de replay documentados permiten comprobar que una ejecucion local coincide exactamente con la publicada. Util para auditar entradas de competicion.
- Baseline para busqueda evolutiva: el linaje g20p2 (once terminos de ruido con semilla, seleccion por head-to-head) sirve como punto de partida documentado para experimentos de estrategia evolutiva sobre politicas donantes en entornos de simulacion.
- Estudio de transplante de red: el caso demuestra como sustituir la red de respaldo de una politica conservando grafo, normalizador y lookup tables, con la propiedad de que las trayectorias coinciden donde las tablas aplican. Util como ejemplo metodologico en investigacion de control.
- Pruebas de determinismo en infraestructura de simulacion: al ejecutarse dos veces en procesos separados con resultado identico, la entrada sirve para validar runners y entornos de ejecucion (runner-5 local x86) en cuanto a reproducibilidad.
- Docencia y demostracion de politicas ONNX para robotica: el artefacto de ~1 MB con formato ONNX y libreria `microduck` es un ejemplo compacto de politica de control desplegable en simulacion, adecuado para ilustrar el ciclo publicacion-evaluacion-replay.

## Benchmarks y rendimiento

El autor publica resultados de replay x86 con el evaluador oficial (dos ejecuciones en procesos separados, identicas bit a bit). La puntuacion global es `168.98172974586487` (`0x1.51f6a54800000p+7`) con cinco `pit_won`.

| Semilla | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Esta entrada | 169.04528737068176 | 169.0950870513916 | 168.75625848770142 | 169.4619357585907 | 168.55008006095886 |
| tug-cup4-c3r11-35e2163d (replay x86) | 169.04528737068176 | 169.0950870513916 | 168.75625848770142 | 169.4619357585907 | 168.55008006095886 |
| tug-cup4-dy11-986b1f1c (replay x86) | 169.04528737068176 | 169.0950870513916 | 168.75625848770142 | 169.4619357585907 | 168.55008006095886 |
| rung 11 de la escalera tn1 (tug-cup3-tn1-c369eaa5) | 169.04528737068176 | 169.0950870513916 | 168.75625848770142 | 169.4619357585907 | 168.55008006095886 |

Los cinco valores coinciden bit a bit con los replays x86 de las entradas comparadas. No se han publicado resultados de benchmarks en la informacion disponible mas alla de estos replays de la arena Tug of War (no hay MMLU, HumanEval ni GSM8K, que no aplican a este tipo de artefacto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa 1.045.628 bytes (~1 MB), por lo que el requisito de memoria es minimo y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion. El replay documentado se realizo en x86 local (runner-5).
- Cabe en GPU consumer: si, por el tamano del artefacto (~1 MB); no se documentan requisitos minimos especificos.
- Opciones de despliegue: libreria `microduck` con runtime ONNX; el autor documenta replay con el evaluador oficial de Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Latencia y throughput estimados: no disponibles. El unico dato de rendimiento es la puntuacion de la arena (168.98172974586487) y los resultados por semilla.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Resultado en Tug (replay x86) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-tug-cup5-g20p2-6d2f13e2 (esta entrada) | Entrada evaluada | No disponible (~1 MB ONNX) | No aplica | 168.98172974586487; identico por semilla a CY11 | No disponible (sin licencia global) | Publica en HF |
| jrubiosainz/microduck-tug-cup4-c3r11-35e2163d (CY11) | Base de la que se hereda grafo, normalizador y tablas | No disponible | No aplica | Identico bit a bit en las 5 semillas | No disponible | Nunca publicada (archivos conservados como `CY11-*`) |
| jrubiosainz/microduck-tug-cup4-dy11-986b1f1c | Entrada comparada en el replay | No disponible | No aplica | Identico bit a bit en las 5 semillas | No disponible | Referenciada en la model card |
| suraj-phanindra/microduck-tug-hc10-aifund | Red donante del fallback g20p2 | No disponible | No aplica | Usada como referencia en head-to-head; sin puntuacion publicada en esta ficha | No declarada en Hugging Face | Publica en HF (tambien como rumezhak/microduck-tug-cup4-hc10-copy) |
| SSH111111/microduck-tug-p10 | Base de la que deriva hc10-aifund | No disponible | No aplica | No disponible | No declarada en Hugging Face | Publica en HF |

## Limitaciones y advertencias

- Solo simulacion: el autor indica explicitamente "Simulation only". No hay evidencia de transferencia a robotica fisica ni a entornos distintos de Microduck Arena Tug of War.
- Licencia no disponible: no se afirma ninguna licencia global ("No blanket licence is asserted"). Los upstream (suraj-phanindra/microduck-tug-hc10-aifund y SSH111111/microduck-tug-p10) tampoco declaran licencia en Hugging Face. El uso comercial queda sin marco legal claro.
- Dependencia de lookup tables: sobre las cinco semillas de tablero, la politica reproduce las trayectorias de CY11 bit a bit; la red g20p2 solo actua cuando ninguna fila de tabla coincide. El comportamiento fuera de esas condiciones no esta cuantificado en la informacion disponible.
- Linaje opaco en parte: CY11 (la base efectiva) nunca se publico; sus archivos se conservan como `CY11-*`, junto con `TN1-*`, `UPSTREAM-GINDUCK-TUG-NORRIS-P10C-*`, `H9-*`, `P10G-*`, `S4-*`, `UPSTREAM-NOOTXLM-ENTRY-2-*`, `N3G53-*` y `G003-table-patch.json`. La trazabilidad completa requiere revisar `G20P2-lineage.json` y `NOTICE`.
- Ruido evolutivo no validado fuera de la arena: los once terminos de ruido gaussiano (9,9 % a 12,0 % rms por tensor) se seleccionaron por head-to-head contra tug-hc10-aifund y entradas publicas de Tug; no hay evaluacion en otros entornos.
- Sin datos de sesgo, alucinacion ni idioma: no aplican las categorias habituales de modelos linguisticos; no se documentan sesgos ni riesgos de alucinacion en el sentido conventional.
- Reproducibilidad ligada al entorno: los resultados bit a bit se obtuvieron en runner-5 local x86 con el evaluador oficial; otras plataformas o versiones del runner podrian no reproducir exactamente los mismos valores.
- Sin soporte documentado: no se describen herramientas de integracion, API ni formatos alternativos de pesos mas alla del ONNX empaquetado para `microduck`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2
- Red donante del fallback: https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund
- Base de la red donante: https://huggingface.co/SSH111111/microduck-tug-p10
- Copia publica de la red hc10: https://huggingface.co/rumezhak/microduck-tug-cup4-hc10-copy
- Base declarada adicional: https://huggingface.co/GinDuck/microduck-tug-norris-p10c
- Base declarada adicional: https://huggingface.co/jrubiosainz/microduck-tug-cup3-h9-29a9ef4a
- Base declarada adicional: https://huggingface.co/jrubiosainz/microduck-tug-cup3-p10g-3a94031b
- Ficheros de linaje citados en la model card: `G20P2-lineage.json`, `NOTICE`, `x86-replay-receipt.json` (dentro del repositorio del modelo)
