# MeteoSwiss/Varda-single-1.0

## Resumen

Varda-single-1.0 es un sistema de predicción meteorológica determinista basado en aprendizaje automático, desarrollado por MeteoSwiss (la Oficina Federal de Meteorología y Climatología de Suiza). Genera predicciones regionales horarias sobre una malla de 1 km de resolución que cubre Suiza y su entorno, junto con predicciones globales a 31 km, complementando los sistemas operativos de predicción numérica del tiempo ICON-CH1/CH2-EPS. El modelo está construido con Anemoi, el marco de código abierto para predicción meteorológica basada en datos co-desarrollado por ECMWF y diversos servicios meteorológicos nacionales europeos.

Técnicamente, Varda-single-1.0 no es un modelo de lenguaje, sino un modelo de grafos (pipeline `graph-ml`) formado por dos modelos independientes de tipo Graph Transformer con arquitectura encoder-processor-decoder, que operan sobre una malla estirada: un pronosticador autorregresivo a 6 horas y un downscaler temporal horario. Esta separación en dos etapas permite obtener resolución horaria sin que el error se acumule seis veces más rápido durante una predicción de 120 horas.

El modelo es relevante porque demuestra predicción meteorológica determinista a escala kilométrica sobre topografía alpina compleja, un dominio especialmente difícil para los sistemas basados en datos. El repositorio ocupa 4,4 GB y los pesos se publican bajo licencia CC BY 4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Transformer encoder-processor-decoder sobre malla estirada (global 31 km / regional 1 km) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de predicción de hasta 120 h en pasos de 6 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y model card) |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | checkpoint de PyTorch (`varda-forecaster-det-sgm/model.ckpt`) |

## Arquitectura y entrenamiento

Varda-single-1.0 se compone de dos modelos Graph Transformer entrenados de forma independiente. El primero es un pronosticador autorregresivo a 6 horas que predice el estado atmosférico en pasos de 6 horas. El segundo es un downscaler temporal horario que reconstruye los cinco estados intermedios entre dos pronósticos consecutivos de 6 horas, más un sexto paso para gestionar correctamente diagnósticos acumulados como la precipitación. Ambos operan sobre una malla estirada que refina una malla global de 31 km hasta 1 km sobre Suiza y la región circundante.

El diseño en dos etapas responde a un compromiso explícito entre resolución temporal y acumulación de error: un modelo autorregresivo que operase directamente a pasos horarios acumularía errores seis veces más rápido a lo largo de una predicción de 120 horas, mientras que el downscaler temporal, condicionado por ambos extremos de cada ventana de 6 horas, no propaga el error hacia delante. En diciembre de 2026 se sustituyó el checkpoint del pronosticador por una versión cuya etapa de ajuste fino operativo se entrena solo con 2024, dejando 2025 fuera del entrenamiento; la arquitectura, entradas y salidas no cambian. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Predicción meteorológica determinista regional horaria a 1 km de resolución sobre Suiza y la región alpina circundante.
- Predicción global a 31 km de resolución como salida complementaria.
- Pronóstico a medio plazo con ventana de hasta 120 horas en pasos de 6 horas (ICON-CH2-EPS) y hasta +33 horas en la comparación operativa a 1 km (ICON-CH1-EPS).
- Downscaling temporal: reconstrucción de estados horarios intermedios entre pronósticos de 6 horas.
- Generación de diagnósticos acumulados (por ejemplo, precipitación) mediante el sexto paso del downscaler.
- Variables de superficie y atmosféricas: la model card ilustra temperatura a 2 m y velocidad del viento a 10 m, aunque no se lista el conjunto completo de variables.
- Ejecución reproducible mediante `anemoi-inference`, con recuperación de condiciones iniciales desde las plataformas de datos abiertos de MeteoSwiss y ECMWF.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje; es un modelo de grafos para predicción numérica.

## Casos de uso

- Predicción operativa regional de alta resolución: el modelo genera pronósticos horarios a 1 km sobre topografía alpina compleja, un escenario donde los modelos globales interpolados pierden detalle; sirve como complemento a ICON-CH1/CH2-EPS en la cadena operativa de MeteoSwiss.
- Downscaling temporal de pronósticos: a partir de salidas a 6 horas, el downscaler reconstruye los estados horarios intermedios, útil para aplicaciones que requieren resolución horaria sin ejecutar un modelo autorregresivo horario.
- Predicción de precipitación acumulada: el sexto paso del downscaler permite generar diagnósticos acumulados correctamente, aplicable a avisos de lluvia intensa y gestión de recursos hídricos.
- Investigación en predicción basada en datos: al estar construido sobre Anemoi y publicarse con licencia CC BY 4.0, sirve como base reproducible para experimentos académicos sobre modelos de grafos aplicados a meteorología.
- Evaluación comparativa de sistemas NWP: el notebook incluido permite ejecutar el modelo y comparar la salida contra ICON-CH1, lo que facilita la verificación contra baselines operativos.
- Docencia y prototipado en plataformas alojadas: el flujo documentado para Kaggle (GPU T4 ×2) y Colab (A100) permite ejecutar una predicción completa en unos 20 minutos, adecuado para demostraciones y formación.
- Aplicaciones energéticas y de viento: la salida de velocidad del viento a 10 m y temperatura a 2 m a 1 km puede alimentar modelos aguas abajo de demanda energética o producción eólica regional.

