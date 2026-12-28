# jrubiosainz/microduck-tug-r1031-8e95a0f4

## Resumen
`microduck-tug-r1031-8e95a0f4` es una política de control para robótica entrenada para la disciplina Tug of War de la Microduck Arena, un espacio de simulación gestionado por Pollen Robotics alojado en Hugging Face Spaces. Lo publica el usuario `jrubiosainz` y consiste en un "search remix": un modelo resultante de fusionar y ajustar decenas de políticas preexistentes de otros autores (alinalabaz, DenRakEiw, jrubiosainz, rumezhak, alexhegit) para maximizar la distancia recorrida en cinco bouts de rating con semillas fijas.

La arquitectura y el tamaño del modelo no se detallan; el repositorio declara la librería `microduck`, el pipeline `robotics` y el formato de pesos ONNX. La model card indica explícitamente que es un modelo "solo de simulación" y no un controlador válido para robots reales. Su interés radica en que documenta de forma verificable una búsqueda evolutiva sobre políticas previas: solo cambia las acciones finales de cada bout y conserva el resto, con un incremento medio de centímetros medido sobre el código de la Arena.

La relevancia actual es doble: por un lado, marca el estado del arte publicado en la Microduck Arena (media de 169,72 cm en los cinco bouts de rating); por otro, ilustra un caso de estudio de composición de modelos y atribución de licencias en un ecosistema donde la mayoría de las fuentes no declaran licencia.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponibles (política de control, sin salida en lenguaje natural) |
| Licencia | no disponible; el autor no relicencia las fuentes sin licencia y conserva la licencia Apache-2.0 de alexhegit |
| Formato de pesos | ONNX (`microduck-policy`) |

## Arquitectura y entrenamiento
La model card no especifica la arquitectura interna de la red (capas, dimensiones, número de parámetros ni mecanismo de atención). Se describe únicamente como una política `microduck-policy` para la Arena, empaquetada en ONNX y ejecutada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y NumPy 2.4.1 en Linux x86_64.

El "entrenamiento" es en realidad una búsqueda local sobre políticas fusionadas. Cada bout de rating parte de la mejor política publicada para esa semilla y el autor añade una búsqueda propia que modifica solo unas pocas acciones cerca del final del bout. La evaluación se realiza reproduciendo el bout en el código oficial de la Arena, y el cambio se conserva únicamente si mejora la puntuación. Los primeros 26 pasos de cada bout se dejan intactos. El resto de bouts (incluidos todos los de cup) usan la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino del autor sobre una cadena que pasa por `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14` y otros modelos base.

Se incluye evidencia de reproducibilidad: dos procesos separados en Linux x86_64 en el runner 5 de la Arena obtuvieron los mismos cinco resultados y la misma traza. El hash SHA-256 de la política es `8e95a0f430f8bf2dc0be562cf8517e6fd4eb34889d463ead2d1b939c8271f486`.

## Capacidades
- Control de política para la disciplina Tug of War de la Microduck Arena en simulación.
- Fusión y ajuste de políticas preexistentes mediante búsqueda local sobre acciones finales de cada bout.
- Reproducibilidad determinista verificada entre procesos (mismas cinco puntuaciones y misma traza).
- Puntuación evaluada en cinco bouts de rating con semillas fijas: 169,72 cm de media.
- Ejecución en ONNX Runtime con dependencias estándar (NumPy, MuJoCo).
- No incluye capacidades de lenguaje, visión, tool calling ni razonamiento multietapa.

