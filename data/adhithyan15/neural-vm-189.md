# adhithyan15/neural-vm-189

## Resumen

`neural-vm-189` es un regresor afín de una entrada y una salida publicado por el usuario `adhithyan15` en Hugging Face. No es un modelo de lenguaje: aproxima una función sintética conocida, `y = 2.125 * x + 1.125`, dentro de la suite de pruebas de estrés `Neural Graph VM` del proyecto `coding-adventures`. Su utilidad es servir como caso de verificación numérica de una máquina virtual de grafos (Neural VM), no como herramienta de propósito general.

El modelo aprende dos coeficientes escalares y reproduce la ecuación generadora con un error absoluto medio de 1,53e-11 sobre cuatro entradas de validación sintéticas, frente a 2,125 del baseline de media constante. Se entrenó con 200 actualizaciones SGD (learning rate 0,05) sobre filas sintéticas en orden exacto. El repositorio ocupa 0,0 GB y los pesos están en SafeTensors en precisión F64.

Es relevante ahora únicamente como referencia reproducible de entrenamiento e inferencia sobre Neural VM: valida el contrato de cursor de muestras, el guardado y la restauración de checkpoints, y la coincidencia entre el forward de la VM y el cálculo escalar. No hay evidencia de transferencia a datos reales ni integración con Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (no es un transformer ni un modelo de lenguaje); ejecutado sobre Neural VM |
| Parámetros totales | 2 coeficientes numéricos (peso y sesgo); el recuento del hub está sin verificar |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; acepta hasta 64 entradas escalares finitas por ejecución |
| Tipos de cuantización | no disponible; pesos en F64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín de un solo parámetro de peso más sesgo: `ŷ = weight * x + bias`. La model card indica que los pesos contienen dos coeficientes numéricos y que el ejemplo en Python realiza aritmética escalar directa, sin capa de integración con Transformers (el autor señala que esa integración no está probada).

El entrenamiento se ejecutó con Python 3.12 sobre las interfaces públicas de Neural VM: compilación del grafo escalar de entrenamiento, creación de parámetros y estado del optimizador, y envío de las filas de entrenamiento en su orden exacto con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD; fueron 200 actualizaciones con learning rate 0,05. Al restaurar el checkpoint en el paso 56 y reproducir las filas restantes se obtuvo el mismo estado serializado final, y la salida congelada del forward de la VM coincidió con el cálculo escalar con un error absoluto inferior a 1e-12. La ecuación aprendida es `2.124999999995924 * x + 1.1249999999846703`.

## Capacidades

- Regresión sintética escalar de una entrada y una salida: dada una `x` numérica finita, devuelve una estimación `ŷ` finita.
- Evaluación de hasta 64 entradas escalares finitas por ejecución mediante el script de ejemplo.
- Verificación numérica: sirve para comprobar que el forward de una implementación de Neural VM coincide con la aritmética escalar dentro de 1e-12.
- Reproducibilidad de checkpoints: permite restaurar el estado en el paso 56 y reproducir el estado final.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües. El autor no documenta ninguna de esas funciones.

## Casos de uso

- Pruebas unitarias de una implementación de Neural VM: se ejecuta `predict.py` con valores de prueba y se comprueba que la salida reproduzca `2.125 * x + 1.125` con un error del orden de 1e-11, tal como reporta el autor con MAE de 1,53e-11.
- Verificación de reproducibilidad de entrenamiento: restaurar el checkpoint del paso 56 y repetir las filas restantes del dataset pareado para confirmar que el estado final coincide bit a bit con el serializado.
- Comprobación del contrato de cursor de muestras: el modelo depende de un identificador de secuencia fijo y un cursor basado en cero, por lo que es útil para validar que un wrapper en otro lenguaje respeta ese orden exacto de filas.
- Validación del guardado y carga en SafeTensors F64: al contener solo dos coeficientes, permite aislar errores de serialización, precisión o endianness en el pipeline de pesos sin ruido de modelos grandes.
- Benchmark mínimo de optimizadores: con 200 pasos SGD a learning rate 0,05 y una función objetivo analítica, sirve como caso de regresión para detectar cambios en la implementación de gradientes o en el acumulador.
- Prueba de wrappers en lenguajes distintos de Python: la model card indica que cualquier lenguaje puede reproducir el flujo si expone APIs equivalentes de grafo, entrenamiento y estado; este modelo es un objetivo de tamaño mínimo para esa validación.
- Docencia o demostración del bucle de entrenamiento: el error cuadrático medio y el baseline de media constante (MAE 2,125) ofrecen una comparación elemental entre un regresor entrenado y un predictor trivial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos de la model card son de validación sintética:

| Métrica | Valor |
|---|---|
| MAE en 4 entradas sintéticas de validación | 1,53295709e-11 |
| MAE del baseline de media constante de entrenamiento | 2,125 |
| Error absoluto entre forward congelado de la VM y cálculo escalar | < 1e-12 |
| Actualizaciones de entrenamiento | 200 |
| Learning rate | 0,05 |
| Checkpoint verificado por replay | paso 56 |

## Requisitos de hardware

- VRAM estimada: despreciable; el modelo consta de dos coeficientes en F64 y el ejemplo ejecuta aritmética escalar directa.
- GPU recomendadas: no disponible; no requiere GPU, cabe en CPU.
- Cabe en cualquier GPU de consumo y en equipos sin GPU.
- Opciones de despliegue: el procedimiento documentado es `python -m pip install -r requirements.txt` y `python -I -B predict.py <valores>` con Python 3.12. La integración con Transformers no está probada; vLLM, llama.cpp, Ollama y TGI no aplican a esta arquitectura.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento de despliegue está sin medir.

## Comparativa con modelos similares

"No disponible". La categoría es la de regresores afines escalares sintéticos dentro de suites de prueba de Neural VM, y la información proporcionada no incluye otros modelos comparables.

| Criterio | neural-vm-189 | Alternativas |
|---|---|---|
| Parámetros | 2 coeficientes | no disponible |
| Contexto | no aplica (hasta 64 entradas escalares) | no disponible |
| Rendimiento | MAE 1,53e-11 en validación sintética | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | no disponible |

## Limitaciones y advertencias

- Sesgos: no aplica en el sentido habitual, pero el modelo está ajustado a una única relación sintética y no tiene competencia fuera de ella.
- Riesgo de alucinación: el modelo extrapola linealmente; fuera del dominio de entrenamiento devolverá valores finitos que no estarán validados por el autor.
- Transferencia a datos reales: la model card afirma explícitamente que la transferencia a observaciones reales está sin medir.
- Entradas: solo acepta escalares numéricos finitos, con un máximo de 64 por ejecución; no procesa texto, imágenes ni secuencias.
- Idiomas: el hub no declara idiomas soportados.
- Licencia MIT: permite uso comercial y modificación con atribución; debe consultarse el fichero LICENSE para los términos completos.
- Producción: el autor advierte que el rendimiento de despliegue está sin medir y que la integración con Transformers no está probada; el recuento de parámetros del hub está sin verificar.
- Entorno de ejecución: las pruebas se hicieron con Python 3.12 y una dependencia fijada; los wrappers en otros lenguajes quedaron fuera de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-189
- Dataset pareado: https://huggingface.co/datasets/adhithyan15/neural-vm-189/tree/eeebc66efbb6964d54c27c110779961acddaf8a6
- Repositorio fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
