# adhithyan15/neural-vm-187

## Resumen

neural-vm-187 es un modelo mínimo de regresión afín univariante publicado por el usuario adhithyan15 bajo el identificador `adhithyan15/neural-vm-187`. No es un modelo de lenguaje ni una red neuronal profunda en el sentido habitual: implementa un regresor escalar `ŷ = 2.125 * x + 0.625` que aproxima una función sintética conocida (`y = 2.125 * x + 0.625`) dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`. Su propósito es servir como banco de pruebas para la maquinaria de grafos, entrenamiento y serialización de un VM neuronal, no para tareas de generación.

El modelo recibe un único escalar numérico finito `x` y devuelve un escalar finito `ŷ`. El repositorio pesa 0,0 GB y sus pesos contienen únicamente dos coeficientes numéricos en formato F64 SafeTensors. Se entrenó con 200 actualizaciones SGD (learning rate 0,08) sobre filas sintéticas ordenadas, con validación mediante reproducción exacta del estado del VM desde el paso 145.

Es relevante únicamente como referencia didáctica y de verificación numérica: el autor advierte explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido. La licencia MIT permite reutilizarlo libremente como fixture de tests.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar univariante (grafo Neural VM con dos parámetros: peso y sesgo) |
| Parametros totales | 2 coeficientes numéricos (no verificado; no se infiere de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada escalar única; hasta 64 escalares por invocación del script) |
| Tipos de cuantizacion | No disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (F64) |
| Entrada | 1 escalar finito `x` |
| Salida | 1 escalar finito `ŷ` |
| Ecuacion generadora | `y = 2.125 * x + 0.625` |
| Ecuacion aprendida | `ŷ = 2.125 * x + 0.6249999999999998` |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín de una entrada y una salida: `ŷ = weight * x + bias`, con dos coeficientes entrenables. El entrenamiento se ejecutó desde Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se crearon los estado de parámetros y optimizador y se enviaron las filas ordenadas exactas del dataset con un ID de secuencia fijo y cursor de muestra basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD; se realizaron 200 actualizaciones con learning rate 0,08.

La validación incluyó restaurar el checkpoint en el paso 145 y reproducir las filas restantes, obteniendo el mismo estado serializado final del VM. La salida del forward congelado coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación, el MAE fue 1,11022302e-16, frente a un MAE de 2,125 para la línea base de la media constante de entrenamiento.

## Capacidades

- Regresion lineal escalar sobre entradas numericas finitas: aproxima `y = 2.125 * x + 0.625`.
- Invocacion por lotes de hasta 64 escalares finitos mediante el script `predict.py`, que devuelve el ID del modelo y predicciones en JSON.
- Verificacion numerica de contratos de checkpoint y reproducibilidad bit a bit del estado del VM.
- Carga desde F64 SafeTensors mediante el ejemplo de Python 3.12 incluido.
- No dispone de generacion de texto, razonamiento, codigo, matematicas simbolicas, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling ni uso como agente.
- No hay modo de pensamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Fixture de pruebas de regresion numerica: usar el par de coeficientes conocidos para comprobar que la serializacion F64 y la recarga reproducen exactamente `weight` y `bias` dentro de 1e-12, como hace la validacion del propio autor.
- Validacion de infraestructura Neural VM: ejecutar `predict.py -1.5 0.5 1.5` en CI y comparar la salida JSON con la ecuacion esperada para detectar regresiones en la capa de carga de SafeTensors.
- Prueba de contrato de checkpoints: restaurar un estado intermedio, reproducir las filas restantes del dataset emparejado y verificar que el estado final coincide con el serializado, tal y como se describe en la model card.
- Tutorial didactico de entrenamiento SGD: reproducir las 200 actualizaciones con learning rate 0,08 sobre el dataset ordenado para ilustrar acumulacion de gradientes y actualizacion de parametros en un grafo minimo.
- Linea base trivial en experimentos sinteticos: emplear el MAE de 1,11022302e-16 frente al baseline de media constante (MAE 2,125) como referencia al evaluar regresores mas complejos sobre el mismo objetivo.
- Comprobacion de entradas invalidas: alimentar escalares no finitos o lotes superiores a 64 para verificar que el script y los wrappers rechazan correctamente entradas fuera de contrato.
- Banco de pruebas multilenguaje del contrato de VM: implementar wrappers equivalentes en otros lenguajes que expongan grafos, entrenamiento y estado con el mismo contrato numerico y de cursor de muestra, segun sugiere el autor.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| MAE en 4 entradas sinteticas de validacion | 1,11022302e-16 | Baseline de media constante: MAE 2,125 |
| Error absoluto del forward congelado frente al calculo escalar | Hasta 1e-12 | Calculo directo `weight * x + bias` |
| Reproducibilidad del checkpoint | Exacta al restaurar el paso 145 y reproducir las filas restantes | Estado serializado final del VM |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no resultan aplicables a un regresor escalar.

## Requisitos de hardware

- No se ha medido VRAM de inferencia; el modelo se compone de dos coeficientes F64 y el ejemplo de la model card usa aritmetica escalar directa en Python, por lo que la huella en memoria es despreciable.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere aceleracion especifica.
- El autor no recomienda GPU concretas ni documenta despliegue con vLLM, llama.cpp, Ollama o TGI; indica que la integracion con Transformers no esta probada.
- Metodo de despliegue documentado: Python 3.12 con `requirements.txt` y `python -I -B predict.py`, cargando pesos F64 SafeTensors.
- Latencia y throughput estimados: no disponibles; al tratarse de una operacion aritmetica escalar, el coste dominante es el arranque del interprete y la carga del fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-187 | 2 coeficientes (no verificado) | No aplica (1 escalar; lotes de hasta 64) | MAE 1,11022302e-16 en 4 entradas sinteticas | MIT | Hugging Face (0 descargas, 0 likes) |
| Regresor de minimos cuadrados clasico sobre `y = 2.125x + 0.625` | 2 coeficientes | No aplica | Error de redondeo F64 | Segun implementacion | scikit-learn / NumPy |
| Baseline de media constante del dataset de entrenamiento | 1 coeficiente | No aplica | MAE 2,125 | No aplica | Trivial |
| Modelos de lenguaje de la misma cuenta (`adhithyan15`) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables publicados con la misma finalidad exacta (fixture de la suite Neural Graph VM); las alternativas de la tabla son funcionalmente equivalentes pero no modelos entrenados con ese contrato.

## Limitaciones y advertencias

- Alcance muy restringido: solo modela una funcion afín sintetica de una variable; no generaliza a otras funciones ni a tareas de lenguaje.
- Transferencia a datos reales no medida, segun el propio autor; el rendimiento en despliegue y sobre observaciones reales queda sin evaluar.
- Validacion con solo 4 entradas sinteticas y 200 actualizaciones SGD: las metricas no constituyen una evaluacion estadisticamente solida.
- Entradas fuera de contrato: solo se aceptan escalares finitos y como maximo 64 por invocacion; no se documenta el comportamiento ante NaN, infinitos o tipos no numericos.
- Integracion con Transformers no probada; el autor indica que el ejemplo usa aritmetica escalar directa.
- Wrappers en lenguajes distintos de Python 3.12 fuera de la evaluacion realizada.
- Recuento de parametros sin verificar segun la informacion proporcionada; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Repositorio sin descargas ni likes y sin datos de idioma o pipeline; disponibilidad y mantenimiento futuros no garantizados.
- Licencia MIT: permite uso comercial, modificacion y redistribucion siempre que se conserve el aviso de copyright y atribucion (ver `LICENSE`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-187
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-187/tree/d02e2375385c4a398da2bfcf8c9097aa9cf6b85c
- Codigo fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
