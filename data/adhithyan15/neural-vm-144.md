# adhithyan15/neural-vm-144

## Resumen

`neural-vm-144` es un modelo de regresión afín muy pequeño desarrollado por el usuario adhithyan15 dentro del repositorio `coding-adventures`, como parte de una suite de estrés denominada Neural Graph VM. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un regresor escalar de una entrada y una salida que aproxima una función sintética conocida, `y = 1.125 * x + (-0.125)`.

El artefacto contiene únicamente dos coeficientes numéricos almacenados en formato SafeTensors (F64) y se carga ejecutando aritmética escalar directa en Python, sin integración con Transformers. Su relevancia es exclusivamente como caso de prueba reproducible de un flujo de entrenamiento (construcción de grafo, SGD con 200 actualizaciones, checkpoint y validación numérica) verificable bit a bit.

El propio autor advierte en la model card de que el rendimiento en despliegue y la transferencia a datos reales no se han medido, por lo que debe tratarse como una pieza de validación sintética y no como un componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor lineal afín escalar (una entrada, una salida); no es un transformer |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo); recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; acepta hasta 64 entradas escalares finitas por ejecución |
| Tipos de cuantizacion | No disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | No aplica (entrada y salida numéricas); no disponibles |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín de un único término: `ŷ = w * x + b`. El peso aprendido es `1.1250000106348348` y el sesgo es `-0.12499994495342336`, frente a la ecuación generadora `y = 1.125 * x + (-0.125)`. No hay capas ocultas, activaciones ni mecanismos de atención; la inferencia se realiza mediante aritmética escalar directa en Python.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se creó el estado de parámetros y del optimizador y se enviaron las filas de entrenamiento en su orden exacto con un identificador de secuencia fijo y un cursor de muestras basado en cero. Se realizaron 200 actualizaciones con SGD y tasa de aprendizaje 0,035. La restauración del checkpoint en el paso 152 reprodujo el estado final serializado, y la salida del forward congelado coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación, el MAE fue 5,50465766e-08, frente a un MAE de 1,125 para la línea base constante (media de entrenamiento).

## Capacidades

- Regresión escalar sintética de una variable: estima un escalar finito `ŷ` a partir de un escalar finito `x`.
- Procesamiento por lotes de hasta 64 entradas escalares finitas en una sola ejecución.
- Verificación numérica de flujos de entrenamiento: el estado serializado y el forward son reproducibles y comprobables frente a una ecuación conocida.
- Serialización y reanudación de checkpoints (validado en el paso 152).
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Pruebas de regresión numérica en CI: el modelo sirve como caso de referencia con solución analítica conocida (`1.125 * x - 0.125`) para comprobar que una implementación de Neural VM produce los mismos resultados en distintos lenguajes.
- Validación de contratos de checkpoint: verificar que restaurar el estado en el paso 152 y reproducir las filas restantes da exactamente el mismo estado serializado final.
- Comprobación de precisión del grafo de forward: comparar la salida del grafo compilado con aritmética escalar y exigir un error absoluto inferior a 1e-12.
- Auditoría de determinismo del dataset: el conjunto de datos emparejado contiene el orden exacto de entrenamiento y las filas de validación, lo que permite reproducir el entrenamiento paso a paso.
- Banco de pruebas de wrappers multi-lenguaje: cualquier wrapper que exponga equivalentes de las APIs de grafo, entrenamiento y estado puede validarse contra este resultado conocido.
- Ejemplo docente mínimo de SGD: el historial de 200 actualizaciones con tasa 0,035 ilustra convergencia en un problema de dos parámetros sin ruido de optimización apreciable.
- Verificación de integridad de artefactos: el `config.json` registra identidad del dataset, ajustes de entrenamiento, revisión de origen y hashes de pesos y checkpoint nativo, lo que permite detectar alteraciones del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos reportados son de validación interna:

| Metrica | Valor |
|---|---|
| MAE en 4 entradas sintéticas de validación | 5,50465766e-08 |
| MAE de la línea base constante (media de entrenamiento) | 1,125 |
| Error absoluto máximo del forward canónico frente a cálculo escalar | 1e-12 |
| Actualizaciones de entrenamiento (SGD, LR 0,035) | 200 |
| Checkpoint reanudado y verificado | Paso 152 |

## Requisitos de hardware

- VRAM estimada: prácticamente nula. El artefacto contiene dos coeficientes en F64 y no requiere acelerador; el autor no infiere tamaño de pesos ni VRAM a partir del recuento de parámetros.
- GPU recomendadas: no aplica; la carga y predicción del ejemplo se hacen en CPU con Python 3.12.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: el flujo documentado es `predict.py` con las dependencias fijadas en `requirements.txt`. vLLM, llama.cpp, Ollama y TGI no aplican al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

No disponible. El artefacto es un regresor escalar de dos parámetros dentro de una suite de pruebas propia y no se han identificado modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Alcance estrictamente sintético: aproxima una única función afín generada artificialmente; no transferible a observaciones reales según el autor.
- Rendimiento en despliegue no medido: la model card indica explícitamente que el rendimiento de despliegue y la transferencia quedan sin medir.
- Sin integración con Transformers: el ejemplo usa aritmética escalar directa; la integración con Transformers está sin probar.
- Entradas restringidas: se aceptan como máximo 64 escalares finitos por ejecución; no hay validación documentada para entradas no finitas (NaN, infinito).
- Wrappers en otros lenguajes fuera de evaluación: solo se ha ejercitado Python 3.12; el contrato numérico, de cursor de muestras y de checkpoint debe preservarse explícitamente en cualquier otra implementación.
- Recuento de parámetros sin verificar y tamaño de repositorio de 0,0 GB en la información de Hugging Face.
- Licencia MIT: permite uso comercial, pero exige conservar el aviso de copyright y la atribución; consúltese el archivo `LICENSE` del repositorio.
- Sin datos de sesgos, idioma ni alucinación: no aplican en el sentido habitual porque el modelo no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-144
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-144/tree/ccc49d0df04be057d0fdbcdf414be403a6c7121a
- Repositorio de origen: https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