## Benchmarks y rendimiento

Varda-single-1.0 se verificó durante un año (abril de 2025 – marzo de 2026) contra los análisis operativos de MeteoSwiss (KENDA-CH1) y las observaciones de superficie de SwissMetNet, comparándose con ICON-CH1-EPS (1 km, hasta +33 h) y ICON-CH2-EPS (2 km, hasta +120 h). La model card referencia una tarjeta de puntuación (`publication_scorecard.png`), pero los valores numéricos concretos no están incluidos en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 GB de memoria de GPU.
- RAM de sistema: unos 14 GB por dispositivo GPU.
- GPU recomendadas: A100 (requerida en Colab, ya que la T4 gratuita de 16 GB se queda sin memoria); en Kaggle se documenta una configuración con GPU T4 ×2.
- Cabe en GPU de consumo: no con la configuración documentada; una T4 de 16 GB no es suficiente. No se dispone de datos sobre cuantizaciones que redujesen el requisito.
- Opciones de despliegue: `anemoi-inference` (ECMWF) sobre el marco Anemoi; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: una ejecución completa de extremo a extremo, incluyendo instalación de dependencias y descarga de condiciones iniciales, tarda unos 20 minutos según la model card. No se detalla el tiempo de inferencia puro.
- Requiere acceso a internet para instalar dependencias y obtener las condiciones iniciales desde las plataformas de datos abiertos de MeteoSwiss y ECMWF.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Varda-single-1.0 | Graph Transformer (Anemoi) | 1 km regional / 31 km global | hasta 120 h (6 h) | CC BY 4.0 | Pesos en Hugging Face |
| ICON-CH1-EPS | NWP numérico operativo | 1 km | hasta +33 h | no disponible | Operativo en MeteoSwiss |
| ICON-CH2-EPS | NWP numérico operativo | 2 km | hasta +120 h | no disponible | Operativo en MeteoSwiss |

La comparación con ICON-CH1-EPS e ICON-CH2-EPS es la que establece la propia model card como baseline operativo. No se dispone de información sobre otros modelos de grafos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un modelo determinista: no genera incertidumbre ni ensembles, a diferencia de los sistemas EPS con los que se compara.
- El dominio regional está limitado a Suiza y su entorno; fuera de esa región solo ofrece la malla global de 31 km.
- El pronosticador autorregresivo acumula error con el horizonte de predicción; el diseño en dos etapas lo mitiga, pero no lo elimina.
- La verificación se realizó sobre un único año (abril de 2025 – marzo de 2026) contra análisis y estaciones suizas; el rendimiento fuera de ese periodo o región no está documentado.
- El ajuste fino operativo del checkpoint actualizado se entrena solo con 2024, lo que puede afectar a la generalización a años posteriores.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de predicciones físicamente inconsistentes en situaciones extremas no representadas en el entrenamiento.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar el paper y a MeteoSwiss.
- Los requisitos de hardware (unos 30 GB de VRAM) limitan el despliegue a GPU de gama alta o plataformas alojadas de pago.
- La información disponible no detalla sesgos conocidos, composición del dataset de entrenamiento ni el conjunto completo de variables predichas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MeteoSwiss/Varda-single-1.0
- Paper (arXiv): https://arxiv.org/abs/2610.01835
- Framework Anemoi: https://anemoi.readthedocs.io/
- Anemoi en GitHub (inferencia): https://github.com/ecmwf/anemoi-inference
- Notebook de ejemplo: https://huggingface.co/MeteoSwiss/Varda-single-1.0.ipynb
- Ejecución en Kaggle: https://www.kaggle.com/notebooks/new?accelerator=nvidiaTeslaT4&src=https://huggingface.co/MeteoSwiss/Varda-single-1.0.ipynb
- Ejecución en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/MeteoSwiss/Varda-single-1.0.ipynb
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- MeteoSwiss: https://www.meteoswiss.admin.ch/
