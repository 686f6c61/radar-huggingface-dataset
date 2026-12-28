# DiChat-models/Shtrih-motion-v1

## Resumen

Shtrih-motion-v1 no es un modelo de lenguaje, sino un paquete de dos redes neuronales minúsculas (un clasificador de intención de comandos y una política de movimiento) extraídas de la aplicación de escritorio Shtrih v1.0.0 para Windows, desarrollada por DiLab. El repositorio las publica de forma aislada para que puedan inspeccionarse y reproducirse fuera de la aplicación.

La red de intenciones clasifica comandos cortos en ruso e inglés sobre un vocabulario cerrado de 33 acciones, utilizando n-gramas de caracteres de 2 a 4 hasheados con FNV-1a. La red de movimiento modela una distribución de 16 posibles movimientos a partir de un estado simulado de 10 variables. En conjunto suman 265.125 parámetros, por lo que su interés es el de un ejemplo reproducible de inferencia diminuta en NumPy/PyTorch, no el de un componente de razonamiento o de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos perceptrones multicapa: clasificador de intención 4096 → 64 (ReLU) → 33 logits y política de movimiento 10 → 28 (ReLU) → 16 logits |
| Parametros totales | 265.125 (264.353 en el clasificador de intención + 772 en la política de movimiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: no es un modelo generativo; la red de intención procesa n-gramas de caracteres de un comando corto |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 little-endian |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | No disponible (el autor indica que no se ha especificado licencia de redistribución) |
| Formato de pesos | Binario propio `motion.bin` (float32 little-endian, no es un pickle de PyTorch); se procesa con un parser NumPy en `inference.py` |

## Arquitectura y entrenamiento

El clasificador de intención transforma el texto de entrada en un vector de 4096 dimensiones mediante n-gramas de caracteres de longitud 2 a 4 hasheados con FNV-1a y normalizados, y lo pasa por una capa oculta de 64 unidades ReLU hasta 33 logits. La política de movimiento es una MLP de 10 entradas, 28 unidades ReLU y 16 salidas que predice una distribución de probabilidad sobre 16 movimientos a partir del estado simulado del personaje. Ambas redes se entrenaron desde inicialización aleatoria en PyTorch (`train.py`).

Los datos de entrenamiento son totalmente sintéticos y generados por procedimiento: 4.455 variantes de comandos para el clasificador y 5.400 estados simulados para la política de movimiento. No hay corpus de diálogo real, ni ajuste con RLHF o DPO, ni datos humanos. La red de movimiento imita una distribución definida a mano sobre el estado del personaje usando objetivos de probabilidad; la aplicación de Windows muestrea la distribución de 16 movimientos resultante.

## Capacidades

- Clasificación de intención de comandos cortos en ruso e inglés sobre un vocabulario fijo de 33 acciones.
- Predicción de una distribución de probabilidad sobre 16 movimientos a partir de 10 variables de estado.
- Inferencia local sin modelo de lenguaje, sin dependencias de red y con un parser NumPy independiente.
- Ejemplos de humo sobre los pesos publicados: «помаши мне» → wave (0,955), «залезь на окно» → climb (0,999), «танцуй» → dance (0,998).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No genera texto, respuestas ni código, y no valida las acciones que sugiere.

## Casos de uso

- Clasificación de órdenes en un personaje de escritorio: el clasificador mapea frases cortas en ruso o inglés a una de las 33 intenciones para que la aplicación lance la animación correspondiente sin cargar un LLM.
- Control de estado de animación en tiempo real: la política de movimiento recibe 10 variables del estado simulado del personaje y devuelve una distribución de 16 movimientos que el motor de animación muestrea en cada tick.
- Prototipado embebido y educativo: las dos redes sirven como ejemplo mínimo y reproducible de entrenamiento en PyTorch e inferencia en NumPy, con 265.125 parámetros y sin GPU.
- Integración en aplicaciones sin conectividad: al no requerir red ni modelo generativo, el par de redes puede ejecutarse en un proceso local de Windows con permisos gestionados por la aplicación anfitriona.
- Verificación de pesos y reproducibilidad: el SHA-256 publicado de `motion.bin` y el script `train.py` permiten reproducir el entrenamiento desde cero para auditorías internas.
- Base de comparación para clasificadores de intención diminutos: el enfoque de n-gramas de caracteres hasheados con FNV-1a es reutilizable como línea base en tareas de intención con vocabulario cerrado y muy pocos recursos.
- Generación de distribuciones de comportamiento para agentes simples: la MLP de movimiento puede emplearse como política estocástica en entornos simulados donde el estado esté acotado a 10 variables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos son las pruebas de humo locales indicadas por el autor, que no constituyen una evaluación en un conjunto de test independiente.

| Prueba de humo (autor) | Salida | Confianza |
|---|---|---|
| «помаши мне» | wave | 0,955 |
| «залезь на окно» | climb | 0,999 |
| «танцуй» | dance | 0,998 |

## Requisitos de hardware

- VRAM: no aplica; los pesos ocupan unos pocos kilobytes en float32 (265.125 parámetros) y residen en memoria del proceso.
- GPU: no se requiere GPU; CPU única suficiente para ambas redes.
- Cabe en cualquier máquina de consumo, incluidos equipos sin GPU dedicada.
- Despliegue: `inference.py` con NumPy como única dependencia en inferencia; `train.py` requiere Python, PyTorch y NumPy.
- Latencia y throughput: no disponibles de forma medida; por el tamaño de las redes, la inferencia es del orden de microsegundos a milisegundos por muestra en CPU.
- Compatibilidad declarada con Windows, dado que los pesos provienen de la aplicación de escritorio Shtrih v1.0.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shtrih-motion-v1 | Dos MLP de clasificación y política | 265.125 | No aplica | No disponible | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no comprende lenguaje natural arbitrario, no razona, no genera respuestas y no valida de forma independiente ninguna acción.
- Vocabulario de acciones restringido a 33 intenciones y 16 movimientos; las entradas fuera de ese dominio pueden producir clasificaciones erróneas.
- Los datos de entrenamiento son sintéticos y generados por procedimiento; no hay evaluación en un conjunto de test independiente y las pruebas de humo del autor se parecen a variantes sintéticas de entrenamiento.
- Las probabilidades de salida no están calibradas y no deben interpretarse como garantías.
- Solo ruso e inglés; no hay soporte multilingüe fuera de esos idiomas.
- Licencia no especificada: no se concede permiso explícito de redistribución, por lo que el uso comercial debe consultarse con el autor.
- No apta para tareas críticas de seguridad; la gestión de permisos de escritorio y la validación de acciones corresponden a la aplicación Shtrih.
- La integración opcional con un LLM externo es independiente de estos pesos y no forma parte del repositorio.
- El repositorio de Hugging Face figura con 0 descargas, 0 likes y tamaño de 0,0 GB, lo que debe tenerse en cuenta al evaluar su mantenimiento y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/DiChat-models/Shtrih-motion-v1
- GitHub: https://github.com/creategames027/shtrih
- Página del proyecto: https://creategames027.github.io/shtrih/
- Demostración animada: https://raw.githubusercontent.com/creategames027/shtrih/main/media/shtrih-demo.gif
