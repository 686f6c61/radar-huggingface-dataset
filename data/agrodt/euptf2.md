# AgroDT/euptf2

## Resumen

EU-PTF 2 es un conjunto de modelos de bosque aleatorio (random forest) entrenados para estimar propiedades hidraulicas del suelo a partir de mediciones edafologicas mas sencillas de obtener. El repositorio, publicado por AgroDT, distribuye los parametros preentrenados de las funciones de pedotransferencia hidraulica europeas actualizadas (euptfv2) en formato NumPy, pensados para usarse con la libreria ptfkit fuera del entorno R. Los modelos originales fueron desarrollados por Brigitta Szabo, Melanie Weynants y Tobias K. D. Weber.

No es un modelo de lenguaje: no genera texto ni codigo, sino que predice variables hidraulicas del suelo (como retencion de agua y conductividad hidraulica) a partir de entradas edafologicas. Su relevancia radica en que permite ejecutar estas funciones de pedotransferencia en Python mediante ptfkit, sin depender de R, y en que las predicciones incluyen incertidumbre comunicada segun la publicacion original. El repositorio ocupa 0,5 GB y no incluye el conjunto de datos de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bosque aleatorio (random forest) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica; parametros distribuidos como arrays NumPy |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | arrays NumPy (convertidos desde la representacion original en R) |

## Arquitectura y entrenamiento

Los modelos son bosques aleatorios (random forest) que implementan las funciones de pedotransferencia hidraulica europeas actualizadas (euptfv2). Estiman propiedades hidraulicas del suelo a partir de mediciones edafologicas mas accesibles. Los parametros se han convertido desde la representacion original en R a arrays NumPy para su uso fuera de R, y estan disenados para ejecutarse con la implementacion correspondiente de ptfkit, no como predictores autonomos.

El conjunto de datos de entrenamiento original no se incluye en el repositorio. Segun la model card, las predicciones de la version euptfv2 incorporan incertidumbre comunicada en las variables predichas, conforme a la publicacion de Szabo, Weynants y Weber (2021) en *Geoscientific Model Development*. No se dispone de informacion sobre el numero de arboles, la profundidad, el numero de muestras de entrenamiento ni la composicion del dataset en la informacion proporcionada.

## Capacidades

- Estimacion de propiedades hidraulicas del suelo a partir de mediciones edafologicas basicas (funciones de pedotransferencia).
- Prediccion con incertidumbre comunicada en las variables estimadas, segun la publicacion original.
- Ejecucion en Python mediante ptfkit, sin necesidad del entorno R.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No tiene capacidades multilingues ni modo de razonamiento (no es un modelo de lenguaje).
- Uso restringido a la implementacion de ptfkit: los arrays no estan pensados como predictores independientes.

## Casos de uso

- Modelizacion hidrologica de cuencas: usar las funciones de pedotransferencia para derivar parametros hidraulicos del suelo a partir de datos edafologicos disponibles y alimentar modelos de escorrentia e infiltracion.
- Agricultura de precision: estimar la retencion de agua del suelo en parcelas a partir de mediciones basicas para planificar el riego y la gestion del agua.
- Evaluacion de riesgos de erosion y lixiviacion: obtener conductividad hidraulica y curvas de retencion para simular el movimiento de agua y solutos en el perfil del suelo.
- Estudios climaticos y de sequia: generar parametros hidraulicos del suelo a escala europea para modelos de balance hidrico y simulaciones de sequia.
- Investigacion edafologica reproducible: ejecutar las euptfv2 en Python con ptfkit para reproducir resultados de la publicacion original sin depender de R.
- Integracion en pipelines de datos geoespaciales: incorporar las predicciones en flujos de trabajo en Python que procesen datos de suelo a escala regional o continental.
- Docencia y formacion: ilustrar el uso de funciones de pedotransferencia y la propagacion de incertidumbre en la estimacion de propiedades del suelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de bosques aleatorios en arrays NumPy, la inferencia se ejecuta en CPU y la memoria depende del tamano del modelo y del lote de datos.
- GPU recomendadas: no aplica; no se requiere GPU para la inferencia.
- Cabe en cualquier equipo consumer: si, la ejecucion es en CPU y el repositorio ocupa 0,5 GB en disco.
- Opciones de despliegue: uso mediante la libreria ptfkit en Python; no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EU-PTF 2 (AgroDT/euptf2) | Bosque aleatorio (pedotransferencia) | no disponible | no aplica | GPL-3.0 | Hugging Face, arrays NumPy para ptfkit |
| euptfv2 original (brigittaszabo/euptfv2) | Bosque aleatorio (pedotransferencia) | no disponible | no aplica | no disponible en la informacion | GitHub y Zenodo |
| euptf2 original (tkdweber/euptf2) | Bosque aleatorio (pedotransferencia) | no disponible | no aplica | no disponible en la informacion | GitHub y Zenodo (version 1.0.0) |

No se dispone de datos de rendimiento comparativo entre estas implementaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Los arrays estan pensados para usarse con la implementacion correspondiente de ptfkit y no como predictores autonomos.
- El conjunto de datos de entrenamiento original no se incluye en el repositorio.
- No se conceden derechos sobre el conjunto de datos de entrenamiento original.
- La licencia GPL-3.0 impone obligaciones de copyleft para uso comercial y distribucion; debe revisarse antes de integrar el modelo en productos propietarios.
- Los artefactos del modelo se licencian por separado del software ptfkit.
- No hay informacion sobre sesgos, dominios de aplicacion fuera del contexto edafologico europeo ni sobre el rendimiento en suelos fuera de Europa.
- Al ser un modelo estadistico de regresion, las predicciones fuera del rango de los datos de entrenamiento pueden ser poco fiables; se recomienda usar la incertidumbre comunicada.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, codigo ni capacidades conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/AgroDT/euptf2
- Repositorio ptfkit: https://github.com/AgroDT/ptfkit
- Documentacion de ptfkit: https://agrodt.github.io/ptfkit/
- Modelos y scripts originales (euptfv2): https://github.com/brigittaszabo/euptfv2
- Archivo Zenodo de euptfv2: https://doi.org/10.5281/zenodo.3759442
- Paquete R original (euptf2): https://github.com/tkdweber/euptf2
- Archivo Zenodo de euptf2 v1.0.0: https://doi.org/10.5281/zenodo.4281046
- Publicacion original: https://doi.org/10.5194/gmd-14-151-2021
