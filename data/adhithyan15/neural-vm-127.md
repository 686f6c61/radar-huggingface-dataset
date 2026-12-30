# adhithyan15/neural-vm-127

## Resumen

Neural VM affine model (ID `adhithyan15/neural-vm-127`) es un regresor afín de una entrada y una salida desarrollado por el usuario adhithyan15 dentro del proyecto `coding-adventures`. No es un modelo de lenguaje ni una red neuronal profunda: es un modelo lineal de dos coeficientes que aproxima una función sintética conocida (`y = 0.625 * x + 0.625`) y que sirve como prueba de carga de la suite Neural Graph VM.

Su función es aceptar un escalar numérico finito `x` y devolver una estimación escalar finita `ŷ`. La ecuación aprendida tras el entrenamiento es `ŷ = 0.625 * x + 0.6249999999999999`, es decir, reproduce la función objetivo con una precisión de coma flotante de doble precisión (MAE de 8,33e-17 en 4 entradas de validación).

Su relevancia es la de un artefacto de verificación para infraestructura de entrenamiento en una VM de grafos: demuestra que el grafo, el estado del optimizador, el cursor de muestras y la serialización de SafeTensors son reproducibles y deterministas. No está pensado para aplicaciones de producción ni para datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo afín escalar (regresión lineal de una entrada y una salida); no es un transformer ni un MoE |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo) en el ejemplo de pesos; el recuento de parámetros del repo no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no procesa secuencias; la utilidad de inferencia acepta hasta 64 escalares finitos) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en F64 (SafeTensors) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

El modelo es un regresor afín de dos parámetros (peso y sesgo) entrenado mediante el entrenamiento de grafos de Neural VM. El script de Python 3.12 compila el grafo escalar de entrenamiento, inicializa el estado de parámetros y del optimizador, y envía las filas de entrenamiento ordenadas del dataset con un ID de secuencia fijo y un cursor de muestras base cero. En cada paso se evalúa la predicción previa a la actualización y el error cuadrático, se acumulan gradientes y se aplica una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,08.

La reproducibilidad se verificó restaurando el checkpoint en el paso 109 y reproduciendo las filas restantes, lo que replicó el estado serializado final de la VM. La salida congelada del forward de la VM coincidió con el cálculo escalar directo con un error absoluto inferior a 1e-12. En 4 entradas sintéticas de validación, el MAE fue de 8,32667268e-17, frente a un MAE de 0,625 de la línea base constante (media de entrenamiento).

## Capacidades

- Regresión escalar sintética: dado un único escalar finito `x`, devuelve `ŷ = weight * x + bias`.
- Verificación numérica de precisión doble: el forward congelado coincide con la aritmética escalar directa con error inferior a 1e-12.
- Procesamiento por lotes de hasta 64 entradas escalares finitas en el script de inferencia.
- Reproducibilidad determinista del entrenamiento y del estado serializado (replay desde el paso 109).
- No soporta generación de texto, razonamiento, código, matemáticas complejas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Prueba de humo de una infraestructura de entrenamiento en VM de grafos: verificar que el compilador de grafos, el optimizador, el acumulador de gradientes y la serialización de SafeTensors producen resultados idénticos al cálculo de referencia.
- Validación de pipelines de checkpoint y reanudación: restaurar el checkpoint del paso 109 y comprobar que el replay reproduce exactamente el estado final, útil para auditar sistemas de formación propios.
- Test de regresión numérica en CI: comprobar tras cambios en la librería de autodiferenciación que el error absoluto frente a la aritmética escalar sigue por debajo de 1e-12.
- Calibración de tolerancias y pruebas de comparación: usar el MAE frente a la línea base constante (0,625) como umbral de aceptación en suites de evaluación.
- Referencia de interoperabilidad: contrastar wrappers de otros lenguajes frente al contrato implementado en Python 3.12 (grafos equivalentes, orden de muestras y checkpoint).
- Sanity check de conversión de formatos: verificar que un export en F64 SafeTensors conserva los dos coeficientes con la precisión esperada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de validación del propio autor. No hay benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LM.

| Metrica | Neural VM affine model | Linea base constante (media de entrenamiento) |
|---|---|---|
| MAE en validación (4 entradas sintéticas) | 8,32667268e-17 | 0,625 |
| Error absoluto frente a cálculo escalar directo | < 1e-12 | No aplica |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo contiene dos coeficientes en F64 (16 bytes) y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier CPU sirve y no se ha medido el uso de GPU.
- ¿Cabe en GPU consumer? Sí, con cualquier GPU o incluso sin GPU. No se han publicado mediciones de latencia ni throughput.
- Opciones de despliegue: script `predict.py` de Python 3.12 (dependencias fijadas en `requirements.txt`) y, según el autor, "usa aritmética escalar directa"; la integración con Transformers está sin probar. No se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados en la información disponible. El modelo se asemeja conceptualmente a ejercicios de regresión lineal en frameworks de ML (Keras o PyTorch), pero no se dispone de artefactos comparables verificados en Hugging Face asociados a esta suite.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adhithyan15/neural-vm-127 | 2 coeficientes | No aplica | MAE 8,33e-17 (4 entradas) | MIT | Repo Hugging Face; 0 descargas, 0 likes |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no genera código ni mantiene conversación.
- Solo acepta un escalar finito por entrada; la utilidad acepta como máximo 64 entradas por llamada.
- El rendimiento de despliegue y la transferencia a datos reales no están medidos, según el propio autor.
- Sobresespecífico: reproduce una única función sintética (`y = 0.625 * x + 0.625`); fuera de ella no hay generalización validada.
- Solo se han ejercitado interfaces de Python 3.12; otros wrappers de lenguaje están fuera de la evaluación.
- La integración con Transformers no está probada.
- El recuento de parámetros del repositorio aparece sin verificar y el tamaño del repo es de 0.0 GB; no se deben inferir tamaños de pesos ni presupuestos de VRAM a partir de ellos.
- Sesgos conocidos: no se han documentado; al no tratar datos reales, no hay sesgos sociodemográficos analizables, pero la validación se limita a 4 entradas sintéticas.
- Riesgo de alucinación: no aplica en el sentido de un LM, pero el modelo devolverá una estimación afín para cualquier escalar aunque el valor quede fuera del rango de entrenamiento.
- Licencia MIT: permite uso comercial con atribución; véase `LICENSE` en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-127
- Dataset emparejado (revisión concreta): https://huggingface.co/datasets/adhithyan15/neural-vm-127/tree/028564013c84e4da3bcb18cbcebb7b57e4c1808a
- Repositorio fuente `coding-adventures` (revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
