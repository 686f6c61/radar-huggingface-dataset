# HanzuRana/wattwise-patchtst-household-energy

## Resumen

Wattwise-PatchTST-Household-Energy es un modelo de predicción de series temporales basado en la arquitectura PatchTST (Nie et al., ICLR 2023), desarrollado por el usuario HanzuRana. Su objetivo es predecir el consumo eléctrico residencial (`Global_active_power`, en kW) con un horizonte de 24 horas a partir de una ventana multivariante de 48 horas de histórico, utilizando las 7 variables eléctricas del dataset UCI Individual Household Electric Power Consumption.

El modelo tiene un tamaño muy reducido (26.208 parámetros, 115,2 KB serializados), lo que lo hace apto para inferencia en CPU con una latencia mediana de 0,611 ms por muestra. Emplea normalización de instancia reversible (RevIN) para mitigar el cambio de distribución típico del consumo doméstico, parcheado de subseries solapadas (longitud 8, stride 4, 11 tokens) y un encoder Transformer de 2 capas y 4 cabezas con independencia de canal que predice las 24 horas futuras en paralelo.

Es relevante porque demuestra que un modelo Transformer de escala mínima puede ofrecer predicciones multi-horizonte en un problema real de gestión energética doméstica, con licencia MIT y despliegue trivial en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchTST (Transformer encoder con RevIN, parcheado solapado y independencia de canal) |
| Parametros totales | 26.208 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 48 horas de lookback multivariante (7 variables); horizonte de salida de 24 horas |
| Tipos de cuantizacion | No disponible (solo pesos PyTorch en precisión original) |
| Idiomas soportados | No aplica (modelo numérico de series temporales) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (tamaño serializado 115,2 KB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PatchTST propuesta por Nie et al. (ICLR 2023): normalización de instancia reversible (RevIN) para compensar el desplazamiento de distribución en series residenciales, división de la serie en parches solapados de longitud 8 con stride 4 (lo que produce 11 tokens por canal a partir de la ventana de 48 horas), y un encoder Transformer de 2 capas y 4 cabezas de atención con independencia de canal. La salida es un tensor `[batch_size, 24]` con las 24 horas futuras de `Global_active_power` estandarizado, que se invierte mediante la media y escala del canal 0 almacenadas en `scaler.json`.

El entrenamiento se realizó sobre el dataset UCI Individual Household Electric Power Consumption, usando las 7 variables eléctricas del dataset (`Global_active_power`, `Global_reactive_power`, `Voltage`, `Global_intensity`, `Sub_metering_1`, `Sub_metering_2`, `Sub_metering_3`). La evaluación se hizo sobre un split cronológico de test con 5.153 ventanas. No se dispone de información sobre número de tokens de entrenamiento, composición detallada del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Predicción de series temporales multivariantes con horizonte de 24 horas y ventana de entrada de 48 horas.
- Modelado conjunto de 7 variables eléctricas domésticas (potencia activa y reactiva, voltaje, intensidad y tres submedidas).
- Inferencia en paralelo de todo el horizonte de predicción (no autorregresiva).
- Normalización reversible de instancia para robustez frente a cambios de distribución.
- Ejecución en CPU con latencia sub-milisegundo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a este tipo de modelo).

## Casos de uso

