# GreenNode/GreenOCR

## Resumen

GreenOCR es un modelo de vision-lenguaje especializado en OCR y analisis de documentos, desarrollado por GreenNode y publicado en Hugging Face como un fine-tuning de lightonai/LightOnOCR-3-0.8B. Con aproximadamente 853 millones de parametros (0,85 B), resuelve el problema de la extraccion estructurada de informacion a partir de imagenes de documentos: texto, tablas y formulas, no solo transcripcion literal. La etiqueta de arquitectura en el Hub es `qwen3_5`, lo que apunta a una base de la familia Qwen 3.5 adaptada a la tarea de image-text-to-text.

Su relevancia ahora es doble: por un lado, ofrece una alternativa ligeramente mas grande y afinada que el modelo base de LightOn OCR (0,8 B), con enfasis declarado en tablas, formulas y modo conversacional; por otro, su licencia Apache 2.0 lo hace apto para despliegue comercial siempre que se cumpla el requisito de acceso restringido (gated) del repositorio. El modelo declara soporte únicamente para vietnamita (`vi`) e ingles (`en`), lo que lo posiciona en pipelines OCR de documentos en esos dos idiomas y no como una solucion multilingue general.

La especificacion publica es escasa: no hay model card con benchmarks, longitudes de contexto ni detalles de entrenamiento. Esta ficha recoge y separa lo que consta en los metadatos del Hub de lo que queda marcado como no disponible. El conteo de descargas (1) y likes (0) en el momento de la consulta indica que es un checkpoint recien publicado, sin validacion externa todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `qwen3_5` (etiqueta del Hub), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 852.985.920 (aprox. 0,85 B, segun metadatos de pesos del Hub) |
| Parametros activos | No aplica: no se declara que sea MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion publicada; al ser un checkpoint `safetensors` de 0,85 B es cuantificable a 4/8 bits con herramientas estandar (no confirmado por el autor) |
| Idiomas soportados | vietnamita (`vi`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (libreria `transformers`); tamano del repo 3,4 GB |

## Arquitectura y entrenamiento

GreenOCR se presenta como un fine-tuning del modelo lightonai/LightOnOCR-3-0.8B, que a su vez se apoya en una base multimodal de la familia Qwen 3.5 segun la etiqueta de arquitectura del Hub. Se trata, por tanto, de un modelo de vision-lenguaje con codificador visual y decodificador de lenguaje en el que la tarea de generacion es image-text-to-text: la imagen del documento entra como entrada visual y la salida es texto estructurado. Los metadatos indican explicitamente que el modelo trabaja tablas y formulas, ademas de OCR convencional, y que tiene un regimen conversacional, lo que sugiere entrenamiento con pares de instruccion multimodal del tipo "extrae esta tabla" o "transcribe esta formula" en lugar de solo transcripcion pagina a pagina.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la posible aplicacion de RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal o similar). Tampoco hay evidencia de que el autor haya modificado el tokenizador para las dos lenguas declaradas. Todo lo que excede el hecho del fine-tuning sobre LightOnOCR-3-0.8B debe considerarse no disponible.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de documentos, con salida en texto plano o estructurado.
- Parsing de documentos: extraccion de tablas y de formulas matematicas, segun los tags `tables` y `formulas` del Hub.
- Generacion conversacional multimodal (`conversational`): el modelo puede recibir instrucciones en lenguaje natural sobre la imagen y responder en texto.
- Idiomas cubiertos: vietnamita e ingles (tags `vi` y `en`). No se declara soporte de castellano ni de otras lenguas.
- Integracion con `transformers` mediante el pipeline `image-text-to-text`, con pesos en `safetensors`.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), es decir, apto para despliegue via la infraestructura de inference endpoints del proveedor.
- Tool calling / function calling, razonamiento multi-paso o modo thinking: no disponibilidad de documentacion que lo confirme, por lo que no se afirma.

## Casos de uso

