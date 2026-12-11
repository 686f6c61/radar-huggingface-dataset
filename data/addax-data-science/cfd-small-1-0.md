# Addax-Data-Science/CFD-SMALL-1-0

## Resumen

CFD-SMALL-1-0 es un modelo de visión por computador especializado en la detección de peces en imágenes, desarrollado originalmente por Filippo Varini, Dan Morris y los contribuidores del proyecto Community Fish Detector. El repositorio de Hugging Face lo publica Addax Data Science como redistribución empaquetada para su integración directa en la plataforma AddaxAI, una herramienta de análisis de imágenes de fauna. No se trata, por tanto, de un modelo de lenguaje, sino de un detector de objetos orientado a un dominio muy concreto: la identificación y localización de peces en fotografías de campo.

El modelo se distribuye bajo licencia Apache 2.0 y ocupa apenas 0,1 GB en el repositorio, lo que sitúa su tamaño en el rango de los detectores ligeros aptos para inferencia en CPU o en GPU de consumo. La model card no proporciona detalles sobre la arquitectura exacta, el número de parámetros ni la longitud de contexto (concepto, por otra parte, no aplicable a un detector de objetos). La información disponible se limita a la atribución de autoría, los enlaces al repositorio original y la procedencia de las imágenes de ejemplo.

Su relevancia actual radica en el ecosistema de monitorización ecológica: los proyectos de ciencia ciudadana y las cámaras trampa generan volúmenes masivos de imágenes que requieren filtrado automático. Un detector pequeño y especializado como este permite procesar lotes grandes con requisitos de hardware modestos, integrándose en pipelines de AddaxAI sin necesidad de infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; la model card no especifica la familia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; la model card no lista los ficheros) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo. Por el contexto del proyecto (Community Fish Detector, integrado en AddaxAI) y por el tamaño del repositorio (0,1 GB), se trata con alta probabilidad de un detector de objetos ligero, pero no se dispone de confirmación explícita sobre la familia arquitectónica, el número de parámetros ni la resolución de entrada.

Respecto a los datos de entrenamiento, la información disponible son las imágenes de ejemplo incluidas en `examples/`, con sus créditos: el dataset Fish de Roboflow (CC0), el dataset Deep Vision (CC BY 4.0), el Community Fish Detection Dataset distribuido vía LILA BC y el dataset MIT Sea Grant River Herring (CDLA-Permissive). No se especifican el número total de imágenes, la composición exacta del dataset, las técnicas de aumento de datos ni si hubo fases de ajuste fino adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o mecanismos de atención lineal, que en cualquier caso no resultan aplicables a este tipo de modelo.

## Capacidades

- Detección de peces en imágenes: localización de instancias mediante cajas delimitadoras, según se deduce del propósito del proyecto Community Fish Detector.
- Procesamiento de imágenes de campo procedentes de cámaras trampa, vídeos subacuáticos y datasets de ciencia ciudadana.
- Integración con la plataforma AddaxAI para el análisis por lotes de imágenes de fauna.
- Inferencia ligera: el tamaño del repositorio (0,1 GB) sugiere un modelo apto para ejecución en hardware modesto.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan modos especiales como thinking mode, visión multimodal general o audio.

## Casos de uso

- Monitorización de poblaciones piscícolas: el modelo permite filtrar automáticamente imágenes de cámaras trampa subacuáticas y contar instancias de peces, reduciendo la revisión manual en estudios de ecología.
- Ciencia ciudadana: integrado en AddaxAI, procesa lotes de imágenes enviadas por voluntarios y descarta las que no contienen peces, agilizando la curaduría de datasets.
- Análisis de vídeo de ríos y estuarios: al ser un detector ligero, puede ejecutarse sobre fotogramas extraídos de grabaciones continuas para generar series temporales de presencia.
- Investigación en biodiversidad: sirve como primer filtro en pipelines de anotación, marcando candidatos que después revisa un experto humano.
- Automatización de inventarios en piscifactorías: detección de individuos en imágenes de tanques para estimaciones de densidad, siempre que el dominio visual sea similar al de entrenamiento.
- Educación y prototipado: su licencia Apache 2.0 y su reducido tamaño permiten desplegarlo en entornos docentes o en prototipos de bajo coste sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tamaño del repositorio (0,1 GB) el modelo debería caber holgadamente en GPUs de consumo, aunque no se confirma.
- GPU recomendadas: no disponibles. Un detector de este tamaño podría ejecutarse en RTX 3060, RTX 4090 o incluso en CPU, pero se trata de una estimación no verificada.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio; sin confirmación oficial.
- Opciones de despliegue: no documentadas. La vía prevista es la integración con AddaxAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con otros detectores de peces o detectores de objetos ligeros.

## Limitaciones y advertencias

- La model card es una ficha de redistribución: no documenta arquitectura, parámetros, dataset de entrenamiento ni métricas, lo que dificulta evaluar su calidad antes de usarlo.
- Es un modelo de dominio específico (detección de peces); su rendimiento fuera de ese dominio no está documentado y probablemente sea deficiente.
- Riesgo de falsos positivos y negativos en condiciones visuales distintas a las del entrenamiento (turbidez, iluminación, especies no representadas).
- Sesgos potenciales derivados de la composición del dataset, que no se detalla; los créditos de las imágenes de ejemplo sugieren una mezcla de fuentes con posibles desequilibrios geográficos y de especie.
- Licencia Apache 2.0 para el paquete redistribuido, pero la model card advierte de que cada modelo conserva su licencia original y que el usuario debe revisar los términos individuales antes del uso.
- Al ser una redistribución, la responsabilidad sobre actualizaciones y soporte recae en el proyecto original (Community Fish Detector), no en el repositorio de Hugging Face.
- No apto para tareas de texto, razonamiento o generación: cualquier uso fuera de la visión por computador es inadecuado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Addax-Data-Science/CFD-SMALL-1-0)
- [Repositorio original Community Fish Detector](https://github.com/filippovarini/community-fish-detector)
- [Instrucciones de citación](https://github.com/filippovarini/community-fish-detector#citing-this-work)
- [Licencia del proyecto original](https://github.com/filippovarini/community-fish-detector)
- [AddaxAI](https://addaxdatascience.com/addaxai/)
- [Addax Data Science](https://addaxdatascience.com/)
