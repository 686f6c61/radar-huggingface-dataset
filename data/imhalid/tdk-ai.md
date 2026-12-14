# imhalid/tdk-ai

## Resumen

tinyfix-tr es un corrector ortografico y de autocompletado para turco disenado para ejecutarse integramente en el dispositivo del usuario, sin servidor ni conexion a internet. Lo desarrolla el usuario de Hugging Face imhalid y se distribuye bajo licencia CC BY-SA 4.0. No es un modelo generativo de proposito general: es un sistema hibrido compuesto por un motor de correccion basado en conteos (canal ruidoso sobre un lexico de aproximadamente un millon de formas) validado por morfologia turca, mas un pequeno transformer de subpalabras opcional de 2,8 millones de parametros en formato ONNX int8 que reordena candidatos usando el contexto de la frase.

El problema que resuelve es concreto: la correccion ortografica del turco en entornos de escritura en tiempo real (navegador, Node.js o cualquier runtime compatible con ONNX), respetando las reglas de la TDK (Turk Dil Kurumu). Cubre errores tipicos del turco: caracteres turcos escritos en ASCII, erratas de hasta dos ediciones, confusiones de/da, ki, mi, escritura junta o separada y apostrofos, ademas de detectar palabras desconocidas y ofrecer hasta cinco sugerencias ordenadas.

Su relevancia actual radica en el enfoque: en lugar de un LLM grande, emplea un pipeline ligero (3,46 MB comprimidos en los ficheros nucleo, 2,51 MB adicionales del modelo de contexto) que puede ejecutarse offline en el navegador con latencia minima y una tasa de falsos positivos muy baja (unas 2 palabras modificadas por cada 1000 en texto correcto de Wikipedia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: motor de canal ruidoso basado en conteos sobre lexico, validado por morfologia turca (Zemberek), mas transformer de subpalabras opcional para reordenar candidatos |
| Parametros totales | 2,8 M (solo el modelo de contexto `context.onnx`); el resto son tablas de frecuencias y reglas morfologicas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo de contexto re-puntua la frase o parrafo en curso; no se especifica ventana numerica) |
| Tipos de cuantizacion | int8 para `context.onnx`; los ficheros de lexico y morfologia son formatos binarios propios (`ALX1`, `AMR2`) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`context.onnx`) mas ficheros binarios propios (`lexicon.bin`, `morph.bin`) y TSV (`known.tsv`) |

## Arquitectura y entrenamiento

El sistema combina tres componentes. El nucleo es un corrector de canal ruidoso basado en conteos sobre un lexico de aproximadamente un millon de formas y pares de palabras, con verificacion morfologica derivada de Zemberek-NLP (Apache 2.0). Genera candidatos para caracteres turcos tecleados en ASCII, erratas de omision, insercion, intercambio y teclas vecinas (hasta dos ediciones), casos de de/da, ki, mi, palabras juntas o separadas y apostrofos; solo aplica un cambio cuando el margen frente a lo tecleado es claro.

El modelo de contexto opcional (`context.onnx`) es un transformer de subpalabras de 2,8 millones de parametros cuantizado a int8 que re-puntua los candidatos competidores usando la frase completa (por ejemplo, distinguiendo oldu/oldu, de/da, yillar/yollar). En la demo relee el parrafo mientras se escribe, de modo que una palabra puede corregirse cuando llega el resto de la frase. Las frecuencias de palabras provienen de Wikipedia en turco (CC BY-SA 4.0) y de subtitulos de OpenSubtitles via OPUS (solo se distribuyen conteos, no texto). No se distribuye texto de entrenamiento con el modelo.

## Capacidades

- Correccion automatica de ortografia turca en tiempo real, siguiendo las reglas de la TDK.
- Conversion de caracteres turcos escritos en ASCII y correccion de erratas de hasta dos ediciones.
- Resolucion de escritura de de/da, ki y mi, y de palabras juntas o separadas.
- Manejo de apostrofos en sufijos.
- Deteccion de palabras desconocidas con hasta cinco sugerencias ordenadas.
- Re-puntuacion contextual de candidatos mediante el modelo ONNX opcional.
- Proteccion de nombres propios, palabras extranjeras, abreviaturas, numeros, URLs y codigo (no se tocan).
- Ejecucion offline en navegador, Node.js o cualquier runtime compatible con ONNX.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre.

## Casos de uso

