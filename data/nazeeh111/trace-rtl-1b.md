# nazeeh111/Trace-RTL-1B

## Resumen

Trace-RTL-1B es un snapshot experimental publicado por el usuario nazeeh111 en Hugging Face bajo licencia MIT. A pesar del sufijo "1B" en el identificador, la model card aclara explicitamente que no contiene pesos de mil millones de parametros: el repositorio agrupa tres experimentos de investigacion de muy pequeno tamano entrenados desde cero con parametros aleatorios, orientados a la optimizacion de circuitos RTL combinacionales.

El componente principal es un ranker de bytes con 35.136 parametros exportado en NumPy, junto con selectores de resintesis de 320 parametros que eligen entre dos flujos de herramientas ABC (grafo AND y LUT de cuatro entradas) para reducir area de celda en circuitos Verilog. El modelo no es un LLM generativo: no hay auto-loader de Transformers, no genera RTL libremente y su alcance se limita a modulos combinacionales sin parametros bajo un contrato virtual de 2 ns con la libreria Nangate45.

Su relevancia es acotada pero interesante como ejemplo de aplicacion de aprendizaje automatico a bajo nivel en EDA: demuestra que un selector neuronal minimo puede integrarse en un pipeline reproducible con Yosys, ABC, EQY, OpenROAD e Icarus, aunque los resultados publicados muestran que una estrategia fija de LUT de cuatro entradas iguala o supera al selector aprendido en la muestra evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ranker de bytes en NumPy (35.136 parametros) y selector MLP con 16 unidades tanh (320 parametros); no es un transformer |
| Parametros totales | 35.136 (ranker) + 320 (selector de resintesis) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | Pesos de 8 bits cargados por la CLI y expandidos para scoring; el ranker opera sobre IDs de byte 0-255 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos NumPy exportados (no safetensors ni GGUF); scripts Python standalone |

## Arquitectura y entrenamiento

El ranker de bytes es un modelo de 35.136 parametros implementado en NumPy que puntua transformaciones candidatas sobre el codigo fuente RTL. El selector de resintesis es una red MLP muy pequena (320 parametros, 16 unidades tanh) que recibe 18 estadisticas del codigo fuente y predice dos cambios relativos de area mapeada, uno por cada flujo de ABC. Ambos se entrenaron desde pesos aleatorios sobre 16 fixtures de logica MIT originales agrupados en cuatro rangos de anchura, sin adaptar ningun modelo externo.

El pipeline de evaluacion es completamente determinista y reproducible: Python 3.12 con NumPy 2.5.5, Yosys 0.33 con ABC, EQY tag yosys-0.33, GNU Make, OpenROAD v2.0-17598 e Icarus 12.0. La verificacion combina el miter de Yosys, comparacion exhaustiva de todos los vectores binarios de entrada con Icarus, agrupacion de salidas correlacionadas con EQY y busqueda SAT con limite de 10 segundos (60 segundos de subproceso). Los resultados desconocidos fallan de forma cerrada. El contrato fija Nangate45 tipico, reloj virtual de 2 ns, retardos de entrada y salida de 0,1 ns, transicion de entrada de 0,05 ns y carga de 5 fF.

## Capacidades

- Puntuacion y ranking de transformaciones RTL sobre modulos combinacionales ANSI sin parametros, sin signo y de dos estados.
- Seleccion entre dos scripts de resintesis ABC (grafo AND y LUT de cuatro entradas) a partir de 18 estadisticas del codigo fuente.
- Emision de Verilog estructural por parte de ABC tras la seleccion; el modelo en si no genera RTL de forma libre.
- Verificacion integrada de equivalencia funcional (miter de Yosys, EQY, simulacion exhaustiva con Icarus).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Optimizacion de comparadores y divisores combinacionales en flujos academicos de sintesis: el pipeline acepta un modulo Verilog combinacional de hasta 18 bits de entrada y 64 bits de salida, aplica el contrato binary-2ns y devuelve una version reducida en area si pasa todas las comprobaciones. En la muestra publicada, comparator_8bit reduce area un 20,00% y divider_4bit un 30,15%.
- Experimentacion reproducible en EDA con herramientas open source: el repositorio fija versiones exactas de Yosys, ABC, EQY, OpenROAD e Icarus, lo que permite replicar cada medicion en un directorio limpio y comparar hashes de fuente y resultados.
- Docencia e investigacion sobre aplicaciones de ML a bajo nivel: el selector de 320 parametros es un caso de estudio minimalista de como integrar un modelo neuronal en un bucle de herramientas de sintesis sin GPU ni infraestructura pesada.
- Evaluacion de estrategias de resintesis: el script policy.py regenera etiquetas de entrenamiento y evaluacion, y transfer.py mide la transferencia a los 86 ficheros simples de Yosys, util para comparar heuristicas fijas frente a selectores aprendidos.
- Auditoria de pipelines de optimizacion RTL: el contrato exige que el candidato sea estrictamente menor y cumpla timing, con fallo cerrado ante resultados desconocidos, lo que facilita integrar el flujo en revisiones de codigo automatizadas.
- Prototipado de selectores de herramientas: el diseno de 18 caracteristicas de entrada y dos salidas relativas de area sirve como plantilla para construir selectores similares sobre otros pares de scripts de sintesis.

