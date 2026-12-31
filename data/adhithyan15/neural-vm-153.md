# adhithyan15/neural-vm-153

## Resumen
`neural-vm-153` es un regresor afín sintético de una entrada y una salida publicado por el usuario `adhithyan15` en Hugging Face, con licencia MIT. No es un modelo de lenguaje: consiste en dos coeficientes numéricos (peso y sesgo) entrenados sobre una función sintética conocida dentro de la suite de estrés "Neural Graph VM" del proyecto `coding-adventures`. Acepta un escalar finito `x` y devuelve una estimación escalar `ŷ = w·x + b`.

Su ecuación generadora es `y = 1.375·x - 0.375`, y la ecuación aprendida es `ŷ = 1.375000000006674·x - 0.3749999999774102`, con un error máximo absoluto de aproximadamente 7·10⁻¹² respecto al cálculo escalar de referencia. Por tanto, su relevancia no reside en capacidades de generación o razonamiento, sino en servir como banco de pruebas mínimo y reproducible de regresión numérica, serialización SafeTensors y determinismo de entrenamiento (replay de checkpoints).

El modelo está pensado para comprobaciones de regresión numérica y verificación de infraestructura (parsers, cargadores de pesos, pipelines de entrenamiento), no para producción ni para tareas con datos reales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor lineal afín de una entrada y una salida (dos coeficientes: peso y sesgo); sin capas de atención ni red neuronal profunda |
| Parámetros totales | No disponible en número de parámetros; el modelo card indica que los pesos contienen dos coeficientes numéricos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; acepta hasta 64 entradas escalares finitas en el script de ejemplo, sin ventana de contexto |
| Tipos de cuantización | No disponible; los pesos se almacenan en SafeTensors con precisión F64 |
| Idiomas soportados | No disponible (modelo numérico sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento
La arquitectura es un modelo afín escalar de dos parámetros (`y = weight * x + bias`). No hay tokenizador, ni embeddings, ni transformer, ni mecanismo de atención. El gráfico de entrenamiento se compiló mediante las interfaces públicas de Neural VM del proyecto `coding-adventures`: se creó el estado de parámetros y del optimizador y se sometieron las filas ordenadas exactas del dataset con un `sequence ID` fijo y un cursor de muestras basado en cero.

El entrenamiento consistió en 200 actualizaciones con SGD y tasa de aprendizaje 0,05. En cada paso se evaluó la predicción previa a la actualización, se calculó el error cuadrático, se acumularon gradientes y se aplicó una actualización. El modelo card indica que restaurar el checkpoint en el paso 59 y reproducir las mismas filas restantes reprodujo el estado final serializado de la VM. La salida congelada del forward de la VM coincidió con el cálculo escalar dentro de un error absoluto de 10⁻¹².

Sobre 4 entradas sintéticas de validación, el MAE fue 2,25898744·10⁻¹¹, frente a un MAE de 1,375 para la línea base constante (media de entrenamiento). El dataset emparejado contiene el calendario de entrenamiento ordenado y las filas de validación separadas; `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de los pesos y el hash del checkpoint nativo.

## Capacidades
- Regresión escalar afín de una entrada y una salida sobre valores numéricos finitos.
- Predicción de `ŷ = weight * x + bias` mediante aritmética escalar directa.
- Procesamiento por lotes de hasta 64 entradas escalares finitas en el script `predict.py`.
- Lectura y carga de pesos en formato SafeTensors F64.
- Verificación de regresión numérica: la salida congelada coincide con el cálculo escalar dentro de 10⁻¹².
- Reproducibilidad determinista del entrenamiento mediante replay de checkpoint (paso 59) y cursor de muestras.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso
- Pruebas de regresión numérica en CI: fijar una tolerancia (por ejemplo 10⁻¹²) y comprobar que el pipeline de carga de SafeTensors F64 y la aritmética escalar devuelven exactamente los coeficientes esperados tras cambios de dependencias.
- Validación de cargadores de SafeTensors: usar un fichero de pesos mínimo con dos coeficientes F64 para verificar que el parser, la gestión de tipos y la serialización funcionan en un entorno concreto sin necesidad de descargar modelos grandes.
- Pruebas de determinismo de entrenadores: reproducir las 200 actualizaciones con SGD y learning rate 0,05 desde el paso 59 y comprobar que el estado final coincide bit a bit, como prueba de integración de una plataforma de entrenamiento.
- Verificación de infraestructura de checkpoints: comparar hashes de pesos y de checkpoint nativo registrados en `config.json` frente a los obtenidos en una ejecución local para detectar derivas.
- Banco de pruebas de wrappers multi-lenguaje: implementar en otro lenguaje las APIs equivalentes de grafo, entrenamiento y estado de Neural VM y contrastar que se preserva el contrato numérico, de cursor de muestras y de checkpoint.
- Comprobación de precisión y tolerancias: comparar el MAE sobre las 4 filas de validación (2,25898744·10⁻¹¹) frente a una línea base constante (1,375) para calibrar umbrales de aceptación en pipelines de evaluación.
- Material didáctico para explicar sobreajuste, SGD y trazabilidad de experimentos con un caso de dos parámetros donde la ecuación objetivo es conocida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas equivalentes, que no aplican a un regresor escalar). Los únicos datos cuantitativos son los del entrenamiento y la validación sintética:

| Metrica | Resultado |
|---|---|
| MAE en validación sintética (4 entradas) | 2,25898744·10⁻¹¹ |
| MAE de línea base constante (media de entrenamiento) | 1,375 |
| Error absoluto máximo del forward congelado frente a cálculo escalar | 10⁻¹² |
| Actualizaciones de entrenamiento | 200 (SGD, learning rate 0,05) |
| Checkpoint verificado por replay | Paso 59 |

No hay comparaciones con modelos similares en la información disponible. El modelo card indica explícitamente que el rendimiento de despliegue y la transferencia a observaciones reales no se han medido.

## Requisitos de hardware
- VRAM estimada: mínima. Los pesos contienen dos coeficientes en F64 (16 bytes de datos numéricos), por lo que la inferencia es aritmética escalar y no requiere GPU.
- GPU recomendadas: no aplica; no necesita acelerador. Cualquier CPU sirve.
- Cabe en tarjeta gráfica de consumo: sí, en cualquier GPU o incluso sin GPU; no hay dependencia de CUDA en el flujo descrito.
- Opciones de despliegue: Python 3.12 con la dependencia fijada en `requirements.txt` y ejecución del script `predict.py`; la integración con Transformers está sin probar. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible; el cálculo es aritmética escalar, pero no se han publicado mediciones. El límite práctico documentado es de 64 entradas finitas por invocación del script.

## Comparativa con modelos similares
No disponible: no se conocen modelos comparables en la información suministrada. Se trata de un regresor afín de dos coeficientes para pruebas sintéticas, sin categoría equivalente publicada en la model card.

## Limitaciones y advertencias
- Solo acepta valores escalares finitos; entradas no finitas (NaN, infinito) o no numéricas quedan fuera del contrato documentado.
- Dominio restringido a una función lineal sintética: la transferencia a datos reales no se ha medido y no debe asumirse.
- El modelo card advierte de que el rendimiento de despliegue no está medido.
- No existe validación sobre más de 4 filas sintéticas, por lo que la evaluación estadística es muy limitada.
- El alcance del recuento de parámetros no está verificado en la ficha de Hugging Face; el tamaño del repositorio es de 0,0 GB.
- No hay información sobre sesgos, alucinación, cobertura idiomática ni contexto, al no ser un modelo de lenguaje.
- La integración con Transformers está sin probar y el flujo soportado depende de Python 3.12 y de las dependencias fijadas.
- Los wrappers en lenguajes distintos de Python quedaron fuera de la evaluación documentada.
- Licencia MIT: permite uso comercial con atribución, según se indica en `LICENSE`; no obstante, el uso recomendado es el de pruebas internas, dado que no aporta capacidad funcional útil en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-153
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-153/tree/0715bb992bdb39cff5986332a3d77585d6c66a99
- Repositorio de origen (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