- Correccion en tiempo real en formularios web: el motor se ejecuta en el navegador via ONNX y corrige o subraya palabras mientras el usuario escribe en campos de texto turcos, sin enviar datos a un servidor.
- Procesamiento por lotes de textos turcos: limpieza ortografica de articulos, comentarios o resenas antes de indexarlos, usando el motor de canal ruidoso y el modelo de contexto para desambiguar.
- Aplicaciones de mensajeria y chat: deteccion de erratas en conversaciones informales (donde la tasa de acierto con contexto alcanza el 83,6 % en errores de letras omitidas), con sugerencias en lugar de sustituciones forzadas.
- Herramientas de accesibilidad y teclados moviles: integracion del corrector en teclados o editores para usuarios que escriben turco sin teclado especifico, convirtiendo ASCII a caracteres turcos.
- Edicion y publicacion de contenidos: revision de borradores en CMS con reglas TDK, marcando palabras dudosas para revision humana en lugar de reescribir automaticamente.
- Entornos con requisitos de privacidad o sin conectividad: despliegue en dispositivos embebidos, aplicaciones de escritorio o intranets donde no se permite enviar texto a servicios externos, gracias a los 3,46 MB comprimidos del nucleo.

## Benchmarks y rendimiento

Resultados publicados por el autor en conjuntos de evaluacion no usados para ajuste. *Fixed* indica correccion automatica; *found* indica correccion o marcado con sugerencias.

| Conjunto | Fixed (nucleo) | Fixed (con contexto) | Found (fixed + flagged) |
|---|---|---|---|
| Frases de Wikipedia con erratas (test2, 400) | 84,0 % | 89,3 % | 98,3 % |
| Frases de Wikipedia con erratas (test, 400) | 84,0 % | 87,3 % | 96,3 % |
| Frases estilo chat, letras omitidas (811 palabras) | 69,7 % | 83,6 % | 99,4 % |
| Frases estilo chat, errores mixtos (602 palabras) | 68,8 % | 75,2 % | 99,5 % |

Falsos positivos sobre texto correcto: aproximadamente 2 palabras modificadas por cada 1000 en frases de Wikipedia (mayoritariamente nombres raros y terminos tecnicos) y 0,1 por cada 1000 en frases de chat limpias.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo de contexto `context.onnx` ocupa 3,02 MB en disco (2,51 MB comprimido) y puede ejecutarse en CPU.
- GPU: no requiere GPU; esta pensado para CPU, navegador y dispositivos de bajos recursos.
- Cabe en cualquier GPU de consumo e incluso en moviles y navegadores; no necesita GPU dedicada.
- Despliegue: runtime ONNX (onnxruntime-web, onnxruntime-node) y el motor tinyfix-tr en TypeScript; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un LLM generativo.
- Latencia y throughput: no se publican cifras concretas; el diseno orientado a escritura en tiempo real sugiere latencia por debajo del umbral de interaccion, pero no hay datos medidos disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables directos de correccion ortografica turca offline con estas caracteristicas. Herramientas como LanguageTool o los correctores de los sistemas operativos no ofrecen datos publicos comparables de arquitectura ni de rendimiento en turco bajo este formato.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tinyfix-tr | 2,8 M (contexto) + lexico | no disponible | CC BY-SA 4.0 | Hugging Face, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los errores en los que la palabra tecleada es valida pero esta mal colocada (apostrofo omitido, de/da) no se marcan; solo se corrigen cuando el motor esta seguro.
- Las grafias coloquiales ("buluscaz") se marcan pero las sugerencias pueden ser debiles.
- Palabras tecnicas raras y extranjeras pueden marcarse como erroneas (falsos positivos).
- El modelo solo soporta turco; no hay capacidades multilingues.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones para uso comercial y para obras derivadas.
- Los formatos binarios propios (`ALX1`, `AMR2`) no son formatos de proposito general y requieren el motor tinyfix-tr; `context.onnx` espera el tokenizador de subpalabras y las caracteristicas de candidatos del motor.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni agentes, y no debe emplearse para tareas de razonamiento o generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imhalid/tdk-ai
- Demo en vivo: https://tdkai.halid.dev
- Zemberek-NLP (morfologia turca, Apache 2.0): https://github.com/ahmetaa/zemberek-nlp
- OpenSubtitles.org: http://www.opensubtitles.org/
- Corpus OPUS (OpenSubtitles2016, Lison y Tiedemann, LREC 2016): no disponible como enlace directo en la informacion proporcionada
