# adhithyan15/neural-vm-104

## Resumen

`neural-vm-104` es un regresor afín sintético de una entrada y una salida publicado por el autor adhithyan15 en Hugging Face. No es un modelo de lenguaje: el propio autor lo describe como un "Neural VM affine model" cuyo objetivo es aproximar una función generadora conocida, `y = 0.125 * x + (-0.125)`, dentro de una suite de pruebas llamada `coding-adventures` Neural Graph VM stress suite.

El entregable contiene únicamente dos coeficientes numéricos almacenados en SafeTensors en formato F64, junto con un script de Python que realiza la predicción mediante aritmética escalar directa. La ecuación aprendida (`ŷ = 0.1250000037599358 * x + (-0.12499996858039102)`) coincide con la generadora salvo error de redondeo en el entorno de 1e-8, y la validación sobre cuatro entradas sintéticas arroja un MAE de 3,14e-08 frente a 0,125 del baseline de media constante.

Su relevancia es exclusivamente metodológica: sirve como pieza mínima de verificación para infraestructura de entrenamiento e inferencia determinista (grafos de cómputo, reanudación de checkpoints, contrato de cursor de muestras y serialización de estado). No aporta capacidades de generación de texto, visión ni razonamiento, y el propio autor declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (una entrada, una salida); no es un transformer ni una red neuronal multicapa |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo). El recuento en Hugging Face está sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; acepta hasta 64 escalares finitos en lote) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en F64 SafeTensors |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64), más `config.json` y script `predict.py` |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín de dos parámetros que implementa `ŷ = weight * x + bias`. La inferencia se resuelve con aritmética escalar directa en Python; el autor indica que la integración con `transformers` no ha sido probada. El grafo de entrenamiento se compiló a través de las interfaces públicas de Neural VM, creando estado de parámetros y de optimizador.

El entrenamiento consistió en 200 actualizaciones con descenso de gradiente estocástico y tasa de aprendizaje 0,035, sobre las filas ordenadas exactas del dataset sintético emparejado, con un identificador de secuencia fijo y un cursor de muestras de base cero. En cada paso se evaluaba la predicción previa a la actualización y el error cuadrático, se acumulaban gradientes y se aplicaba una actualización. El autor reporta que restaurar el checkpoint en el paso 87 y reproducir las filas restantes regeneró el estado final serializado, y que la salida congelada del forward coincidió con el cálculo escalar dentro de 1e-12 de error absoluto. `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de pesos y el hash del checkpoint nativo.

## Capacidades

- Aproximación de una función lineal escalar de una variable: recibe un `x` finito y devuelve un `ŷ` finito.
- Predicción por lotes de hasta 64 escalares finitos en una sola invocación.
- Regresión numérica sintética y comprobaciones de regresión numérica en pipelines de pruebas.
- Verificación determinista de infraestructura de entrenamiento: reanudación desde checkpoint, reproducibilidad de estado y consistencia entre forward congelado y aritmética escalar.
- No soporta generación de texto, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni razonamiento multi-paso.
- No hay capacidades multilingües ni modo de razonamiento: el modelo no opera sobre tokens ni secuencias.

## Casos de uso

- Pruebas de humo de una infraestructura de entrenamiento: ejecutar las 200 actualizaciones del dataset emparejado y comparar la ecuación aprendida con `y = 0.125 * x - 0.125` para validar compilación de grafos, acumulación de gradientes y aplicación de SGD.
- Verificación de reanudación de checkpoints: restaurar el estado del paso 87, reproducir las filas restantes y comprobar que el estado serializado final coincide bit a bit con el publicado.
- Comprobación de serialización F64 en SafeTensors: cargar los dos coeficientes con la librería de SafeTensors y confirmar que la aritmética escalar reproduce la salida del forward congelado dentro de 1e-12.
- Test de contrato de cursor de muestras: alimentar filas sintéticas en orden exacto con un identificador de secuencia fijo y detectar desviaciones en el ordenamiento o en el avance del cursor.
- Implementación de wrappers en otros lenguajes: el autor indica que cualquier lenguaje puede reproducir el flujo si expone APIs equivalentes de grafo, entrenamiento y estado con el mismo contrato numérico, de cursor y de checkpoint.
- Referencia de línea base en experimentos de regresión: comparar el MAE del modelo (3,14e-08) con el baseline de media constante (0,125) en conjuntos sintéticos nuevos de la misma familia.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| MAE en validación (4 entradas sintéticas) | 3,1419609e-08 | Baseline de media constante: 0,125 |
| Error absoluto forward congelado frente a cálculo escalar | < 1e-12 | — |
| Coincidencia ecuación generadora frente a aprendida | 0,125 * x - 0,125 frente a 0,1250000037599358 * x - 0,12499996858039102 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni evaluaciones de rendimiento en despliegue o de transferencia a observaciones reales.

## Requisitos de hardware

- VRAM estimada: despreciable. Los pesos son dos escalares F64; el modelo cabe en cualquier CPU o GPU y en unos pocos cientos de bytes de memoria.
- GPU recomendadas: ninguna en particular; no se requiere acelerador.
- Cabe en GPU consumer y en CPU sin restricciones prácticas.
- Opciones de despliegue: script de Python 3.12 con la dependencia fijada en `requirements.txt` (`python -I -B predict.py -1.5 0.5 1.5`). No hay soporte verificado para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no sigue el formato de pesos ni la interfaz de inferencia de un LLM.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de aritmética escalar, el coste dominante será el arranque del intérprete de Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adhithyan15/neural-vm-104 | 2 coeficientes numéricos | No aplica | Regresión afín escalar sintética | MIT | Hugging Face |
| Modelos comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos de la misma suite Neural Graph VM ni alternativas equivalentes de regresión afín publicadas.

## Limitaciones y advertencias

- Dominio estrictamente sintético: el autor declara que la transferencia a observaciones reales no se ha medido.
- Entrada restringida a escalares numéricos finitos, con un máximo de 64 por invocación; no procesa texto, tokens ni secuencias.
- Sin evaluación de rendimiento en despliegue ni pruebas de latencia o throughput.
- La integración con `transformers` no está probada.
- El recuento de parámetros que muestra Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni memoria.
- No hay datos sobre sesgos, alucinación o comportamiento fuera de dominio, porque el modelo no genera contenido y su salida es una transformación lineal exacta dentro del dominio declarado.
- La licencia MIT permite uso comercial y modificación con atribución; debe conservarse el aviso de copyright y la atribución.
- En producción solo tiene sentido como test de infraestructura o como baseline, nunca como componente funcional de un sistema de decisión.
- El flujo de entrenamiento se validó únicamente con Python 3.12; otros wrappers de lenguaje quedaron fuera de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-104
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-104/tree/43c63116d861019a4b92c03e297bae35aa7b29a8
- Código fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
