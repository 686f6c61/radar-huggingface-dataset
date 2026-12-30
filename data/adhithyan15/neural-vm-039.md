# adhithyan15/neural-vm-039

## Resumen

`neural-vm-039` es un regresor afín sintético de una entrada y una salida desarrollado por `adhithyan15` dentro de la suite de pruebas "Neural Graph VM" del proyecto `coding-adventures`. El modelo aprende a aproximar la función objetivo `y = -1.625 * x + 1.125` a partir de datos sintéticos, y la ecuación aprendida es `ŷ = -1.625 * x + 1.1249999999999998`.

No es un modelo de lenguaje ni una red neuronal profunda convencional: sus pesos contienen dos coeficientes numéricos y su carga se realiza mediante SafeTensors en formato F64, con una inferencia basada en aritmética escalar directa (`y = weight * x + bias`). Su relevancia es como banco de pruebas reproducible para validar interfaces de máquina virtual neuronal, serialización de pesos y contratos de entrenamiento determinista, no como componente de producción.

El repositorio tiene un tamaño de 0,0 GB, no registra descargas ni likes, y la integración con Transformers no ha sido probada según la model card. El alcance del recuento de parámetros no está verificado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (una entrada, una salida); grafo de máquina virtual neuronal |
| Parametros totales | 2 coeficientes numéricos; recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada escalar; hasta 64 valores escalares finitos por ejecución según la model card) |
| Tipos de cuantizacion | No disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

El modelo es un regresor afín de un único parámetro de peso y un sesgo, expresado como `y = weight * x + bias`. El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas de Neural VM: compilación del grafo escalar de entrenamiento, creación del estado de parámetros y optimizador, y envío de las filas de entrenamiento en orden exacto con un ID de secuencia fijo y un cursor de muestra basado en cero. En cada paso se evaluó la predicción previa a la actualización y el error cuadrático, se acumularon gradientes y se aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,08.

La reproducibilidad se verificó restaurando el checkpoint en el paso 89 y repitiendo las filas restantes, lo que reprodujo el estado final serializado de la VM. La salida del forward congelado coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación, el MAE fue de 1,66533454e-16, frente a un MAE de 1,625 para la línea base de media constante del entrenamiento. El dataset emparejado con el calendario de entrenamiento ordenado y las filas de validación está publicado en Hugging Face.

## Capacidades

- Regresión sintética escalar: aproxima una función afín conocida a partir de una entrada numérica finita.
- Verificación numérica: utilizable como prueba de conformidad de interfaces de máquina virtual neuronal (grafo, entrenamiento, estado).
- Reproducibilidad determinista: el contrato de cursor de muestra y reconstrucción desde checkpoint permite reproducir el estado final bit a bit.
- Serialización F64 en SafeTensors: lectura de pesos desde fichero mediante dependencias fijadas.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling ni agentes.
- No tiene capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Pruebas de regresión de infraestructura de IA: usar el modelo como caso de referencia con salida esperada conocida (`-1.625 * x + 1.125`) para validar cambios en la capa de carga de pesos o en el ejecutor de la VM.
- Verificación de serialización: comprobar que los ficheros SafeTensors F64 se leen correctamente y que el error frente al cálculo escalar es inferior a 1e-12.
- Reproducibilidad de entrenamiento: restaurar el checkpoint en el paso 89 y repetir las filas del dataset para confirmar que el estado final coincide con el publicado.
- Integración de wrappers en lenguajes distintos de Python: implementar una API equivalente de grafo, entrenamiento y estado y contrastar la salida con este modelo como referencia.
- Docencia y demostraciones: ilustrar descenso de gradiente con SGD sobre un problema lineal de dos parámetros con convergencia medible.
- Validación de pipelines de dataset: verificar el orden exacto de filas, el cursor de muestra y la separación entre entrenamiento y validación con el dataset emparejado.

## Benchmarks y rendimiento

Datos de validación publicados en la model card:

| Metrica | Valor |
|---|---|
| MAE en validación (4 entradas sintéticas) | 1,66533454e-16 |
| MAE de línea base (media constante del entrenamiento) | 1,625 |
| Error absoluto máximo frente al cálculo escalar | < 1e-12 |
| Ecuación generadora | y = -1.625 * x + 1.125 |
| Ecuación aprendida | ŷ = -1.625 * x + 1.1249999999999998 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; los pesos son dos coeficientes en F64 y el cálculo es aritmética escalar.
- GPU: no se requiere GPU; el modelo se ejecuta en CPU.
- GPU de consumo: cabe en cualquier equipo, incluidos entornos sin acelerador.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; la carga se realiza mediante SafeTensors y el ejemplo en Python usa aritmética escalar directa.
- Latencia y throughput: no medidos; la model card indica que el rendimiento de despliegue no se ha evaluado.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables de la misma categoría y el repositorio no publica comparativas frente a otros regresores.

## Limitaciones y advertencias

- Transferencia a datos reales no medida: el modelo se entrenó y validó únicamente con datos sintéticos generados por la ecuación afín.
- Dominio estrictamente numérico: no es un modelo de lenguaje y no procesa texto, imágenes ni audio.
- Entrada restringida: solo acepta valores escalares finitos; el ejemplo limita a 64 entradas por ejecución.
- Integración con Transformers no probada según la model card.
- Recuento de parámetros sin verificar y tamaño de repo de 0,0 GB; no se deben inferir tamaños de pesos ni requisitos de memoria a partir de esos datos.
- Sesgos conocidos: no disponibles, al tratarse de un regresor sobre una función definida analíticamente.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero cualquier salida fuera del dominio escalar finito queda sin garantías.
- Licencia MIT: permite uso comercial con atribución según el fichero LICENSE del repositorio.
- Los wrappers en lenguajes distintos de Python 3.12 quedan fuera de la evaluación realizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-039
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-039/tree/f65e1f8bc637cb52832ac68f7996cac75c1c4939
- Código fuente (revisión: 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