## Casos de uso
- Investigación sobre fusión de políticas en robótica simulada: usar el modelo como caso de estudio reproducible de cómo la búsqueda local sobre acciones terminales mejora una política base sin reentrenar la red.
- Reproducción de resultados de la Microduck Arena: el hash SHA-256 y el recibo `x86-replay-receipt.json` permiten verificar localmente los cinco bouts de rating en un runner estándar Linux x86_64 con ONNX Runtime.
- Punto de partida para nuevas búsquedas: el autor documenta exactamente qué fuentes usa cada bout y cuánto añade su búsqueda, lo que facilita continuar la cadena de mejoras sobre las mismas semillas.
- Benchmark de herramientas de evaluación en simulación: sirve para probar pipelines de verificación determinista (comparación de trazas y puntuaciones entre dos ejecuciones independientes).
- Estudio de atribución de licencias en modelos fusionados: el repositorio incluye `NOTICE` con las revisiones exactas de cada fuente y distingue explícitamente las fuentes Apache-2.0 de las que no declaran licencia.
- Entrada en competiciones de la Arena: el modelo se presenta como participante válido en los bouts de rating gestionados por Pollen Robotics, siempre dentro del entorno de simulación.

## Benchmarks y rendimiento
La model card presenta los resultados de los cinco bouts de rating. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Bout | Resultado (cm) | Origen | Aporte de esta búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | `jrubiosainz/microduck-tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,01959 | `alinalabaz/microduck-tug-rating-v139` (169,62747 cm) | +0,392121 cm |
| Seed 4 | 170,31189 | `alinalabaz/microduck-tug-rating-v157` (170,31189 cm) | sin cambios |
| Seed 5 | 169,32176 | `alinalabaz/microduck-tug-rating-v150` (169,32176 cm) | sin cambios |
| **Media** | **169,721311** | — | — |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el repositorio declara 0,0 GB, compatible con una política ONNX ligera).
- GPU recomendadas: no disponibles; la evaluación se ha realizado en CPU en un runner Linux x86_64.
- Cabe en hardware de propósito general: la ejecución documentada usó NumPy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64.
- Opciones de despliegue: ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos de parámetros, contexto ni benchmarks de lenguaje para comparar. La comparativa se limita al desempeño en los bouts de rating documentados en la model card y en los modelos base citados.

| Modelo | Puntuación en su bout | Notas |
|---|---|---|
| `jrubiosainz/microduck-tug-r1031-8e95a0f4` | 169,72 cm de media (5 bouts) | Modelo descrito en esta ficha |
| `alinalabaz/microduck-tug-rating-v123` | 169,71912 cm (Seed 1) | Base del Seed 1; sin cambios relevantes en este remix |
| `alinalabaz/microduck-tug-rating-v139` | 169,62747 cm (Seed 3) | Base del Seed 3; esta búsqueda añade +0,392121 cm |
| `alinalabaz/microduck-tug-rating-v157` | 170,31189 cm (Seed 4) | Base del Seed 4; sin cambios |
| `alinalabaz/microduck-tug-rating-v150` | 169,32176 cm (Seed 5) | Base del Seed 5; sin cambios |
| `jrubiosainz/microduck-tug-r806-21fea38e` | 169,23400 cm (Seed 2) | Base del Seed 2; sin cambios |

No se dispone de datos comparativos de arquitectura, contexto ni licencias de los modelos de la lista anterior más allá de lo indicado en la model card.

## Limitaciones y advertencias
- Solo simulación: el propio autor advierte de que no es un controlador para un robot real.
- No se publican arquitectura, número de parámetros, contexto ni cuantizaciones; la evaluación técnica detallada no es posible con la información disponible.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas ni multilingüismo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (salida de control, no de lenguaje).
- Licencias mixtas y posible ambigüedad: salvo alexhegit (Apache-2.0, texto incluido), el resto de fuentes no declara licencia y el autor indica explícitamente que no las relicencia ni contactó previamente con sus autores. Antes de reutilizar el modelo en producción conviene revisar el `NOTICE` y contactar con los autores originales.
- Reproducibilidad limitada al entorno documentado: la verificación se hizo con versiones concretas de NumPy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; cambios de versión podrían alterar los resultados.
- La búsqueda solo modifica acciones cercanas al final de cada bout; los primeros 26 pasos son los de la política base.
- La puntuación es altamente específica de cada semilla y del código de la Arena: no debe extrapolarse a otras tareas de robótica.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/jrubiosainz/microduck-tug-r1031-8e95a0f4
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base: https://huggingface.co/alexhegit/microduck-tug-rocm
