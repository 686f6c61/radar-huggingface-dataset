# aira-holding/Fluxa-30K

## Resumen

Fluxa-30K es un modelo fundacional de series temporales desarrollado por aira-holding, disenado especificamente para ser tan pequeno que pueda ejecutarse dentro de una FPGA. Con solo 29.984 parametros, es un pronosticador probabilistico que predice los cuantiles 0,1, 0,5 y 0,9 a 64 pasos de horizonte a partir de 256 pasos de contexto. Su propuesta de valor es radical: llevar inferencia de un modelo fundacional a hardware embebido de bajo consumo, sin DSP y con un motor tensorial secuencial que convive con un nucleo RISC-V en un chip Cologne Chip GateMate CCGM1A1.

La arquitectura es un patch transformer de 2 bloques, anchura 32, 2 cabezas de atencion, MLP de 64 y tamano de parche 16. Se entrena desde cero sobre series sinteticas y 17 datasets publicos del corpus Chronos, con un pipeline de cuatro etapas que incluye entrenamiento en coma flotante, ajuste de rango y cuantizacion consciente (QAT) al formato `B3W6A11` (pesos de 6 bits, activaciones de 11 bits). El resultado es un modelo que cabe en 5.757 celdas logicas y 34 de 64 mitades de RAM del FPGA, con un motor de 120 instrucciones que ejecuta la inferencia en 149 ms a 14 MHz.

Es relevante ahora porque demuestra que el paradigma de modelos fundacionales de series temporales puede comprimirse hasta el extremo TinyML sin abandonar la formulacion probabilistica por cuantiles. Frente a alternativas como Chronos o TimesFM, que requieren GPU, Fluxa-30K apunta a despliegues en sensores, PLCs y sistemas de control donde el consumo y la latencia determinista son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Patch transformer, 2 bloques, anchura 32, 2 cabezas, MLP 64, patch size 16 |
| Parametros totales | 29.984 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 pasos |
| Horizonte de prediccion | 64 pasos |
| Tipos de cuantizacion | QAT a `B3W6A11` (6 bits pesos, 11 bits activaciones); pesos float disponibles |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | HDF5 de Keras (`.weights.h5`): `qat.weights.h5` y `float.weights.h5` |
| Libreria | Keras |
| Pipeline | time-series-forecasting |
| Dataset de entrenamiento | autogluon/chronos_datasets (17 datasets) + series sinteticas |
| Salida | Cuantiles 0,1 / 0,5 / 0,9 |

## Arquitectura y entrenamiento

Fluxa-30K es un patch transformer compacto: divide la serie de entrada en parches de 16 pasos, los proyecta a una anchura de 32 dimensiones y procesa la secuencia con 2 bloques transformer de 2 cabezas y MLP de 64. La cabeza de salida produce tres cuantiles por paso de horizonte, entrenados con perdida pinball sobre la verdad de referencia (sin profesor, es decir, sin destilacion de un modelo mayor). El modelo no usa mecanismos exoticos como atencion lineal o SSM; la innovacion esta en la compresion extrema y en el flujo de cuantizacion.

El entrenamiento consta de cuatro etapas de 1.000 pasos por epoca con batch 256: (A) preentrenamiento en coma flotante solo con 3 millones de ventanas sinteticas (kernels de proceso gaussiano, tendencia y estacionalidad, ARMA, cambios de regimen, picos, recuentos intermitentes y un proceso de primer orden con retardo), 40 epocas a lr 2e-3; (B) mezcla de 80 % corpus real (17 datasets Chronos, 153 millones de pasos, ponderados por raiz cuadrada del tamano) y 20 % sintetico, 40 epocas a lr 1e-3; (C) ajuste de rango con `range_clip` para que las salidas de bloque saturen como el modelo de punto fijo, 15 epocas a lr 5e-4; (D) QAT al formato `B3W6A11`, 20 epocas a lr 1e-5, conservando la epoca con mejor perdida de validacion. El motor FPGA se compila a 120 instrucciones y ejecuta en 2.087.155 ciclos (149 ms a 14 MHz), con 16 bits de RAM de datos y bit-exactitud verificada contra el RTL en Verilator.

## Capacidades

- Pronostico probabilistico de series temporales: predice cuantiles 0,1, 0,5 y 0,9 a 64 pasos de horizonte.
- Contexto de 256 pasos con escalado automatico identico al de entrenamiento.
- Inferencia zero-shot sobre series no vistas, sin reentrenamiento.
- Ejecucion en FPGA (Cologne Chip GateMate CCGM1A1) como motor tensorial secuencial junto a un nucleo RISC-V.
- Inferencia en Python via Keras con pesos QAT o float.
- Modelo bit-exacto entre simulador de instrucciones y RTL Verilog.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo puramente numerico de series temporales.

## Casos de uso

