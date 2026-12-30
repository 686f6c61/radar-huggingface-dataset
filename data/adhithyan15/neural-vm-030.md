# adhithyan15/neural-vm-030

## Resumen

neural-vm-030 es un modelo de regresión afín de una sola entrada y una sola salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una función objetivo sintética conocida (`y = -1.625 * x + (-1.125)`) dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`. Acepta un escalar numérico finito `x` y devuelve un escalar finito `ŷ`.

El interés del repositorio es metodológico más que aplicado: documenta de forma reproducible el entrenamiento de un grafo escalar con el Neural VM (200 actualizaciones SGD, tasa de aprendizaje 0,065, reanudación desde el paso 59 con reproducción exacta del estado serializado) y verifica que la salida forward coincide con el cálculo escalar con un error absoluto inferior a 1e-12. El MAE en 4 entradas de validación sintéticas es 4,16e-16, frente a 1,625 del baseline de media constante.

Es relevante únicamente como referencia de trazabilidad y como comprobación de regresión numérica: el propio autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido. El tamaño del repositorio es 0,0 GB y los pesos contienen dos coeficientes numéricos en F64 SafeTensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (grafo de cómputo Neural VM, un parámetro de peso y un sesgo) |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo); alcance sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de un único escalar; hasta 64 entradas por invocación del script) |
| Tipos de cuantizacion | No disponible (pesos almacenados en F64) |
| Idiomas soportados | No disponible (modelo numérico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un grafo de cómputo escalar del Neural VM que implementa `ŷ = w * x + b`, con dos coeficientes aprendidos. La ecuación generadora era `y = -1.625 * x + (-1.125)` y la ecuación aprendida resultante es `ŷ = -1.6249999999999998 * x + (-1.1249999999999996)`, es decir, una recuperación de los parámetros con precisión de coma flotante de doble precisión.

El entrenamiento se ejecutó en Python 3.12 mediante las interfaces públicas del Neural VM: se compiló el grafo escalar, se creó el estado de parámetros y del optimizador y se enviaron las filas de entrenamiento ordenadas del dataset con un ID de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,065. La restauración del checkpoint en el paso 59 y la repetición de las filas restantes reprodujeron el estado final serializado de la VM, lo que aporta una verificación de determinismo del pipeline. No hay datos de RLHF, DPO ni ninguna otra técnica de alineación, ni información sobre composición de datasets más allá de que es sintético.

## Capacidades

- Regresión escalar de una entrada y una salida: calcula `ŷ = weight * x + bias` para valores numéricos finitos.
- Procesamiento por lotes de hasta 64 entradas finitas por ejecución del script `predict.py`.
- Verificación de regresión numérica frente a un objetivo sintético concreto.
- Reproducibilidad del entrenamiento mediante semilla de secuencia fija, cursor de muestras y contrato de checkpoint.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe.
- La integración con Transformers no está probada; el ejemplo de Python utiliza aritmética escalar directa.

## Casos de uso

- Comprobación de regresión numérica en CI: ejecutar `predict.py` con un conjunto fijo de entradas y comparar la salida frente a `-1.625 * x - 1.125` con una tolerancia de 1e-12 para detectar cambios no intencionados en las bibliotecas del Neural VM.
- Validación de serialización de checkpoints: restaurar el estado en el paso 59 y reproducir las filas restantes para verificar que el formato de guardado y carga conserva el estado exacto de parámetros y del optimizador.
- Prueba de integración de nuevos wrappers de lenguaje: cualquier wrapper que exponga las APIs equivalentes de grafo, entrenamiento y estado del Neural VM puede reproducir este flujo y compararse con la referencia en Python 3.12.
- Sanidad de infraestructura de inferencia: al ser un modelo de dos parámetros en SafeTensors F64, sirve para probar lectura de pesos, gestión de lotes de hasta 64 entradas y serialización de salidas en la plataforma de despliegue.
- Docencia y demostración de SGD: el historial de 200 actualizaciones con tasa 0,065 y la convergencia a los coeficientes exactos permite ilustrar el funcionamiento de un bucle de entrenamiento mínimo.
- Referencia de baseline: su MAE de 4,16e-16 y el del baseline de media constante (1,625) permiten calibrar los umbrales de aceptación de nuevas variantes del mismo grafo dentro de la suite de estrés.

## Benchmarks y rendimiento

| Metrica | neural-vm-030 | Baseline (media constante del entrenamiento) |
|---|---|---|
| MAE en validación (4 entradas sintéticas) | 4,16333634e-16 | 1,625 |
| Error absoluto forward frente a cálculo escalar | < 1e-12 | No disponible |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; los pesos son dos coeficientes en F64 (16 bytes de datos, más metadatos del archivo SafeTensors). El repositorio ocupa 0,0 GB.
- GPU recomendadas: no se requiere GPU; la inferencia es aritmética escalar en CPU.
- Cabe en cualquier GPU consumer e incluso en CPU sin aceleración; no aplica el concepto de modelo que "no cabe".
- Opciones de despliegue: el script `predict.py` con Python 3.12 y la dependencia fijada en `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la integración con Transformers no está probada.
- Latencia y throughput estimados: no disponibles (el autor no reporta mediciones de despliegue).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neural-vm-030 | Regresor afín escalar Neural VM | 2 coeficientes | No aplica (1 escalar por llamada) | MAE 4,16e-16 en 4 entradas sintéticas | MIT | Hugging Face |
| Baseline media constante | Predicción constante | 1 | No aplica | MAE 1,625 en las mismas entradas | No disponible | Referencia de la model card |
| Otras variantes de la suite Lingua/Neural VM | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen otros modelos comparables fuera de la suite `coding-adventures`; comparar con modelos de lenguaje o de regresión tabular no sería pertinente por tamaño y tarea.

## Limitaciones y advertencias

- Modelo de dos parámetros para una única función sintética; no generaliza a otras funciones ni a datos reales.
- El propio autor declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.
- El alcance del recuento de parámetros no está verificado; el tamaño del repo se reporta como 0,0 GB.
- Solo se admiten entradas escalares finitas; el comportamiento con NaN, infinitos o entradas no numéricas no está documentado.
- Sin soporte de idiomas, texto, imágenes ni audio; no apto para ninguna tarea de PNL o visión.
- Sin integración probada con Transformers; las pruebas solo cubren Python 3.12 y los wrappers de otros lenguajes quedan fuera de la evaluación.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo extrapola linealmente fuera del rango de entrenamiento sin que se documenten rangos de validez.
- Licencia MIT, permite uso comercial y modificación con atribución según el archivo `LICENSE`; el autor remite a él para las condiciones exactas.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-030
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-030/tree/645baf75e520fff88c20c7ab40d09b12fad0aaa4
- Código fuente: https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
