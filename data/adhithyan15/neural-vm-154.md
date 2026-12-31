# adhithyan15/neural-vm-154

## Resumen
neural-vm-154 es un regresor afín de una entrada y una salida publicado por adhithyan15 dentro de la suite de estrés Neural Graph VM del proyecto `coding-adventures`. Aproxima una función sintética conocida (`y = 1.375 * x - 0.125`) y devuelve una estimación escalar finita `ŷ` a partir de un escalar numérico finito `x`. No es un modelo de lenguaje ni una red neuronal profunda en el sentido habitual: sus pesos contienen únicamente dos coeficientes numéricos.

Su relevancia es exclusivamente de verificación: sirve para comprobar la corrección numérica de interfaces Neural VM (grafo, entrenamiento, estado y checkpoint) frente a un cálculo escalar analítico. El autor declara explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido, y que la integración con Transformers no está probada. El repositorio ocupa 0.0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y se creó y actualizó el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | regresor afín escalar (dos coeficientes: peso y sesgo), no disponible como arquitectura de red neuronal |
| Parametros totales | no disponible (los pesos contienen dos coeficientes numéricos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (acepta hasta 64 entradas escalares finitas por invocación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada y salida estrictamente numéricas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento
El modelo implementa una regresión afín unidimensional: `ŷ = weight * x + bias`. Los pesos serializados son dos escalares en precisión F64, de modo que no hay capas, atención, tokens ni vocabulario. La ecuación objetivo generada sintéticamente es `y = 1.375 * x - 0.125`, y la ecuación aprendida es `ŷ = 1.375 * x + (-0.12499999999999956)`, con una discrepancia en el sesgo del orden de 1e-15.

El entrenamiento se ejecutó desde Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se instanciaron los parámetros y el estado del optimizador y se enviaron las filas ordenadas del conjunto de datos con un identificador de secuencia fijo y un cursor de muestras basado en cero. Se realizaron 200 actualizaciones con descenso de gradiente estocástico y tasa de aprendizaje 0.065, evaluando en cada paso la predicción previa a la actualización y el error cuadrático. Restaurar el checkpoint en el paso 76 y reproducir las filas restantes reprodujo el estado final serializado, y la salida congelada del forward coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación el MAE fue de 4.4408921e-16, frente a un MAE de 1.375 de la línea base constante basada en la media de entrenamiento.

## Capacidades
- Regresión numérica escalar de una entrada y una salida sobre valores finitos.
- Inferencia directa por aritmética escalar (`weight * x + bias`), sin tokenizador ni procesado de texto.
- Procesamiento por lotes de hasta 64 entradas escalares finitas por invocación mediante el script de ejemplo.
- Verificación de contratos de interfaz Neural VM: grafo, parámetros, estado del optimizador, cursor de muestras y checkpoint.
- Reproducibilidad determinista del entrenamiento y de la restauración de checkpoints.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Pruebas de regresión numérica en integraciones de Neural VM: usar el modelo como caso de referencia con solución analítica conocida para detectar desviaciones en el forward, en la serialización SafeTensors o en la carga de pesos.
- Validación de checkpoints y reproducibilidad: restaurar el checkpoint del paso 76, reproducir las filas restantes y comparar el estado final con el hash nativo registrado en `config.json` como prueba de determinismo.
- Verificación de precisión de tipos: comprobar que la ruta F64 preserva la coincidencia con el cálculo escalar dentro de 1e-12, útil para auditorías de wrappers de distintos lenguajes.
- Pruebas de humo de pipelines de despliegue: alimentar hasta 64 valores finitos y comprobar que la salida es JSON válido con el identificador del modelo y las predicciones, antes de sustituir el modelo por uno de mayor coste.
- Comparación de líneas base en experimentos sintéticos: emplear el MAE de 4.4408921e-16 y la línea base constante de 1.375 como referencias de control en suites de estrés de entrenamiento.
- Detección de errores de cursor o de orden de muestras: reproducir la secuencia exacta del dataset emparejado para comprobar que la implementación respeta el identificador de secuencia fijo y el cursor basado en cero.

## Benchmarks y rendimiento
Los únicos datos numéricos publicados proceden de la evaluación sintética del propio autor:

| Metrica | Valor |
|---|---|
| MAE (4 entradas sinteticas de validacion) | 4.4408921e-16 |
| MAE de linea base constante (media de entrenamiento) | 1.375 |
| Error absoluto maximo del forward congelado frente a calculo escalar | 1e-12 |
| Actualizaciones de SGD | 200 |
| Tasa de aprendizaje | 0.065 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: inferior a 1 MB; el repositorio ocupa 0.0 GB y los pesos son dos escalares F64, aunque el alcance del recuento de parámetros no está verificado.
- GPU recomendadas: no aplica; la inferencia descrita es aritmética escalar y no requiere aceleración.
- Cabe en cualquier GPU de consumo y también en CPU, sin requisitos de memoria apreciables.
- Opciones de despliegue: script `predict.py` en Python 3.12 con dependencias fijadas en `requirements.txt`; vLLM, llama.cpp, Ollama y TGI no son compatibles ni se han probado. Transformers está indicado como no probado.
- Latencia y throughput: no disponible; no hay mediciones publicadas de rendimiento en despliegue.

## Comparativa con modelos similares
No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencias internas de la propia model card, la línea base constante con la media de entrenamiento obtiene un MAE de 1.375 frente a 4.4408921e-16 del modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-154 | dos coeficientes numericos | no aplica (64 entradas por invocacion) | MAE 4.4408921e-16 en 4 entradas sinteticas | MIT | Hugging Face, 0 descargas |
| Linea base constante (media de entrenamiento) | no disponible | no aplica | MAE 1.375 | no disponible | interna a la evaluacion del autor |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se han evaluado; el modelo solo ha sido probado sobre datos sintéticos generados por la ecuación `y = 1.375 * x - 0.125`.
- Riesgo de alucinación: no procede en sentido lingüístico, pero cualquier entrada fuera del dominio sintético de entrenamiento produce extrapolación lineal sin garantía de validez.
- El autor declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.
- Validez probada únicamente en Python 3.12; los wrappers en otros lenguajes quedaron fuera de la evaluación.
- La integración con Transformers no está probada y el pipeline de Hugging Face no está disponible.
- Alcance del recuento de parámetros sin verificar; no debe inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- Exigencia de entradas finitas: no se documenta comportamiento ante NaN, infinitos, valores no numéricos o más de 64 entradas.
- Licencia MIT: permite uso comercial con atribución y conservación del aviso de licencia; el autor remite al archivo `LICENSE` del repositorio de código fuente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-154
- Conjunto de datos emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-154/tree/5abacbdce6b53705f207c77fee35e9f3a79acf90
- Codigo fuente (coding-adventures, revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