- Digitalizacion de facturas y albaranes en vietnamita o ingles: el modelo puede recibir la imagen del documento y devolver texto y campos tabulares extraidos, lo que evita construir un pipeline separado de deteccion de tablas y OCR por columnas.
- Extraccion de tablas financieras para analitica: al declarar capacidad `tables`, GreenOCR es candidato para convertir capturas de balances o imagenes de hojas de calculo en estructuras de filas y columnas, que despues se depuran con un validador de esquema.
- Transcripcion de formulacion matematica: util en entornos educativos o editoriales donde llegan imagenes de formulas; el modelo genera una representacion textual de la formula en lugar de descartar ese bloque del documento.
- Clasificacion y enrutado de documentos en un flujo de negocio: usando la salida conversacional, una instruccion breve ("indica si este documento es un contrato o una factura") puede servir como primer paso antes de un OCR completo, reduciendo coste en documentos que no requieren procesado.
- Digitalizacion de archivo historico en vietnamita: el soporte declarado de `vi` lo hace adecuado para proyectos de busqueda o archivo donde el OCR generalista de OEM falla, siempre que se valide manualmente por la ausencia de metricas publicadas.
- Preprocesado para RAG sobre documentos escaneados: pasar paginas escaneadas por el modelo para obtener texto limpio e inyectarlo en un indice vectorial; su tamano de 0,85 B permite ejecutarlo en GPU de consumo, lo que abarata el reprocesado masivo de un corpus.
- Asistencia en revisión de contratos en ingles: alimentar el modelo con capturas de clausulas y pedir resumen o extracción de fechas e importes, aprovechando el modo conversacional para preguntas de seguimiento sobre la misma imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio del modelo no incluye tabla comparativa de metricas de OCR (por ejemplo, CER/WER, TEDS para tablas o metricas de formulas), ni referencias a evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,85 B de parametros, en `bfloat16`/`float16` se situa aproximadamente en 1,7 GB solo de pesos, mas la memoria del codificador visual y del cache de clave-valor; en cuantizacion de 8 bits baja a aproximadamente 0,9 GB y en 4 bits a unos 0,5 GB, siempre sin contar activaciones ni imagenes de alta resolucion.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia ejecutar el modelo en precision completa; tarjetas tipo RTX 3060/4060 (8-12 GB) o superiores como RTX 4090 o A100/H100 son adecuadas, y estas ultimas solo tienen sentido si se necesita alto throughput o contexto de imagen grande.
- Cabe en GPU de consumo: si, previsiblemente en cualquier tarjeta con 8 GB o mas, dado el tamano de parametros; no hay cifras oficiales delIngresor que confirmen el pico exacto.
- Opciones de despliegue: `transformers` con el pipeline `image-text-to-text` es la ruta soportada de forma explicita. Los metadatos marcan `endpoints_compatible`, lo que apunta a despliegue en Hugging Face Inference Endpoints. Servidores de alto rendimiento (vLLM, TGI) o `llama.cpp`/`Ollama` no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Idiomas | Estado |
|---|---|---|---|---|---|---|
| GreenNode/GreenOCR | 0,85 B | no disponible | OCR y parsing de documentos con tablas, formulas y modo conversacional | Apache 2.0 (repo gated) | vi, en | Publicado 2026-11, sin metricas |
| lightonai/LightOnOCR-3-0.8B | aprox. 0,8 B | no disponible | OCR de documentos (modelo base de GreenOCR) | no disponible en la informacion proporcionada | no disponible | Modelo base del que deriva |
| Otros modelos OCR multimodal de escala 1 B | no disponible | no disponible | OCR generalista | variable | no disponible | No se dispone de datos en la busqueda |

La comparacion concreta con alternativas de terceros no esta disponible: no hay metricas que permitan situar a GreenOCR frente a otros modelos de OCR. El unico contraste objetivo es con su modelo base, LightOnOCR-3-0.8B, del que GreenOCR anade aproximadamente 50 millones de parametros y un enfasis declarado en tablas, formulas y conversacion.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada sobre composicion del dataset de fine-tuning ni analisis de sesgos; al cubrir solo vietnamita e ingles, cualquier uso fuera de esas lenguas produce resultados no garantizados.
- Riesgo de alucinacion: en tareas OCR el riesgo tipico es la invencion de texto en zonas ilegibles, especialmente en tablas y formulas; dado que no hay benchmarks ni evaluaciones independientes, cualquier cifra de precision debe validarse en muestras propias antes de produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible, y el modelo no declara castellano; para documentos en espanol debe asumirse un comportamiento o inexistente o degradado.
- Restricciones de licencia: la ficha del Hub indica Apache 2.0, pero el repositorio es de acceso restringido (`gated`): es necesario aceptar las condiciones en Hugging Face antes de descargar pesos. La licencia del modelo base LightOnOCR-3-0.8B no se ha verificado en la informacion proporcionada y deberia comprobarse porque puede imponer condiciones adicionales.
- Madurez: el checkpoint tiene 1 descarga y 0 likes en el momento de la consulta y fue publicado el 9 de noviembre de 2026; no existe validacion externa.
- Caveat de despliegue: la compatibilidad con vLLM, Ollama o llama.cpp no esta confirmada; la ruta documentada es `transformers` con pipeline `image-text-to-text`.
- La cuantizacion no esta documentada por el autor; cualquier cuantizacion a 4 u 8 bits es una opcion del usuario y debe verificarse su impacto en la precision de extraccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenNode/GreenOCR
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Repositorio de LightOn (referencia del modelo base): https://github.com/lightonai
- No se han encontrado otros enlaces relevantes (papers, blogs, demos) en la informacion proporcionada.
