# Kai9987kai/SONAPSE-SUPERMIX-APEX

## Resumen

APEX Courier v1 (identificador de repo SONAPSE-SUPERMIX-APEX) es una política de navegación para CPU desarrollada por Kai9987kai, entrenada por imitación sobre el mundo sintético Courier. No es un modelo de lenguaje: se trata de un controlador basado en una GRU de 32 unidades con una cabeza afín, que recibe un parche de ocupación 5×5, componentes de baliza, bits de movimiento ejecutado y valores de visita, y emite una dirección de movimiento (norte, este, sur, oeste). El checkpoint por defecto se distribuye cuantizado a INT4 en un formato propietario APX1 de 5.008 bytes.

El modelo resuelve una tarea concreta: recoger un recurso marcado en un laberinto sintético y volver al punto de partida, con demostraciones deterministas generadas por el autor. Su relevancia es la de un artefacto de investigación reproducible y ligero, ejecutable en CPU y en WebAssembly, más que la de un sistema de propósito general. La arquitectura completa del controlador contiene 6.948 parámetros en la GRU y la cabeza afín, con un estado recurrente de 128 bytes que debe reiniciarse en cada episodio.

El proyecto se publica con licencia MIT sobre el código, los pesos y los datos generados, e incluye un laboratorio en navegador, un runtime en Python, kernels en C99 y WebAssembly, y un conjunto de datos de demostraciones. Las capacidades lingüísticas, de razonamiento general o de visión real no están contempladas: el texto es una gramática de comandos y la entrada visual es un decodificador de parches sintéticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GRU de 32 unidades con cabeza afín, sobre un controlador con memoria de coordenadas y mapa de votos opcional |
| Parámetros totales | 6.948 (GRU y cabeza afín); el runtime Python expande a 27.792 bytes |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 25 valores de ocupación 5×5, 4 componentes de baliza, 4 bits de movimiento y 4 valores de visita |
| Tipos de cuantización | INT4 en formato APX1; checkpoint FP32 compartido para variantes de precisión |
| Idiomas soportados | no disponible (el texto es una gramática de comandos, no lenguaje natural) |
| Licencia | MIT para código, pesos y datos generados |
| Formato de pesos | APX1 (INT4 empaquetado, 5.008 bytes con cabecera de 16 bytes); checkpoint FP32 compartido para la GRU |

## Arquitectura y entrenamiento

El controlador es una red recurrente mínima: una GRU de 32 unidades que procesa una entrada de 37 valores (25 de ocupación del parche 5×5 centrado en orden row-major, 4 componentes normalizados de baliza, 4 bits de movimiento ejecutado y 4 valores de visita de celdas cercanas), seguida de una cabeza afín que produce puntuaciones por dirección. El orden de direcciones es norte, este, sur, oeste. La ocupación desconocida se mapea a 0,5. El estado recurrente de 128 bytes debe reiniciarse en cada episodio. El controlador completo añade 16 pares de coordenadas con signo (64 bytes) y puede activar un mapa de votos de 25 bytes. Un módulo ejecutivo enmascara los obstáculos reportados si existe un movimiento no suprimido y resta tres veces la característica de visita; las barras de confianza muestran softmax sobre las puntuaciones ajustadas, sin garantía de calibración probabilística.

El entrenamiento se realizó por imitación sobre trayectorias de ida en el mundo Courier sintético, con revisión de código fuente `e1be14c41155d24db195f65cdb6308928b8e6648` y congelación inicial del modelo `62c87007e74f8596dfa4b9cfa0967ea87d2d87b3`. Se ejecutaron cinco semillas de CPU por brazo, 640 actualizaciones con AdamW y 64 trayectorias por actualización. La semilla 11 se fijó antes del entrenamiento. El control de reinicio limpia la memoria en cada paso y el control de aumento invierte el 10% de los bits del parche durante el entrenamiento. Las variantes de precisión comparten el checkpoint FP32 de la GRU. El manifiesto del proyecto recoge configuración exacta, hashes, versiones, resultados por checkpoint y uso aproximado de recursos. El readout experimental requiere silenciar las unidades 0 a 15 antes y después de la recurrencia; el pronóstico separado es una matriz float32 little-endian de 51 × 25.

## Capacidades

- Navegación en rejilla sintética: selección de dirección (norte, este, sur, oeste) a partir de un parche de ocupación 5×5 y señales de baliza.
- Recogida y retorno: la política está entrenada para recoger un recurso marcado y volver al punto de partida en el mundo Courier.
- Memoria episódica: estado recurrente de 128 bytes más 16 pares de coordenadas con signo para el controlador completo.
- Mapa de votos opcional de 25 bytes para señalizar celdas visitadas.
- Ejecución en CPU y WebAssembly: kernels en C99 y WASM que transmiten filas empaquetadas; memoria lineal de 65.536 bytes por instancia más un módulo de 4.901 bytes.
- Laboratorio en navegador para editar obstáculos, inspeccionar decisiones y reproducir fallos.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento matemático, visión real ni capacidades multilingües. El texto es una gramática de comandos y la entrada visual es un decodificador de parches sintéticos.

