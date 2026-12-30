# adhithyan15/neural-vm-120

## Resumen

neural-vm-120 es un regresor afín sintético de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una función objetivo conocida dentro de la batería de pruebas Neural Graph VM del repositorio coding-adventures. El modelo acepta un escalar numérico finito x y devuelve una estimación escalar finita ŷ.

La ecuación generadora es y = 0,625 · x + (-1,125) y la ecuación aprendida es ŷ = 0,6250000271273345 · x + (-1,1249998490185436), es decir, dos coeficientes numéricos en formato F64 SafeTensors. Su relevancia es de verificación de infraestructura, no de aplicación general: sirve para comprobar que un runtime de Neural VM reproduce el grafo de entrenamiento, el estado del optimizador, el cursor de muestras y los checkpoints de forma determinista.

El modelo se distribuye con licencia MIT, ocupa 0,0 GB en el repositorio y no tiene descargas ni likes registrados en el momento de la consulta. La model card indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín (y = w · x + b) ejecutado sobre una máquina virtual Neural Graph VM; la model card describe el grafo escalar compilado, sin capas transformer |
| Parámetros totales | Dos coeficientes numéricos (peso y sesgo); el recuento del campo de parámetros de Hugging Face no está verificado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; admitida como máximo de 64 entradas escalares finitas por ejecución |
| Tipos de cuantización | No disponible; los pesos se almacenan en F64 (coma flotante de doble precisión) |
| Idiomas soportados | No aplica (modelo numérico) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín de un solo término, implementado como grafo escalar dentro de la interfaz Neural VM. El entrenamiento se ejecutó en Python 3.12: se compiló el grafo de entrenamiento escalar, se crearon el estado de parámetros y el estado del optimizador y se recorrieron las filas ordenadas del dataset con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con una tasa de aprendizaje de 0,035.

El proceso se validó restaurando el checkpoint del paso 113 y repitiendo las mismas filas restantes, lo que reprodujo el estado final serializado de la VM. La salida en modo forward congelado coincidió con un cálculo escalar con un error absoluto menor que 1e-12. Sobre 4 entradas de validación sintéticas, el MAE fue de 1,50981457e-07, frente a un MAE de 0,625 para la línea base constante equivalente a la media de entrenamiento. La model card señala que estas ejecuciones se hicieron únicamente con Python 3.12 y que otros wrappers de lenguaje quedaron fuera de la evaluación.

## Capacidades

- Regresión escalar sintética: dado un escalar finito x, devuelve el escalar finito ŷ = w · x + b con los coeficientes aprendidos.
- Entrada por lotes: admite hasta 64 entradas escalares finitas en una misma ejecución.
- Verificación determinista: la salida congelada de la VM coincide con el cálculo escalar en menos de 1e-12 de error absoluto.
- Reproducibilidad de checkpoints: replica exactamente el estado final al restaurar el paso 113 y reejecutar las filas restantes.
- Ejecución con aritmética directa: el ejemplo oficial carga los SafeTensors F64 y calcula la predicción con aritmética escalar, sin dependencia del pipeline de Transformers.
- Sin capacidades de generación de texto, código, matemáticas simbólicas, visión, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Pruebas de regresión numérica de un runtime Neural VM: este modelo sirve como referencia conocida (y = 0,625x − 1,125) para comprobar que un wrapper de lenguaje expone correctamente las APIs de grafo, entrenamiento y estado.
- Validación de checkpoints y reanudación de entrenamiento: restaurar el paso 113 y reejecutar las filas restantes permite verificar que el serializado de parámetros, el estado del optimizador y el cursor de muestras producen el mismo estado final.
- Comprobación de precisión de SafeTensors en F64: se carga el fichero con los dos coeficientes y se compara la salida con un cálculo escalar en coma flotante de doble precisión para medir degradaciones de precisión en la carga y deserialización.
- Test de integración de pipelines de datos sintéticos: el dataset emparejado incluye el calendario exacto de entrenamiento y las filas de validación, lo que permite alimentar frameworks de orquestación y comprobar que respetan el orden de muestras.
- Sanity check de errores de gradiente: al ser un problema cuadrático de dos parámetros, el gradiente y el error cuadrático son analíticamente conocidos; sirve para comprobar acumulación de gradientes y actualizaciones SGD en un framework nuevo.
- Ejercicio didáctico de wrappers multi-lenguaje: la model card describe el contrato mínimo (grafo, entrenamiento, estado, cursor de muestras y checkpoint) que cualquier otro lenguaje debe satisfacer.
- Comprobación de la instrumentación de inferencia: dada la coincidencia por debajo de 1e-12 con el cálculo escalar, el modelo se usa como oráculo para comparar implementaciones de forward de un runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

| Métrica | neural-vm-120 | Línea base (media constante de entrenamiento) |
|---|---|---|
| MAE de validación (4 entradas sintéticas) | 1,50981457e-07 | 0,625 |
| Error absoluto máximo frente a cálculo escalar en forward congelado | < 1e-12 | No aplica |

## Requisitos de hardware

- No disponible estimación de VRAM: el repositorio ocupa 0,0 GB y los pesos son dos escalares F64; en la práctica se ejecuta enteramente en CPU con memoria despreciable.
- La model card no hacer recomendaciones de GPU; no es necesaria ninguna GPU dedicada (A100, H100 ni RTX 4090) para la inferencia.
- No aplica el soporte de Ollama, llama.cpp, vLLM ni TGI: el pipeline no está definido y la integración con Transformers no está probada.
- Despliegue en Python 3.12 con la dependencia fijada en requirements.txt y ejecución mediante `python -I -B predict.py -1.5 0.5 1.5`.
- Latencia y throughput no medidos; la model card indica que el rendimiento en despliegue no se ha evaluado.
- Se admite un máximo de 64 entradas escalares finitas por ejecución.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables de la misma categoría de regresores sintéticos de este autor ni de la suite Neural Graph VM.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-120 | 2 coeficientes F64 | hasta 64 escalares por ejecución | MAE de validación 1,50981457e-07 | MIT | Hugging Face, repositorio de 0,0 GB |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo procesa escalares numéricos finitos; no admite texto ni entradas discretas y no es un modelo de lenguaje ni se integra con pipelines de Transformers.
- La model card fija un límite práctico de 64 entradas escalares finitas por ejecución; no se documenta el comportamiento con entradas más grandes ni con valores no finitos.
- No se ha medido el rendimiento en despliegue ni la transferencia a observaciones reales; el modelo aproxima una función sintética, no datos del mundo real.
- Todos los resultados de validación proceden de 4 entradas sintéticas, por lo que la evidencia estadística es mínima.
- La superficie de error frente al cálculo escalar es menor que 1e-12 en F64; no hay evaluación en F32, F16 o cuantizaciones enteras.
- El entrenamiento y la reproducción se validaron solo con Python 3.12; otros wrappers de lenguaje no fueron evaluados.
- La licencia MIT permite uso comercial, siempre que se conserve el aviso de copyright y la atribución; consulte el fichero LICENSE del repositorio.
- No se documenta sesgo: la entrada es numérica y la función es lineal, por lo que no hay comportamiento idiomático o demográfico que evaluar.
- El recuento de parámetros que muestra la ficha de Hugging Face no está verificado y no debe utilizarse para inferir tamaño de pesos ni consumo de VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-120
- Dataset emparejado (calendario de entrenamiento y filas de validación): https://huggingface.co/datasets/adhithyan15/neural-vm-120/tree/c05f8c7d92f437121d7758642e6c91907e1a6e98
- Código fuente (coding-adventures, rev 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Paper: no disponible
- Blog o demo: no disponible
