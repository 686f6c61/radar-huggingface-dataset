# asm3515/bert-base-uncased-agnews-lora

## Resumen

`asm3515/bert-base-uncased-agnews-lora` es un adaptador LoRA de rango 8 sobre el encoder `google-bert/bert-base-uncased` (BERT base, aproximadamente 110 millones de parametros en el modelo base) especializado en clasificacion de noticias en cuatro categorias: World, Sports, Business y Sci/Tech. Lo publica Ajinkya Shekhar More (usuario `asm3515`), autor de una tesis de master en Purdue University y de un articulo en IEEE SoutheastCon 2026 sobre robustez adversarial de tecnicas de ajuste eficiente de parametros (PEFT).

El modelo resuelve una tarea concreta: dado un titular o sumario de noticia en ingles, predecir su tematica con un 93,3 % de accuracy y 0,933 de F1 macro sobre el conjunto de test completo de AG News (7.600 ejemplos). Su relevancia no es tanto el rendimiento en si, que es el esperable para BERT base afinado sobre AG News, sino que sirve como artefacto reproducible de un estudio comparativo entre LoRA y ajuste completo frente a ataques adversariales de texto.

Al ser un adaptador y no un modelo completo, su huella en disco es minima (el repositorio ocupa 0,0 GB en la ficha de Hugging Face) y requiere cargar primero el modelo base. Esta pensado para investigacion academica, no para despliegues de produccion sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (12 capas, 768 de dimension oculta, 12 cabezas de atencion) con adaptador LoRA |
| Parametros totales | No disponible de forma explicita; el modelo base google-bert/bert-base-uncased tiene aproximadamente 110 M parametros, mas los pesos LoRA del adaptador |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (limite posicional de BERT; la evaluacion se hizo truncando a 512 tokens) |
| Tipos de cuantizacion | No disponible (no se documentan versiones cuantizadas; el adaptador se distribuye en precision de entrenamiento junto al base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o PyTorch |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones `key`, `query` y `value` de la atencion de BERT base con rango 8, alpha 32 y dropout 0.1. Se entrena con 5 epocas, tasa de aprendizaje 3e-05, tamano de lote 16, optimizador Adam y semilla 42, sobre el dataset `fancyzhx/ag_news` (clasificacion de noticias en cuatro clases). La cabecera de clasificacion se instancia con `num_labels=4` sobre `AutoModelForSequenceClassification`. El registro de entrenamiento muestra una perdida de entrenamiento que baja de 0,2785 en la epoca 1 a 0,1915 en la epoca 5, y una perdida de validacion que desciende de 0,2489 a 0,2202; la model card advierte de que el checkpoint guardado puede corresponder a una epoca anterior a la ultima.

El interes tecnico del modelo proviene del trabajo de investigacion asociado: comparar si el ajuste con LoRA hace a los modelos mas vulnerables a ataques adversariales que el ajuste completo. Segun la model card, en 54 comparaciones cara a cara el ajuste completo gano en 27, LoRA en 26 y hubo un empate, lo que sugiere que LoRA no introduce un compromiso claro de robustez. No se documenta uso de RLHF ni DPO, algo esperable en un encoder de clasificacion.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias fijas de noticias: `LABEL_0` (World), `LABEL_1` (Sports), `LABEL_2` (Business) y `LABEL_3` (Sci/Tech).
- Procesamiento de titulares y sumarios de noticias de hasta 512 tokens.
- Inferencia como adaptador PEFT cargable sobre BERT base, con opcion de fusionar (`merge_and_unload()`) para obtener un modelo autonomo.
- Capacidad de evaluacion de robustez adversarial: el modelo se emplea en el estudio para medir tasas de exito de ataques de texto (TextFooler, TextBugger, BAE).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador con cabecera de cuatro clases.
- Sin modo de razonamiento extendido ni plantillas de chat.

## Casos de uso

- Clasificacion automatica de agregadores de noticias: el modelo etiqueta titulares y sumarios en categorias World, Sports, Business y Sci/Tech, adecuado para pre-filtrar o enrutar contenido en un pipeline de sindicacion donde el texto es corto y en ingles.
- Enrutado interno de alertas de prensa: en un sistema de monitorizacion de medios, el clasificador asigna cada mencion a una seccion editorial para dirigirla al equipo correspondiente (economia, deportes, tecnologia, internacional).
- Investigacion academica sobre robustez adversarial: reproduce los experimentos del estudio que compara LoRA y ajuste completo frente a ataques como TextFooler o BAE, sirviendo como referencia controlada.
- Evaluacion de tecnicas PEFT: base para comparar distintos rangos de LoRA, metodos de adaptacion o estrategias de defensa (fine-tuning adversario, regularizacion) sobre una tarea estandar como AG News.
- Clasificacion de noticias como etapa previa a modelos generativos: usar este encoder ligero como router de un sistema RAG o de resumen de noticias, donde la etiqueta determina que generador o que fuentes consultar.
- Generacion de conjuntos de datos etiquetados para dominios especificos: aplicar el modelo como anotador debil sobre corpus de prensa en ingles y despues depurar manualmente los casos con baja confianza (logits proximos entre clases).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por terceros):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Clasificacion de texto | AG News (`fancyzhx/ag_news`) | test | Accuracy | 0,9329 |
| Clasificacion de texto | AG News (`fancyzhx/ag_news`) | test | Macro F1 | 0,9329 |

