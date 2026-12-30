# adhithyan15/neural-vm-130

## Resumen
`neural-vm-130` es un modelo de regresion afín de una entrada y una salida sintetizado por el autor `adhithyan15` como prueba de estrés para la suite Neural Graph VM del proyecto `coding-adventures`. No es un modelo de lenguaje: no genera texto, codigo ni razonamiento, sino un escalar finito `ŷ` a partir de un escalar numerico finito `x`.

El modelo aproxima la ecuacion sintetica `y = 0.875 * x - 1.125`, y sus coeficientes aprendidos son `0.8750000000000007` (peso) y `-1.1249999999999984` (sesgo). El objetivo es validar la correccion numerica de un flujo de entrenamiento (grafo de entrenamiento escalar, estado de optimizador y checkpoint) dentro de la Virtual Machine del proyecto de origen, no resolver una tarea real de prediccion.

Su relevancia es metodologica: sirve como referencia reproducible de regresion numerica en coma flotante F64 (errores MAE del orden de `1e-15`) y como caso de prueba para interfaces de entrenamiento, serializacion y restauracion de checkpoints. El repositorio ocupa 0.0 GB y los recuentos de parametros o descargas son 0 en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion afín de una entrada y una salida (dos coeficientes: peso y sesgo); no es transformer ni MoE |
| Parametros totales | 2 coeficientes numericos (segun la model card: "two numeric coefficients") |
| Parametros activos | no disponible (no aplica, no es MoE) |
| Longitud de contexto | no disponible (no aplica; acepta hasta 64 escalares finitos por ejecucion) |
| Tipos de cuantizacion | no disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (F64) |

## Arquitectura y entrenamiento
La arquitectura es un modelo afín escalar equivalente a `ŷ = w * x + b`, con `w ≈ 0.875` y `b ≈ -1.125`. El autor lo describe como un "affine regressor" de una entrada y una salida pensado para la suite de pruebas Neural Graph VM (`coding-adventures`). No hay atencion, capas residuales, tokenizador ni arquitectura secuencial.

El entrenamiento se ejecuto en Python 3.12 a traves de interfaces publicas de Neural VM: se compilo el grafo escalar de entrenamiento, se creo el estado de parametros y del optimizador, y se enviaron las filas ordenadas del dataset con un ID de secuencia fijo y cursor de muestras base cero. Cada paso evalua la prediccion previa al update y el error cuadratico, acumula gradientes y aplica una actualizacion SGD. Se realizaron 200 actualizaciones con `learning_rate = 0.065`. Restaurar el checkpoint en el paso 160 y reproducir las filas restantes reprodujo el estado final serializado, y la salida frozen de la VM coincidio con el calculo escalar con un error absoluto menor que `1e-12`.

En 4 entradas de validacion sinteticas la MAE fue `1.63757896e-15`, frente a `0.875` de la linea base constante (media de entrenamiento).

## Capacidades
- Regresion numerica escalar: dado un `x` finito, devuelve `ŷ = 0.8750000000000007 * x - 1.1249999999999984`.
- Acepta hasta 64 entradas escalares finitas por llamada.
- Ejecucion en Python 3.12 con `predict.py`, que lee pesos F64 en SafeTensors y devuelve el ID del modelo y predicciones JSON.
- Aritmetica escalar directa de los dos coeficientes, sin necesidad de entorno de transformers.
- Uso previsto: comprobaciones de regresion numerica y pruebas de la VM sintetica.
- No soporta generacion de texto, codigo, matematicas simbolicas, vision ni audio.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no procesa lenguaje natural).

## Casos de uso
- Pruebas de regresion numerica en CI: el modelo sirve para verificar que una actualizacion del codigo de inferencia mantiene el error absoluto por debajo de `1e-12` respecto al calculo escalar de referencia `0.875 * x - 1.125`.
- Validacion de serializacion de pesos: cargar el SafeTensors F64 y comprobar que los coeficientes coinciden con los de la model card, util para probar pipelines de lectura de pesos.
- Reproducibilidad de entrenamiento: reejecutar las 200 actualizaciones SGD con `learning_rate = 0.065` sobre el dataset emparejado y comprobar que se obtiene el mismo checkpoint final.
- Prueba de restauracion de checkpoints: restaurar el paso 160 y reproducir las filas restantes para verificar que la VM recupera el estado serializado final.
- Test de contrato de la VM: impulsar el grafo de entrenamiento, el estado del optimizador y el cursor de muestras desde un wrapper de lenguaje (la model card indica que otras implementaciones quedan fuera de la evaluacion original).
- Verificacion de baseline de una suite: comparar las metricas de un nuevo modelo contra una referencia trivial (`MAE ≈ 1.6e-15` en validacion sintetica frente a `0.875` de la linea base constante) para descartar problemas de integracion numerica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de la familia habitual (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, porque el modelo no realiza tareas de lenguaje. Los unicos datos numericos publicados son los de regresion:

| Metrica | Valor |
|---|---|
| MAE en 4 entradas de validacion sinteticas | 1.63757896e-15 |
| MAE de linea base constante (media de entrenamiento) | 0.875 |
| Error absoluto frente a calculo escalar (salida frozen de la VM) | < 1e-12 |
| Actualizaciones de entrenamiento | 200 (SGD, learning rate 0.065) |
| Coeficiente aprendido (peso) | 0.8750000000000007 |
| Coeficiente aprendido (sesgo) | -1.1249999999999984 |

## Requisitos de hardware
- VRAM estimada: no disponible; los pesos consisten en dos coeficientes en F64 y el repositorio ocupa 0.0 GB.
- GPU recomendadas: no aplicable; la ejecucion descrita usa aritmetica escalar en Python 3.12 y no requiere GPU.
- Cabida en GPU de consumo: si, sin requisitos de aceleracion (CPU suficiente).
- Opciones de despliegue: `python -I -B predict.py -1.5 0.5 1.5` con `pip install -r requirements.txt`; no se documento integracion con vLLM, llama.cpp, Ollama ni TGI (la integracion con transformers se indica como no probada).
- Latencia y throughput estimados: no disponibles; el alcance es de hasta 64 entradas escalares por ejecucion.

## Comparativa con modelos similares
No disponible: no se han proporcionado modelos comparables en la misma categoria (regresores afines escalares de referencia para una suite de pruebas).

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al estar entrenado sobre una ecuacion sintetica, el modelo reproduce exactamente esa relacion y no representa datos reales.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero cualquier prediccion fuera del dominio numerico finito de la ecuacion no esta respaldada por la validacion descrita.
- Limitaciones de contexto o idioma: no maneja texto ni idiomas; solo entradas escalares finitas (hasta 64 por llamada).
- Restricciones de licencia: MIT, uso comercial permitido con atribucion segun el archivo `LICENSE` del repositorio.
- Caveat de produccion: la model card indica explicitamente que el rendimiento de despliegue y la transferencia a observaciones reales no han sido medidos; la integracion con transformers no esta probada; el recuento de parametros y el tamano del repo (0.0 GB) no deben usarse para inferir requisitos de VRAM; el numero de descargas y de likes es 0 en la fecha de consulta.

## Enlaces
- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-130
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-130/tree/a6eb91f891fc1024e67bf47982e5f2e9281bd308
- Codigo fuente (`coding-adventures`, revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
