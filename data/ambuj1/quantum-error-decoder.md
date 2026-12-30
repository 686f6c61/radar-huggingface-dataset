# ambuj1/quantum-error-decoder

## Resumen

`ambuj1/quantum-error-decoder` es un conjunto de cuatro decodificadores para correccion de errores cuanticos sobre el codigo de superficie (surface code) de distancia 5 del chip Sycamore de Google Quantum AI. Lo desarrolla el autor independiente ambuj1 dentro del proyecto frugl, un lenguaje y compilador open source orientado a entrenar modelos, y se distribuye en Hugging Face con licencia MIT.

El problema que resuelve es la decodificacion de sindromes: a partir de las mediciones reales del chip, el modelo determina si el bit logico almacenado se ha invertido. Segun la model card, acierta con un 2,89 % de error por ronda frente al 4,36 % del decodificador de referencia (matching, PyMatching) sobre 600.000 ejecuciones de entre 3 y 25 rondas, evaluadas en datos que el modelo no ha visto.

Es relevante porque demuestra que una red pequena (unos 331.000 parametros entrenados por fichero) puede superar a un decodificador clasico en datos reales de hardware cuantico, y porque la inferencia completa se ejecuta en CPU en unos 2 segundos para 1.024 ejecuciones de 9 rondas en un MacBook Air, sin GPU ni reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena que evalua ventanas de 7 rondas y combina las probabilidades mediante una suma exacta sobre combinaciones de errores (no se detalla la topologia interna) |
| Parametros totales | Aproximadamente 331.000 numeros entrenados por cada uno de los cuatro decodificadores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 7 rondas por inferencia; disenado para secuencias de 3 a 25 rondas |
| Tipos de cuantizacion | No disponible; pesos en `safetensors` sin cuantizacion documentada |
| Idiomas soportados | No aplica (entrada numerica de mediciones, no texto) |
| Licencia | MIT (codigo y decodificadores); datos de Google Quantum AI bajo CC BY 4.0 |
| Formato de pesos | safetensors (`.safetensors`) y programa frugl (`.frugl`) |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, una red neuronal pequena procesa siete rondas de mediciones consecutivas y estima la probabilidad de cada tipo de error en ese instante. Segundo, una suma exacta sobre todas las formas de combinar esos errores calcula la probabilidad de que el bit logico se haya invertido; una respuesta por encima de cero indica inversion. Todo el proceso esta implementado en un unico programa frugl legible (`decoder.frugl`).

Se distribuyen cuatro variantes segun la base de almacenamiento (X o Z) y la paridad del indice de ejecucion (`even`/`odd`), de modo que cada decodificador se entrene con la mitad de las ejecuciones y se evalue en la otra mitad. Los pesos se inicializan a partir de las tasas de error del modelo de ruido de Google, promediadas sobre las longitudes de ejecucion. El entrenamiento se realizo sobre ejecuciones del chip Sycamore de 49 qubits (distancia 5) con entre 3 y 25 rondas. No se documenta el numero exacto de tokens ni el uso de RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Decodificacion binaria de errores logicos: indica si el bit almacenado se ha invertido a partir de las mediciones de sindromes.
- Estimacion de probabilidad de error por tipo en ventanas de siete rondas.
- Funcionamiento en dos bases, X y Z, con ficheros independientes para cada una.
- Inferencia en CPU sin GPU y sin reentrenamiento.
- Generalizacion a longitudes de ejecucion de 3 a 25 rondas dentro del codigo de distancia 5.
- Ejecucion reproducible mediante la CLI de frugl (`frugl predict`) y un script `decode.py` de ejemplo.
- No soporta texto, vision, audio, tool calling ni razonamiento multi-paso: su dominio es exclusivamente la correccion de errores cuanticos.

## Casos de uso

