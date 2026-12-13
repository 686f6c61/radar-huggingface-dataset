# John-Amal/cirrus-serving-5625

## Resumen

Cirrus serving bundle (identificador `John-Amal/cirrus-serving-5625`) es un paquete de inferencia publicado por el desarrollador John-Amal que contiene un modelo TorchScript de predicción probabilística de precipitación junto con las estadísticas de normalización y los umbrales de excedencia necesarios para servirlo. No se trata de un modelo de lenguaje, sino de un modelo meteorológico especializado que transforma dos pasos temporales de campos ERA5 normalizados en los parámetros de una distribución gamma desplazada y censurada por celda de rejilla.

El modelo resuelve el problema de la predicción probabilística de precipitación: en lugar de emitir un valor puntual, devuelve los parámetros de una distribución `Y = max(0, Gamma(shape, scale) + shift)`, de la que se derivan de forma cerrada la precipitación esperada, las probabilidades de excedencia y cuantiles arbitrarios. Esto lo hace útil para alertas meteorológicas y gestión de riesgos asociados a eventos extremos, terreno en el que las predicciones deterministas son insuficientes.

El bundle se distribuye con licencia MIT, ocupa aproximadamente 0,1 GB e incluye los pesos en formato TorchScript (`.pt`) y ONNX (`.onnx`), además de ficheros JSON con estadísticas por canal calculadas sobre los años de entrenamiento 1979-2014 y umbrales por celda definidos en el percentil 98 de los pasos de 6 horas. Los datos de entrenamiento proceden de ERA5 a través de WeatherBench 2, e incluyen información modificada del Copernicus Climate Change Service (1979-2022).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de predicción meteorológica; cabecera sobre un encoder MAE, `cirrus-mae-5625`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de dos pasos temporales de campos ERA5) |
| Tipos de cuantizacion | No disponible (se distribuye en TorchScript y ONNX en precisión original) |
| Idiomas soportados | No aplica (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | TorchScript (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del predictor. Se sabe que las cabezas de predicción se entrenaron sobre el encoder `cirrus-mae-5625`, un modelo de autoencoder enmascarado (MAE) aplicado a campos meteorológicos. La salida del sistema no es un campo de precipitación directo, sino los parámetros de una distribución gamma desplazada y censurada por celda de rejilla, lo que convierte al modelo en un predictor probabilístico con salida paramétrica.

El entrenamiento utilizó ERA5 a través de WeatherBench 2, con estadísticas de normalización por canal calculadas sobre los años 1979-2014 y umbrales de excedencia por celda fijados en el 2 % de los pasos de 6 horas (equivalente al percentil 98). La función de pérdida parece estar relacionada con el threshold-weighted CRPS (twCRPS) en el percentil 90, a juzgar por el nombre del artefacto `twcrps_p90.pt`. No se especifican en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (poco probable en un modelo de este tipo).

Una innovación destacable es el empaquetado de las estadísticas de normalización y los umbrales junto con los pesos: el autor advierte que usar estadísticas distintas a las del entrenamiento produce resultados plausibles pero incorrectos sin lanzar error, por lo que el bundle viaja como unidad autocontenida.

## Capacidades

- Predicción probabilística de precipitación por celda de rejilla a partir de dos pasos temporales de campos ERA5 normalizados.
- Emisión de parámetros de una distribución gamma desplazada y censurada (`shape`, `scale`, `shift`), de los que se derivan de forma cerrada la media, las probabilidades de excedencia y cuantiles arbitrarios.
- Cálculo de probabilidades de superación de umbrales por celda, calibrados al percentil 98 de los pasos de 6 horas.
- Inferencia en dos runtimes: TorchScript nativo y ONNX para entornos sin PyTorch.
- Verificación de equivalencia bit a bit entre el TorchScript y el modelo PyTorch original, según indica el autor.
- Servicio de inferencia integrado mediante el comando `cirrus serve --arm twcrps_p90`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Alertas de precipitación extrema: el modelo permite calcular la probabilidad de que la precipitación en una celda supere un umbral crítico, lo que sirve para emitir avisos con antelación en lugar de depender de una predicción determinista.
- Gestión de riesgos hidrológicos: los cuantiles de la distribución permiten dimensionar escenarios pesimistas (por ejemplo, el percentil 95 o 99) para planes de contingencia en cuencas fluviales.
- Predicción por conjuntos sin ensemble: al ser paramétrico, un único pase produce una distribución completa, lo que abarata el coste computacional frente a generar múltiples miembros de un ensemble tradicional.
- Investigación en ciencias del clima: el bundle incluye las estadísticas de normalización y los umbrales, de modo que un investigador puede reproducir exactamente el preprocesado del autor y comparar resultados sin ambigüedad.
- Despliegue en servicios ligeros: el formato ONNX permite integrar el modelo en infraestructuras sin PyTorch (por ejemplo, servicios en C++ o en la nube con runtime ONNX), con un tamaño de repo de 0,1 GB.
- Evaluación de modelos meteorológicos: el uso de twCRPS en el percentil 90 como criterio de entrenamiento lo hace adecuado como referencia para comparar otros predictores probabilísticos de precipitación en WeatherBench 2.
- Docencia y prototipado: el servicio `cirrus serve` y la API desplegada en Render permiten probar el modelo sin montar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el predictor se entrenó con twCRPS en el percentil 90 y que el TorchScript es bit-idéntico al modelo PyTorch original, pero no incluye tablas comparativas con otros modelos ni métricas numéricas de error.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 0,1 GB, lo que sugiere que el modelo completo cabe holgadamente en cualquier GPU consumer, pero no se especifica la VRAM de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del artefacto, cualquier GPU con al menos unos pocos GB de memoria debería ser suficiente.
- GPU consumer: probablemente sí, dado el tamaño del bundle, aunque no se confirma en la model card.
- Opciones de despliegue: TorchScript con PyTorch, ONNX Runtime, y el servicio propio `cirrus serve` del repositorio GitHub del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de predicción probabilística de precipitación (por ejemplo, variantes de GraphCast, Pangu-Weather o modelos de downscaling estadístico), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes. Cualquier uso fuera de la predicción numérica de precipitación es inadecuado.
- Dependencia crítica de las estadísticas de normalización: usar estadísticas distintas a las del bundle produce resultados plausibles pero erróneos sin lanzar error, según advierte el propio autor.
- Cobertura temporal y geográfica limitada a lo que cubre ERA5/WeatherBench 2 (1979-2022 en entrenamiento), sin garantías fuera de ese régimen.
- Los umbrales de excedencia están fijados al 2 % de los pasos de 6 horas (percentil 98), lo que puede no ser adecuado para otras frecuencias temporales o regiones con regímenes de precipitación distintos.
- No se documentan sesgos específicos, pero al entrenarse con reanálisis ERA5 hereda sus limitaciones de representación de la precipitación, especialmente en zonas con escasa cobertura observacional.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones confiadas pero incorrectas si se alimenta con entradas fuera de distribución.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; además, los datos de entrenamiento contienen información modificada del Copernicus Climate Change Service, cuyos términos de atribución deben respetarse.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica una validación comunitaria prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/John-Amal/cirrus-serving-5625
- Encoder asociado: https://huggingface.co/John-Amal/cirrus-mae-5625
- Repositorio GitHub: https://github.com/John-Amal/cirrus
- Servicio en vivo: https://cirrus-3s24.onrender.com/docs
