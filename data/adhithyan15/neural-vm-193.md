# adhithyan15/neural-vm-193

## Resumen

neural-vm-193 es un regresor afín de una entrada y una salida publicado por adhithyan15 dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`. Su objetivo no es el procesamiento de lenguaje natural, sino aproximar una función sintética conocida (`y = 2.375 * x + (-0.375)`) a partir de un único escalar numérico finito `x`, devolviendo una estimación escalar `ŷ`. Los pesos contienen únicamente dos coeficientes numéricos en formato F64 SafeTensors.

El modelo se ha entrenado con 200 actualizaciones SGD (learning rate 0.05) sobre filas sintéticas ordenadas, alcanzando un MAE de 3,2592512e-11 en cuatro entradas de validación sintéticas frente a un MAE de 2,375 de la línea base constante. Es relevante ahora solo como pieza de verificación numérica y de reproducibilidad de un pipeline de entrenamiento con grafo escalar, no como modelo de propósito general. No hay integración con Transformers, ni tokenizador, ni capacidades de texto, visión o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (una entrada, una salida); grafo de entrenamiento Neural VM |
| Parametros totales | 2 coeficientes numericos (peso y sesgo); el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; admite hasta 64 entradas escalares finitas por invocacion |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en F64 SafeTensors |
| Idiomas soportados | No disponibles (el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín de dos parametros, `ŷ = weight * x + bias`, ejecutado sobre las interfaces publicas de Neural VM. El grafo escalar de entrenamiento se compila y se crean el estado de parametros y el del optimizador; despues se envian las filas de entrenamiento en el orden exacto del dataset con un ID de secuencia fijo y un cursor de muestra base cero. Cada paso evalua la prediccion previa a la actualizacion y el error cuadratico, acumula gradientes y aplica una actualizacion SGD. Se realizaron 200 actualizaciones con learning rate 0.05.

La reproducibilidad se verifico restaurando el checkpoint del paso 124 y reproduciendo las filas restantes hasta obtener el mismo estado serializado final; la salida congelada del forward de la VM coincidio con el calculo escalar con un error absoluto inferior a 1e-12. Ecuacion generadora: `y = 2.375 * x + (-0.375)`. Ecuacion aprendida: `ŷ = 2.3750000000086664 * x + (-0.3749999999674075)`. No hay RLHF, DPO ni datos en lenguaje natural.

## Capacidades

- Regresion escalar sintetica de una entrada y una salida sobre enteros o reales finitos.
- Prediccion por lotes de hasta 64 escalares finitos en una sola invocacion.
- Ejecucion reproducible con cursor de muestra y checkpoint deterministas.
- Verificacion numerica de implementaciones de Neural VM (comparacion forward frente a aritmetica escalar con tolerancia de 1e-12).
- Carga de pesos F64 SafeTensors y prediccion mediante aritmetica escalar directa en el script de ejemplo.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision, audio, thinking mode ni capacidades multilingues.

## Casos de uso

- Pruebas de humo de un pipeline Neural VM: ejecutar `predict.py` con valores como `-1.5 0.5 1.5` y comprobar que las salidas coinciden con `2.375 * x - 0.375` dentro de tolerancia, validando la ruta de carga de SafeTensors F64.
- Verificacion de determinismo de entrenamiento: reproducir los 200 pasos SGD con lr 0.05 y comparar el hash del checkpoint nativo y el de pesos, tal como hace la model card al restaurar el paso 124.
- Comprobacion de wrappers de otros lenguajes: portar las APIs de grafo, entrenamiento y estado preservando el contrato de cursor de muestra y checkpoint, y contrastar el resultado contra la referencia Python 3.12.
- Validacion de precision numerica: usar el MAE de 3,2592512e-11 sobre las cuatro filas de validacion como umbral de regresion en integracion continua de una libreria de grafos computacionales.
- Comparacion frente a linea base trivial: contrastar un MAE de ~3e-11 con el MAE de 2,375 de un predictor constante (media de entrenamiento) para confirmar que el optimizador aprende la pendiente y no solo el sesgo.
- Empaquetado de referencia de bajo coste: servir el modelo como ejemplo minimo de carga de safetensors y calculo aritmetico en un taller o documentacion de la suite, dado que el repo ocupa 0,0 GB y no requiere GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de la model card son de validacion sintetica:

| Metrica | Valor |
|---|---|
| MAE en validacion (4 entradas sinteticas) | 3,2592512e-11 |
| MAE de la linea base constante (media de entrenamiento) | 2,375 |
| Error absoluto del forward congelado frente a calculo escalar | < 1e-12 |
| Ecuacion generadora | y = 2.375 * x + (-0.375) |
| Ecuacion aprendida | y_hat = 2.3750000000086664 * x + (-0.3749999999674075) |

## Requisitos de hardware

- Inferencia solo en CPU: el modelo consta de dos coeficientes F64 y no necesita GPU.
- VRAM estimada: practicamente nula; el repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna; cualquier CPU sirve.
- Cabe en cualquier GPU consumer y tambien en entornos sin GPU.
- Despliegue: script `predict.py` con Python 3.12 y dependencias fijadas en `requirements.txt`; no hay integracion con vLLM, llama.cpp, Ollama ni TGI (Transformers sin probar).
- Latencia y throughput: no disponibles; el coste dominante es el arranque del interprete y la carga del fichero SafeTensors, no el calculo.
- El alcance del recuento de parametros del repositorio no esta verificado, por lo que no debe inferirse tamano de pesos ni VRAM a partir de el.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables dentro de la suite Neural VM ni referencias externas con las que contrastar parametros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- Solo admite escalares numericos finitos; cualquier otra entrada (texto, tensores, valores no finitos) queda fuera del contrato.
- No se ha medido el rendimiento en despliegue ni la transferencia a observaciones reales; la utilidad demostrada se limita al objetivo sintetico.
- Riesgo de alucinacion no aplica en su sentido habitual, pero el modelo extrapola de forma lineal sin acotar el dominio de validez.
- Limite operativo de 64 entradas escalares finitas por invocacion en el script de ejemplo.
- Sin idiomas ni tokenizador; no es apto para tareas de NLP, codigo, vision o agentes.
- Sin evaluacion de robustez numerica fuera del rango de entrenamiento ni con valores muy grandes o muy pequenos.
- El autor no ha fijado fecha de actualizacion posterior a la creacion (2026-12-31) ni ha publicado resultados de benchmarks o de latencia.
- La licencia MIT permite uso comercial, pero se debe conservar la atribucion y el texto de `LICENSE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-193
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-193/tree/aa4bc1e4c3bf61313cf5c395b1acd1690ef7ce3c
- Repositorio fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
