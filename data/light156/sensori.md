# light156/Sensori

## Resumen

Sensori es un modelo fundacional auto-supervisado desarrollado por el grupo OxWearables (Universidad de Oxford) que aprende representaciones generales de salud y enfermedad humana a partir de 24 horas de movimiento bruto triaxial de muñeca, registrado con acelerometros de dispositivos vestibles. El modelo se entreno y evaluo sobre cuatro cohortes poblacionales de Reino Unido (UK Biobank, English Longitudinal Study of Ageing), China (China Kadoorie Biobank) y Estados Unidos (NHANES), con un total de 122.640 participantes y 683.617 dias-persona de grabaciones en condiciones de vida libre.

La relevancia actual del modelo radica en su enfoque de "foundation model" para series temporales biomedicas: en lugar de entrenar un clasificador especifico por estudio, Sensori produce embeddings de un dia completo de acelerometria que pueden reutilizarse en tareas de reconocimiento de actividad y "probing" de fenotipos de salud. Su entrada tiene una forma fija de `(2880, 300, 3)` en float32 (10 Hz, unidades de g, un dia natural completo), lo que lo hace directamente aplicable a datos de acelerometro sin ingenieria de caracteristicas manual.

El repositorio de Hugging Face ocupa 0,7 GB y se distribuye bajo una licencia de uso academico no comercial, con contacto con Oxford University Innovation para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional auto-supervisado para series temporales; detalles de capas no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; entrada fija de un dia completo: tensor `(2880, 300, 3)` a 10 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre senales de acelerometro, no texto) |
| Licencia | Academic Use Licence (uso academico interno no comercial; comercial via Oxford University Innovation) |
| Formato de pesos | pesos PyTorch (libreria `pytorch`; descarga automatica en el primer uso via `sensori.inference`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de backbone, numero de capas, dimensiones de los embeddings ni mecanismo de atencion o convolucion). Lo que si se especifica es el paradigma: aprendizaje auto-supervisado sobre senales brutas de acelerometro triaxial de muñeca, con el objetivo de aprender representaciones generales de salud y enfermedad a partir de 24 horas de movimiento.

El entrenamiento se realizo sobre 683.617 dias-persona de grabaciones en vida libre procedentes de 122.640 participantes de cuatro cohortes: UK Biobank y English Longitudinal Study of Ageing (Reino Unido), China Kadoorie Biobank (China) y NHANES (Estados Unidos). No se indica el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de ajuste adicional como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La prepublicacion esta pendiente de publicacion segun la model card.

## Capacidades

- Generacion de embeddings de un dia completo de acelerometria triaxial de muñeca (entrada `(2880, 300, 3)`, 10 Hz, unidades de g).
- Aprendizaje de representaciones generales de salud y enfermedad humana a partir de movimiento bruto, sin ingenieria de caracteristicas manual.
- Reconocimiento de actividad fisica y comportamiento a partir de los embeddings (hay notebooks de tutorial para "activity recognition").
- "Health probing": uso de los embeddings para predecir fenotipos y condiciones de salud (hay notebook de tutorial especifico).
- Procesamiento de grabaciones en formato `.cwa` (Axivity) mediante el script `get_npy.py`, que convierte la grabacion bruta al array que espera el modelo.
- Inferencia por lotes que escribe un embedding por cada dia valido.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues, ya que el modelo no opera sobre texto.

## Casos de uso

- Investigacion epidemiologica a gran escala: extraer embeddings de dias completos de acelerometria de cohortes como UK Biobank o NHANES y usarlos como variables derivadas en modelos de riesgo de enfermedad, evitando definir manualmente metricas de actividad.
- Reconocimiento de actividad fisica en estudios observacionales: clasificar patrones de movimiento (sedentarismo, actividad moderada, sueno) a partir de los embeddings generados por `sensori.inference`, con los notebooks de tutorial como punto de partida.
- "Health probing" de fenotipos: entrenar cabezales ligeros sobre los embeddings para predecir condiciones de salud o biomarcadores asociados al movimiento, aprovechando que el modelo ya ha visto 683.617 dias-persona de datos reales.
- Estandarizacion de pipelines de acelerometria: usar `get_npy.py` y `sensori.inference` como cadena reproducible que convierte grabaciones `.cwa` en arrays `(2880, 300, 3)` y embeddings diarios, reduciendo la variabilidad entre estudios.
- Estudios comparativos entre cohortes: al estar entrenado con datos de Reino Unido, China y Estados Unidos, los embeddings permiten comparar patrones de movimiento entre poblaciones bajo una misma representacion.
- Desarrollo de modelos predictivos de bajo coste computacional: los embeddings diarios pueden alimentar clasificadores pequenos en lugar de entrenar redes profundas desde cero sobre senales brutas.
- Investigacion en salud digital y wearables: base para prototipos academicos de deteccion temprana de deterioro funcional o cambios de comportamiento a partir de datos de muñeca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados se reportan en la prepublicacion (pendiente) y en el sitio web del proyecto, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio de pesos ocupa 0,7 GB, lo que sugiere que la inferencia cabe holgadamente en GPU de consumo, aunque el pico de memoria depende del tamano de lote y de la longitud de la entrada `(2880, 300, 3)`.
- GPU recomendadas: no se especifican. Por el tamano del repositorio (0,7 GB), es razonable esperar que funcione en GPU de consumo (por ejemplo, RTX 3090/4090) y posiblemente en CPU para lotes pequenos, pero esto no esta confirmado en la documentacion.
- Cabe en GPU de consumo: probablemente si, dado el tamano de los pesos; sin cifras oficiales de VRAM.
- Opciones de despliegue: el flujo oficial es el paquete Python `sensori` instalado con `pip install -e .` en un entorno conda con Python 3.13, y la inferencia via `python -m sensori.inference --data-path ...`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Sensori pertenece a la categoria de modelos fundacionales para acelerometria y series temporales de wearables; no se dispone en esta ficha de cifras de parametros, contexto ni rendimiento de alternativas para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Licencia restrictiva: Academic Use Licence, que solo permite investigacion academica interna no comercial sujeta a condiciones. Cualquier uso comercial requiere contactar con Oxford University Innovation.
- Sesgos potenciales derivados de las cohortes de entrenamiento (Reino Unido, China y Estados Unidos); el comportamiento en poblaciones no representadas no esta documentado.
- La entrada es rigida: un dia natural completo en formato `(2880, 300, 3)` a 10 Hz en unidades de g. Dias incompletos o grabaciones con otra frecuencia requieren preprocesamiento previo con `get_npy.py`.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings y las predicciones derivadas pueden reflejar correlaciones espurias de las cohortes de entrenamiento.
- No hay informacion publicada sobre arquitectura interna, numero de parametros ni cuantizaciones, lo que dificulta estimar costes de despliegue con precision.
- La prepublicacion esta pendiente, por lo que no hay resultados de benchmarks revisados por pares disponibles en la model card.
- El modelo esta orientado a investigacion en salud digital; no debe interpretarse como dispositivo medico ni usarse para diagnostico clinico sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/light156/Sensori
- Codigo y tutoriales: https://github.com/OxWearables/Sensori
- Sitio web del proyecto: https://oxwearables.github.io/Sensori
- Licencia: https://github.com/OxWearables/Sensori/blob/main/LICENSE.md
- Tutoriales (notebooks): https://github.com/OxWearables/Sensori/tree/main/tutorials
