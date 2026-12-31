# adhithyan15/neural-vm-190

## Resumen

`neural-vm-190` es un modelo de regresión afín univariante publicado por el usuario `adhithyan15` en Hugging Face. No es un modelo de lenguaje: se trata de un artefacto con dos coeficientes numéricos (`peso` y `sesgo`) entrenado para aproximar una función sintética conocida, `y = 2.375 * x - 1.125`, dentro de una suite de pruebas denominada `coding-adventures` Neural Graph VM.

El objetivo declarado por el autor es servir como comprobación de estrés de regresión numérica y de regresión sintética: verifica que un flujo de entrenamiento basado en una máquina virtual numérica (Neural VM) compila el grafo, itera las filas del dataset en orden exacto, aplica descenso de gradiente estocástico y serializa el estado de forma reproducible. Es relevante únicamente como caso de prueba de infraestructura y reproducibilidad, no como componente de producto.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero valoraciones en el momento de la consulta. Los pesos se almacenan en `safetensors` en precisión F64, y la integración con la librería `transformers` está explícitamente sin probar. No hay idiomas, arquitectura de red neuronal ni contexto declarados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo afín univariante de una entrada y una salida (`y = weight * x + bias`); no es un transformer ni una red neuronal profunda |
| Parametros totales | dos coeficientes numéricos (peso y sesgo); el recuento de parámetros del Hub figura sin verificar y no debe inferirse |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; el modelo recibe escalares finitos, no secuencias, con un máximo de 64 entradas por ejecución en el script de ejemplo |
| Tipos de cuantizacion | no disponible; los pesos se publican en F64 sin variantes cuantizadas |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (F64) |

Otros datos de la ficha del Hub: ID `adhithyan15/neural-vm-190`, etiquetas `neural-vm`, `synthetic`, `regression`, `region:us`; pipeline no disponible; creado el 31 de diciembre de 2026 a las 09:25 UTC y actualizado el mismo día dos segundos más tarde.

## Arquitectura y entrenamiento

La «arquitectura» es una transformación afín escalar: el modelo toma un escalar finito `x` y devuelve una estimación escalar `ŷ` mediante `ŷ = peso * x + sesgo`. La ecuación generadora del dataset es `y = 2.375 * x + (-1.125)` y la ecuación aprendida serializada es `ŷ = 2.375000000000001 * x + (-1.1249999999999982)`, es decir, los dos coeficientes se recuperan con error de redondeo en coma flotante. No hay capas, mecanismos de atención, tokenizador ni embeddings implicados.

