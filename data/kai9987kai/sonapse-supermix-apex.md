# Kai9987kai/SONAPSE-SUPERMIX-APEX

## Resumen

APEX Courier v1 es una política de navegación para CPU entrenada por imitación en un entorno sintético denominado Courier. No es un modelo de lenguaje: se trata de un controlador compacto (GRU de 32 unidades y cabeza afín, con 6.948 parámetros en el checkpoint por defecto) que aprende a recoger un recurso marcado y regresar a la base a partir de demostraciones deterministas de trayectorias de ida. Lo publica el usuario Kai9987kai bajo el identificador SONAPSE-SUPERMIX-APEX, con licencia MIT y un repositorio que incluye código fuente, dataset, exportaciones cuantizadas y kernels en C99 y WebAssembly.

Su relevancia es de nicho y experimental: demuestra un flujo completo de entrenamiento por imitación, cuantización INT4 empaquetada (formato APX1), inferencia en navegador mediante WebAssembly y un banco de pruebas reproducible con 256 diseños de prueba. El modelo ocupa 5.008 bytes en disco y se ejecuta en memoria lineal de 65.536 bytes por instancia, lo que lo sitúa en la categoría de políticas embebidas para simulación, no de modelos generativos.

El alcance está explícitamente acotado: el texto es una gramática de comandos y la entrada visual es un decodificador de parches sintéticos. El autor declara que no hay validación de seguridad en el mundo real y que el artefacto no es apto para navegación crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente: GRU de 32 unidades con cabeza afín (no es un transformer ni un modelo de lenguaje) |
| Parametros totales | 6.948 parámetros en el controlador (GRU + cabeza afín); el runtime Python expande a 27.792 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de tokens; la observación es un parche de ocupación 5×5 (25 valores) más 4 componentes de baliza normalizadas, 4 bits de movimiento ejecutado y 4 valores de visita cercana. Estado recurrente de 128 bytes que se reinicia por episodio |
| Tipos de cuantizacion | INT4 empaquetado (formato APX1, checkpoint `models/gru-11/w4.apex`); variantes de precisión comparten el checkpoint flotante del GRU; existe exportación FP32 de referencia |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el texto de entrada es una gramática de comandos) |
| Licencia | MIT para código, pesos y datos generados originales de APEX |
| Formato de pesos | APX1 (5.008 bytes: cabecera de 16 bytes, 3.424 bytes de matrices empaquetadas con signo y relleno, 784 bytes de escalas por fila, 784 bytes de sesgos); también checkpoint flotante del GRU y matriz de pronóstico de 51×25 float32 little-endian |

## Arquitectura y entrenamiento

La política es una GRU de 32 unidades seguida de una cabeza afín, con 6.948 parámetros. Las entradas se ordenan así: 25 valores de ocupación del parche centrado 5×5 en orden row-major, 4 componentes normalizadas de baliza, 4 bits de movimiento ejecutado y 4 valores de visita cercana; el orden de direcciones es norte, este, sur, oeste. La ocupación desconocida se mapea a 0,5. El estado recurrente de 128 bytes se reinicia en cada episodio. El controlador completo mantiene además 16 pares de coordenadas con signo (64 bytes) y puede activar un mapa de votación de 25 bytes. La capa ejecutiva enmascara los obstáculos reportados si existe un movimiento no suprimido y resta tres veces la característica de visita; las barras de confianza muestran softmax sobre las puntuaciones ajustadas, sin garantía de calibración probabilística.

El entrenamiento es por imitación sobre el dataset `Kai9987kai/SONAPSE-SUPERMIX-APEX`, con demostraciones deterministas de trayectorias de ida. La revisión de entrenamiento es `e1be14c41155d24db195f65cdb6308928b8e6648` y el congelado inicial del modelo es `62c87007e74f8596dfa4b9cfa0967ea87d2d87b3`. Se ejecutaron cinco semillas de CPU por brazo, 640 actualizaciones AdamW y 64 trayectorias por actualización; la semilla 11 se fijó antes del entrenamiento. Hay dos controles: uno de reinicio que limpia la memoria en cada paso y otro de aumento que invierte el 10 % de los bits del parche durante el entrenamiento. El archivo de entrenamiento conserva 15 estados primarios y una ejecución de humo separada. El readout experimental requiere silenciar las unidades 0 a 15 antes y después de la recurrencia. El pronóstico separado es una matriz float32 little-endian de 51×25.

## Capacidades

- Navegación reactiva en el mundo sintético Courier: recoger un recurso marcado y volver a la base.
- Política de imitación entrenada sobre trayectorias de ida deterministas, con control de reinicio de memoria y aumento de datos.
- Inferencia en CPU con kernels en C99 y WebAssembly que transmiten filas empaquetadas; el navegador usa 65.536 bytes de memoria lineal por instancia más el módulo de 4.901 bytes, el host JS, copias de ficheros y el simulador.
- Ejecución offline en Chrome abriendo `studio/index.html`, y ejecución en Python con `python -m examples.courier --seed 275` (requiere NumPy).
- Controlador Unity en C# probado en modo headless; el editor de Unity no está probado.
- Edición de obstáculos, inspección de decisiones y repetición de fallos en el laboratorio de navegador del Space.
- No se declara capacidad de lenguaje general, biología, razonamiento físico, visión real ni tool calling.

