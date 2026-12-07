# analystai-hq/chunk-furniture-mdeberta-v1

## Resumen

chunk-furniture-mdeberta-v1 es un clasificador de texto derivado de microsoft/mdeberta-v3-base (278,8 millones de parametros) que separa el "mobiliario" de documentos y paginas web —banners de cookies, menus de navegacion, avisos legales, cabeceras y pies de pagina, indices y bloques de copyright— del contenido sustantivo antes de indexar en un pipeline RAG o de pasarlo a un LLM para extraccion. Lo desarrolla AnalystAI con ANA Studio y esta pensado para ejecutarse en CPU dentro de una cascada de tres vias (furniture / content / escalate).

El modelo se entrena mediante destilacion Soft-KL sobre particiones disjuntas por documento y aplica un escalado de temperatura calibrado sobre un conjunto de validacion retenido (T = 0.5537). Su interes practico es que permite descartar ruido estructural de forma barata y local antes de gastar tokens en un modelo generativo, reduciendo el coste y mejorando la precision del contexto recuperado.

La relevancia actual viene de la explosion de pipelines RAG que ingieren documentos web y PDFs con mucho ruido de plantilla: un encoder pequeno, calibrado y desplegable en CPU cubre esa necesidad sin depender de GPUs ni de APIs externas. El contexto de entrada esta limitado a 384 tokens por fragmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (mDeBERTa-v3-base) con cabeza de clasificacion de secuencia |
| Parametros totales | 278.810.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | FP32 obligatorio; el autor desaconseja explicitamente la cuantizacion INT8 de DeBERTa-v3 |
| Idiomas soportados | en, vi, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (furniture / content) con banda de escalado |
| Calibracion | Temperature Scaling, T = 0.5537 (calibration.json) |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

La base es mDeBERTa-v3-base, un encoder transformer multilingue con atencion desenredada (disentangled attention) y embeddings relativos de posicion, sobre el que se anade una cabeza de clasificacion de dos clases. El modelo recibe un texto compuesto por el titulo (hasta 300 caracteres) y el pasaje (hasta 1000 caracteres, truncado a 384 tokens) y devuelve logits para las clases furniture y content.

El entrenamiento usa destilacion Soft-KL sobre particiones disjuntas por documento, lo que evita fuga de informacion entre train y test. Sobre el modelo destilado se aplica Temperature Scaling calibrado sobre un conjunto retenido, con T = 0.5537, para que las probabilidades sean utilizables como umbrales operativos en la cascada. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, aunque por la naturaleza del problema se infiere un corpus de fragmentos de documentos y web etiquetados como mobiliario o contenido.

## Capacidades

- Clasificacion binaria de fragmentos de texto en mobiliario (boilerplate) o contenido sustantivo.
- Deteccion especifica de banners de cookies, menus de navegacion, avisos legales, cabeceras y pies, indices y bloques de copyright.
- Salida probabilistica calibrada apta para umbrales operativos y para una cascada de tres vias.
- Funcionamiento en CPU con coste practicamente nulo, orientado a pre-filtrado masivo.
- Soporte multilingue (al menos ingles y vietnamita, con la etiqueta multilingual heredada de mDeBERTa-v3).
- No incluye tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento; es un encoder de clasificacion puro.

## Casos de uso

- Limpieza previa a indexacion RAG: cada fragmento extraido de una web o PDF se puntua con el modelo; los que superan 0.90 de probabilidad de mobiliario se descartan antes de generar embeddings, reduciendo el ruido y el coste de almacenamiento vectorial.
- Reduccion de coste en extraccion con LLM: al eliminar cabeceras, pies y avisos legales antes de enviar el texto al modelo generativo, se disminuyen los tokens de entrada y se mejora la relacion senal-ruido del contexto.
- Ingesta masiva de documentacion corporativa: el modelo se ejecuta en CPU dentro de un sidecar FastAPI y permite procesar lotes grandes sin consumir GPU, manteniendo la GPU libre para el modelo generativo.
- Auditoria en sombra de pipelines existentes: con el kit de auditoria del autor se puede medir cuantos fragmentos se descartarian y cuantos son contenido real, para validar los umbrales antes de activar el borrado.
- Filtrado de resultados de scraping: en un crawler o agregador de noticias, el modelo separa el cuerpo del articulo de menus y bloques de copyright antes de almacenar.
- Gating en cascada con escalado: los fragmentos en la banda incierta (0,10 < p < 0,90) se envian a un segundo clasificador o a un LLM, mientras que los extremos se resuelven localmente, lo que en el conjunto de test deja el 90,34% resuelto con un 99,09% de precision.
- Preprocesado de datasets para fine-tuning: filtrar mobiliario de corpus web antes de construir datasets de entrenamiento o evaluacion.

