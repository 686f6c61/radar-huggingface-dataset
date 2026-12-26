# asm3515/roberta-base-agnews-lora

## Resumen

`asm3515/roberta-base-agnews-lora` es un adaptador LoRA de rango 8 montado sobre el encoder `FacebookAI/roberta-base` para clasificar noticias en cuatro categorias (World, Sports, Business y Sci/Tech) a partir del dataset AG News. Lo publica Ajinkya Shekhar More (usuario `asm3515`, Universidad de Purdue) como artefacto reproducible de su tesis y del articulo presentado en IEEE SoutheastCon 2026 sobre robustez adversarial en fine-tuning con parametros eficientes (PEFT).

El modelo resuelve una tarea concreta de clasificacion de texto corto en ingles: recibe titulares y sumarios de noticias y devuelve una de las cuatro etiquetas. Su relevancia no esta en el rendimiento bruto (94,29 % de accuracy en el split de test de AG News), sino en que viene acompanado de mediciones de ataque adversarial (TextFooler, TextBugger, BAE) que documentan cuanto se degrada bajo perturbaciones de redaccion, un dato poco habitual en el ecosistema open source.

Tecnicamente es un transformer encoder de 12 capas y 768 dimensiones ocultas (base de RoBERTa) con un adaptador LoRA de rango 8 sobre las proyecciones `key`, `query` y `value`. El contexto maximo util es el de RoBERTa-base: 512 tokens. El repo pesa 0,0 GB porque solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con adaptador LoRA |
| Parametros totales | No disponible (peso del adaptador LoRA de rango 8 sobre 124 M del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors a precision completa) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha / dropout | 8 / 32 / 0,1 (aplicado a `key`, `query`, `value`) |
| Numero de clases | 4 (LABEL_0 World, LABEL_1 Sports, LABEL_2 Business, LABEL_3 Sci/Tech) |
| Biblioteca | PEFT (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base es `FacebookAI/roberta-base`, un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atencion (aproximadamente 124 millones de parametros), preentrenado por Facebook AI con 160 GB de texto en ingles. Sobre esa columna vertebral se anade una cabeza de clasificacion de secuencia con 4 etiquetas y un adaptador LoRA de rango 8 y alpha 32 aplicado a las proyecciones de key, query y value, con dropout de 0,1. El adaptador se entrena durante 5 epocas con learning rate 5e-5, batch size 16, optimizador Adam y semilla 42 sobre el dataset `fancyzhx/ag_news` (120 000 noticias de entrenamiento en cuatro categorias).

El registro de entrenamiento del autor muestra una perdida de entrenamiento que baja de 0,2384 (epoca 1, paso 7500) a 0,1641 (epoca 5, paso 37500), con una perdida de validacion que decrece de 0,2120 a 0,1859. El autor advierte que el checkpoint subido puede provenir de una epoca anterior a la ultima, de modo que el artefacto no necesariamente coincide con el mejor punto de validacion. No se documenta uso de RLHF ni DPO: es un ajuste supervisado clasico de clasificacion, con la peculiaridad de que la seleccion de hiperparametros y el analisis de robustez se enmarcan en un estudio comparativo frente a fine-tuning completo.

## Capacidades

- Clasificacion de texto multiclase en 4 categorias tematicas de noticias (World, Sports, Business, Sci/Tech).
- Procesamiento de titulares y sumarios noticiosos en ingles, con truncado a 512 tokens.
- Fusión de los pesos LoRA al modelo base mediante `merge_and_unload()` para obtener un modelo único standalone.
- Evaluacion de robustez adversarial documentada con TextFooler, TextBugger y BAE (medida en la tesis del autor, no reejecutada en este upload concreto).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue: limitada al ingles; el autor advierte de peor rendimiento fuera de ese idioma.

## Casos de uso

- Clasificacion de feeds de noticias: en un pipeline de agregacion RSS, el modelo etiqueta automaticamente cientos de titulares por segundo assignandoles una de las cuatro categorias y permite enrutarlos a secciones concretas de un portal.
- Moderacion y triaje de contenido editorial: un medio puede preclasificar entradas de usuarios o comentarios y derivar a revision humana las que caen en categorias sensibles (Sci/Tech o Business), reduciendo carga manual.
- Etiquetado de datasets de dominio publico: como adaptador ligero y de licencia MIT, sirve para generar etiquetas preliminares a escala y usarlas como preanonimizado en proyectos de investigacion sobre sesgo o medios.
- Investigacion academica en robustez adversarial: el artefacto incluye el protocolo de ataque (TextFooler 80,5 %, TextBugger 49,4 %, BAE 17,2 %) y sirve como linea base reproducible para comparar metodos PEFT frente a fine-tuning completo.
- Prototipado rapido de clasificadores tematicos en entornos con poca VRAM: al ser solo un adaptador LoRA, se puede cargar sobre una instancia gratuita de GPU compartida o incluso en CPU, y luego fusionar y desplegar como modelo estandar.
- Analisis de cobertura mediatica: combinado con un scraper, permite medir la proporcion diaria de noticias de Sci/Tech o Business frente a Sports y World en un corpus historico dado.
- Generacion de conjuntos de test debiles para otros modelos: clasificar titulares con este modelo y usar las etiquetas para entrenar o evaluar modelos teachers en escenarios de destilacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), sobre el split de test de AG News (7 600 ejemplos, truncado a 512 tokens, medido en diciembre de 2026):

