# adhithyan15/neural-vm-177

## Resumen

neural-vm-177 es un regresor afín de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face dentro de la suite de pruebas `coding-adventures` Neural Graph VM. No es un modelo de lenguaje: aproxima una función sintética conocida, `y = 1.875 * x + 0.625`, recibiendo un escalar numérico finito `x` y devolviendo una estimación escalar finita `ŷ`. Su utilidad es servir como caso de control para validar interfaces de grafos de cómputo, entrenamiento y serialización del proyecto Neural VM.

El repositorio contiene únicamente dos coeficientes numéricos (peso y sesgo) en formato F64 SafeTensors, con una ecuación aprendida de `ŷ = 1.8749999999983773 * x + 0.6249999999914848`. El entrenamiento se realizó con 200 actualizaciones SGD (learning rate 0.05) sobre filas sintéticas ordenadas, y se verificó la reproducibilidad restaurando el checkpoint en el paso 98. El error absoluto medio en 4 entradas de validación fue de 8,5e-12 frente a 1,875 del baseline de media constante.

Su relevancia es acotada pero concreta: es un artefacto de verificación numérica y de contrato de checkpoints, no un componente para producción ni para tareas de lenguaje, visión o agentes. La integración con Transformers no está probada y el propio autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido. El tamaño del repositorio es de 0,0 GB, coherente con un artefacto de dos escalares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (una entrada, una salida); no es un transformer ni un modelo de lenguaje |
| Parámetros totales | 2 coeficientes numéricos (peso y sesgo); el recuento de parámetros de la plataforma no está verificado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; acepta hasta 64 entradas escalares finitas por ejecución |
| Tipos de cuantización | No disponible; los pesos se distribuyen en F64 SafeTensors |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín de un solo parámetro de peso y un sesgo, es decir, `ŷ = w * x + b`, implementado sobre las interfaces públicas de Neural VM del proyecto `coding-adventures`. El entrenamiento se ejecutó con Python 3.12: se compiló el grafo escalar de entrenamiento, se crearon el estado de parámetros y el del optimizador, y se enviaron las filas de entrenamiento del dataset en su orden exacto con un identificador de secuencia fijo y un cursor de muestra basado en cero. En cada paso se evaluó la predicción previa a la actualización y el error cuadrático, se acumularon gradientes y se aplicó una actualización SGD, con 200 actualizaciones y learning rate 0.05.

La verificación de reproducibilidad consistió en restaurar el checkpoint del paso 98 y reproducir las filas restantes, obteniendo el mismo estado serializado final. La salida congelada del forward de la VM coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación, el MAE fue de 8,51529958e-12, frente a 1,875 del baseline de media constante del conjunto de entrenamiento. No se emplearon RLHF, DPO ni datos reales; el dataset es sintético y está emparejado en el repositorio del autor.

## Capacidades

- Regresión escalar sintética: aproxima la función afín `y = 1.875 * x + 0.625` con precisión numérica del orden de 1e-12 en el conjunto de validación.
- Procesamiento por lotes de hasta 64 entradas escalares finitas por ejecución mediante el script `predict.py`.
- Verificación de contratos de checkpoint: reproduce el estado serializado al restaurar el paso 98 y reejecutar las filas restantes.
- Comprobación de paridad numérica entre el forward de la VM y aritmética escalar directa (tolerancia de 1e-12).
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingües ni modo de pensamiento; las etiquetas think no aparecen en la model card.

## Casos de uso

- Pruebas de humo de wrappers de Neural VM: el modelo permite comprobar que un wrapper en otro lenguaje expone APIs equivalentes de grafo, entrenamiento y estado, preservando el contrato numérico, el cursor de muestra y el checkpoint.
- Validación de pipelines de serialización SafeTensors en F64: sirve para verificar que la lectura de pesos, el hash de pesos y el hash del checkpoint nativo coinciden con los registrados en `config.json`.
- Test de regresión numérica en CI: al conocer la ecuación generadora, cualquier desviación superior a 1e-12 en la salida detecta cambios accidentales en la capa de aritmética o en el cargador de pesos.
- Comprobación de reproducibilidad de entrenamiento: restaurar el checkpoint en el paso 98 y reejecutar las filas restantes debe reproducir el estado final, lo que valida el determinismo del optimizador SGD y del orden del dataset.
- Benchmark de baseline trivial: el MAE de 1,875 de la media constante sirve como referencia mínima para comparar modelos de regresión más complejos sobre el mismo dataset sintético.
- Documentación de referencia del formato de checkpoint nativo: el par de hashes (pesos y checkpoint) y la configuración de entrenamiento permiten ilustrar cómo se registra la procedencia de un artefacto en un repositorio de modelos.
- Verificación de entradas límite: el límite de 64 escalares finitos permite probar el manejo de entradas no finitas (NaN, infinito) y el rechazo de lotes sobredimensionados en el script de predicción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son de validación interna:

| Métrica | neural-vm-177 | Baseline de media constante |
|---|---|---|
| MAE en 4 entradas de validación | 8,51529958e-12 | 1,875 |
| Error absoluto máximo del forward congelado frente a cálculo escalar | 1e-12 | No aplica |
| Actualizaciones de entrenamiento | 200 (SGD, lr 0.05) | No aplica |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; los pesos son dos escalares en F64 (16 bytes) y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no se requiere GPU; el ejemplo de la model card se ejecuta con Python 3.12 y aritmética escalar directa.
- Cabe en cualquier GPU de consumo y también en CPU; no hay requisito de acelerador.
- Opciones de despliegue: script `predict.py` con el archivo `requirements.txt` fijado; no hay integración con vLLM, llama.cpp, Ollama ni TGI, y la integración con Transformers está sin probar.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento en despliegue no se ha medido.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresores escalares sintéticos de dos parámetros con contrato de checkpoint Neural VM).

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo fundacional: no procesa texto, imágenes ni audio, y no debe evaluarse con benchmarks de MMLU, HumanEval o GSM8K.
- El propio autor declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido; el modelo solo está validado sobre datos sintéticos de la misma distribución.
- Solo se evaluó con Python 3.12; otros wrappers de lenguaje quedaron fuera de la evaluación.
- La integración con Transformers no está probada; el ejemplo de la model card usa aritmética escalar directa.
- El alcance del recuento de parámetros de la plataforma no está verificado, por lo que no debe inferirse tamaño de pesos ni VRAM a partir de ese dato.
- El límite de 64 entradas escalares finitas por ejecución restringe su uso a lotes pequeños; las entradas no finitas quedan fuera del contrato.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; se debe consultar el archivo `LICENSE` para los términos de atribución.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de extrapolación fuera del rango de entrenamiento: al ser un modelo afín, el error crece linealmente con entradas alejadas de la distribución sintética.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-177
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-177/tree/2dab9d99edece8888f3b3871d8edc83160992b5d
- Código fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
