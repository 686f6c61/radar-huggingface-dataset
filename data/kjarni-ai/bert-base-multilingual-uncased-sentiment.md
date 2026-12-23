# kjarni-ai/bert-base-multilingual-uncased-sentiment

## Resumen

`kjarni-ai/bert-base-multilingual-uncased-sentiment` es un modelo de clasificacion de texto basado en BERT que predice valoraciones de 1 a 5 estrellas a partir de resenas de productos. No es un modelo nuevo: es un reempaquetado del modelo original `nlptown/bert-base-multilingual-uncased-sentiment`, con los pesos (`model.safetensors`) identicos byte a byte, preparado para ejecutarse localmente con la libreria Kjarni sin necesidad de Python, servidor ni servicio en la nube.

El modelo cubre seis idiomas (ingles, neerlandes, aleman, frances, italiano y espanol) y cuenta con 167.360.261 parametros. Su relevancia radica en que permite inferencia nativa en multiples lenguajes (Rust, C++, C#, Go, Python y linea de comandos) con un unico binario, lo que simplifica el despliegue en entornos de produccion donde no se quiere depender de un runtime de Python.

Al estar bajo licencia MIT y derivar de un modelo BERT multilingue ampliamente utilizado, resulta util para analisis de sentimiento a escala en catalogos de comercio electronico, moderacion de opiniones y sistemas de encuestas multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, `BertForSequenceClassification`) |
| Parametros totales | 167.360.261 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, nl, de, fr, it, es |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT multilingue sin distincion de mayusculas (`uncased`) configurado como `BertForSequenceClassification` con cinco clases, correspondientes a valoraciones de 1 a 5 estrellas. Los pesos son los del modelo original `nlptown/bert-base-multilingual-uncased-sentiment`, sin modificacion alguna: el archivo `model.safetensors` es identico byte a byte.

Los cambios introducidos por `kjarni-ai` son exclusivamente de empaquetado: se anade un `tokenizer.json` generado a partir del `vocab.txt` original y se regraban los archivos de configuracion y tokenizador con una version mas reciente de `transformers`. No se documenta en la informacion disponible el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), aunque segun la model card original el modelo fue evaluado sobre 5.000 resenas de productos retenidas por idioma.

## Capacidades

- Clasificacion de sentimiento en escala de 1 a 5 estrellas para resenas de productos.
- Clasificacion multilingue en ingles, neerlandes, aleman, frances, italiano y espanol.
- Devuelve puntuaciones de confianza por clase (distribucion sobre las cinco estrellas), no solo la etiqueta predicha.
- Ejecucion local nativa mediante la libreria Kjarni, con bindings en Python, Rust, C# (C++23), Go y linea de comandos.
- Compatibilidad con `transformers` de Hugging Face: los archivos cargan tambien en el ecosistema Python estandar.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador discriminativo.

## Casos de uso

- Analisis de sentimiento en catalogos de comercio electronico: clasificar automaticamente miles de resenas multilingues en una escala de 1 a 5 estrellas para calcular puntuaciones agregadas por producto y detectar caidas de satisfaccion.
- Moderacion y triaje de opiniones: priorizar resenas con prediccion de 1 estrella y alta confianza para revision humana en equipos de atencion al cliente.
- Encuestas de satisfaccion (NPS/CSAT): convertir respuestas abiertas en texto libre a una puntuacion numerica comparable entre idiomas.
- Analisis de feedback de soporte: procesar tickets o correos de clientes en varios idiomas para medir el tono y escalar casos negativos.
- Monitorizacion de reputacion de marca: agregar menciones en redes sociales o foros en seis idiomas y seguir la evolucion del sentimiento por region.
- Integracion en pipelines sin Python: desplegar el clasificador como binario nativo en servicios escritos en Rust, Go o C++ donde no se quiere mantener un entorno Python.
- Enriquecimiento de datos para investigacion: etiquetar corpus multilingues de resenas para entrenar o validar otros modelos de analisis de opinion.

## Benchmarks y rendimiento

La model card original reporta precision sobre 5.000 resenas de productos retenidas por idioma, midiendo la proporcion de predicciones exactas ("Exact") y dentro de una estrella ("Off by one"). La tabla aparece truncada en la informacion proporcionada, por lo que no se dispone de las cifras completas.

| Idioma | Exact | Off by one |
|---|---|---|
| no disponible (tabla truncada en la informacion) | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 670 MB segun la model card (tamano del modelo descargado); el repositorio completo ocupa 1,3 GB.
- GPU recomendadas: no se especifican; al ser un modelo BERT base de 167 M de parametros, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1060, RTX 3060, RTX 4090, etc.). Tambien funciona en CPU, como muestra el ejemplo de la model card (`Device: Cpu`).
- Opciones de despliegue: libreria Kjarni (nativa, con bindings en Python, Rust, C#, C++ y Go), linea de comandos `kjarni classify`, y `transformers` de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `kjarni-ai/bert-base-multilingual-uncased-sentiment` | 167,4 M | no disponible (BERT base: 512) | en, nl, de, fr, it, es | MIT | Reempaquetado para Kjarni; pesos identicos al original |
| `nlptown/bert-base-multilingual-uncased-sentiment` | 167,4 M | no disponible (BERT base: 512) | en, nl, de, fr, it, es | no disponible en la informacion | Modelo original; requiere `transformers` |
| Alternativas de clasificacion de sentimiento multilingue | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un clasificador de sentimiento especifico de resenas de productos; su uso en dominios distintos (noticias, redes sociales, textos tecnicos) puede degradar la precision.
- La salida es una distribucion sobre cinco clases; en textos ambiguos o mixtos la prediccion puede ser poco fiable (el ejemplo de la model card muestra "C'est correct, sans plus." clasificado como 3 estrellas con 0.76 de confianza).
- No es un modelo generativo: no produce texto, no razona ni soporta instrucciones.
- La longitud de contexto no se documenta en la informacion proporcionada; al derivar de BERT base, el limite habitual es de 512 tokens, por lo que resenas largas pueden truncarse.
- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado con resenas, puede reflejar sesgos de los datos originales.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en textos fuera de dominio.
- Licencia MIT: permite uso comercial sin restricciones significativas, aunque conviene verificar la licencia del modelo base original (`nlptown/bert-base-multilingual-uncased-sentiment`), no disponible en la informacion proporcionada.
- El modelo depende de la libreria Kjarni 0.9.5 (probado con esa version); versiones distintas pueden requerir ajustes.
- El repositorio incluye archivos de configuracion regrabados con una version mas reciente de `transformers`, lo que puede afectar la compatibilidad con versiones antiguas de la libreria.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/bert-base-multilingual-uncased-sentiment
- Modelo base original: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Documentacion de Kjarni: https://kjarni.ai
- Instalacion de Kjarni: https://kjarni.ai/install.sh
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Libreria Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
