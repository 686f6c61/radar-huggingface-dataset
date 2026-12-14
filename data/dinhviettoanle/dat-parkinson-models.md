# dinhviettoanle/dat-parkinson-models

## Resumen

`dinhviettoanle/dat-parkinson-models` es un repositorio de pesos entrenados publicado en Hugging Face que recoge la solucion ganadora (primer puesto, equipo "TheAvengers") del desafio DaT Parkinson's organizado por DrivenData. No se trata de un modelo de lenguaje, sino de un conjunto de pesos de modelos de vision medica orientados a la clasificacion de imagenes de transporte de dopamina (DaTscan / SPECT) para la deteccion de Parkinson y trastornos relacionados. El autor del repositorio en Hugging Face es `dinhviettoanle`, que actua como espejo de los artefactos del repositorio oficial de DrivenData.

El interes practico del repositorio es que permite reproducir y reutilizar una solucion de referencia con rendimiento de primer nivel en un problema de diagnostico asistido por imagen, sin necesidad de reentrenar desde cero. El tamano del repositorio (11,0 GB) es coherente con un ensemble de varias redes convolucionales o modelos tridimensionales con pesos en precision completa, aunque la model card no detalla la composicion exacta.

La informacion publicada es muy escasa: no hay especificaciones de arquitectura, contexto, idiomas ni benchmarks en la model card, y el pipeline no esta declarado. Por tanto, esta ficha se limita a lo verificable y marca explicitamente como "no disponible" todo aquello que no aparece en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (segun el contexto del desafio, modelos de vision para imagenes DaTscan; detalle no publicado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 11,0 GB; no se especifica safetensors, PyTorch, ONNX ni otro) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. Por el dominio del desafio (DaT Parkinson's Challenge de DrivenData) cabe esperar un ensemble de redes neuronales convolucionales aplicadas a volumenes de neuroimagen SPECT, pero el repositorio no confirma ni detalla capas, backbones, resolucion de entrada ni estrategia de agregacion. Cualquier afirmacion concreta al respecto seria especulativa y no se incluye.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del dataset, el uso de aumentacion de datos, funciones de perdida, ni si hubo ajuste fino sobre pesos preentrenados. La unica referencia tecnica es el enlace al repositorio de DrivenData con la solucion de primer puesto, que es donde reside la documentacion real del pipeline. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de imagenes medicas de transporte de dopamina (DaTscan / SPECT) segun el proposito declarado del desafio.
- Prediccion de patrones asociados a Parkinson y sindromes parkinsonianos, en el marco del reto de DrivenData.
- Capacidad de servir como solucion de referencia (baseline de alto rendimiento) para comparar otros modelos en la misma tarea.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni de generacion de texto.
- No se documenta modo thinking, vision general, audio ni otras capacidades fuera del dominio del desafio.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar los pesos del repositorio y ejecutar el pipeline del primer puesto de DrivenData para verificar metricas publicadas y servir de base a comparaciones reproducibles.
- Desarrollo de sistemas de triaje en neuroimagen: usar el modelo como componente de clasificacion en un flujo donde un especialista revisa las imagenes marcadas como sospechosas, reduciendo el tiempo de lectura preliminar.
- Educacion y formacion tecnica: emplear el repositorio como ejemplo real de ensemble de vision medica con licencia permisiva en cursos de aprendizaje automatico aplicado a salud.
- Benchmark interno de nuevos modelos: comparar arquitecturas propias contra esta solucion de referencia sobre el mismo conjunto de datos del desafio, con protocolo de evaluacion identico.
- Prototipado de herramientas de apoyo al diagnostico: integrar el modelo en un servicio de inferencia por lotes que procese estudios DaTscan y devuelva una puntuacion de riesgo para priorizar revision.
- Auditoria y analisis de sesgos: estudiar el comportamiento del modelo en subgrupos de pacientes para detectar disparidades antes de considerar cualquier uso clinico real.
- Base para aprendizaje por transferencia: reutilizar los pesos como inicializacion en tareas relacionadas de imagen cerebral, siempre que la arquitectura subyacente sea compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que corresponde a la submission con rango numero 1 del desafio, sin cifras de metrica, sin tabla comparativa y sin detalle del conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 11,0 GB, lo que sugiere pesos de varios modelos; el pico de VRAM depende de la arquitectura y del tamano de lote, datos no publicados.
- GPU recomendadas: no disponible. Por el volumen de pesos, es razonable esperar necesidad de GPU con al menos 16-24 GB para cargar el conjunto completo en memoria, pero no hay confirmacion en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. Una GPU de 24 GB (por ejemplo, RTX 3090 o RTX 4090) podria ser suficiente si se carga un unico miembro del ensemble, pero esto no esta verificado.
- Opciones de despliegue: no documentadas. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de este tipo; el despliegue previsible seria via PyTorch o el framework usado en el repositorio de DrivenData.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables, ni arquitecturas de referencia, ni metricas que permitan establecer una comparacion fundamentada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion tecnica practicamente inexistente: no hay arquitectura, formato de pesos, ni instrucciones de uso en la model card, lo que dificulta la reutilizacion directa.
- El modelo se distribuye como artefacto de un desafio competitivo, no como producto validado clinicamente; no debe usarse para decision diagnostica sin validacion externa y supervision medica.
- Riesgo de sobreajuste al conjunto de evaluacion del desafio: el rendimiento en datos de otros centros, equipos o protocolos de adquisicion puede degradarse de forma significativa.
- Riesgo de sesgo demografico y de adquisicion no evaluado: no se documenta composicion del dataset ni analisis por subgrupos.
- No hay informacion sobre calibracion de probabilidades ni sobre umbrales operativos recomendados.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero no implica idoneidad regulatoria; el uso en producto sanitario requeriria marcado CE o equivalente y evidencia clinica propia.
- Ausencia de garantias del autor del repositorio espejo: el mantenimiento real depende del repositorio de DrivenData.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni generacion, por lo que no encaja en pipelines de agentes conversacionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dinhviettoanle/dat-parkinson-models
- Repositorio de la solucion ganadora (DrivenData, 1st Place): https://github.com/drivendataorg/dat-parkinsons/tree/main/1st%20Place
- Repositorio principal del desafio en DrivenData: https://github.com/drivendataorg/dat-parkinsons