## Benchmarks y rendimiento

Resultados congelados publicados en la model card (mediciones pre-layout, contrato binary-2ns, Nangate45):

| Entrada RTL-OPT | Area antes / despues (um2) | Slack antes / despues (ns) | Reduccion | Vectores exhaustivos |
|---|---:|---:|---:|---:|
| comparator_2bit | 10,374 / 9,310 | 1,615 / 1,689 | 10,26% | 16 |
| comparator_4bit (desarrollo) | 23,142 / 21,812 | 1,567 / 1,608 | 5,75% | 256 |
| comparator_8bit | 46,550 / 37,240 | 1,458 / 1,577 | 20,00% | 65.536 |
| divider_4bit | 52,934 / 36,974 | 1,222 / 1,496 | 30,15% | 64 |
| sub_4bit (desarrollo) | 22,610 / 21,812 | 1,621 / 1,538 | 3,53% | 256 |

Metricas agregadas: reduccion media del 1,742% en RTL-OPT, 0% en los 86 ficheros simples de Yosys y 0,553% en el conjunto combinado; excluyendo los dos casos de desarrollo, 0,487% sobre 124 ficheros. Solo nueve ficheros tuvieron un par medido. La resintesis fija con LUT de cuatro entradas alcanza toda la ganancia de dos slots en el primer intento, mientras que la estrategia AND logra un 0,087% en RTL-OPT; las tres primeras elecciones aprendidas obtienen 0,087%, 1,097% y 0,087%. El selector sin calibrar no demuestra ventaja sobre la LUT fija. El entrenamiento de etiquetas consumio 135,89 segundos de CPU hijo y la evaluacion final 122,10 segundos, sin uso de GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; todo el pipeline se ejecuta en CPU.
- GPU recomendadas: no aplica; la model card indica explicitamente que no se uso GPU.
- Cabe en cualquier CPU consumer capaz de ejecutar Python 3.12, Yosys, ABC, EQY, OpenROAD e Icarus.
- Opciones de despliegue: scripts Python standalone (general.py, policy.py, transfer.py, check_transfer.py); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el entrenamiento de etiquetas requirio 135,89 segundos de CPU hijo y la evaluacion final 122,10 segundos de CPU hijo para el conjunto completo; no se publican cifras por fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trace-RTL-1B (ranker + selector) | 35.136 + 320 | no aplica | Reduccion media 1,742% en RTL-OPT; LUT fija iguala o supera al selector | MIT | Hugging Face, snapshot experimental |
| Estrategia fija LUT de cuatro entradas (ABC) | 0 (heuristica) | no aplica | Alcanza toda la ganancia de dos slots en el primer intento | Herramienta open source | Incluida en el flujo ABC |
| Estrategia fija grafo AND (ABC) | 0 (heuristica) | no aplica | 0,087% en RTL-OPT | Herramienta open source | Incluida en el flujo ABC |

No se dispone de modelos comparables de la misma categoria con pesos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El identificador "1B" es enganoso: no existen pesos de mil millones de parametros en el repositorio, cuyo tamano es de 0,0 GB.
- El modelo no genera RTL de forma libre; solo elige entre dos flujos de resintesis ABC.
- El selector aprendido no demuestra ventaja sobre la estrategia fija de LUT de cuatro entradas en la muestra evaluada.
- Alcance muy restringido: solo modulos combinacionales ANSI sin parametros, sin signo y de dos estados, con entrada maxima de 18 bits y salida maxima de 64 bits.
- El parser excluye logica secuencial, parametros, directivas, aserciones y muchas construcciones no soportadas; no hay soporte para SDC de proyecto ni compilacion jerarquica.
- Las mediciones son estimaciones pre-layout; no hay signoff de netlist mapeada ni de rutado.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el selector puede elegir un flujo no optimo; los resultados desconocidos fallan de forma cerrada.
- La model card advierte de inspeccionar los scripts descargados antes de ejecutarlos y de no publicar el directorio de ejecucion, que contiene el codigo fuente del usuario, logs de herramientas y ficheros de tecnologia de terceros.
- La evidencia completa (results/comparator8) no esta incluida en el snapshot de Hugging Face; solo esta en el repositorio Git.
- Sesgos conocidos: no disponible.
- Restricciones de licencia para uso comercial: licencia MIT, sin restricciones adicionales declaradas, pero el estado experimental desaconseja su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nazeeh111/Trace-RTL-1B
- Repositorio fuente del circuito comparator_8bit: https://github.com/hkust-zhiyao/RTL-OPT (commit 25e4bbe)
