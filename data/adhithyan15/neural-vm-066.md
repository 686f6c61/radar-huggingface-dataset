# adhithyan15/neural-vm-066

## Resumen

neural-vm-066 es un modelo de regresión afín de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje fundacional ni un transformer: se trata de un artefacto de juguete (dos coeficientes en F64) que aproxima una función sintética conocida, `y = -0.875 * x + 0.375`, mediante entrenamiento con descenso de gradiente estocástico sobre el arnés de pruebas "Neural Graph VM" del proyecto `coding-adventures`.

El modelo recibe un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`. Su relevancia es exclusivamente didáctica y de verificación numérica: sirve como caso de prueba reproducible para validar implementaciones del VM neural (compilación de grafos, estado de optimizador, puntos de control) en distintos lenguajes. La ecuación aprendida, `ŷ = -0.8750000000000002 * x + 0.37499999999999933`, coincide con la generadora hasta el orden de 1e-16.

El repositorio ocupa 0,0 GB, no tiene descargas ni "likes", y la propia model card advierte de que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (no transformer; sin capas neuronales, dos coeficientes) |
| Parámetros totales | Dos coeficientes numéricos (peso y sesgo) en F64; recuento en el Hub sin verificar |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de hasta 64 escalares por invocación, sin ventana de contexto) |
| Tipos de cuantización | No disponible (pesos F64 en SafeTensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor lineal univariante de la forma `ŷ = weight * x + bias`, con exactamente dos pesos serializados en SafeTensors en precisión F64. No hay capas de atención, embeddings ni tokenizador; el script `predict.py` realiza aritmética escalar directa y no se ha probado la integración con Transformers.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas del Neural VM: compilación del grafo escalar de entrenamiento, creación del estado del optimizador y envío de las filas ordenadas del dataset sintético con un ID de secuencia fijo y un cursor de muestra basado en cero. Cada paso evaluaba la predicción previa a la actualización y el error cuadrático, acumulaba gradientes y aplicaba una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,065. La restauración del punto de control en el paso 56 y la repetición de las filas restantes reprodujo el estado final serializado; la salida congelada del VM coincidió con el cálculo escalar dentro de 1e-12 de error absoluto.

En 4 entradas sintéticas de validación, el MAE fue 6,66133815e-16, frente a un MAE de 0,875 para la línea base de media constante del conjunto de entrenamiento. El dataset emparejado contiene el calendario exacto de entrenamiento y las filas de validación separadas, y `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de los pesos y el hash del punto de control nativo.

## Capacidades

- Regresión lineal escalar: dado un `x` finito, devuelve `ŷ = -0.8750000000000002 * x + 0.37499999999999933`.
- Procesamiento por lotes de hasta 64 entradas escalares finitas por invocación.
- Verificación numérica de implementaciones del Neural VM (grafos, estado del optimizador, puntos de control).
- Reproducción determinista del estado final desde el paso 56.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Pruebas de regresión numérica del Neural VM: usar el modelo como oráculo de referencia para comprobar que un wrapper en otro lenguaje reproduce el mismo estado serializado tras las mismas 200 actualizaciones con lr 0,065.
- Validación de serialización SafeTensors en F64: comprobar que una cadena de carga y predicción en C++, Rust o Java lee los dos coeficientes con precisión sub-1e-15.
- Test de integración en CI de arneses de entrenamiento: ejecutar el calendario exacto de filas del dataset emparejado y verificar la coincidencia con el punto de control nativo.
- Comprobación de reproducibilidad de puntos de control: restaurar el estado del paso 56, reanudar las filas restantes y comparar el hash de los pesos con el registrado en `config.json`.
- Referencia de línea base para suites de estrés sintéticas: comparar el MAE (6,66e-16) frente a la línea base de media constante (0,875) en otros regresores del mismo suite.
- Demostración pedagógica de SGD: ilustrar cómo un modelo lineal converge a la ecuación generadora en 200 pasos y por qué la precisión F64 introduce derivas del orden de 1e-16.
- Aritmética escalar embebida en scripts de Python 3.12: sustituir una fórmula `weight * x + bias` por una carga desde SafeTensors cuando se necesita trazabilidad del origen de los coeficientes.

## Benchmarks y rendimiento

| Métrica | neural-vm-066 | Línea base (media constante) |
|---|---|---|
| MAE en validación sintética (4 entradas) | 6,66133815e-16 | 0,875 |
| Error absoluto frente al cálculo escalar (forward congelado) | < 1e-12 | No aplica |
| Reproducibilidad desde el paso 56 | Éxito (mismo estado serializado) | No aplica |

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Requisitos de hardware

- VRAM estimada: despreciable; los pesos ocupan dos valores F64 (16 bytes) y el repositorio completo mide 0,0 GB.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en CPU y en cualquier GPU consumer, pero no aporta ventaja ejecutarlo en GPU.
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje ni emplea GGUF. El despliegue previsto es el script `predict.py` de Python 3.12 con las dependencias fijadas en `requirements.txt`.
- Latencia y throughput: no disponibles. Por la naturaleza del cálculo (una multiplicación y una suma en F64 por entrada, hasta 64 entradas por invocación), la latencia dominante será la del arranque del intérprete y la carga del SafeTensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-066 | Dos coeficientes F64 | No aplica | MAE 6,66e-16 en validación sintética | MIT | Hugging Face, repositorio de 0,0 GB |
| Otros regresores del suite Neural VM | No disponible | No aplica | No disponible | No disponible | No disponible |
| Regresores lineales de scikit-learn | No comparable (ajuste en tiempo de ejecución) | No aplica | No disponible | BSD-3-Clause | PyPI |
| Modelos de lenguaje de juguete tipo "tiny" | Millones | Cientos de tokens | No disponible | Variable | Hugging Face |

No disponible información sobre otros modelos del mismo suite `coding-adventures` ni comparativas publicadas por el autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no tiene tokenizador ni vocabulario, y no debe evaluarse con benchmarks de NLP.
- Solo admite un escalar de entrada y una salida; no hay soporte de entradas multivariantes, categóricas ni secuenciales.
- Las entradas deben ser escalares finitos y en lotes de hasta 64; no se documenta comportamiento con NaN, infinito o valores fuera de rango.
- La model card advierte explícitamente de que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido: el MAE de 6,66e-16 solo es válido dentro del dominio sintético de la ecuación generadora.
- El recuento de parámetros del Hub está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Integración con Transformers no probada; la ejecución fuera de Python 3.12 no ha sido evaluada.
- Riesgo de alucinación: no aplica en el sentido habitual, pero cualquier uso del modelo como aproximador de funciones distintas de `y = -0.875 * x + 0.375` carece de garantías.
- Sesgos: no se documentan sesgos, ya que el entrenamiento es completamente sintético; la única "fuente de sesgo" es la deriva numérica F64 en los coeficientes (diferencias del orden de 1e-16 respecto a la ecuación generadora).
- Licencia MIT: permite uso comercial, modificación y redistribución, con atribución; consultar `LICENSE` en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-066
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-066/tree/0c300420c68363de857b2b1cedff8280baa83ece
- Código fuente (coding-adventures, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face
