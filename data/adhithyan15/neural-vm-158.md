# adhithyan15/neural-vm-158

## Resumen

neural-vm-158 es un regresor afín (lineal univariable) diminuto publicado por adhithyan15 en Hugging Face dentro de la suite de estrés `coding-adventures` Neural Graph VM. El modelo acepta un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`, ajustada a la ecuación sintética `y = 1.375 * x + 0.875`. Su relevancia no reside en capacidades generativas, sino en servir como pieza de verificación numérica reproducible para un motor de entrenamiento tipo Neural VM escrito en Python 3.12.

No es un transformer ni un modelo de lenguaje: es un grafo de entrenamiento mínimo con dos coeficientes (peso y sesgo) que se serializa en SafeTensors en formato F64. La model card documenta que las ecuaciones aprendidas (`ŷ = 1.3749999999999998 * x + 0.8749999999999997`) coinciden con el objetivo generador prácticamente hasta precisión de doble precisión, y que en 4 entradas sintéticas de validación se obtiene un MAE de 3.88578059e-16 frente a 1.375 del baseline de media constante.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar univariable (no transformer, no red neuronal profunda) |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo); tamaño de pesos no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; acepta hasta 64 entradas escalares finitas por invocación |
| Tipos de cuantizacion | No disponible; los pesos se publican en F64 SafeTensors |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un grafo escalar de una entrada y una salida implementado sobre las interfaces públicas de Neural Graph VM (`neural-vm`). No emplea atención, capas ocultas ni mecanismos de secuencia: el modelo aprende directamente dos parámetros mediante SGD aplicado a la predicción pre-actualización y al error cuadrático. La rutina de entrenamiento compiló el grafo escalar, creó el estado de parámetros y optimizador, y presentó las filas exactas y ordenadas del dataset con un identificador de secuencia fijo y un cursor de muestras basado en cero.

Se ejecutaron 200 actualizaciones con tasa de aprendizaje 0,065. La model card indica que restaurar el checkpoint en el paso 144 y reproducir las filas restantes reprodujo el estado serializado final de la VM, y que la salida de forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. La validación se realizó sobre 4 entradas sintéticas, obteniendo un MAE de 3,88578059e-16. No se documenta composición de dataset real, tokens de entrenamiento ni técnicas de alineación (RLHF/DPO).

## Capacidades

- Regresión numérica escalar sobre una única variable de entrada.
- Evaluación de lotes de hasta 64 valores finitos por invocación.
- Verificación de reproducibilidad numérica y de contrato de checkpoint de la Neural VM.
- Comprobación de paridad entre aritmética escalar en Python y la salida de forward del grafo.
- No es un modelo de lenguaje: no genera texto, no razona, no escribe código, no tiene modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Test unitario de pipelines de entrenamiento propios: usar neural-vm-158 como referencia conocida (peso 1,375, sesgo 0,875) para comprobar que un wrapper de Neural VM en otro lenguaje reproduce el mismo resultado dentro de 1e-12 de error absoluto.
- Verificación de serialización SafeTensors en F64: cargar los dos coeficientes con una implementación propia y validar que el orden, tipo y valores coinciden con el checkpoint publicado.
- Regresión numérica sintética en CI: ejecutar `predict.py` con entradas predefinidas y comparar contra las salidas esperadas para detectar regresiones en la toolchain de inferencia.
- Validación de wrappers multi-lenguaje: emplear el contrato documentado (ID de secuencia fijo, cursor de muestras, restauración en el paso 144) para probar implementaciones de Neural VM fuera de Python 3.12.
- Demo mínima de pipeline end-to-end (instalación, carga de pesos, predicción) en entornos educativos sobre grafos de cómputo numéricos.
- Benchmark de precisión numérica: medir el error absoluto entre el forward congelado y la aritmética escalar directa como criterio de aceptación de una nueva versión del motor.

## Benchmarks y rendimiento

| Metrica | neural-vm-158 | Baseline (media constante) |
|---|---|---|
| MAE en 4 entradas sintéticas de validación | 3,88578059e-16 | 1,375 |
| Paridad forward escalar (error absoluto máximo) | 1e-12 | No aplica |
| Reproducibilidad desde checkpoint (paso 144) | Reproducida según model card | No aplica |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K; el modelo no es un modelo de lenguaje y no aplica.

## Requisitos de hardware

- VRAM estimada: despreciable; los pesos ocupan dos valores F64 (16 bytes), según los coeficientes documentados.
- GPU recomendadas: no requiere GPU; la inferencia es aritmética escalar sobre CPU.
- Cabida en GPU consumer: sí, en cualquier CPU o GPU; el cuello de botella es el intérprete de Python, no los pesos.
- Opciones de despliegue: `python -I -B predict.py` con Python 3.12 y las dependencias fijadas en `requirements.txt`; la integración con Transformers está indicada como no probada por el autor.
- Latencia y throughput: no medidos; el modelo admite hasta 64 escalares por invocación.

## Comparativa con modelos similares

No disponibles en la información proporcionada. neural-vm-158 es una pieza sintética dentro de la suite Neutral Graph VM de `coding-adventures`; no se han identificado en el material publicado otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Dominio sintético: únicamente reproduce la función `y = 1.375 * x + 0.875`; cualquier transferencia a observaciones reales está explícitamente sin medir.
- Riesgo de extrapolación: al ser un modelo lineal, las entradas fuera del rango de entrenamiento pueden degradar la precisión sin aviso.
- Entrada restringida a escalares finitos (hasta 64 por invocación); no acepta NaN, infinitos ni estructuras más complejas.
- No es un modelo de lenguaje ni admite texto: no tiene capacidades generativas, de razonamiento ni multimodales.
- La integración con Transformers no está probada; el uso documentado es mediante el script `predict.py` con Python 3.12 y dependencias fijadas.
- Licencia MIT sin restricciones de uso comercial, pero requiere conservar el aviso de atribución indicado en `LICENSE`.
- El recuento de parámetros no está verificado por la plataforma; no debe estimarse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-158
- Dataset emparejado (revisión 3b4e8e6f9d8bbab38b71da0083157a1085febc7a): https://huggingface.co/datasets/adhithyan15/neural-vm-158/tree/3b4e8e6f9d8bbab38b71da0083157a1085febc7a
- Repositorio fuente coding-adventures (commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