- Predicción de consumo eléctrico doméstico a 24 horas: el modelo recibe 48 horas de histórico de las 7 variables y devuelve las 24 horas siguientes de `Global_active_power` en kW, útil para sistemas de gestión energética del hogar (HEMS) que programan cargas en franjas de menor consumo previsto.
- Programación de electrodomésticos y carga de vehículo eléctrico: con la predicción horaria de potencia activa, un controlador puede decidir cuándo encender cargas diferibles para minimizar coste o picos de demanda.
- Detección de anomalías en consumo: comparando la predicción del modelo con la medición real, las desviaciones sostenidas pueden señalar averías, consumos fantasma o manipulaciones del contador.
- Integración en sistemas de respuesta a la demanda: el modelo permite anticipar picos locales y activar políticas de reducción de carga con 24 horas de antelación.
- Dimensionamiento y simulación de microrredes domésticas: sirve como componente de simulación para evaluar el impacto de baterías, paneles fotovoltaicos o tarifas dinámicas sobre el perfil de consumo previsto.
- Investigación y benchmarking de forecasting: al ser un modelo pequeño, reproducible y con licencia MIT, es útil como línea base para comparar arquitecturas de series temporales en el dataset UCI Household Power sin requerir GPU.
- Despliegue en dispositivos edge: con 115,2 KB de pesos y 0,611 ms de latencia mediana en CPU, puede ejecutarse en gateways domésticos o Raspberry Pi para predicción local sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split cronológico de test (5.153 ventanas):

| Metrica | Valor |
|---|---|
| RMSE (kW) | 0,5978 |
| MAE (kW) | 0,4257 |
| MAPE (%) | 57,75 |
| MSE normalizado | 0,4162 |
| MAE normalizado | 0,4595 |
| R² | 0,2651 |
| Parametros | 26.208 |
| Tamano serializado | 115,2 KB |
| Latencia mediana en CPU | 0,611 ms / muestra |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (115,2 KB serializados); el consumo real depende del tamaño de batch y de las activaciones intermedias, pero es despreciable en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier modelo consumer (RTX 3060, RTX 4090, etc.) o profesional (A100, H100) ejecuta la inferencia sin cuello de botella.
- Cabe en cualquier GPU consumer y en dispositivos embebidos (Raspberry Pi, gateways IoT).
- Opciones de despliegue: inferencia directa con PyTorch; exportación a TorchScript u ONNX para producción; no se ha publicado integración con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: latencia mediana de 0,611 ms por muestra en CPU según la model card. El throughput no está publicado, pero con esa latencia base es del orden de miles de muestras por segundo en CPU.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. Como referencia arquitectónica, PatchTST (Nie et al., ICLR 2023) es la base de este modelo; alternativas típicas en forecasting de series temporales como DLinear, Informer, Autoformer o TimesNet no aparecen evaluadas en la model card.

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wattwise-PatchTST-Household-Energy | 26.208 | 48 h lookback / 24 h horizonte | MIT | Hugging Face (HanzuRana) |
| PatchTST (referencia original) | No disponible | Configurable | No disponible | Paper ICLR 2023 |
| Alternativas (DLinear, Informer, Autoformer, TimesNet) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- R² de 0,2651 en el split de test: el poder explicativo es limitado y la varianza no explicada es alta, lo que indica que las predicciones deben tratarse como orientativas y no como valores exactos.
- MAPE del 57,75%: el error porcentual es elevado, especialmente en horas de bajo consumo donde pequeños errores absolutos inflan el porcentaje.
- Entrenado exclusivamente sobre el dataset UCI Individual Household Electric Power Consumption (un único hogar francés); la generalización a otros hogares, países o patrones de consumo no está validada.
- No se ha publicado información sobre sesgos, composición del dataset de entrenamiento ni validación fuera de distribución.
- El modelo solo predice `Global_active_power`; el resto de variables se usan únicamente como entrada.
- Licencia MIT: permite uso comercial, modificación y redistribución sin restricciones relevantes, manteniendo el aviso de copyright.
- No dispone de mecanismos de calibración de incertidumbre ni de intervalos de predicción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento activo.

## Enlaces

- Hugging Face: https://huggingface.co/HanzuRana/wattwise-patchtst-household-energy
- Paper de referencia PatchTST: Nie, Y., Nguyen, N. H., Sinthong, P., & Kalagnanam, J. (2023). A Time Series is Worth 64 Words: Long-Term Forecasting with Transformers. ICLR 2023.
- Dataset UCI Individual Household Electric Power Consumption: https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption
