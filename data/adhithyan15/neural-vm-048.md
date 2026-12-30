# adhithyan15/neural-vm-048

## Resumen

`adhithyan15/neural-vm-048` es un regresor afín de una sola entrada y una sola salida publicado por el autor `adhithyan15` en Hugging Face. No es un modelo de lenguaje: aproxima una función objetivo sintética y conocida, `y = -1.375 * x + 0.875`, dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`. El modelo aprende dos coeficientes numéricos (peso y sesgo) y devuelve una estimación escalar finita para cada entrada escalar finita.

Su relevancia es instrumental: sirve como caso de control reproducible para validar interfaces de entrenamiento, serialización de estado, curvas de aprendizaje y contratos de checkpoint en un entorno de máquina virtual neuronal. La ecuación aprendida (`ŷ = -1.3750000245283673 * x + 0.874999863483491`) reproduce la generadora con un MAE de 1,36e-07 sobre 4 entradas de validación, frente a un MAE de 1,375 de la línea base que predice la media constante del entrenamiento.

El repositorio ocupa 0,0 GB y contiene pesos en SafeTensors en precisión F64 junto con un script de inferencia en Python 3.12. No hay integración con Transformers probada ni datos publicados de rendimiento en despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | regresor afín de una entrada y una salida (dos coeficientes: peso y sesgo) |
| Parametros totales | 2 coeficientes numéricos (recuento de parámetros no verificado por la plataforma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; admite hasta 64 entradas escalares finitas por invocación del script |
| Tipos de cuantizacion | no disponible (pesos en F64 sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín escalar mínimo con dos parámetros entrenables. El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo de entrenamiento escalar, se crearon el estado de parámetros y el del optimizador, y se enviaron las filas de entrenamiento del conjunto de datos en su orden exacto con un identificador de secuencia fijo y un cursor de muestras basado en cero. En cada paso se evaluó la predicción previa a la actualización y el error cuadrático, se acumularon gradientes y se aplicó una actualización SGD. Se realizaron 200 actualizaciones con una tasa de aprendizaje de 0,035.

La reproducibilidad se verificó restaurando el checkpoint en el paso 119 y reproduciendo las filas restantes: el estado final serializado de la VM coincidió. La salida del forward congelado de la VM coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. Sobre 4 entradas sintéticas de validación, el MAE fue de 1,36516509e-07, frente a 1,375 del predictor que emite la media constante del entrenamiento. El conjunto de datos emparejado incluye la programación ordenada exacta de entrenamiento y las filas de validación separadas; `config.json` registra la identidad del conjunto de datos, los ajustes de entrenamiento, la revisión de origen, el hash de pesos y el hash del checkpoint nativo.

## Capacidades

- Regresión escalar de una variable sobre una función afín conocida.
- Predicción de `y = weight * x + bias` para entradas escalares finitas.
- Procesamiento por lotes de hasta 64 entradas finitas mediante el script `predict.py`.
- Comprobaciones numéricas de regresión y validación de contratos de máquina virtual (estado, checkpoint, cursor de muestras).
- Serialización y carga de estado en SafeTensors F64.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio ni tool calling.
- No hay soporte multilingüe ni modo de razonamiento.

## Casos de uso

- Verificación de pipelines de entrenamiento: usar el modelo como caso de control para comprobar que una implementación de SGD, acumulación de gradientes y serialización de checkpoints reproduce la ecuación conocida dentro de 1e-12.
- Pruebas de regresión numérica en CI: incluir `predict.py` con entradas fijas (-1,5; 0,5; 1,5) y comparar la salida frente al valor esperado para detectar rupturas en el formato de pesos o en la carga de SafeTensors.
- Validación de portabilidad entre lenguajes: ejecutar el mismo contrato numérico (grafo, entrenamiento, cursor de muestras y checkpoint) desde un wrapper en otro lenguaje y comparar el estado serializado del paso 119 en adelante.
- Calibración de métricas de evaluación: utilizar el MAE de validación (1,36e-07) frente a la línea base de media constante (1,375) como referencia para comprobar que el cálculo de métricas de regresión está bien implementado.
- Docencia y ejemplos mínimos: ilustrar el ciclo completo de compilación de grafo, entrenamiento y serialización sin el coste computacional de un modelo grande.
- Comprobación de integridad de artefactos: verificar el hash de pesos y el hash del checkpoint nativo registrados en `config.json` tras descargar el repositorio.
- Detección de deriva en herramientas: monitorizar que las actualizaciones de una librería de VM neuronal no alteran el resultado de un entrenamiento determinista con 200 pasos y tasa 0,035.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE en validación (4 entradas sintéticas) | 1,36516509e-07 |
| MAE de la línea base (media constante del entrenamiento) | 1,375 |
| Error absoluto del forward de la VM frente al cálculo escalar | menor que 1e-12 |
| Ecuación generadora | `y = -1.375 * x + 0.875` |
| Ecuación aprendida | `ŷ = -1.3750000245283673 * x + 0.874999863483491` |
| Pasos de entrenamiento | 200 actualizaciones SGD, tasa de aprendizaje 0,035 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en la práctica; el modelo son dos coeficientes en F64 y `predict.py` usa aritmética escalar directa en CPU.
- GPU recomendada: ninguna; la inferencia y el entrenamiento descritos se ejecutaron en Python 3.12 sin requisitos de acelerador.
- Cabe en cualquier equipo, incluidos portátiles sin GPU y entornos de CI con CPU únicamente.
- Opciones de despliegue: script `predict.py` con Python 3.12 y la dependencia fijada en `requirements.txt`; la integración con Transformers no está probada. No hay artefactos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se han medido el rendimiento de despliegue ni la transferencia a observaciones reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adhithyan15/neural-vm-048 | 2 coeficientes | no aplica (64 entradas por lote) | MAE 1,36e-07 en validación sintética | MIT | Hugging Face |
| Regresor lineal ajustado con mínimos cuadrados | 2 coeficientes | no aplica | exacto hasta error de redondeo en la función afín | no aplica | implementación propia |
| Línea base de media constante | 1 coeficiente | no aplica | MAE 1,375 en el mismo conjunto de validación | no aplica | implementación propia |

No hay modelos comparables en la misma categoría publicados en la información disponible; el resto de regresores afines de la suite `coding-adventures` no se ha detallado en la búsqueda.

## Limitaciones y advertencias

- Solo modela una función afín univariante sintética; no generaliza a datos reales ni a relaciones no lineales. El propio autor indica que la transferencia a observaciones reales no está medida.
- Las entradas deben ser escalares finitos; el script acepta como máximo 64 por invocación.
- No es un modelo de lenguaje: no procesa texto, no tiene tokenizador, no soporta idiomas y no ofrece tool calling ni capacidades de agente.
- Sesgos conocidos: no disponibles; al ser un ajuste sobre datos sintéticos generados por una ecuación, no hay conjunto de datos del mundo real donde medir sesgo.
- Riesgo de alucinación: no aplica en el sentido habitual, pero fuera del rango de entrenamiento la extrapolación de la recta puede alejarse de cualquier objetivo real.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; debe conservarse el aviso de licencia y la atribución del proyecto `coding-adventures`.
- La integración con Transformers no está probada y el pipeline no está definido en la ficha de Hugging Face.
- El recuento de parámetros no está verificado por la plataforma y el repositorio ocupa 0,0 GB; no debe inferirse tamaño de pesos ni VRAM a partir de esos metadatos.
- El rendimiento de despliegue, la latencia y el throughput no se han medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-048
- Conjunto de datos emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-048/tree/3c1bcb5c99182008590f5f81db7343c628849c40
- Repositorio de origen (revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
