# aira-holding/Fluxa-6K

## Resumen

Fluxa-6K es un modelo fundacional de series temporales desarrollado por aira-holding, diseñado específicamente para ser tan pequeño que pueda ejecutarse dentro de una FPGA. Con solo 6.000 parámetros, es un predictor probabilístico que estima los cuantiles 0,1, 0,5 y 0,9 a 64 pasos de horizonte a partir de 256 pasos de contexto. Está preentrenado desde cero sobre series sintéticas y 17 conjuntos de datos públicos, y se ejecuta íntegramente dentro de una Cologne Chip GateMate CCGM1A1 (20.480 celdas lógicas, sin DSP) como motor tensorial secuencial junto a un núcleo soft RISC-V.

El modelo emplea una arquitectura de patch transformer con un único bloque, anchura 16, 2 cabezas de atención, MLP de 32 y tamaño de parche 16. Su interés radica en demostrar que un modelo fundacional de forecasting puede caber en hardware reconfigurable de bajo coste, con un motor de 69 instrucciones que ejecuta la inferencia en 403.978 ciclos (29 ms a 14 MHz) y consume 5.633 celdas según Yosys, ocupando 26 de las 64 mitades de RAM disponibles.

La relevancia actual de Fluxa-6K está en la intersección entre TinyML, forecasting probabilístico y entrenamiento consciente de cuantización (QAT). Frente a modelos fundacionales de series temporales de cientos de millones de parámetros, Fluxa-6K demuestra que es viable obtener predicciones probabilísticas útiles con un presupuesto de parámetros extremadamente reducido y un formato numérico de 6 bits en pesos y 7 bits en activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Patch transformer, 1 bloque, anchura 16, 2 cabezas, MLP 32, tamano de parche 16 |
| Parametros totales | 6.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 pasos |
| Horizonte de prediccion | 64 pasos |
| Salida | Cuantiles 0,1, 0,5 y 0,9 |
| Tipos de cuantizacion | QAT con preset `B3W6` (pesos de 6 bits, activaciones de 7 bits); tambien pesos en coma flotante |
| Idiomas soportados | No disponible (modelo de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | HDF5 (`qat.weights.h5`, `float.weights.h5`); configuracion en `config.json` |
| Libreria | Keras |
| Pipeline | time-series-forecasting |
| Motor FPGA | 69 instrucciones, 403.978 ciclos (29 ms a 14 MHz) |
| Recursos del motor (Yosys) | 5.633 celdas, 26 de 64 mitades de RAM |
| Hardware objetivo | Cologne Chip GateMate CCGM1A1 (20.480 celdas logicas, sin DSP) |

## Arquitectura y entrenamiento

Fluxa-6K es un patch transformer de un solo bloque. Las series de entrada se dividen en parches de 16 pasos, se proyectan a una anchura de 16 y se procesan mediante 2 cabezas de atención con un MLP de 32 unidades. La cabeza de salida produce tres cuantiles por paso de horizonte, lo que convierte al modelo en un predictor probabilístico en lugar de un regresor puntual. El modelo sigue la arquitectura de patch transformer de Timestral (Mistral) pero no contiene ninguno de sus pesos ni salidas.

El entrenamiento consta de cuatro etapas con lote de 256 y pérdida pinball sobre la verdad de referencia, sin profesor. La etapa A (`A_synthetic`) entrena en coma flotante solo con ventanas sintéticas: 3 millones de ventanas generadas con kernels de proceso gaussiano, tendencia y estacionalidad, ARMA, cambios de régimen, picos, recuentos intermitentes y un proceso de primer orden con retardo, durante 40.000 pasos. La etapa B (`B_real`) mezcla un 80 % de corpus real (17 conjuntos de datos de Chronos, 153 millones de pasos temporales, ponderados por la raíz cuadrada de su tamaño) con un 20 % sintético, durante 40.000 pasos. La etapa C (`C_range_matched`) aplica `range_clip` para que las salidas del bloque saturen como el modelo de punto fijo, 15.000 pasos con tasa de aprendizaje 5e-4. La etapa D (`D_qat`) aplica entrenamiento consciente de cuantización al formato `B3W6`, 20.000 pasos con tasa de aprendizaje 1e-4. La reproducción completa requiere aproximadamente 1-2 horas en la CPU de un portátil.

## Capacidades

- Predicción probabilística de series temporales: genera los cuantiles 0,1, 0,5 y 0,9 a 64 pasos de horizonte.
- Forecasting zero-shot sobre series no vistas durante el preentrenamiento, usando los últimos 256 pasos como contexto.
- Manejo de patrones diversos: tendencia, estacionalidad, procesos ARMA, cambios de régimen, picos, recuentos intermitentes y procesos con retardo.
- Ejecución en FPGA: motor tensorial secuencial de 69 instrucciones que corre junto a un núcleo soft RISC-V.
- Inferencia cuantizada bit-exacta respecto al RTL en Verilog (validada con Verilator).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo especializado exclusivamente en series temporales.

## Casos de uso

- Monitorización de calidad del aire: el modelo puede predecir los cuantiles de contaminantes a 64 pasos de horizonte a partir de 256 pasos de contexto, integrándose en sensores desplegados en campo donde el consumo energético es crítico.
- Predicción de afluencia peatonal: con datos de conteo de peatones (como el conjunto de Melbourne), Fluxa-6K estima la mediana y los intervalos de confianza para planificación de recursos en espacios públicos.
- Gestión de tipos de cambio: el modelo puede generar intervalos de predicción probabilísticos para pares de divisas, útil en sistemas de alerta temprana embebidos en hardware de bajo consumo.
- Previsión de retiradas de efectivo en cajeros: usando datos tipo NN5, el modelo permite planificar la recarga de cajeros con intervalos de incertidumbre, desplegable en FPGA dentro de la propia infraestructura del cajero.
- Predicción de carga en la red eléctrica: con datos de ERCOT, el modelo genera cuantiles de demanda a 64 pasos, adecuado para sistemas de control embebidos en subestaciones.
- Caudal de ríos y alerta de inundaciones: usando datos como los de Saugeen, el modelo puede predecir caudales con intervalos de confianza en estaciones de monitorización remotas alimentadas por energía solar.
- Demanda de electricidad en Australia: predicción probabilística de consumo eléctrico para gestión de microrredes con hardware de bajo coste.
- Predicción de recogidas de Uber: estimación de demanda por zona con cuantiles, integrable en sistemas de planificación de flota en tiempo real.

## Benchmarks y rendimiento

| Benchmark | Fluxa-6K |
|---|---|
| Zero-shot, 8 conjuntos de datos retenidos, MASE relativo vs naive estacional | 0,976 |
| Zero-shot, 8 conjuntos de datos retenidos, WQL relativo vs naive estacional | 0,841 |
| Chronos Benchmark II (4 conjuntos de datos), MASE | 1,431 |

Los resultados zero-shot se calculan sobre 8 conjuntos de datos retenidos (calidad del aire de KDD Cup 2018, conteo de peatones de Melbourne, tipos de cambio, retiradas de cajeros NN5, carga de red ERCOT, electricidad australiana, caudal del río Saugeen y recogidas de Uber), puntuando las últimas 5 ventanas no solapadas de 64 pasos con 256 pasos de contexto, como media geométrica sobre conjuntos de datos. El Chronos Benchmark II sigue el protocolo de Ansari et al. (TMLR 2024) sobre los cuatro conjuntos de datos de Benchmark II fuera del corpus de preentrenamiento, con bootstrap sobre series.

Limitaciones de estas cifras: provienen de una única ejecución de entrenamiento. Benchmark II tiene entre 5 y 111 series por conjunto de datos, por lo que diferencias de MASE de aproximadamente 0,1 están dentro del ruido. Todos los números de FPGA provienen del simulador a nivel de instrucciones del motor, que es bit-exacto con el RTL en Verilog (Verilator).

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable en GPU; el modelo tiene 6.000 parámetros (del orden de decenas de kilobytes en el formato cuantizado `B3W6`).
- GPU recomendadas: no requiere GPU; el entrenamiento se reproduce en 1-2 horas en la CPU de un portátil.
- Cabe en GPU de consumo: sí, con enorme holgura; también cabe en microcontroladores y en la FPGA objetivo.
- FPGA objetivo: Cologne Chip GateMate CCGM1A1 (20.480 celdas lógicas, sin DSP), donde el motor ocupa 5.633 celdas y 26 de 64 mitades de RAM.
- Opciones de despliegue: Keras (Python) para inferencia en CPU/GPU; motor FPGA generado con `python -m fluxa deploy`; proyecto de Kolibri Studio para despliegue en FPGA e IPs; QKeras para el flujo de cuantización.
- Latencia: 403.978 ciclos por inferencia, equivalentes a 29 ms a 14 MHz en la FPGA objetivo.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | MASE Benchmark II | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluxa-6K | 6.000 | 256 / 64 pasos | 1,431 | Apache-2.0 | Hugging Face, codigo en GitHub |
| Fluxa-30K | no disponible (hermano mayor) | no disponible | no disponible | no disponible | Hugging Face (aira-holding/Fluxa-30K) |
| Chronos (referencia) | cientos de millones (no disponible en la informacion) | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con Fluxa-30K, el hermano mayor del mismo autor, del que no se detallan parametros, contexto ni resultados en la model card. No se dispone de datos de benchmarks de otros modelos fundacionales de series temporales en la informacion disponible para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus de preentrenamiento mezcla conjuntos de datos con licencias CC BY 4.0, MIT, Apache-2.0, CC0 y otros sin licencia declarada; es responsabilidad del usuario verificar cada conjunto para su caso de uso.
- Riesgo de alucinacion: como todo modelo probabilístico, puede generar predicciones poco realistas ante series con patrones muy distintos a los del entrenamiento (por ejemplo, series con estacionalidades múltiples complejas o cambios estructurales abruptos).
- Limitaciones de contexto: la ventana de contexto es de solo 256 pasos y el horizonte de 64 pasos; series con dependencias de mayor alcance no se capturan.
- Limitaciones de idioma: no aplica, es un modelo de series temporales, no procesa texto.
- Restricciones de licencia: los pesos y el codigo son Apache-2.0, pero el corpus de preentrenamiento incluye conjuntos sin licencia declarada; conviene revisarlos antes de un uso comercial.
- Caveat de produccion: los resultados de benchmarks provienen de una única ejecución de entrenamiento y los de Benchmark II tienen pocas series por conjunto, por lo que diferencias de MASE de ~0,1 son ruido.
- Los números de FPGA provienen de un simulador a nivel de instrucciones bit-exacto con el RTL, no de mediciones en silicio.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso esta acotado exclusivamente a forecasting de series temporales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aira-holding/Fluxa-6K
- Modelo hermano Fluxa-30K: https://huggingface.co/aira-holding/Fluxa-30K
- Codigo de entrenamiento, evaluacion y despliegue: https://github.com/makoeppel/fluxa
- Modelo, QAT, compilador del motor y RTL: https://github.com/fastmachinelearning/qkerasV3
- Despliegue en FPGA e IPs via Kolibri Studio: https://github.com/makoeppel/kolibri-studio/
- Conjunto de datos de preentrenamiento: https://huggingface.co/datasets/autogluon/chronos_datasets