- Decodificacion en tiempo real de sindromes de un chip superconductor: el modelo consume las mediciones por ronda y devuelve la prediccion de inversion con un coste de CPU bajo, adecuado para integrarse en el bucle de control de un experimento.
- Evaluacion comparativa de decodificadores: usar las 1.024 ejecuciones incluidas en `runs_X.safetensors` y `runs_Z.safetensors` para medir la tasa de error de un decodificador propio frente a este modelo y frente a PyMatching.
- Validacion de nuevos codigos de superficie: como el modelo trabaja sobre datos reales de distancia 5, sirve de linea base empirica al probar variantes del codigo o del modelo de ruido.
- Investigacion en decodificadores neuronales: el programa `decoder.frugl` es legible y entrenable, lo que permite modificar la red o la etapa de suma exacta y reproducir el entrenamiento con los comandos del ejemplo.
- Docencia y divulgacion: la demo web permite comparar la prediccion humana con la del modelo ronda a ronda, util para explicar sindromes y errores logicos.
- Prototipado de bajo coste en portatiles: al ejecutarse en CPU (2 segundos para 1.024 ejecuciones en un MacBook Air), permite experimentar sin acceso a GPU ni a hardware cuantico.

## Benchmarks y rendimiento

| Metrica | Matching (PyMatching) | Este decodificador |
|---|---|---|
| Error por ronda, 49 qubits (distancia 5), base X | 4,36 % | 2,89 % |
| Ejecuciones erroneas sobre 1.024 ejecuciones de 9 rondas, base X | 261 | 187 |
| Ejecuciones erroneas sobre 1.024 ejecuciones de 9 rondas, base Z | 256 | 192 |

Los datos de la primera fila corresponden a 600.000 ejecuciones de entre 3 y 25 rondas para las variantes `even`. Las respuestas de matching provienen del conjunto de datos de Google. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU y el modelo ronda los 331.000 parametros por fichero, por lo que el uso de memoria es minimo.
- GPU recomendadas: no se requiere GPU; el autor indica explicitamente que no hace falta tarjeta grafica.
- Compatibilidad con GPU de consumo: irrelevante, el modelo cabe en cualquier equipo con Python 3.
- Opciones de despliegue: CLI de frugl (`frugl predict decoder.frugl --load ... -o ...`) y el script `decode.py` incluido en el repositorio descargado.
- Latencia y throughput: aproximadamente 2 segundos para 1.024 ejecuciones de 9 rondas en un MacBook Air (CPU).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Error por ronda (distancia 5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ambuj1/quantum-error-decoder | Red neuronal + suma exacta | ~331.000 por fichero | Ventana de 7 rondas; secuencias de 3 a 25 rondas | 2,89 % | MIT | Hugging Face |
| PyMatching (matching) | Decodificador clasico de grafos | No aplica | Sin ventana fija | 4,36 % | No disponible en la informacion | Referencia incluida en los datos de Google |
| Otros decodificadores neuronales para surface code | Redes neuronales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con PyMatching es la unica documentada por el autor; no hay datos de otros decodificadores neuronales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el codigo de superficie de distancia 5 (49 qubits) del chip Sycamore y en ejecuciones de 3 a 25 rondas; no se garantiza su validez fuera de ese regimen.
- Cada fichero se entrena con la mitad de las ejecuciones (paridad par o impar); debe evaluarse siempre sobre la mitad no vista para evitar fuga de datos.
- Los datos de entrenamiento son mediciones reales del chip, por lo que el modelo hereda el modelo de ruido especifico de ese dispositivo y puede degradarse en otro hardware.
- No se documentan sesgos en el sentido habitual de modelos de lenguaje, pero si una dependencia fuerte de la calibracion del ruido de Google.
- El tamano del repositorio es de 0,0 GB y no se especifican cuantizaciones; no hay informacion sobre el comportamiento con pesos comprimidos.
- La model card esta en ingles con un estilo informal; la documentacion tecnica del entrenamiento completo esta en el repositorio de frugl, no en la propia ficha.
- La licencia MIT permite uso comercial del codigo y los decodificadores, pero los datos de Google Quantum AI estan bajo CC BY 4.0 y requieren atribucion.
- frugl es un proyecto independiente y no esta respaldado por Google; la madurez y el soporte a largo plazo del compilador son una incertidumbre para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambuj1/quantum-error-decoder
- Demo interactiva: https://ambujone.github.io/frugl/quantum.html
- Ejemplos y resultados de frugl para errores cuanticos: https://github.com/ambujone/frugl/tree/main/examples/quantum-errors
- Conjunto de datos de Google Quantum AI: https://doi.org/10.5281/zenodo.6804040
- Paper del chip (Nature, 2022): https://doi.org/10.1038/s41586-022-05434-1