- Monitorizacion industrial en PLC: el modelo cabe en una FPGA de 20.480 celdas logicas y puede ejecutar pronosticos de 64 pasos en 149 ms junto al controlador RISC-V, habilitando mantenimiento predictivo sin conexion a la nube.
- Sensores de bajo consumo: con 29.984 parametros y 6 bits de pesos, se integra en nodos TinyML que predicen demanda, caudal o temperatura localmente y solo transmiten los cuantiles.
- Prediccion de consumo electrico: entrenado sobre ERCOT y electricidad australiana, es adecuado para pronosticar carga de red a corto plazo en dispositivos de borde.
- Gestion de recursos hidricos: el dataset Saugeen river flow en evaluacion lo hace util para predecir caudales en estaciones remotas con hardware embebido.
- Aforo de peatones y movilidad: evaluado sobre Melbourne pedestrian counts y Uber pickups, sirve para pronosticar ocupacion en infraestructuras con computo local.
- Calidad del aire: con KDD Cup 2018 en el conjunto de evaluacion, puede desplegarse en estaciones de sensores para anticipar episodios de contaminacion.
- Prototipado rapido en Python: la API `fluxa.zeroshot.student_forecaster` permite validar el modelo en un portatil antes de compilar el motor FPGA.

## Benchmarks y rendimiento

| Benchmark | Fluxa-30K |
|---|---|
| Zero-shot, 8 datasets reservados, MASE relativo a seasonal naive | 0,884 |
| Zero-shot, 8 datasets reservados, WQL relativo a seasonal naive | 0,740 |
| Chronos Benchmark II (4 datasets), MASE | 1,278 |
| Chronos Benchmark II, ratio vs seasonal naive (FPGA) | 1,06 (IC 90 %: 0,99-1,16) |

Los resultados provienen de una unica ejecucion de entrenamiento. En Benchmark II, con 5 a 111 series por dataset, diferencias de MASE de aproximadamente 0,1 estan dentro del ruido. En ese benchmark, Fluxa-30K en FPGA no supera aun a seasonal naive. Las cifras de FPGA proceden del simulador a nivel de instrucciones, bit-exacto con el RTL Verilog.

## Requisitos de hardware

- Inferencia en Python: modelo de 29.984 parametros; cabe en cualquier CPU, sin GPU necesaria.
- Pesos QAT `B3W6A11`: aproximadamente 22,5 KB teoricos (29.984 parametros x 6 bits), mas overhead de formato HDF5.
- Pesos float: aproximadamente 120 KB en float32.
- FPGA objetivo: Cologne Chip GateMate CCGM1A1 (20.480 celdas logicas, sin DSP); el motor ocupa 5.757 celdas y 34 de 64 mitades de RAM.
- Sistema en chip: RAM principal de 16 KiB y SRAM de 4 KiB junto al motor.
- Latencia: 2.087.155 ciclos, 149 ms a 14 MHz.
- Despliegue: Keras para Python; `fluxa deploy` genera el motor GateMate y el proyecto Kolibri Studio; `fluxa eval --engine` ejecuta el motor bit-exacto.
- No requiere vLLM, llama.cpp, Ollama ni TGI: no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Enfoque | Licencia | Hardware |
|---|---|---|---|---|---|
| Fluxa-30K | 29.984 | 256 / 64 | Patch transformer probabilistico, QAT | Apache-2.0 | FPGA / CPU |
| Fluxa-6K | no disponible en la informacion | no disponible | Hermano menor del mismo autor | no disponible | FPGA |
| Chronos (referencia del corpus) | no disponible en la informacion | no disponible | Modelo fundacional de series temporales | no disponible | GPU |
| Seasonal naive | 0 | no aplica | Baseline estadistico | no aplica | cualquiera |

La comparacion cuantitativa con Chronos o TimesFM no esta disponible en la informacion proporcionada; solo se aporta el ratio frente a seasonal naive en los benchmarks citados.

## Limitaciones y advertencias

- En Chronos Benchmark II el modelo no supera a seasonal naive (ratio 1,06, IC 90 % 0,99-1,16); su ventaja se limita a los 8 datasets reservados del primer conjunto.
- Los resultados provienen de una unica ejecucion de entrenamiento; la variabilidad entre semillas no esta caracterizada.
- Contexto fijo de 256 pasos y horizonte fijo de 64 pasos; no admite ventanas arbitrarias sin reescalado.
- Entrenado sobre 17 datasets del corpus Chronos mas series sinteticas; puede degradarse en dominios alejados de esa distribucion.
- Solo salida por cuantiles (0,1, 0,5, 0,9); no ofrece densidad completa ni intervalos configurables.
- El motor FPGA se ha validado en simulador bit-exacto, no se documentan despliegues fisicos a gran escala en la informacion disponible.
- Licencia Apache-2.0 para pesos y codigo; el corpus de preentrenamiento tiene su propia licencia en autogluon/chronos_datasets, que debe verificarse para uso comercial.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni razonamiento simbolico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aira-holding/Fluxa-30K
- Hermano menor: https://huggingface.co/aira-holding/Fluxa-6K
- Codigo de entrenamiento, evaluacion y despliegue: https://github.com/makoeppel/fluxa
- QAT, compilador de motor y RTL: https://github.com/fastmachinelearning/qkerasV3
- Despliegue FPGA e IPs: https://github.com/makoeppel/kolibri-studio
- Corpus de preentrenamiento: https://huggingface.co/datasets/autogluon/chronos_datasets