El autor especifica que la evaluacion se realizo en diciembre de 2026 sobre el conjunto completo (7.600 ejemplos) truncando el texto a 512 tokens.

Tasas de exito de ataques adversariales declaradas en la tesis (no re-ejecutadas sobre este upload concreto; menor es mejor):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 84,5 % |
| TextBugger | 58,5 % |
| BAE | 17,4 % |

Registro de entrenamiento por epoca:

| Perdida de entrenamiento | Epoca | Paso | Perdida de validacion |
|---|---|---|---|
| 0,2785 | 1.0 | 7.500 | 0,2489 |
| 0,232 | 2.0 | 15.000 | 0,2331 |
| 0,1996 | 3.0 | 22.500 | 0,2291 |
| 0,2062 | 4.0 | 30.000 | 0,2213 |
| 0,1915 | 5.0 | 37.500 | 0,2202 |

## Requisitos de hardware

- VRAM para inferencia: el modelo base BERT base (aproximadamente 110 M parametros) junto con el adaptador ocupa del orden de 400-500 MB en float32 y alrededor de 220 MB en float16; no se han publicado mediciones del autor para este artefacto.
- Cabe en cualquier GPU consumer actual, incluidas GTX 1060 6 GB, RTX 2060, RTX 3050 y superiores, y tambien funciona en CPU para inferencia por lotes pequenos.
- GPUs de datacenter como A100 o H100 no son necesarias para esta tarea; resultan utiles solo si se procesan millones de ejemplos en batch o se realizan ataques adversariales masivos.
- Opciones de despliegue: libreria PEFT + Transformers en PyTorch; tras `merge_and_unload()` puede exportarse a formato compatible con ONNX Runtime, TorchScript o vLLM/llama.cpp (este ultimo solo si se convierte previamente a GGUF mediante herramientas externas, no documentadas por el autor).
- Latencia y throughput: no disponibles; dado el tamano del modelo cabria esperar decenas de miles de inferencias por segundo en una GPU moderna, pero no hay cifras publicadas.
- La fusion del adaptador con el base evita cargar PEFT en produccion, simplificando el despliegue.

## Comparativa con modelos similares

No se han documentado comparativas del autor frente a otros modelos. A modo de referencia de la categoria, se pueden mencionar alternativas conocidas de clasificacion de noticias en ingles, aunque la tabla no refleja datos publicados por el autor:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| asm3515/bert-base-uncased-agnews-lora | Aprox. 110 M (base) + LoRA r=8 | 512 tokens | Apache-2.0 | HF, PEFT | Adaptador de investigacion sobre AG News |
| google-bert/bert-base-uncased | Aprox. 110 M | 512 tokens | Apache-2.0 | HF | Modelo base preentrenado, sin cabecera |
| DistilBERT base uncased (destilado) | Aprox. 66 M | 512 tokens | Apache-2.0 | HF | Mas ligero y rapido, requiere fine-tuning propio |
| RoBERTa base | Aprox. 125 M | 512 tokens | MIT | HF | Referencia habitual para AG News y clasificacion de noticias |

Rendimiento comparativo frente a estos modelos: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Vulnerabilidad adversarial documentada: una alteracion minima de palabras puede cambiar la prediccion (TextFooler consigue cambiar respuestas correctas en el 84,5 % de los casos). No debe usarse en entornos donde un atacante pueda manipular el texto sin defensas adicionales.
- Sesgos: el autor indica explicitamente que el modelo no ha sido auditado para sesgo; entrenado solo sobre titulares y sumarios de AG News, puede reproducir los sesgos del corpus.
- Idioma: solo ingles; el rendimiento decae fuera del dominio de noticias en ingles.
- Dominio acotado: entradas largas, conversacionales o fuera de estilo periodistico pueden degradar la accuracy; el truncado a 512 tokens descarta informacion del final de textos largos.
- Licencia: Apache-2.0, permite uso comercial y modificacion siempre que se conserve el aviso de licencia y atribucion; se heredan ademas las condiciones del modelo base.
- Uso previsto: el autor senala que fue construido para investigacion y no para produccion; el checkpoint guardado puede no corresponder a la ultima epoca de entrenamiento.
- Verificacion de resultados: las metricas del model-index estan marcadas como no verificadas por terceros y las tasas de ataque proceden de la tesis, no re-ejecutadas sobre este upload concreto.
- Al ser un adaptador, requiere descargar el modelo base `google-bert/bert-base-uncased` y mantener la version exacta de PEFT/Transformers para asegurar compatibilidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/asm3515/bert-base-uncased-agnews-lora
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis en Purdue University: https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Sitio personal del autor: https://www.theasmtheory.com
- Perfil GitHub del autor: https://github.com/Asm3515
- Perfil LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
