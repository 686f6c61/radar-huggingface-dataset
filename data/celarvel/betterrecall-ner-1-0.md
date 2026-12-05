# Celarvel/BetterRecall-NER-1.0

## Resumen

BetterRecall-NER-1.0 es un modelo de etiquetado de tokens (token classification) especializado en la deteccion y marcado de informacion personal identificable (PII) para su posterior redaccion. Lo desarrolla Celarvel como componente del proyecto BetterRecall, una aplicacion que procesa texto leido de la pantalla mediante OCR y necesita eliminar datos personales antes de almacenarlo. El modelo es un fine-tune de Wismut/nym-pii-multilingual-small, un ModernBERT multilingue de tipo small, y mantiene intactas la arquitectura, la tokenizacion y el esquema de 81 etiquetas BIO del modelo base.

Su rasgo diferencial es el entrenamiento sobre texto de pantalla sintetico con ruido OCR: chats, correos, formularios, mapas, paginas de pedidos y listas de contactos, en diez idiomas. Esto eleva la recall en ese dominio hasta el 97-100% para nombres, direcciones, contrasenas y correos, y reduce los falsos positivos en un factor de seis respecto al modelo base. Incluye ademas cobertura especifica de vietnamita, idioma no contemplado en el entrenamiento del modelo original, con manejo de tonos, mayusculas, texto NFD y las iniciales tipicas de la prensa vietnamita.

El modelo se distribuye en formato ONNX (0,3 GB de repositorio) con licencia MIT, lo que facilita su despliegue en entornos de inferencia ligeros y en aplicaciones de escritorio. Es relevante ahora porque la redaccion de PII en local, sin enviar datos a servicios en la nube, se ha convertido en un requisito habitual en herramientas de productividad y cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de Wismut/nym-pii-multilingual-small |
| Parametros totales | no disponible (modelo base de tipo small; repositorio de 0,3 GB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de inferencia de 510 tokens por fragmento (documentado por el autor) |
| Tipos de cuantizacion | el modelo base publica una variante int8 (usada en la evaluacion); el repo distribuye ONNX |
| Idiomas soportados | vi, en, de, fr, es, pt, ru, ja, zh, ko |
| Licencia | MIT |
| Formato de pesos | ONNX (libreria `onnx`) |
| Tarea | token-classification (81 etiquetas BIO) |
| Modelo base | Wismut/nym-pii-multilingual-small |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base sin modificaciones: un encoder transformer ModernBERT de escala small, con la misma tokenizacion y el mismo conjunto de 81 etiquetas BIO que el original. El fine-tune se realizo sobre texto de pantalla sintetico generado a partir de plantillas y contextos de interfaz (chats, correos, formularios, mapas, paginas de envio y pedidos, listas de contactos, UI de aplicaciones), en diez idiomas, con ocho modos de ruido OCR simulados: perdida de diacriticos, lineas rotas, espacios perdidos o duplicados y confusion de caracteres como l/I/1 u O/0. Las plantillas y los nombres propios usados en entrenamiento se excluyeron del conjunto de evaluacion.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de una tarea de etiquetado, el entrenamiento supervisado token a token es el enfoque declarado. La innovacion principal no es arquitectonica sino de dominio: la adaptacion a texto OCR ruidoso y la incorporacion del vietnamita, ausente en el modelo base. En inferencia, el autor documenta un flujo con softmax sobre las 81 etiquetas, umbral de probabilidad de 0,3 y restriccion al subconjunto de etiquetas mapeadas por la aplicacion, seguido de comprobaciones deterministas (Luhn para tarjetas, mod-97 para IBAN, validacion de fechas y longitudes de telefono).

## Capacidades

- Etiquetado token a token de PII con 81 etiquetas BIO: nombres, apellidos, direcciones, codigos postales, ciudades, correos, telefonos, fax, fechas de nacimiento, contrasenas, PIN, CVV, claves API, tarjetas, IBAN, SSN, identificadores gubernamentales, pasaportes, identificadores fiscales y permisos de conducir.
- Deteccion robusta frente a errores OCR: diacriticos perdidos, lineas cortadas, espacios corruptos y caracteres confundidos.
- Cobertura especifica de vietnamita: nombres con y sin tonos, mayusculas, texto descompuesto NFD e iniciales del estilo "N.H.P.".
- Multilingue en diez idiomas (vi, en, de, fr, es, pt, ru, ja, zh, ko).
- Diseñado para ejecutarse una vez por fotograma OCR, con texto concatenado por saltos de linea y ventanas de hasta 510 tokens cortadas preferentemente en fin de linea.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Su salida son etiquetas por token que la aplicacion agrupa en spans.

## Casos de uso

- Redaccion de PII en herramientas de captura de pantalla: el modelo procesa el texto OCR de cada fotograma y marca nombres, correos, contrasenas y direcciones antes de que el texto se almacene, gracias a su recall del 99,7-99,8% en nombres y direcciones sobre texto de pantalla.
- Cumplimiento y privacidad en aplicaciones de escritorio: integrado en un pipeline local con ONNX, permite anonimizar datos personales sin enviar contenido a la nube, lo que encaja con requisitos de RGPD en herramientas de productividad.
- Preprocesado de registros y logs: etiquetado de correos, telefonos e identificadores en texto de aplicaciones antes de persistirlo en sistemas de analitica.
- Atencion al cliente con datos sensibles: marcado de PII en transcripciones de chats y correos para su redaccion previa al envio a sistemas de ticketing o a modelos posteriores.
- Procesamiento de documentos escaneados en espanol y portugues: el modelo alcanza el 97,9% y el 91,7% en fechas de nacimiento y el 99,9% y 99,7% en direcciones sobre texto de pantalla en es y pt respectivamente, util para digitalizacion de formularios.
- Filtrado de datos en pipelines de entrenamiento: deteccion de PII en corpus multilingues (incluido japones, chino y coreano) antes de reutilizar texto para otros fines, con la salvedad de que en prosa real la mejora en nombres es moderada (78,2% frente a 77,3% del base).
- Enmascarado en aplicaciones de mapas y envios: identificacion de direcciones, codigos postales y numeros de pedido en pantallas de logistica, con la precaucion de excluir numeros precedidos de "#" o "№" en la deteccion de telefonos.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del autor sobre 8.400 documentos sinteticos de texto de pantalla en 10 idiomas, 7 contextos y 8 modos de ruido OCR, con las comprobaciones deterministas activadas y sin detectores regex. Se compara con Wismut/nym-pii-multilingual-small (variante int8) ejecutado del mismo modo. Recall agregada en todos los idiomas:

| Metrica (todas las lenguas) | Base | BetterRecall-NER-1.0 |
|---|---|---|
| Contrasenas | 47,3 | 97,2 |
| Tarjetas | 63,2 | 43,4 |
| Identificadores | 82,9 | 67,2 |
| Fechas de nacimiento | 36,2 | 80,8 |
| Correos | 76,0 | 99,1 |
| Telefonos | 89,9 | 52,0 |
| Nombres | 78,1 | 99,7 |
| Direcciones | 86,3 | 99,8 |
| Falsos positivos por 1.000 caracteres | 45,0 | 7,3 |

Recall de nombres en prosa real (Wikipedia, foros, noticias): 77,3% en el base frente a 78,2% en el fine-tune. Por idioma, suben vietnamita, ingles, aleman, espanol, frances, portugues y ruso; bajan coreano (-2,7 puntos) y japones (-1,3). En texto de pantalla, el modelo alcanza el 100% en contrasenas para ruso, japones y chino, y el 100% en nombres para japones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,3 GB en ONNX) y la escala small del modelo base, la inferencia cabe holgadamente en GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna con al menos unos pocos GB de VRAM; el modelo esta pensado para ejecucion ligera por fotograma, por lo que una RTX 4090 o una A100 estan sobredimensionadas para esta carga.
- GPU de consumo: si, cabe en cualquier GPU de consumo reciente e incluso en equipos sin GPU dedicada mediante ONNX Runtime en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), y por herencia del modelo base, herramientas compatibles con transformers/ModernBERT. No se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BetterRecall-NER-1.0 | no disponible (small) | ventana de 510 tokens | NER de PII afinado para texto OCR, 10 idiomas | MIT | ONNX en Hugging Face |
| Wismut/nym-pii-multilingual-small | no disponible (small) | no disponible | NER de PII multilingue general | MIT | Hugging Face (incluye int8) |
| Modelos NER multilingues genericos (p. ej. variantes de XLM-R) | variable | variable | NER generico, no especifico de PII | variable | Hugging Face |