## Casos de uso

- Investigación en imitación y cuantización: el proyecto permite reproducir el pipeline completo (demostraciones deterministas, entrenamiento con AdamW, exportación INT4 APX1) y comparar variantes de precisión con el mismo checkpoint FP32.
- Evaluación de robustez en navegación: el experimento de invertir una columna de sensor interno, que reduce el éxito del controlador completo por debajo del 1%, sirve para estudiar sensibilidad a fallos de sensores en políticas pequeñas.
- Despliegue embebido en WebAssembly: con 65.536 bytes de memoria lineal por instancia y un módulo de 4.901 bytes, el controlador puede integrarse en demos web o entornos con restricciones severas de memoria.
- Docencia de sistemas reactivos: el ejecutivo con enmascarado de obstáculos y coste de visita, junto con las barras de confianza sin calibración, es un caso didáctico de arquitectura de control por capas.
- Pruebas de bucle cerrado en simulación: el laboratorio de navegador permite editar obstáculos y reproducir fallos, útil para validar cambios en el simulador antes de reentrenar.
- Referencia para comparación de estrategias: los resultados del control de reinicio (94,22%) y de la estrategia reactiva con el mismo coste de visita (92,19%) permiten contrastar políticas con memoria frente a políticas reactivas en el mismo mundo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 256 diseños de test limpios:

| Configuración | Tasa de éxito |
|---|---|
| Exportación INT4 por defecto | 231 viajes completados (90,23%) |
| Media de cinco semillas de entrenamiento | 90,55% (empatada en agregado con FP32) |
| Control de reinicio entrenado por separado | 94,22% |
| Estrategia reactiva con la misma máscara y coste de visita | 92,19% |
| Política INT4 sin controlador completo | 82,89% |
| Controlador completo con una columna de sensor interno invertida | por debajo del 1% |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, y no procede aplicarlos a este artefacto.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El runtime Python expande los parámetros a 27.792 bytes y el checkpoint INT4 ocupa 5.008 bytes en disco.
- GPU: no requiere GPU; no se han publicado requisitos de GPU.
- Consumer GPU: no aplica, el despliegue previsto es CPU y WebAssembly.
- Despliegue: runtime Python (`python -m examples.courier --seed 275` con NumPy instalado), kernels en C99, kernels WebAssembly y laboratorio en navegador (`studio/index.html` en Chrome).
- Memoria en navegador: 65.536 bytes de memoria lineal por instancia más el módulo de 4.901 bytes, el host JS, copias de ficheros y el simulador.
- Latencia y throughput: no disponible; la model card solo indica uso aproximado de recursos en el manifiesto del proyecto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de navegación sintética en la documentación proporcionada. La model card menciona que el formato APX1 es distinto de PICO, pero no ofrece datos de este último. Comparativa con alternativas: no disponible.

## Limitaciones y advertencias

- Sin validación de seguridad en el mundo real: el autor declara explícitamente que el artefacto no es apto para navegación crítica para la seguridad.
- Supuestos fuertes: realimentación de movimiento, dirección del objetivo, obstáculos estáticos y límites de baldosa idealizados. El rendimiento fuera de esas condiciones no está caracterizado.
- Sensibilidad extrema a fallos de sensores: invertir una sola columna de sensor interno reduce el éxito del controlador completo por debajo del 1%.
- Confianza no calibrada: las barras de softmax sobre puntuaciones ajustadas no tienen garantía de calibración probabilística.
- Ámbito limitado: no se reclama capacidad de lenguaje general, biología ni razonamiento físico. El texto es una gramática de comandos y la visión es un decodificador de parches sintéticos.
- Estado recurrente: debe reiniciarse en cada episodio; no hacerlo invalida el comportamiento esperado.
- Formato de pesos propietario: requiere el cargador proporcionado; APX1 no es compatible con formatos estándar como safetensors o GGUF.
- Licencia: MIT para el código, los pesos y los datos generados originales; los modelos de otros proyectos incluidos quedan fuera de esta línea de entrenamiento y sujetos a sus propias licencias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigación sin adopción externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX
- Dataset de demostraciones: https://huggingface.co/datasets/Kai9987kai/SONAPSE-SUPERMIX-APEX
- Laboratorio en navegador (Space): https://huggingface.co/spaces/Kai9987kai/SONAPSE-SUPERMIX-APEX
- Descarga del proyecto completo: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX/resolve/main/dist/SONAPSE-SUPERMIX-APEX-0.1.0.zip
- Pesos INT4: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX/resolve/main/models/gru-11/w4.apex
- Sumas de verificación: SHA256SUMS (en el repositorio del modelo)
