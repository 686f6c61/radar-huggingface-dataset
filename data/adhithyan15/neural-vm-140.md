# adhithyan15/neural-vm-140

## Resumen
neural-vm-140 es un regresor afín sintético de una entrada y una salida publicado por adhithyan15 en Hugging Face. Aproxima una función objetivo conocida, `y = 1.125 * x + (-1.125)`, dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`. Acepta un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

No es un modelo de lenguaje: no procesa texto, no tiene tokenizador ni ventana de contexto. Su relevancia es limitada y estrictamente de validación: sirve como comprobación numérica de regresión sintética y como test de integración de las interfaces Neural VM (grafo, entrenamiento y estado). El autor indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

El repositorio ocupa 0,0 GB y se distribuye en SafeTensors con dos coeficientes numéricos en F64. La licencia es MIT. No hay integración probada con Transformers ni idiomas declarados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín de una entrada y una salida (Neural VM); no es un transformer |
| Parametros totales | Dos coeficientes numéricos (peso y sesgo) según la model card; el recuento de parámetros no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; admite hasta 64 entradas escalares por invocación) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en F64 |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento
La arquitectura es un regresor lineal de dos parámetros que aproxima una función afín sintética. La ecuación generadora es `y = 1.125 * x + (-1.125)` y la ecuación aprendida es `ŷ = 1.1250000177664672 * x + (-1.1249998515359003)`. El script de ejemplo lee SafeTensors F64 y devuelve predicciones JSON para `y = weight * x + bias`; el ejemplo en Python usa aritmética escalar directa.

El entrenamiento se ejecutó con Python 3.12 a través de interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se creó el estado de parámetros y optimizador y se enviaron las filas de entrenamiento en orden exacto con un ID de secuencia fijo y un cursor de muestra basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,035. Restaurar el checkpoint en el paso 84 y reproducir las filas restantes reprodujo el estado final serializado; la salida forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12.

Sobre 4 entradas de validación sintéticas, el MAE fue 1,484641e-07, frente a un MAE de 1,125 de la línea base constante (media de entrenamiento). El dataset emparejado contiene el calendario de entrenamiento ordenado y las filas de validación separadas; `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de pesos y el hash del checkpoint nativo.

## Capacidades
- Regresión escalar sintética: estima `ŷ` a partir de un único `x` finito.
- Procesamiento por lotes de hasta 64 entradas escalares finitas por invocación.
- Salida en JSON con ID de modelo y predicciones `y = weight * x + bias`.
- Comprobación numérica reproducible mediante checkpoint y cursor de muestra.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión ni audio.
- No dispone de tool calling, function calling ni soporte de agentes.
- No tiene capacidades multilingües ni modo de razonamiento.

## Casos de uso
- Validación de pipelines de regresión: se usa como objetivo sintético conocido para comprobar que un pipeline de entrenamiento converge al coeficiente esperado (peso 1,125 y sesgo -1,125).
- Test de integración de Neural VM: permite verificar que las APIs de grafo, entrenamiento y estado producen estados serializados idénticos al restaurar un checkpoint en el paso 84.
- Comprobación de precisión numérica: la coincidencia dentro de 1e-12 entre la salida forward congelada y el cálculo escalar sirve para detectar regresiones de precisión en envoltorios.
- Pruebas de contrato de checkpoint: el hash del checkpoint nativo y el hash de pesos en `config.json` permiten validar reproducibilidad entre ejecuciones y versiones.
- Verificación de lotes de entrada: el límite de 64 escalares finitos sirve para probar el manejo de lotes y la validación de entradas no finitas en un envoltorio.
- Referencia de línea base: el MAE de 1,484641e-07 frente al 1,125 de la media constante sirve como umbral para comparar implementaciones alternativas del mismo grafo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son los de validación sintética de la model card:

| Metrica | neural-vm-140 | Linea base constante (media de entrenamiento) |
|---|---|---|
| MAE en validación (4 entradas sintéticas) | 1,484641e-07 | 1,125 |
| Error absoluto forward congelado frente a cálculo escalar | <= 1e-12 | No aplica |
| Ecuación aprendida | `ŷ = 1.1250000177664672 * x - 1.1249998515359003` | No aplica |
| Ecuación generadora | `y = 1.125 * x - 1.125` | No aplica |

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son dos coeficientes F64, por lo que la inferencia es aritmética escalar en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabida en GPU de consumo: sí, en cualquier GPU o incluso sin GPU, aunque no hay datos de despliegue medidos.
- Opciones de despliegue: script `predict.py` con Python 3.12 y dependencias fijadas en `requirements.txt`; la integración con Transformers no está probada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento en despliegue no se ha medido.

## Comparativa con modelos similares
No disponible. No hay modelos comparables identificados en la información proporcionada; se trata de un artefacto de prueba sintética de la suite Neural Graph VM del proyecto `coding-adventures`, sin categoría equivalente publicada.

## Limitaciones y advertencias
- Ámbito muy restringido: solo acepta un escalar numérico finito y devuelve un escalar; no procesa texto, imágenes ni secuencias.
- El autor declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido; no debe usarse como modelo predictivo real.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La integración con Transformers no está probada; el ejemplo en Python usa aritmética escalar directa.
- Solo se ejercitó Python 3.12; otros envoltorios de lenguaje quedan fuera de la evaluación.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de extrapolación incorrecta fuera del dominio sintético de entrenamiento.
- Licencia MIT: permite uso comercial con atribución según el archivo `LICENSE`; no se documentan restricciones adicionales.
- No hay idiomas ni sesgos documentados; no se ha evaluado comportamiento fuera de las 4 entradas de validación sintéticas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-140
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-140/tree/e941b8dd87d826ffc602a878df2193139ead8b58
- Repositorio de origen (coding-adventures, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Perfil del autor: https://huggingface.co/adhithyan15