La comparacion directa disponible es con su modelo base: BetterRecall-NER-1.0 mejora de forma clara en texto de pantalla (nombres, direcciones, contrasenas, correos y falsos positivos) pero empeora en recall aislada de tarjetas, identificadores y telefonos, por lo que el autor recomienda combinarlo con detectores deterministas. Para el resto de alternativas no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Recall aislada inferior al modelo base en tarjetas (43,4 frente a 63,2), identificadores (67,2 frente a 82,9) y telefonos (52,0 frente a 89,9): debe usarse junto con detectores regex para esos tipos.
- La mejora obtenida sobre texto sintetico de pantalla no se traslada por completo a prosa real: en nombres solo sube del 77,3% al 78,2%.
- Descenso de rendimiento en coreano (-2,7 puntos) y japones (-1,3) en prosa real respecto al base.
- El vietnamita esta cubierto mediante el fine-tune, pero el modelo base no fue entrenado en ese idioma, por lo que su comportamiento fuera de los dominios probados no esta garantizado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en el etiquetado; el umbral de 0,3 y las comprobaciones deterministas son parte del diseno y deben replicarse.
- Ventana de 510 tokens por fragmento: textos mas largos requieren troceado, preferiblemente en fin de linea.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las condiciones del modelo base y citar adecuadamente.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/BetterRecall-NER-1.0
- Modelo base: https://huggingface.co/Wismut/nym-pii-multilingual-small