El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se crearon el parámetro y el estado del optimizador, y se enviaron las filas de entrenamiento del dataset en su orden exacto con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD; se realizaron 200 actualizaciones con tasa de aprendizaje 0,065. El autor documenta una prueba de reproducibilidad: restaurar el checkpoint en el paso 73 y reproducir las filas restantes llevó al mismo estado final serializado de la VM, y la salida forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas de validación sintéticas el MAE fue 1,66533454e-15, frente a un MAE de 2,375 para la línea base constante basada en la media de entrenamiento. `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión fuente, el hash de los pesos y el hash del checkpoint nativo. El autor advierte que otros wrappers de lenguaje distintos de Python 3.12 no se evaluaron.

## Capacidades

- Regresión numérica escalar de una sola variable: estimación de `ŷ` para entradas `x` finitas.
- Aproximación exacta (hasta error de coma flotante) de la función sintética `y = 2.375 * x - 1.125`.
- Verificación de regresión numérica en pipelines de prueba: comprobación de que una implementación de Neural VM reproduce un estado serializado.
- Carga mediante el script `predict.py` con hasta 64 entradas escalares finitas por ejecución, que devuelve el ID del modelo y predicciones en JSON.
- Restauración de checkpoints y reproducción determinista de los 200 pasos de SGD documentados.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, uso de agentes, capacidades multilingües ni razonamiento en varios pasos.

## Casos de uso

- Pruebas de regresión numérica en CI: ejecutar `predict.py` con entradas fijas y comparar las salidas JSON con `2.375 * x - 1.125` para detectar alteraciones accidentales en wrappers o en la serialización de SafeTensors.
- Validación de una implementación propia de Neural VM: cualquier wrapper que exponga grafos, entrenamiento y estado equivalentes puede reproducir el entrenamiento y contrastar que el checkpoint del paso 73 conduce al estado final publicado.
- Comprobación de determinismo de datos y cursores: el dataset emparejado contiene el orden exacto de entrenamiento y las filas de validación, de modo que un ejecutor puede verificar que respeta el cursor de muestras basado en cero y el identificador de secuencia fijo.
- Test de tolerancia en coma flotante: el MAE de 1,66533454e-15 sobre 4 entradas de validación sirve como umbral de referencia para tests que exijan alineación en F64 con error absoluto menor que 1e-12.
- Demostración educativa de descenso de gradiente estocástico: con dos coeficientes, 200 actualizaciones y tasa 0,065, el artefacto ilustra convergencia y error cuadrático sin ruido de arquitecturas profundas.
- Integración mínima en Python: cargar los pesos F64 y aplicar la aritmética escalar directamente, útil para probar dependencias fijadas, entornos Python 3.12 y formatos `safetensors` antes de escalar a modelos mayores.
- Referencia de línea base trivial: el MAE de 2,375 de la predicción constante sirve como control negativo al comparar otros modelos de la misma suite sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas del entrenamiento sintético:

| Metrica | Valor |
|---|---|
| MAE en 4 entradas de validación sintéticas | 1,66533454e-15 |
| MAE de la línea base constante (media de entrenamiento) | 2,375 |
| Discrepancia máxima del forward congelado frente al cálculo escalar | 1e-12 (error absoluto) |
| Actualizaciones SGD | 200 |
| Tasa de aprendizaje | 0,065 |
| Checkpoint de reproducibilidad | paso 73 |
| Coeficiente aprendido (peso) | 2,375000000000001 |
| Coeficiente aprendido (sesgo) | -1,1249999999999982 |

El autor indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no han sido medidos.

## Requisitos de hardware

- VRAM estimada: despreciable. Los pesos son dos escalares en F64 (16 bytes); el cómputo es aritmética escalar en CPU.
- GPU recomendadas: no disponibles ni necesarias. El artefacto se ejecuta en Python 3.12 estándar con la dependencia fijada del repositorio.
- GPU de consumo: el modelo cabe en cualquier máquina con Python, y también en cualquier GPU de consumo, aunque no hay razón de rendimiento para usar una.
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI, dado que no hay pipeline de texto ni tokenizador. El despliegue documentado es `python -I -B predict.py` con el script y `requirements.txt` del repositorio.
- Latencia y throughput: no disponibles como cifras publicadas; por tamaño y operación, cada predicción es una multiplicación y una suma escalar.
- Restricción operativa: el script de ejemplo admite como máximo 64 entradas escalares finitas por ejecución.

## Comparativa con modelos similares

No es posible establecer una comparativa con modelos de lenguaje o de visión porque el artefacto no pertenece a esas categorías. El único punto de referencia publicado es la línea base constante del propio autor.

| Modelo | Metodo | Parametros | MAE (validacion sintetica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adhithyan15/neural-vm-190 | regresion afin escalar | dos coeficientes | 1,66533454e-15 | MIT | Hugging Face |
| Linea base constante (media de entrenamiento) | prediccion constante | un coeficiente | 2,375 | no disponible | definida en la model card |

Otros comparables en la misma categoría de regresión escalar: no disponible.

## Limitaciones y advertencias

- Sesgos: no se documenta ninguno; el artefacto se ajusta a una función sintética, por lo que cualquier sesgo se limita al rango y a la distribución del dataset sintético emparejado.
- Riesgo de alucinación: no aplica en sentido generativo; fuera del dominio sintético devolverá una extrapolación lineal, no un error.
- Dominio limitado: solo es válido para entradas escalares finitas y para aproximar la función `y = 2.375 * x - 1.125`; no se ha medido su transferencia a observaciones reales.
- Idiomas y contexto: no procede; no existe tokenización, ventana de contexto ni soporte multilingüe.
- Restricciones de licencia: MIT, que permite uso comercial, con obligación de atribución; el README remite a `LICENSE` para la atribución.
- Integración con `transformers`: no probada; no asumir compatibilidad con `AutoModel`, pipelines ni servidores de inferencia de texto.
- Wrappers de otros lenguajes: fuera de la evaluación, que solo cubrió Python 3.12; el autor indica que la reproducibilidad depende de preservar el contrato numérico, de cursor de muestras y de checkpoint.
- Recuento de parámetros del Hub: aparece sin verificar; no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.
- Uso en producción: el autor declaró sin medir el rendimiento en despliegue; el artefacto no ha de tratarse como componente productivo ni como modelo evaluado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-190
- Dataset emparejado (orden exacto de entrenamiento y filas de validación): https://huggingface.co/datasets/adhithyan15/neural-vm-190/tree/1bea127dfc9c0487614cbd755b0ba2fc3372e14a
- Código fuente (`coding-adventures`, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Licencia y atribución: disponible en el archivo `LICENSE` referenciado por el autor, no publicado como URL independiente en la información disponible
- Demo o paper: no disponible
