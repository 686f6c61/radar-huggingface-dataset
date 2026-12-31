# adhithyan15/neural-vm-182

## Resumen
`neural-vm-182` es un modelo de regresión afín de una sola entrada y una sola salida publicado por el usuario `adhithyan15` en Hugging Face. Aproxima una función objetivo sintética conocida, `y = 2.125 * x - 0.625`, que forma parte de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`. No es un modelo de lenguaje: no procesa texto, no genera respuestas y no tiene capas transformer, atención ni vocabulario.

Su interés es metodológico: sirve como prueba de extremo a extremo de un entrenamiento numérico de precisión doble (F64), con reproducibilidad verificada del estado del checkpoint y de la salida del grafo VM frente a una aritmética escalar convencional. El modelo hace ahora lo que ya hacía el generador; el valor está en el contrato de entrenamiento e inferencia que ejercita, no en la capacidad de generalización.

La ficha se publica con fines de evaluación interna del pipeline de registro: el modelo no está pensado para despliegue productivo, no tiene benchmarks estándar y su autor indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no han sido medidos.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar de una entrada y una salida (no es un transformer) |
| Parámetros totales | 2 coeficientes numéricos (peso y sesgo); el titular del modelo no está verificado y el repo no informa recuento |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta hasta 64 escalares finitos por invocación según la model card) |
| Tipos de cuantización | No disponible; el checkpoint se serializa en F64 SafeTensors |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

Otros datos técnicos: el repositorio de Hugging Face tiene un tamaño de 0.0 GB, no tiene pipeline asignado, no registra descargas ni likes y fue creado el 2026-12-31.

## Arquitectura y entrenamiento
La arquitectura es un modelo lineal de dos parámetros: `ŷ = w * x + b`. La model card declara que el modelo aproxima la ecuación generadora `y = 2.125 * x + (-0.625)` y que los pesos aprendidos producen `ŷ = 2.125 * x + (-0.6249999999999998)`. No hay capas ocultas, ni función de activación no lineal, ni mecanismo de atención. Los pesos llevan dos coeficientes numéricos y la inferencia de referencia en el ejemplo de Python se realiza con aritmética escalar directa; la integración con la librería `transformers` no ha sido probada.

El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas de Neural VM, compilando el grafo escalar de entrenamiento y creando el estado de parámetros y del optimizador. Se enviaron las filas de entrenamiento exactas del dataset en su orden, con un identificador de secuencia fijo y un cursor de muestras basado en cero. En cada paso se evaluó la predicción previa a la actualización y el error cuadrático, se acumularon los gradientes y se aplicó una actualización de SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0.065. La verificación de reproducibilidad consistió en restaurar el checkpoint del paso 60 y reproducir las filas restantes, obteniendo el mismo estado serializado final. La salida del grafo VM congelado coincidió con el cálculo escalar dentro de un error absoluto de 1e-12.

## Capacidades
- Regresión numérica escalar: devuelve una estimación finita `ŷ` a partir de una entrada finita `x`.
- Procesamiento por lotes: la model card indica que admite hasta 64 entradas escalares finitas por ejecución.
- Aritmética en doble precisión (F64) en los pesos serializados.
- Reproducibilidad determinista del estado del modelo a partir de los datos exactos de entrenamiento.
- No soporta llamada a herramientas, agentes, razonamiento multietapa ni conversación.
- No tiene capacidades multilingües, de visión, de audio ni de generación de texto.

## Casos de uso
- Pruebas de humo de infraestructura de registro de modelos: se utiliza como caso extremo de un modelo que no es un LLM y que debe sobrevivir intacto si el pipeline que genera fichas asume texto, contexto o tokens. Permite detectar cuando el registro infiere metadatos incorrectos sobre el tipo de modelo.
- Validación de precisión numérica: la coincidencia entre la salida del grafo VM y el cálculo escalar dentro de 1e-12 sirve como comprobación de que un backend de inferencia conserva la aritmética F64 sin degradación a F32.
- Verificación de reanudación desde checkpoint: la prueba descrita en la model card (parar en el paso 60 y reproducir las filas restantes) es un test regresivo reproducible para validar la serialización y deserialización de estado de optimizador.
- Suite de estrés de Neural Graph VM: se emplea en el proyecto `coding-adventures` como prueba de carga de compilación de grafos de entrenamiento y de gestión de cursores de muestras.
- Comprobación de contratos de API entre implementaciones: la model card afirma que cualquier lenguaje puede implementar el mismo flujo mediante un wrapper que exponga grafos, entrenamiento y estado equivalentes; este modelo sirve como referencia de comportamiento esperado para esas implementaciones portables.
- Evaluación de herramientas de análisis de pesos: al tener solo dos coeficientes, es útil para detectar fallos en herramientas de inspección de SafeTensors, lectura de `config.json` o cálculo de hashes de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de evaluación aportados son de regresión sintética:

| Métrica | Resultado |
|---|---|
| MAE en 4 entradas de validación sintéticas | 1.11022302e-16 |
| MAE de la línea base (media constante de entrenamiento) | 2.125 |
| Error absoluto del grafo VM congelado frente a cálculo escalar | <= 1e-12 |
| Actualizaciones de entrenamiento | 200 (SGD, tasa de aprendizaje 0.065) |

El dato de 1.11022302e-16 corresponde al límite de precisión de doble precisión para magnitudes de orden unidad y no comporta una mejora que extrapole a otros datos.

## Requisitos de hardware
- VRAM estimada: inapreciable. Los pesos consisten en dos valores F64, por lo que el checkpoint ocupa unos pocos cientos de bytes y el repositorio informa 0.0 GB.
- GPU recomendadas: ninguna en particular. El cálculo puede ejecutarse en CPU con Python estándar.
- Cabida en GPU de consumo: cabe en cualquier CPU, GPU integrada o GPU dedicada, incluida una Raspberry Pi, sin restricción práctica.
- Opciones de despliegue: el procedimiento documentado es instalar `requirements.txt` con Python 3.12 y ejecutar `python -I -B predict.py -1.5 0.5 1.5`. La integración con `transformers` no está probada. No hay información sobre soporte en vLLM, llama.cpp, Ollama ni TGI, y ninguna de esas herramientas está indicada para este caso.
- Latencia y throughput: no disponibles como medida publicada. Por la naturaleza del cálculo (dos operaciones escalares por entrada) la latencia está dominada por la carga del intérprete de Python y no por el modelo.

## Comparativa con modelos similares
No hay modelos comparables publicados en la misma categoría dentro de la información disponible. El único paralelo directo es la propia función generadora `y = 2.125 * x - 0.625`, que el modelo replica con dos coeficientes:

| Elemento | Parámetros | Formato | Licencia | Propósito |
|---|---|---|---|---|
| `neural-vm-182` | 2 coeficientes | SafeTensors F64 | MIT | Aproximación aprendida de la función objetivo |
| Función objetivo (`y = 2.125 * x - 0.625`) | 2 constantes | Código fuente | No aplica | Referencia generadora |
| Línea base de media constante | 1 constante (2.125) | No disponible | No aplica | Baseline de validación con MAE 2.125 |

No existe comparación significativa frente a modelos de lenguaje o de visión porque este modelo no comparte categoría funcional con ellos.

## Limitaciones y advertencias
- Válido solo para una variable escalar finita: la model card no describe comportamiento para `NaN`, infinitos, vectores, matrices, texto o secuencias.
- No es un modelo de lenguaje: no procesa ni genera texto, no tiene tokenizador ni ventana de contexto en el sentido habitual.
- Transferencia a datos reales no medida: el autor indica que el modelo aproxima un objetivo sintético conocido y que el rendimiento en despliegue y la transferencia a observaciones reales no han sido evaluados.
- Restricción de alcance del experimento: la evaluación se realizó únicamente en Python 3.12; las implementaciones en otros lenguajes quedaron fuera de la validación.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe el riesgo de usar el modelo fuera de su dominio de definición y obtener una salida numérica finita que parezca válida sin serlo.
- Sesgos: no se reportan sesgos ni análisis de sesgo en la información disponible.
- Verificación de parámetros: el recuento de parámetros del titular no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia MIT: permite uso comercial con atribución, según se indica en el archivo `LICENSE` del repositorio.
- Uso en producción: no recomendado. No hay pipeline definido, no hay benchmarks de rendimiento, no hay pruebas de integración con herramientas de inferencia estándar y el modelo no aporta ninguna función que no realice directamente la aritmética escalar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-182
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-182/tree/ffeb91e13b1ea2c78d485c878ee1fa925f15a50c
- Repositorio de origen (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Paper, blog o demo: no disponible.
