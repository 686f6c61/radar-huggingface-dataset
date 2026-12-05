# monydochev/bgmtts

## Resumen

bgmtts es un modelo de síntesis de voz (text-to-speech) para el búlgaro desarrollado por monydochev como parte del proyecto Glas BG, una iniciativa de BRAIN++ y colaboradores para crear modelos abiertos y gratuitos para el búlgaro. El modelo ofrece dos voces, una femenina y una masculina, y está diseñado para ejecutarse íntegramente en CPU mediante onnxruntime, sin necesidad de GPU ni de servidor. El repositorio ocupa 0,4 GB y los pesos se distribuyen en formato ONNX.

La propuesta de valor del modelo es la ligereza y la corrección lingüística en un idioma con pocos recursos como el búlgaro. Incorpora un módulo de normalización de texto que expande números, fechas, unidades y abreviaturas a palabras, así como un modelo neuronal de acentuación que coloca la marca de énfasis en la sílaba correcta sin depender de un diccionario. Además, gestiona de forma diferenciada la lectura de palabras extranjeras, acrónimos latinos y términos cirílicos según el contexto.

El modelo está pensado para su uso en el navegador y en dispositivos modestos, con una descarga de aproximadamente cincuenta megabytes según la model card, y funciona también sin conexión tras la primera carga. Su licencia MIT permite uso comercial sin restricciones significativas. La información pública disponible no detalla la arquitectura interna ni los datos de entrenamiento, por lo que varios apartados técnicos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal de TTS; la model card no especifica el tipo exacto) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos ONNX; la model card no detalla variantes de cuantización) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de indicar que se trata de una red neuronal pequeña ejecutada con onnxruntime sobre CPU. Sí menciona explícitamente un componente separado de acentuación, descrito como "una pequeña red neuronal que coloca las tildes en el propio dispositivo, sin diccionario", y un módulo de normalización de texto que convierte números, fechas, unidades y abreviaturas en palabras antes de la síntesis. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación destacable es la integración de la normalización y la acentuación en el propio pipeline del modelo, de modo que el texto de entrada se procesa automáticamente antes de generar audio. La model card indica que la entonación sigue la puntuación, aunque reconoce que todavía no es suficientemente expresiva. No hay información pública sobre la técnica de síntesis concreta (por ejemplo, si es un modelo acústico con vocoder neuronal o un enfoque extremo a extremo).

## Capacidades

- Síntesis de voz en búlgaro con dos voces seleccionables, femenina y masculina, mediante etiquetas entre corchetes en el texto de entrada.
- Normalización automática de números, fechas, unidades de medida y abreviaturas, que se leen como palabras.
- Acentuación automática mediante una red neuronal que asigna la tilde a cada palabra sin diccionario.
- Control manual de la acentuación: el usuario puede escribir la marca de énfasis en el propio texto cuando necesite una pronunciación concreta (por ejemplo, para distinguir palabras homógrafas).
- Gestión de palabras extranjeras y anglicismos, que se leen de forma aproximada a la pronunciación habitual.
- Lectura de acrónimos latinos letra a letra y tratamiento diferenciado de acrónimos cirílicos según la palabra.
- Ejecución en CPU sin GPU y funcionamiento en el navegador y sin conexión tras la primera descarga.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de noticias y boletines: el modelo normaliza fechas, cifras y unidades, y permite alternar voces femenina y masculina para simular un informativo con dos locutores, como muestra el ejemplo de "новини" de la model card.
- Anuncios en transporte público: frases como avisos de andén y horarios se benefician de la lectura correcta de horas y números, y de la voz masculina para anuncios institucionales.
- Asistentes de voz para atención al cliente en búlgaro: al ejecutarse en CPU y en el navegador, puede integrarse en aplicaciones web sin infraestructura de GPU, ofreciendo respuestas habladas con dos voces.
- Accesibilidad y lectura de contenido web: conversión de artículos, menús o formularios a voz para usuarios con discapacidad visual, con pronunciación correcta de cifras y abreviaturas.
- Audiolibros y cuentos infantiles: el ejemplo de "приказка" muestra el uso de dos voces para narrar diálogos entre personajes, con entonación guiada por la puntuación.
- Aplicaciones educativas de aprendizaje del búlgaro: la marca de acentuación explícita permite generar audio con la sílaba tónica correcta para ejercicios de pronunciación.
- Sistemas de megafonía y avisos en comercios o aeropuertos: la ligereza del modelo permite desplegarlo en dispositivos de bajo coste sin conexión.
- Prototipado rápido de interfaces de voz: al ser un modelo ONNX pequeño con licencia MIT, se puede integrar en demos y pruebas de concepto sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU mediante onnxruntime; no requiere GPU.
- El repositorio completo ocupa 0,4 GB, y la model card indica una descarga de aproximadamente cincuenta megabytes para el uso en el navegador.
- Ejecutable en ordenadores de consumo y en el navegador; no se especifican modelos de GPU recomendados porque el diseño prescinde de ellas.
- Opciones de despliegue: onnxruntime en servidor o en el navegador; la model card menciona una demo en Hugging Face Spaces.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS para búlgaro ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La entonación sigue la puntuación, pero la propia model card reconoce que todavía no es suficientemente expresiva.
- El modelo solo soporta búlgaro; no se documentan otros idiomas.
- La acentuación automática puede fallar en casos ambiguos; la model card recomienda escribir la tilde manualmente cuando se requiera una pronunciación concreta (por ejemplo, "Борис" frente a "Борис").
- No se detallan sesgos conocidos, riesgos de alucinación en el sentido de contenido inventado, ni limitaciones de contexto, por tratarse de un modelo de síntesis y no de generación de texto.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la calidad del audio en dominios especializados.
- No hay información pública sobre la composición del dataset de entrenamiento, lo que impide evaluar posibles sesgos de habla o de género en las dos voces.
- El rendimiento en textos muy largos o con abundante terminología técnica no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmtts
- Demo en el navegador: https://huggingface.co/spaces/monydochev/bgmtts-demo
- Proyecto Glas BG: https://brainplusplus.bg/bg/glas-bg/
- Muestras de audio: https://huggingface.co/monydochev/bgmtts/resolve/main/samples/features.wav
