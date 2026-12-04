# beleata74/bgmtts

## Resumen

bgmtts es un modelo de sintesis de voz (text-to-speech) para bulgaro desarrollado originalmente por Moni Dochev y re-alojado en el repositorio beleata74/bgmtts. Se distribuye en formato ONNX y esta disenado para ejecutarse en CPU convencional mediante onnxruntime, sin necesidad de GPU. El modelo ofrece dos voces, una femenina y otra masculina, y esta pensado para sintesis local, incluyendo navegador y entornos sin servidor.

El modelo incorpora modulos de normalizacion de texto que expanden numeros, fechas, unidades y abreviaturas a palabras, ademas de un componente de prediccion de acentuacion (stress) que coloca la tilde en la silaba correcta sin depender de un diccionario. El repositorio ocupa aproximadamente 0,4 GB y se distribuye bajo licencia MIT, lo que facilita su integracion en productos comerciales.

Su relevancia radica en ser una solucion ligera y offline para una lengua con pocos recursos TTS (bulgaro), con soporte para cambio de voz mediante etiquetas en el texto y tratamiento de prestamos del ingles. No se dispone de informacion sobre arquitectura interna, numero de parametros ni datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no detalla variantes) |
| Idiomas soportados | bulgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La model card unicamente indica que se ejecuta con onnxruntime en CPU y que incluye componentes auxiliares: un normalizador de texto (numeros, fechas, unidades y abreviaturas) y un modelo de prediccion de acentuacion descrito como una "pequena red neuronal" que opera en el propio dispositivo sin diccionario. No se detalla si el sintetizador es un modelo acustico con vocoder neuronal, un sistema end-to-end o una arquitectura hibrida.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La informacion sobre innovaciones tecnicas se limita a la ejecucion en CPU, el cambio de voz por etiquetas y la normalizacion integrada de texto.

## Capacidades

- Sintesis de voz en bulgaro con dos voces seleccionables (femenina y masculina) mediante etiquetas en el texto.
- Normalizacion de texto: lectura de numeros, fechas, unidades de medida y abreviaturas como palabras.
- Prediccion automatica de acentuacion (stress) por red neuronal en el dispositivo, sin diccionario.
- Tratamiento de prestamos del ingles y terminos latinos, con lectura letra a letra de siglas cuando corresponde.
- Ejecucion offline en navegador y en CPU con onnxruntime.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura por voz en aplicaciones web: el modelo puede integrarse en el navegador via ONNX y sintetizar contenido bulgaro sin servidor, adecuado para lectores de articulos o accesibilidad.
- Asistentes de voz offline: al ejecutarse en CPU, permite construir asistentes locales que funcionen sin conexion en dispositivos de bajos recursos.
- Audiolibros y narracion: las dos voces permiten alternar narrador y dialogos en cuentos o novelas, como muestran los ejemplos de la model card.
- Anuncios y avisos automatizados: estaciones, aeropuertos o comercios pueden generar avisos en bulgaro con lectura correcta de horas, fechas y numeros.
- Sistemas de telefonia y atencion al cliente: sintesis de respuestas y menus interactivos en bulgaro con voces diferenciadas por genero.
- Contenido educativo y aprendizaje de idiomas: generacion de material audio con acentuacion correcta para practicar bulgaro.
- Prototipado rapido de TTS: el formato ONNX y la licencia MIT facilitan experimentar e integrar el modelo en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU con onnxruntime.
- GPU recomendadas: no necesarias; no se documenta uso de GPU.
- Cabe en GPU de consumo: si, aunque el diseno objetivo es CPU; no se especifican requisitos.
- Opciones de despliegue: onnxruntime (CPU y navegador); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la model card menciona una descarga de aproximadamente 50 MB para la demo en navegador y ejecucion offline posterior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones internas suficientes para establecer una comparativa rigurosa con otros modelos TTS para bulgaro. La informacion disponible no permite comparar parametros, contexto ni rendimiento con alternativas.

## Limitaciones y advertencias

- Solo soporta bulgaro; no se documentan otros idiomas.
- La entonacion sigue la puntuacion pero, segun el autor, aun no es suficientemente expresiva.
- Riesgo de errores en la acentuacion de palabras ambiguas; el autor recomienda marcar manualmente la tilde cuando se requiera una pronunciacion precisa.
- Posibles errores en la lectura de siglas y prestamos; el comportamiento depende del contexto y del marcado del texto.
- No se documentan sesgos especificos, pero al ser un modelo de voz pueden aparecer sesgos de genero o de pronunciacion regional.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar la procedencia del modelo original (monydochev/bgmtts).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- No se dispone de informacion sobre el proceso de entrenamiento, lo que limita la evaluacion de riesgos de alucinacion o artefactos acusticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beleata74/bgmtts
- Modelo original: https://huggingface.co/monydochev/bgmtts
- Demo en navegador: https://huggingface.co/spaces/monydochev/bgmtts-demo
