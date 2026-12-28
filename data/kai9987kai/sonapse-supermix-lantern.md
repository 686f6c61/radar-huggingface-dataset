# Kai9987kai/SONAPSE-SUPERMIX-LANTERN

## Resumen

LANTERN 2 (SONAPSE-SUPERMIX-LANTERN) es un conjunto de controladores de política de muy bajo tamaño desarrollados por Kai9987kai para estudiar el aprendizaje por refuerzo y la imitación bajo observabilidad parcial. No es un modelo de lenguaje: cada política lee 8 bytes públicos por tick y emite una decisión discreta (esperar, negativo o positivo), operando en entornos sintéticos definidos por el propio autor.

El paquete incluye 13 diseños (entre ellos P4 para capacidad de memoria, ECHO para crédito diferido y RULE/MUTE como controles) y cinco ajustes (fits 113, 227, 331, 449 y 557) empaquetados en un formato binario propietario LNT2, con lectores en Python, C99 y WebAssembly. Los tamaños son extremos: 421 bytes de datos nativos medidos para ECHO y 409 bytes para RULE, con 12 bytes de estado persistente.

Su relevancia es de investigación reproducible: el repositorio incluye protocolo pre-ajuste, congelación del modelo, análisis de fiabilidad y un laboratorio offline, con resultados internos que documentan ganancias de 13,57 y 10,69 puntos porcentuales al empaquetar cuatro registros en 12 bytes. No se ha realizado validación conductual externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Controlador de política en formato binario LNT2 (lectura de 8 bytes públicos por tick, decisión de 3 acciones); no es un transformer ni un modelo de lenguaje |
| Parámetros totales | No aplica en el sentido habitual; 421 bytes de datos nativos medidos para ECHO y 409 bytes para RULE (incluye pila, modelo, estado, constantes y E/S) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; estado persistente de 12 bytes en ECHO; ventana de observación de 8 bytes por tick |
| Tipos de cuantización | No disponible; representación entera de precisión fija (formato LNT2) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | LNT2 (formato binario propio del proyecto; lectores en Python, C99 y WebAssembly) |

## Arquitectura y entrenamiento

LANTERN 2 no utiliza una arquitectura de red neuronal convencional documentada en la información disponible. El proyecto compara "controladores enteros pequeños" (small integer controllers) bajo observabilidad parcial, con 13 diseños evaluados en cinco ajustes. Cada controlador consume 8 bytes públicos por tick y elige entre tres códigos de acción: 0 (esperar), 1 (negativo) y 2 (positivo). Los modelos se almacenan en el formato binario LNT2 y se acompañan de un fichero JSON por ajuste con información de ajuste en coma flotante y el digest del flujo público.

El entrenamiento combina aprendizaje por refuerzo e imitación sobre datos sintéticos; no hay pesos externos ni observaciones humanas. El protocolo pre-ajuste, la congelación del modelo (commit `116d0634fcc1`) y el análisis de fiabilidad están versionados en el repositorio. Los resultados internos muestran que empaquetar cuatro registros en los mismos 12 bytes mejora el éxito en 13,57 y 10,69 puntos porcentuales frente a tres registros, y que ECHO supera al control RULE seleccionado en validación en 2,01 y 2,51 puntos; sin embargo, ECHO pierde 4,31 puntos frente a RULE durante ráfagas correlacionadas de sensores. La versión 1 clásica (90 ficheros LNT1) mantiene B5 como referencia tras el fallo de la hipótesis de transferencia original.

## Capacidades

- Toma de decisiones discretas a partir de 8 bytes de observación pública por tick.
- Memoria persistente limitada (12 bytes de estado en el diseño ECHO).
- Aprendizaje de crédito diferido (delayed credit) en entornos con retroalimentación retrasada.
- Controles de referencia explícitos (RULE y MUTE) para aislar el efecto de los mecanismos aprendidos.
- Ejecución en C99 nativo y en WebAssembly (runtime con 128 KiB de memoria lineal separada).
- Lectura de modelos mediante API de Python (`lantern2.model.Policy`, `lantern2.abi.frame`).
- Laboratorio offline reproducible con pruebas (`python -m lantern2 smoke`, `python -m lantern2 full --workers 3`).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Estudio de capacidad de memoria en agentes con observación parcial: comparar P4 frente a controles con los mismos 8 bytes de entrada y 12 bytes de estado para medir cuánta memoria aporta cada diseño.
- Investigación de crédito diferido: usar ECHO junto con RULE y MUTE para aislar el efecto del aprendizaje de retroalimentación retrasada frente a heurísticas fijas.
- Experimentación educativa en TinyML: los modelos de ~400 bytes y los lectores en C99 y WebAssembly permiten ejecutar controladores en microcontroladores o en el navegador sin instalación (versión HTML autónoma).
- Reproducción de resultados científicos: el ZIP completo con protocolo, código de entrenamiento, lotes de puntuación, recibos y pruebas permite verificar cada cifra publicada.
- Integración en simulaciones sintéticas propias: la API de Python (`Policy`, `frame`) permite sustituir controladores en entornos con observaciones de 8 bytes y recompensas retrasadas.
- Evaluación de robustez ante ruido correlacionado: emplear el resultado de ECHO (-4,31 puntos frente a RULE en ráfagas de sensores) como caso de prueba para estudiar degradación por correlación de entradas.
- Docencia sobre formatos binarios y runtimes mínimos: el formato LNT2 y el contrato de runtime (`v2/RUNTIME.md`) sirven como ejemplo didáctico de serialización y ejecución restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos son internos y sintéticos:

