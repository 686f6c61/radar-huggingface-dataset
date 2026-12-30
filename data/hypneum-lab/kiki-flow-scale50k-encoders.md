# hypneum-lab/kiki-flow-scale50k-encoders

## Resumen

Kiki Flow scale50k es un repositorio de artefactos de investigación publicado por hypneum-lab que contiene dos codificadores ("encoders") fijos de extracción de características, `B_distilled` y `C_hash_mlp`, empaquetados en formato safetensors y pensados para ejecutarse con NumPy. No se trata de un modelo generativo ni de un modelo de lenguaje: son funciones de codificación deterministas que transforman texto en vectores de 384 valores mediante características de n-gramas a nivel de carácter.

Su relevancia es acotada y experimental. Ambos codificadores se publicaron sin entrenamiento posterior: sus pesos corresponden a la inicialización con semilla 0 y coinciden por hash SHA-256 con los de la campaña scale50k. Las cabezas de clasificación que producían las métricas históricas no están incluidas en el repositorio, por lo que con estos ficheros solo es posible recalcular los vectores de 384 dimensiones, no reproducir los resultados de la campaña.

El paquete está orientado a trazabilidad y reproducibilidad de una investigación interna más que a uso en producción. La documentación indica explícitamente que los dos codificadores no comparten un espacio aprendido común y que no pueden predecir cambios de estado a partir de ellos solos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores fijos basados en n-gramas de caracteres (bigramas con conteo normalizado en 4 096 casillas y media de vectores de trigramas de 96 valores); no son redes neuronales entrenadas |
| Parametros totales | `B_distilled`: 2 442 496; `C_hash_mlp`: 639 872 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (codificadores sin ventana de contexto; dependen de la longitud de la cadena de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | No disponible para el modelo (la licencia MIT adjunta corresponde al codigo fuente; no se aportan textos del corpus ni derechos sobre fuentes aguas arriba) |
| Formato de pesos | safetensors (`B_distilled.encoder.safetensors`, `C_hash_mlp.encoder.safetensors`) |

## Arquitectura y entrenamiento

No hay entrenamiento de red neuronal en sentido estricto. Ambos artefactos son codificadores deterministas generados por el constructor de Kiki Flow con semilla 0. `B_distilled` toma como entrada el conteo normalizado de bigramas distribuido en 4 096 casillas y produce un vector de 384 valores con 2 442 496 parámetros almacenados. `C_hash_mlp` calcula la media de los vectores de 96 valores de los trigramas de la entrada y devuelve igualmente un vector de 384 valores, con 639 872 parámetros.

Los textos se normalizan a minúsculas y se delimitan con chevrones. La documentación afirma que los pesos se registraron antes de exponerlos a texto alguno y que su huella SHA-256 coincide con la del fichero de la campaña scale50k. En el experimento, los codificadores permanecieron en su inicialización y fueron las cabezas situadas detrás las que aprendieron; esas cabezas no se incluyen en este export. Como control de fidelidad, sobre ocho cadenas de prueba la diferencia absoluta máxima entre el script NumPy y los encodeadores del proyecto se mantiene por debajo de 0,00000005.

## Capacidades

- Extracción determinista de características de texto: `encode()` devuelve un vector de 384 valores por cadena de entrada, calculado con NumPy y safetensors.
- Verificación de integridad del paquete mediante `check_manifest()`.
- Funciones de codificación independientes para dos esquemas: conteo de bigramas (`B_distilled`) y media de vectores de trigramas (`C_hash_mlp`).
- Reproducción exacta de los pesos de inicialización (semilla 0), verificable por hash SHA-256.
- Ejecución local sin GPU y sin dependencias pesadas más allá de NumPy y safetensors.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No soporta multilingüismo general: la documentación declara francés e inglés, y la codificación opera sobre n-gramas de carácter.

## Casos de uso

- Reproducción de experimentos de investigación: cargar los dos codificadores y regenerar los vectores de 384 valores de un conjunto de frases para compararlos con registros previos de la campaña scale50k.
- Auditoría de integridad de artefactos: ejecutar `check_manifest()` y comparar hashes SHA-256 para verificar que los pesos exportados corresponden a la inicialización con semilla 0.
- Comprobación de implementaciones alternativas: validar un reimplementado del pipeline NumPy frente a los ficheros publicados usando las ocho cadenas de control, donde la discrepancia máxima debe ser inferior a 0,00000005.
- Extracción de rasgos para prototipos de clasificación textual: usar los vectores de n-gramas como entrada para una cabeza entrenada aparte, sin esperar un espacio semántico compartido entre ambos codificadores.
- Análisis lingüístico de bajo nivel: medir la distribución de bigramas o trigramas en dominios concretos (por ejemplo, frases técnicas o preguntas frecuentes) mediante `B_distilled` y `C_hash_mlp`.
- Docencia y divulgación sobre características de n-gramas: mostrar cómo se construye un vector de 384 dimensiones a partir de conteos de n-gramas con una dependencia mínima.
- Verificación de derivas en pipelines internos: detectar cambios no esperados en los ficheros de codificación comparando los vectores de salida frente a una línea base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La documentación menciona una divergencia KL media en el conjunto de prueba de 0,073790 para B y 0,073568 para C, pero se refiere a cadenas completas que incluían las cabezas entrenadas y no mide la calidad de los codificadores aislados. No es posible reproducir estos valores con los ficheros publicados, ya que faltan las cabezas, los estados de entrada y los objetivos del banco de pruebas.

## Requisitos de hardware

- Inferencia completamente en CPU: la dependencia declarada es NumPy, sin necesidad de GPU.
- VRAM estimada: 0 GB (no requiere aceleración gráfica).
- GPU recomendadas: no aplica; el cálculo es aritmética de n-gramas y operaciones vectoriales.
- Tamaño en disco: el repositorio ocupa 0,0 GB según Hugging Face, con dos ficheros safetensors de 2,44 millones y 640 mil parámetros respectivamente.
- Opciones de despliegue: ejecución directa con `python encode.py` o importando `encode` desde Python; no hay integración con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponible (depende de la longitud de la cadena y del hardware CPU; la documentación no publica cifras).

## Comparativa con modelos similares

No disponible: no se describen modelos comparables en la información proporcionada, y los codificadores de n-gramas de propósito interno no tienen una referencia estándar publicada. A modo orientativo, técnicas clásicas como hashing trick o HashingVectorizer de scikit-learn comparten la idea de mapear n-gramas de carácter a vectores de dimensión fija, pero no hay datos comparativos de esta campaña.

## Limitaciones y advertencias

- Los dos codificadores permanecieron en su inicialización (semilla 0): no se ha realizado entrenamiento sobre texto, por lo que sus representaciones no son vectores semánticos aprendidos.
- Los vectores de `B_distilled` y `C_hash_mlp` no viven en un espacio común aprendido; mezclarlos o compararlos directamente no es significativo.
- Las cabezas de clasificación que producían los resultados históricos no están en el repositorio, de modo que los hitos de la campaña scale50k no son reproducibles con estos ficheros.
- La procedencia completa de los textos asociados a la campaña no está documentada: el autor indica que localizó 9 911 filas de B en cuatro ficheros locales, 19 986 filas de C en el fichero generalista y atribuye las 19 983 restantes a generación sintética D, sin manifiesto de procedencia.
- La licencia del modelo no está disponible; la Licencia MIT adjunta cubre el código fuente y no incluye textos del corpus ni derechos sobre fuentes aguas arriba, lo que limita su uso comercial.
- El alcance lingüístico se declara en francés e inglés, aunque al operar sobre n-gramas de carácter su comportamiento con otros idiomas no está documentado.
- No hay soporte para generación, razonamiento, tool calling ni agentes; cualquier intento de usarlo como modelo de lenguaje no es aplicable.
- Al ser un artefacto experimental con 0 descargas y 0 likes en Hugging Face, no hay evidencia externa de uso en producción ni de mantenimiento a largo plazo.
- Las etiquetas think no aparecen mencionadas en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypneum-lab/kiki-flow-scale50k-encoders
- Repositorio de investigación (constructores de los codificadores): https://github.com/hypneum-lab/kiki-flow-research/tree/b520de9b3859c1be4d1f88dcc36570919ae3c82a/kiki_flow_core/track3_deploy/encoders
- Script de la campaña (sweep.py): https://github.com/hypneum-lab/kiki-flow-research/blob/b520de9b3859c1be4d1f88dcc36570919ae3c82a/kiki_flow_core/track3_deploy/sweep.py