| Dataset / split | Metrica | Valor |
|---|---|---|
| AG News test | Accuracy | 0,9429 |
| AG News test | Macro F1 | 0,9429 |

Tasa de exito de ataques adversariales (tomada de la tesis del autor; el propio autor indica que no se ha reejecutado sobre este upload):

| Ataque | Tasa de exito (menor es mejor) |
|---|---|
| TextFooler | 80,5 % |
| TextBugger | 49,4 % |
| BAE | 17,2 % |

Registro de entrenamiento reportado (por epoca):

| Epoca | Training loss | Validation loss |
|---|---|---|
| 1 | 0,2384 | 0,2120 |
| 2 | 0,2004 | 0,1931 |
| 3 | 0,1787 | 0,1968 |
| 4 | 0,1733 | 0,1880 |
| 5 | 0,1641 | 0,1859 |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, ni comparativas directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: 0,3-0,5 GB en FP32 por los pesos del adaptador; el modelo base RoBERTa-base en FP32 ocupa aproximadamente 500 MB, y en FP16 unos 250 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (T4, RTX 3060, RTX 4090, A100/H100). Al ser un encoder pequeno, no requiere GPU de datacenter.
- Si cabe en GPU de consumo: si, en practicamente cualquier GPU de los ultimos 10 anos, y tambien en CPU con latencias de decenas de milisegundos por ejemplo.
- Opciones de despliegue: `transformers` + `peft` para inferencia del adaptador; tras `merge_and_unload()` se puede exportar a ONNX o TorchScript; tambien es compatible con `text-embeddings-inference`, `Optimum` y servidor Hugging Face TGI, aunque no se documenta soporte especifico de vLLM o llama.cpp (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (base de 124 M y texto truncado a 512 tokens), se espera inferencia en el rango de pocos milisegundos por ejemplo en GPU moderna, pero el autor no aporta medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asm3515/roberta-base-agnews-lora | Adaptador LoRA rango 8 sobre 124 M | 512 tokens | 0,9429 (declarado por el autor) | MIT | Hugging Face |
| FacebookAI/roberta-base + cabeza de clasificacion (fine-tuning completo) | 124 M | 512 tokens | No disponible en la informacion | MIT | Hugging Face |
| `textattack/roberta-base-ag-news` (referencia historica de la comunidad) | 124 M | 512 tokens | No disponible en la informacion | MIT (modelo base) | Hugging Face |

Nota: no se dispone de datos comparativos verificados de otros modelos en la informacion proporcionada; la comparativa se limita a familia y licencia. El propio autor senala que, en 54 comparaciones cara a cara entre LoRA y fine-tuning completo, el fine-tuning completo gano 27 y LoRA 26, con un empate.

## Limitaciones y advertencias

- Vulnerabilidad adversarial documentada: los ataques TextFooler (80,5 % de exito), TextBugger (49,4 %) y BAE (17,2 %) demuestran que cambios minimos de redaccion pueden alterar la prediccion. No debe usarse en produccion donde un atacante pueda manipular el texto de entrada sin protecciones adicionales.
- Monolingue: entrenado solo con noticias en ingles; el rendimiento en otros idiomas no esta documentado y el autor advierte de caida esperable.
- Dominio restringido: solo cubre las cuatro etiquetas de AG News; no es un clasificador generico y su comportamiento fuera de noticias (por ejemplo, opiniones o redes sociales) no esta evaluado.
- Sin auditoria de sesgos: el autor indica explicitamente que el modelo se creo con fines de investigacion y no se ha revisado por sesgo.
- Checkpoint no equivalente al mejor punto de validacion: el autor advierte de que el artefacto puede proceder de una epoca anterior a la 5, por lo que la perdida de validacion real del checkpoint subido no esta garantizada.
- Tasa de descargas y likes practicamente nulas (4 descargas, 0 likes en la fecha de consulta); no hay evidencia de uso productivo ni de soporte activo de la comunidad.
- Metrica declarada como no verificada (`verified: false`) en el model-index: los resultados son autoinformados.
- Licencia MIT heredada del modelo base: permisiva y apta para uso comercial, pero el autor no ofrece garantias sobre robustez ni sobre rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/roberta-base-agnews-lora
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Repositorio con tablas de resultados: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
