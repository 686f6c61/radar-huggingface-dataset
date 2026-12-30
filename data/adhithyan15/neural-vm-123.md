# adhithyan15/neural-vm-123

## Resumen

`neural-vm-123` es un regresor afín de una entrada y una salida publicado por el usuario `adhithyan15` en Hugging Face. No es un modelo de lenguaje: implementa una función lineal escalar `ŷ = 0,625 · x − 0,375` aprendida sobre un objetivo sintético generado por la ecuación `y = 0,625 · x − 0,375`, dentro de la suite de pruebas de estrés `Neural Graph VM` del proyecto `coding-adventures`.

Su relevancia es exclusivamente instrumental: sirve como caso de prueba reproducible de numerical regression para validar interfaces de Neural VM (compilación de grafo escalar, estado de optimizador, cursores de muestra y restauración de checkpoints). El repositorio ocupa 0,0 GB, el recuento de parámetros no está verificado y la model card indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

No debe confundirse con un modelo fundacional ni evaluarse con benchmarks de lenguaje: su ámbito es la verificación numérica de precisión en torno a los coeficientes entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar de una entrada y una salida (`y = weight * x + bias`) sobre Neural VM |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; los pesos contienen dos coeficientes numéricos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (el modelo acepta escalares individuales; el script de ejemplo admite hasta 64 entradas escalares finitas por invocación) |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en SafeTensors con precisión F64) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor lineal de dos parámetros (peso y sesgo) ejecutado sobre las interfaces de Neural VM del proyecto `coding-adventures` (revisión `75d5b596eed6c4536eb0dde0c5e4b1456846c0b9`). El propio ejemplo de Python del autor utiliza aritmética escalar directa en lugar de un grafo de red neuronal convencional; la integración con `transformers` está declarada como no probada.

El entrenamiento se ejecutó con Python 3.12: se compiló el grafo escalar de entrenamiento, se creó el estado de parámetros y del optimizador y se enviaron las filas de entrenamiento del dataset en su orden exacto con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,08. Restaurar el checkpoint en el paso 41 y reproducir las filas restantes reprodujo el estado serializado final, y la salida forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12.

La ecuación generadora es `y = 0,625 * x + (-0,375)` y la ecuación aprendida es `ŷ = 0,625 * x + (-0,37499999999999994)`. Sobre 4 entradas sintéticas de validación, el MAE fue de 1,38777878e-17, frente a un MAE de 0,625 para la línea base constante basada en la media de entrenamiento.

## Capacidades

- Regresión numérica escalar de una entrada y una salida: devuelve una estimación finita `ŷ` para un escalar finito `x`.
- Ejecución determinista y reproducible del grafo de entrenamiento e inferencia mediante las interfaces de Neural VM.
- Verificación de contratos numéricos: precisión de forward frente a cálculo escalar dentro de 1e-12 de error absoluto.
- Lote de inferencia limitado: el script `predict.py` acepta hasta 64 entradas escalares finitas por invocación y devuelve el ID del modelo junto con las predicciones en JSON.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Verificación de interfaces de Neural VM: usar el modelo como fixture para comprobar que una implementación del wrapper (compilación de grafo, creación de estado, carga de SafeTensors F64) reproduce las predicciones esperadas con error inferior a 1e-12.
- Pruebas de regresión numérica en CI: incluir `predict.py` en una batería de comprobaciones que detecte cambios de precisión o de serialización en las librerías de Neural VM antes de publicar una versión.
- Validación de contratos de checkpoint: restaurar el estado en un paso intermedio y comprobar que el replay de las filas restantes produce el mismo estado serializado, como se documenta para el paso 41.
- Comprobación de cursores de muestra y orden de datos: comprobar que los wrappers externos respetan el orden exacto de filas y el cursor basado en cero del dataset emparejado.
- Docencia y demostraciones de regresión lineal con SGD: ilustrar con un caso mínimo verificable (dos coeficientes, 200 actualizaciones, tasa 0,08) cómo se acumulan gradientes y se aplican actualizaciones en un motor de grafo.
- Comparación de wrappers entre lenguajes: usar las predicciones JSON como referencia para evaluar si un wrapper en otro lenguaje expone APIs equivalentes de grafo, entrenamiento y estado (la model card solo ejercitó Python 3.12).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos de la model card son de validación interna:

| Metrica | Valor |
|---|---|
| MAE del modelo en 4 entradas sintéticas de validación | 1,38777878e-17 |
| MAE de la línea base trivial (media constante de entrenamiento) | 0,625 |
| Error absoluto máximo del forward congelado frente a cálculo escalar | 1e-12 |
| Coeficiente aprendido (peso) | 0,625 |
| Coeficiente aprendido (sesgo) | -0,37499999999999994 |
| Actualizaciones SGD / tasa de aprendizaje | 200 / 0,08 |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y el recuento de parámetros no está verificado; los pesos contienen dos coeficientes F64, por lo que la carga en memoria es despreciable en cualquier arquitectura.
- GPU recomendadas: ninguna; la model card no menciona aceleración por GPU. La ejecución de referencia es CPU con Python 3.12.
- Cabe en cualquier GPU de consumo (e incluso en CPU pura) por el tamaño de los pesos, aunque no se aportan mediciones.
- Opciones de despliegue: script `predict.py` incluido en el repositorio con la dependencia fijada en `requirements.txt`; la integración con `transformers` está declarada como no probada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato de modelo.
- Latencia y throughput: no disponibles (no hay mediciones de despliegue).

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables de la misma categoría (regresores escalares de dos parámetros sobre Neural VM). Las referencias cuantitativas disponibles son internas al propio experimento: la línea base de media constante (MAE 0,625) y la ecuación generadora exacta, frente a las cuales el modelo entrenado reduce el MAE a 1,38777878e-17.

## Limitaciones y advertencias

- Ámbito estrictamente sintético: aproxima una única función afín conocida; no hay evidencia de transferencia a observaciones reales, y el autor indica que el rendimiento en despliegue no se ha medido.
- Sin capacidades de lenguaje ni de razonamiento: no es utilizable para generación de texto, código, visión ni tareas de agente.
- Dominio de entrada restringido a escalares finitos; no se documenta comportamiento ante NaN, infinito, entradas no numéricas o lotes superiores a 64 elementos.
- La integración con `transformers` no está probada y el ejemplo de inferencia emplea aritmética escalar directa, no un pipeline estándar.
- La reproducibilidad documentada se limita a Python 3.12; los wrappers en otros lenguajes quedaron fuera de la evaluación.
- El recuento de parámetros no está verificado y el repositorio ocupa 0,0 GB, por lo que no deben inferirse tamaño de pesos ni requisitos de memoria a partir de esos metadatos.
- Sesgos conocidos: no disponibles; al tratarse de un ajuste sobre datos sintéticos generados por una ecuación, no hay un dataset real del que puedan derivarse sesgos muestrales.
- Riesgo de alucinación: no aplicable, aunque sí existe riesgo de extrapolación inválida si se alimenta el modelo con entradas fuera del rango sintético usado en el entrenamiento.
- Licencia: MIT, sin restricciones documentadas para uso comercial; se requiere conservar la atribución según el archivo `LICENSE` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-123
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-123/tree/68f3f125a5c7d13eaa63813f0c0d9833c5eab4b2
- Código fuente (revisión `75d5b596eed6c4536eb0dde0c5e4b1456846c0b9`): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