## Casos de uso

- Evaluación reproducible de políticas de imitación: el banco de 256 diseños de prueba limpios permite comparar variantes de precisión (INT4, FP32, controles de reinicio y aumento) con una métrica única de viajes completados.
- Investigación en cuantización de políticas pequeñas: el formato APX1 y las exportaciones INT4 permiten estudiar la degradación de precisión frente al checkpoint flotante del GRU en un modelo de 6.948 parámetros.
- Simulación educativa en navegador: el laboratorio web permite editar obstáculos y reproducir fallos sin instalar nada, útil para enseñar imitación, memoria recurrente y enmascarado de acciones.
- Integración en entornos Unity: el controlador C# permite incrustar la política en un proyecto de simulación o videojuego para agentes de recogida y retorno con obstáculos estáticos.
- Prototipado de agentes embebidos: el consumo de 65.536 bytes de memoria lineal por instancia y un módulo de 4.901 bytes lo hacen apto para experimentos de inferencia en dispositivos con recursos muy limitados.
- Análisis de sensibilidad a entradas: el autor documenta que invertir una sola columna de sensor interno reduce el éxito del controlador completo por debajo del 1 %, lo que sirve como caso de estudio de robustez y dependencia de características.
- Reproducción de artefactos de investigación: el archivo de entrenamiento con 15 estados primarios, el historial Git en `APEX-main.bundle` y los checksums SHA-256 permiten reconstruir el linaje del modelo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Viajes completados en 256 diseños de prueba limpios (exportación INT4 por defecto) | 231 |
| Media de éxito en cinco semillas de entrenamiento (INT4) | 90,55 % (empatado en agregado con FP32) |
| Control de reinicio entrenado por separado | 94,22 % |
| Estrategia reactiva con la misma máscara y coste de visita | 92,19 % |
| Política INT4 sin controlador completo | 82,89 % |
| Inversión de una columna de sensor interno (controlador completo) | Éxito por debajo del 1 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es en CPU. El checkpoint INT4 ocupa 5.008 bytes y el runtime Python expande los parámetros a 27.792 bytes.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabe en cualquier CPU moderna y en navegador: el módulo WebAssembly ocupa 4.901 bytes y cada instancia usa 65.536 bytes de memoria lineal, más el host JS, las copias de ficheros y el simulador.
- Opciones de despliegue: kernels C99, WebAssembly en navegador (Chrome, `studio/index.html` offline), runtime Python con NumPy (`python -m examples.courier --seed 275`), controlador Unity en C# (probado headless, editor no probado).
- Latencia y throughput: no disponibles. El manifiesto del proyecto incluye uso aproximado de recursos, pero no se detallan cifras de latencia o throughput en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de navegación sintética cuantizadas para CPU). Los únicos puntos de referencia internos son los controles del propio autor: control de reinicio (94,22 %), estrategia reactiva (92,19 %) y política INT4 sin controlador completo (82,89 %), frente al 90,55 % de media del modelo por defecto.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo depende fuertemente de características concretas; invertir una sola columna de sensor interno reduce el éxito por debajo del 1 %.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero las barras de confianza son softmax sobre puntuaciones ajustadas y no tienen garantía de calibración probabilística.
- Limitaciones de contexto o idioma: no hay ventana de tokens ni soporte multilingüe; la entrada de texto es una gramática de comandos y la entrada visual es un decodificador de parches sintéticos.
- Supuestos fuertes: retroalimentación de movimiento, dirección de objetivo, obstáculos estáticos y fronteras de baldosa idealizadas.
- Restricciones de licencia: MIT para el código, los pesos y los datos generados originales de APEX; los modelos de otros proyectos pertenecen a sus respectivas licencias y quedan fuera de este linaje de entrenamiento.
- Caveat para producción: el artefacto es de investigación y no tiene validación de seguridad en el mundo real; es inadecuado para navegación crítica. El editor de Unity no está probado. Los snapshots intermedios y las precisiones alternativas son exportaciones de investigación fuera del roster original de 30 ficheros del benchmark.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pesados se distribuyen como assets de release y no como pesos en el árbol principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX
- Dataset: https://huggingface.co/datasets/Kai9987kai/SONAPSE-SUPERMIX-APEX
- Space (laboratorio de navegador): https://huggingface.co/spaces/Kai9987kai/SONAPSE-SUPERMIX-APEX
- Release completo (ZIP): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX/resolve/main/dist/SONAPSE-SUPERMIX-APEX-0.1.0.zip
- Código fuente en el repo: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX/tree/main/project
- Release en GitHub: https://github.com/kai9987kai/SONAPSE-SUPERMIX-APEX/releases/tag/v0.1.0
- Checksums SHA-256: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX/blob/main/SHA256SUMS
- Commit de referencia: https://github.com/kai9987kai/SONAPSE-SUPERMIX-APEX/commit/0f060aeb849634c0ef043ccdabadcdb814e0911c
- Assets de release: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX/tree/main/dist
- Archivo de entrenamiento: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-APEX/resolve/main/dist/courier-training-v1.zip