| Comparación | Diferencia observada |
|---|---|
| Empaquetado de 4 registros vs. 3 registros (12 bytes, 4 claves activas) | +13,57 y +10,69 puntos porcentuales de éxito |
| ECHO vs. RULE (seleccionado en validación) | +2,01 y +2,51 puntos; el primer margen supera el umbral de 2 puntos por 7 éxitos |
| ECHO vs. RULE con ráfagas correlacionadas de sensores | -4,31 puntos para ECHO |

Estos resultados cubren dos mecanismos nombrados y cinco ajustes, y no han recibido validación conductual externa.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (modelos de ~400 bytes y estado de 12 bytes; el runtime WebAssembly reserva 128 KiB de memoria lineal).
- GPU recomendadas: no se requiere GPU; la inferencia es totalmente CPU y apta para entornos embebidos.
- Cabe en cualquier GPU de consumo y en microcontroladores TinyML; no hay requisito mínimo de VRAM.
- Opciones de despliegue: Python 3.12 con el paquete `lantern2`, biblioteca C99 con GCC y binutils, runtime WebAssembly con Node 24 y versión HTML autónoma para navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. El proyecto es un estudio sintético de controladores enteros bajo observabilidad parcial y la información no incluye modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Validación exclusivamente interna y sintética: no se ha realizado validación conductual externa.
- Los resultados proceden de dos mecanismos nombrados y cinco ajustes, lo que limita la generalización estadística.
- ECHO pierde 4,31 puntos frente a RULE en escenarios con ráfagas correlacionadas de sensores, mostrando sensibilidad a correlación de entradas.
- La hipótesis de transferencia de la versión 1 falló; B5 sigue siendo la referencia clásica.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual, al no ser un modelo generativo de lenguaje, pero las políticas pueden producir decisiones erróneas en distribuciones no vistas.
- Restricciones de licencia: MIT para software, resultados sintéticos y controladores originales; se permite uso comercial con atribución y aviso de licencia, aunque los autores no ofrecen garantías.
- El formato LNT2 es propietario y requiere los lectores incluidos; no hay soporte en ecosistemas estándar como GGUF o safetensors.
- El repositorio ocupa 0,0 GB y tiene 0 descargas, por lo que el soporte de la comunidad es nulo en el momento de la consulta.
- El ZIP completo y la versión HTML se distribuyen por versiones etiquetadas; conviene verificar el SHA-256 antes de extraer.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-LANTERN
- Space (workbench en vivo): https://huggingface.co/spaces/Kai9987kai/SONAPSE-SUPERMIX-LANTERN
- Dataset de evaluación: https://huggingface.co/datasets/Kai9987kai/SONAPSE-SUPERMIX-LANTERN
- Estudio y límites (RESULTS.md): https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/blob/v2.0.0/v2/RESULTS.md
- Release en GitHub: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/releases/tag/v2.0.0
- Release en GitLab: https://gitlab.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/-/releases/v2.0.0
- ZIP reproducible: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-LANTERN/resolve/v2.0.0/LANTERN-v2-116d0634fc.zip
- SHA-256 del ZIP: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-LANTERN/resolve/v2.0.0/LANTERN-v2-116d0634fc.zip.sha256
- HTML autónomo: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-LANTERN/resolve/v2.0.0/LANTERN-v2-116d0634fc.html
- Replays: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-LANTERN/resolve/v2.0.0/LANTERN-v2-116d0634fc-replays.zip
- Contrato de runtime: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/blob/v2.0.0/v2/RUNTIME.md
- Protocolo pre-ajuste: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/blob/v2.0.0/v2/PROTOCOL.md
- Congelación del modelo: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/blob/v2.0.0/v2/freeze.json
- Análisis de fiabilidad: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/blob/v2.0.0/v2/RELIABILITY.md
- Código fuente (commit): https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/tree/116d0634fcc1e55460bf88f5fee9a4619e372ebd
- Versión 1 clásica: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-LANTERN/tree/v1.0.0
