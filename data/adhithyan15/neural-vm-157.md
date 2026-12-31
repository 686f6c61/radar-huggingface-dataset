# adhithyan15/neural-vm-157

## Resumen

`neural-vm-157` es un modelo de regresión afín de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face. Su única función es aproximar una ecuación sintética conocida, `y = 1.375 * x + 0.625`, dentro del conjunto de pruebas "Neural Graph VM stress suite" del proyecto `coding-adventures`. No es un modelo de lenguaje: acepta un escalar numérico finito `x` y devuelve un escalar finito `ŷ`.

El modelo se compone de dos coeficientes numéricos (peso y sesgo) almacenados en formato SafeTensors F64, con los valores aprendidos 1.3749999999986975 y 0.6249999999951013. Se entrenó durante 200 pasos de SGD con tasa de aprendizaje 0.05 sobre filas sintéticas ordenadas, alcanzando un MAE de 4,9e-12 en 4 entradas de validación frente a 1,375 del baseline de media constante.

Su relevancia es exclusivamente metodológica: sirve como comprobación de regresión numérica y como caso mínimo reproducible para validar interfaces de Neural VM (grafo, estado, checkpoints y cursor de muestra). No tiene aplicaciones en procesamiento de lenguaje natural ni capacidades de generación de texto. El tamaño del repositorio es de 0,0 GB y no se ha verificado el recuento de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín de una entrada y una salida (dos coeficientes numéricos) |
| Parametros totales | No disponible (recuento sin verificar; los pesos contienen dos coeficientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; acepta hasta 64 escalares finitos por ejecución) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín escalar, no un transformer ni un modelo secuencial. El grafo de entrenamiento se compiló a través de las interfaces públicas de Neural VM desde Python 3.12: se creó el estado de parámetros y del optimizador y se enviaron las filas exactas y ordenadas del dataset con un ID de secuencia fijo y un cursor de muestra basado en cero. En cada paso se evaluó la predicción previa a la actualización y el error cuadrático, se acumularon gradientes y se aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0.05.

La reproducibilidad se verificó restaurando el checkpoint en el paso 127 y repitiendo las filas restantes, obteniendo el mismo estado serializado final. La salida forward de la VM congelada coincidió con el cálculo escalar con un error absoluto inferior a 1e-12. No hay datos sobre número de tokens, composición de dataset, RLHF ni DPO, porque el entrenamiento no es de tipo lingüístico: el dataset está formado por filas sintéticas de la ecuación generadora.

## Capacidades

- Regresión numérica escalar: dado un valor finito `x`, devuelve la estimación `ŷ = 1.3749999999986975 * x + 0.6249999999951013`.
- Procesamiento por lotes de hasta 64 entradas escalares finitas en una sola ejecución del script `predict.py`.
- Comprobación de regresión numérica: compara la salida con un cálculo escalar de referencia con tolerancia de 1e-12.
- Reproducción determinista de entrenamiento mediante checkpoints y cursor de muestra.
- No dispone de generación de texto, razonamiento, código, matemáticas generales, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Verificación de implementaciones de Neural VM: el modelo permite validar que un wrapper en otro lenguaje expone correctamente las APIs de grafo, entrenamiento y estado, reproduciendo el checkpoint del paso 127 y comprobando la coincidencia de la salida con el cálculo escalar dentro de 1e-12.
- Pruebas de regresión numérica en CI: integrar `predict.py` en una pipeline que ejecute las 4 entradas de validación y falle si el MAE supera el umbral esperado de 4,9e-12.
- Validación de contratos de serialización SafeTensors F64: comprobar que un lector de SafeTensors recupera exactamente dos coeficientes y que la aritmética de doble precisión no introduce desviaciones.
- Pruebas de determinismo y reanudación de entrenamiento: usar el par dataset-checkpoint enlazado para comprobar que una reanudación desde el paso 127 produce el mismo estado final serializado.
- Banco de pruebas de envoltorios multi-lenguaje: cualquier lenguaje que implemente APIs equivalentes de grafo, entrenamiento y estado puede ejecutar este flujo como caso mínimo de conformidad.
- Calibración de baselines en experimentos sintéticos: el MAE del baseline de media constante (1,375) sirve como referencia para comparar otros regresores sobre la misma ecuación generadora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de validación sobre el propio objetivo sintético:

| Metrica | Valor |
|---|---|
| Ecuacion generadora | `y = 1.375 * x + 0.625` |
| Ecuacion aprendida | `ŷ = 1.3749999999986975 * x + 0.6249999999951013` |
| Error absoluto medio en 4 entradas de validacion | 4,89874807e-12 |
| Error absoluto medio del baseline de media constante | 1,375 |
| Error maximo entre salida forward congelada y calculo escalar | Inferior a 1e-12 |
| Actualizaciones SGD | 200 |
| Tasa de aprendizaje | 0,05 |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo son dos coeficientes en F64 y la inferencia se realiza con aritmetica escalar directa en CPU.
- GPU recomendadas: no se necesita GPU; cualquier CPU compatible con Python 3.12 es suficiente.
- Cabe en cualquier GPU de consumo, pero no hay motivo para utilizarla.
- Opciones de despliegue: ejecucion directa con `predict.py` (Python 3.12 y la dependencia fijada en `requirements.txt`); la integracion con Transformers no ha sido probada.
- Latencia y throughput: no disponibles de forma medida; se espera dependencia minima de una operacion de suma y multiplicacion escalar por entrada, con un maximo de 64 entradas por ejecucion.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; se trata de un regresor sintetico de dos coeficientes sin equivalencia funcional en el catalogo de modelos evaluados.

## Limitaciones y advertencias

- Dominio restringido: solo sirve para la ecuacion sintetica `y = 1.375 * x + 0.625`; cualquier transferencia a observaciones reales no ha sido medida.
- No es un modelo de lenguaje: no procesa texto, no tiene tokenizador, contexto ni idiomas.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero fuera del intervalo de valores validado y del formato numerico finito la salida carece de garantias.
- Entradas no finitas o fuera del limite de 64 escalares pueden no estar soportadas por el script de inferencia.
- Solo se ha ejercitado Python 3.12; los wrappers en otros lenguajes quedaron fuera de la evaluacion.
- La integracion con Transformers no esta probada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- Licencia MIT: permite uso comercial, pero exige conservar el aviso de licencia y la atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-157
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-157/tree/03e6c2ba86b5802c7edc8347caa8f87e6a94e25a
- Repositorio fuente `coding-adventures` (revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