## Benchmarks y rendimiento

Conjunto de test bloqueado: 5.000 fragmentos no vistos de 509 documentos no vistos, con T = 0.5537.

| Metrica | Valor |
|---|---|
| ROC-AUC | 0,9921 |
| Exactitud global | 96,18% |
| Brier score | 0,0285 |

Rendimiento de la cascada en test bloqueado:

| Banda (furniture_min / content_max) | Resuelto localmente | Precision en resueltos | Contenido real borrado por error | Mobiliario no detectado |
|---|---:|---:|---:|---:|
| 0,85 / 0,15 | 92,08% (4.604/5.000) | 98,59% | 9 (0,22%) | 56 |
| 0,90 / 0,10 | 90,34% (4.517/5.000) | 99,09% | 4 (0,10%) | 37 |
| 0,95 / 0,10 | 89,02% (4.451/5.000) | 99,12% | 2 (0,05%) | 37 |

Auditoria en sombra en produccion: 1.500 fragmentos no vistos de 47 documentos en vivo.

| Banda (furniture_min / content_max) | Resuelto localmente | Precision en resueltos | Contenido real borrado por error | Mobiliario no detectado |
|---|---:|---:|---:|---:|
| 0,85 / 0,15 | 83,8% (1.257/1.500) | 98,41% | 3 | 17 |
| 0,90 / 0,10 | 80,2% (1.203/1.500) | 98,75% | 0 | 15 |
| 0,95 / 0,10 | 78,5% (1.178/1.500) | 98,73% | 0 | 15 |

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU en FP32; 278,8 M de parametros ocupan aproximadamente 1,1 GB en memoria.
- GPU: no es necesaria; si se usa, cualquier GPU con al menos 2 GB de VRAM en FP32 es suficiente (por ejemplo, GTX 1650, RTX 3060 o superiores). No se recomienda cuantizar a INT8.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Despliegue: transformers con PyTorch en FP32, sidecar FastAPI (proporcionado por el autor) y servicio HTTP para integrarlo en pipelines. No se documenta soporte especifico para vLLM, TGI o llama.cpp, que no aplican a un encoder de clasificacion de este tipo.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; el diseno apunta a coste nulo por inferencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chunk-furniture-mdeberta-v1 | 278,8 M | 384 | Clasificacion de mobiliario para RAG | MIT | Hugging Face |
| microsoft/mdeberta-v3-base | 278,8 M | 512 | Encoder base multilingue | MIT | Hugging Face |
| Filtros heuristicos o reglas (regex) | no aplica | no aplica | Deteccion de boilerplate por patrones | variable | no aplica |

La comparacion con benchmarks frente a otros clasificadores de boilerplate no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado para una cascada de tres vias con umbrales recomendados 0,90 / 0,10; no debe usarse como borrado duro con umbral unico al 100%.
- La banda incierta (0,10 < p < 0,90) debe escalarse a otro modelo o conservar el fragmento ante la duda.
- Ventana de contexto de 384 tokens: no inspecciona la estructura multipagina del documento ni relaciones entre fragmentos.
- Requiere cargar en FP32 y aplicar la temperatura T = 0,5537; el autor desaconseja cuantizar a INT8.
- Riesgo de falsos negativos: en produccion quedaron sin detectar entre 15 y 17 fragmentos de mobiliario segun la banda; no es un filtro perfecto.
- Sesgos: no se documentan sesgos especificos, pero al derivar de mDeBERTa-v3 hereda los del corpus de entrenamiento de la base y del corpus de destilacion, no publicado en detalle.
- Cobertura linguistica limitada a en, vi y multilingue generico; el rendimiento en castellano no esta validado en la informacion disponible.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones de la model card y del modelo base.
- Riesgo de alucinacion no aplica al ser un clasificador, pero sus probabilidades deben tratarse como senal calibrada, no como certeza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/analystai-hq/chunk-furniture-mdeberta-v1
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Kit de codigo, entrenador, sidecar FastAPI y auditor en sombra: https://github.com/analystai-hq/small-gate-kit
- AnalystAI: https://analystai.ai
- ANA Studio: https://anastudio.co
