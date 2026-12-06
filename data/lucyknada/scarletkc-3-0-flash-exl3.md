# lucyknada/ScarletKc-3.0-Flash-exl3

## Resumen

ScarletKc-3.0-Flash-exl3 es una cuantizacion EXL3 del modelo multimodal ScarletKc-3.0-Flash, publicada por el usuario lucyknada en Hugging Face. Se trata de un artefacto derivado, no de un modelo original: su proposito es ofrecer los pesos del modelo base en formatos comprimidos de baja precision (entre 2,17 y 6,08 bits por peso) compatibles con el motor de inferencia ExLlamaV3. El pipeline declarado es image-text-to-text, lo que indica que el modelo base acepta entradas de imagen y texto y genera texto.

La relevancia de esta publicacion es practica: las cuantizaciones EXL3 permiten ejecutar modelos de gran tamano en GPUs con VRAM limitada reduciendo el coste de memoria a cambio de una perdida de calidad controlada. El autor declara que las cuantizaciones estan autoclibradas y que replican la configuracion de referencia de turboderp/Qwen4-35B-A3B-exl3, lo que sugiere una metodologia de calibracion ya validada en la comunidad.

No se dispone de informacion sobre la arquitectura interna, el numero de parametros, la longitud de contexto ni los datos de entrenamiento del modelo base ScarletKc-3.0-Flash. La model card del repositorio cuantizado es minima y se limita a describir el proceso de cuantizacion y los requisitos de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en 2,17 bpw (h3_ng8), 2,65 bpw (h4_ng8), 3,17 bpw (h4_ng8), 3,65 bpw (h5_ng8), 4,17 bpw (h5_ng8), 5,13 bpw (h6_ng8) y 6,08 bpw (h6_ng8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.7.0 o rama main) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base ScarletKc-3.0-Flash. El pipeline image-text-to-text indica que se trata de un modelo multimodal capaz de procesar imagenes junto con texto, pero se desconoce si emplea un transformer denso, una arquitectura MoE, un encoder visual acoplado a un decoder de lenguaje o cualquier otra variante. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Respecto al proceso de cuantizacion, la model card indica que se trata de cuantizaciones EXL3 autoclibradas, generadas con ExLlamaV3 y con una configuracion de calibracion que replica la del repositorio turboderp/Qwen4-35B-A3B-exl3. Las etiquetas h3, h4, h5 y h6 hacen referencia al numero de bits del cabezal de cuantizacion, y ng8 al tamano de grupo. El autor senala que el trabajo esta en curso y que las distintas variantes se iran subiendo como ramas del repositorio.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline declarado image-text-to-text.
- Procesamiento de imagenes combinadas con instrucciones en lenguaje natural, propia de los modelos image-text-to-text.
- El resto de capacidades del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, multilingueismo) no estan documentadas en la informacion disponible.
- No se confirma soporte de modo thinking, audio ni otras modalidades especiales.

## Casos de uso

- Despliegue en GPU de consumo: las variantes de 2,17 y 2,65 bpw permiten cargar el modelo en tarjetas con VRAM limitada, algo inviable con los pesos originales en precision completa. Adecuado para prototipado local.
- Evaluacion comparativa de cuantizaciones: las siete variantes de bpw permiten medir la degradacion de calidad frente al modelo base y elegir el punto de equilibrio entre VRAM y fidelidad.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede emplearse para extraer informacion de capturas, formularios o figuras acompanadas de texto, siempre que la calidad de la cuantizacion elegida sea suficiente.
- Servicio de inferencia con ExLlamaV3: integrable en un servidor que ya use ExLlamaV3 v1.7.0 o superior, aprovechando la compresion de pesos para aumentar el numero de peticiones concurrentes por GPU.
- Investigacion sobre cuantizacion: util como caso de estudio para analizar el impacto de la calibracion EXL3 en modelos multimodales.
- Pruebas de regresion en pipelines multimodales: las distintas ramas de bpw permiten fijar una version concreta y verificar que las actualizaciones del motor no degradan la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con exactitud, ya que se desconoce el numero de parametros del modelo base. Como referencia, el consumo en memoria es aproximadamente proporcional a los bits por peso indicados (2,17 a 6,08 bpw) mas el overhead de cache KV y del encoder visual.
- GPU recomendadas: no disponible. La viabilidad depende del tamano del modelo base.
- Compatibilidad con GPU de consumo: probable en las variantes de menor bpw si el modelo base es de tamano moderado, pero no confirmable sin conocer los parametros.
- Opciones de despliegue: ExLlamaV3 v1.7.0 o rama main es un requisito explicito. No se mencionan otros motores compatibles con el formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| lucyknada/ScarletKc-3.0-Flash-exl3 | no disponible | no disponible | EXL3 | apache-2.0 | Cuantizacion del modelo base; requiere ExLlamaV3 |
| ScarletKc/ScarletKc-3.0-Flash | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| turboderp/Qwen4-35B-A3B-exl3 | no disponible | no disponible | EXL3 | no disponible | Referencia de calibracion citada por el autor |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad respecto al modelo base; las variantes de 2,17 bpw son las mas agresivas y las mas propensas a degradar la fidelidad de las respuestas.
- El repositorio esta marcado como trabajo en curso: las ramas con las distintas variantes de bpw pueden no estar disponibles en el momento de la consulta.
- Requiere ExLlamaV3 v1.7.0 o la rama main; no funciona con versiones anteriores ni con otros motores de inferencia sin conversion previa.
- Se desconoce la composicion del dataset de entrenamiento del modelo base, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia apache-2.0 se aplica al artefacto cuantizado; conviene verificar que el modelo base permita su redistribucion en estos terminos.
- Sin datos sobre idiomas soportados ni sobre el comportamiento del modelo fuera del ingles.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Referencia de calibracion EXL3: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
