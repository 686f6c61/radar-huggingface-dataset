# lexometrica/lexo-outcome-ru

## Resumen

Lexo Outcome (lexometrica/lexo-outcome-ru) es un clasificador compacto de texto en ruso desarrollado por Lexometrica. Toma la parte resolutiva (operativa) de una sentencia de un tribunal arbitral de comercio ruso (arbitrazh) y determina si la demanda fue estimada en su totalidad, estimada parcialmente o desestimada. No predice el resultado de un caso: clasifica una sentencia ya emitida.

El modelo es un fine-tune de cointegrated/rubert-tiny2, con 29,19 millones de parametros y una ventana maxima de 2048 tokens. Su interes radica en la relacion coste/precision: alcanza un macro-F1 de 0,926 y una precision del 95,2 % en un conjunto de prueba de 497 decisiones, a unos 2 ms por documento en Apple Silicon con MPS (batch de 8), tres ordenes de magnitud mas rapido que un LLM en modo zero-shot que obtiene 0,940 de macro-F1 en el mismo conjunto.

Forma parte de la familia Lexo, un conjunto de modelos compactos y de proposito especifico para texto legal ruso. La relevancia practica esta en su uso como capa de extraccion estructurada en pipelines de analitica judicial: etiquetado masivo de resoluciones, construccion de series historicas por tipo de disputa y enrutado previo a revision humana, sin depender de reglas escritas a mano ni de inferencia con modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia rubert-tiny2, transformer encoder) |
| Parametros totales | 29.194.707 (~29,2 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (truncado desde el final con `truncation=True, max_length=2048`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; repo de 0,1 GB) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer BERT de tamano reducido, inicializado desde cointegrated/rubert-tiny2 y ajustado para clasificacion de secuencias con tres clases. La entrada esperada es exclusivamente la parte resolutiva de la sentencia, es decir, el texto que sigue a la formula «РЕШИЛ» (incluida su variante con espaciado de letras «Р Е Ш И Л»). No se ha evaluado el modelo sobre el texto completo de la sentencia.

Los datos proceden del banco de decisiones de los tribunales arbitrales rusos (ras.arbitr.ru), en la categoria de disputas sobre proteccion de la reputacion empresarial y en primera instancia. El conjunto consta de 2483 decisiones con una de las tres etiquetas: 1986 para entrenamiento (1157 desestimadas, 482 estimadas en su totalidad, 347 estimadas parcialmente) y 497 para prueba. Las etiquetas provienen de la ficha documental del tribunal, fijadas por personal judicial, sin anotacion manual. El autor informa de ruido en las etiquetas: de 100 decisiones de entrenamiento inspeccionadas, 5 estaban etiquetadas como estimadas en su totalidad de forma incorrecta segun el propio conteo. No se documenta el uso de RLHF ni de DPO, algo coherente con un encoder de clasificacion.

## Capacidades

- Clasificacion de texto en tres clases sobre la parte resolutiva de sentencias arbitrales rusas, con etiquetas devueltas en ruso tal como figuran en la ficha del tribunal: `В иске отказать полностью`, `Иск удовлетворить полностью` e `Иск удовлетворить частично`.
- Procesamiento de entradas de hasta 2048 tokens, con truncado por el final para textos mas largos.
- Inferencia de baja latencia: aproximadamente 2 ms por decision en Apple Silicon con MPS y batch de 8.
- Compatibilidad con el pipeline `text-classification` de transformers y con Text Embeddings Inference / endpoints compatibles (segun los tags del Hub).
- Sin soporte de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento explicito: es un clasificador discriminativo de una sola tarea.

## Casos de uso

- Etiquetado masivo de resoluciones judiciales: procesar lotes de sentencias de arbitrazh para construir un indice estructurado por resultado (desestimada, estimada total o parcialmente), con un coste computacional minimo gracias a los 2 ms por documento.
- Analitica de litigios por categoria: agregar tasas de estimacion parcial y de desestimacion en disputas de proteccion de la reputacion empresarial para detectar tendencias temporales o diferencias entre jurisdicciones.
- Enrutado previo a revision humana: usar la etiqueta y la puntuacion de confianza para ordenar los expedientes y priorizar la revision de los casos con menor seguridad, ya que el modelo alcanza precision de 1,00 en la clase desestimada frente a 0,88-0,89 en las clases minoritarias.
- Validacion de datos en un pipeline ETL legal: comprobar la coherencia entre la etiqueta registrada en la ficha del tribunal y el contenido de la parte resolutiva, detectando errores de clasificacion antes de alimentar bases analiticas.
- Extraccion de variables para modelos econometricos o de investigacion juridica: generar una variable dependiente binaria o ternaria a partir de texto no estructurado sin depender de expresiones regulares especificas de cada redaccion.
- Clasificacion en entornos con recursos limitados: al tratarse de 29,2 M de parametros y pesos de 0,1 GB, puede ejecutarse en CPU o en GPU de consumo integrada en servidores de produccion modestos, lo que permite desplegar el modelo junto a la base documental sin infraestructura dedicada.
- Preprocesado para un LLM posterior: filtrar o preetiquetar automaticamente miles de documentos con el clasificador y reservar el modelo generativo solo para los casos ambiguos, reduciendo el coste de inferencia en tres ordenes de magnitud segun los datos del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de prueba de 497 decisiones judiciales rusas (293 desestimadas, 126 estimadas en su totalidad, 78 estimadas parcialmente):

| Metrica | Valor |
|---|---|
| Macro F1 | 0,926 |
| Accuracy | 0,952 |

Desglose por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Desestimada | 1,00 | 0,98 | 0,99 | 293 |
| Estimada en su totalidad | 0,89 | 0,93 | 0,91 | 126 |
| Estimada parcialmente | 0,88 | 0,87 | 0,88 | 78 |

Matriz de confusion (filas: etiqueta real; columnas: salida del modelo):

| | Desestimada | En su totalidad | Parcialmente |
|---|---|---|---|
| Desestimada | 288 | 4 | 1 |
| En su totalidad | 1 | 117 | 8 |
| Parcialmente | 0 | 10 | 68 |

Comparativa de enfoques en el mismo conjunto de prueba:

| Metodo | Macro F1 | Accuracy |
|---|---|---|
| Reglas con expresiones regulares sobre la parte resolutiva | 0,949 | 0,962 |
| LLM zero-shot (qwen3.5) | 0,940 | 0,956 |
| Este modelo | 0,926 | 0,952 |
| TF-IDF + regresion logistica | 0,872 | 0,918 |
| Embeddings BGE-M3 congelados + regresion logistica | 0,829 | 0,891 |
| Linea base de clase mayoritaria | 0,247 | 0,590 |

El autor advierte de una varianza entre ejecuciones de 0,911 y 0,926 para dos entrenamientos con ajustes identicos sobre el mismo conjunto de prueba, y una validacion cruzada de 5 pliegues de 0,928 ± 0,013. Las diferencias inferiores a unos 0,015 deben considerarse ruido. La particion train/test se hace por documento, no por caso. El LLM zero-shot se evaluo con 0,940 de macro-F1; el modelo es aproximadamente tres ordenes de magnitud mas rapido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en fp32 para los 29,2 M de parametros; los pesos ocupan 0,1 GB en el repositorio. Con batch pequeno cabe holgadamente en cualquier GPU.
- GPU recomendadas: el autor reporta mediciones en Apple Silicon con MPS (batch de 8, ~2 ms por decision). No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna e incluso en hardware integrado; el cuello de botella no es la memoria sino el throughput del preprocesado.
- Opciones de despliegue: pipeline `text-classification` de transformers, Text Embeddings Inference y endpoints compatibles (segun los tags del Hub). No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: aproximadamente 2 ms por decision en Apple Silicon con MPS y batch de 8, segun el autor. No se ofrecen cifras para CPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo / enfoque | Parametros | Contexto | Macro F1 en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lexo Outcome (este modelo) | 29,2 M | 2048 tokens | 0,926 | MIT | Abierto en Hugging Face |
| Baseline de reglas (expresiones regulares) | no aplica | no aplica | 0,949 | no aplica | Codigo propio del autor |
| LLM zero-shot (qwen3.5) | no disponible | no disponible | 0,940 | no disponible en la informacion | Inferencia generalista |
| TF-IDF + regresion logistica | no disponible | no aplica | 0,872 | no aplica | Entrenamiento propio |
| Embeddings BGE-M3 congelados + regresion logistica | no disponible | no disponible | 0,829 | no disponible en la informacion | Disponible como embeddings |

No se han documentado comparaciones con otros clasificadores legales rusos especificos; la model card solo compara con los enfoques listados en la tabla.

## Limitaciones y advertencias

- Dominio restringido: entrenado con decisiones de tribunales arbitrales rusos de primera instancia y de la categoria de proteccion de la reputacion empresarial. La calidad en otras categorias de disputa, en tribunales de jurisdiccion general, en apelacion y en casacion no ha sido medida.
- Entrada especifica: debe alimentarse unicamente la parte resolutiva (tras «РЕШИЛ»). No se ha evaluado con el texto completo de la sentencia.
- Truncado: cualquier texto superior a 2048 tokens se recorta por el final, lo que puede eliminar informacion relevante en resoluciones largas.
- No es un modelo predictivo: clasifica sentencias ya dictadas y no sustituye la revision legal humana.
- Ruido en etiquetas: el autor detecto que 5 de 100 decisiones de entrenamiento inspeccionadas estaban mal etiquetadas como estimadas en su totalidad.
- Varianza de entrenamiento: dos ejecuciones identicas dieron 0,911 y 0,926; no deben interpretarse diferencias por debajo de 0,015 como mejoras o degradaciones reales.
- Particion por documento y no por caso: puede favorecer ligeramente las metricas en casos relacionados.
- Clases minoritarias mas debiles: la precision es de 0,89 y 0,88 para las clases «estimada en su totalidad» y «estimada parcialmente», frente a 1,00 en «desestimada»; el desequilibrio de clases (293 frente a 78 en el test) es notable.
- Rendimiento por debajo del baseline de reglas: el enfoque de expresiones regulares obtiene 0,949 frente a 0,926; el propio autor lo reconoce. El valor del modelo esta en no requerir reglas escritas a mano y en su transferibilidad a tareas donde estas no pueden formularse.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, con la obligacion de conservar el aviso de copyright y la licencia. No se indican restricciones adicionales de uso en la informacion disponible.
- No se documentan sesgos especificos mas alla del dominio y del desequilibrio de clases.

## Enlaces

- Hugging Face: https://huggingface.co/lexometrica/lexo-outcome-ru
- Modelo base: https://huggingface.co/cointegrated/rubert-tiny2
- Sitio del autor (Lexometrica): https://lexometrica.com/
- Banco de decisiones de los tribunales arbitrales rusos: https://ras.arbitr.ru/
