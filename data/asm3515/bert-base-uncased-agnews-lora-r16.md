# asm3515/bert-base-uncased-agnews-lora-r16

## Resumen

bert-base-uncased-agnews-lora-r16 es un adaptador LoRA de rango 16 sobre el modelo base google-bert/bert-base-uncased, publicado por asm3515 (Ajinkya Shekhar More) y orientado a clasificación de noticias en cuatro categorias (World, Sports, Business y Sci/Tech) sobre el conjunto de datos AG News. El adaptador fue entrenado en el marco de una tesis de maestria y un articulo de IEEE SoutheastCon 2026 sobre robustez adversarial de metodos de ajuste eficiente de parametros.

El modelo resuelve una tarea concreta de clasificacion de texto corto (titulares y sumarios de noticias en ingles) con una huella de almacenamiento minima, ya que solo se publican los pesos del adaptador y no una copia completa de BERT. Su relevancia actual es doble: por un lado, es un ejemplo reproducible de fine-tuning con PEFT sobre un backbone ampliamente conocido; por otro, aporta datos empiricos sobre si el ajuste con LoRA degrada o no la resistencia a ataques adversariales frente al fine-tuning completo.

La evaluacion declarada por el autor sobre el split de test de AG News (7.600 ejemplos) reporta un 92,2 % de accuracy y un 0,9218 de Macro F1, con una ventana de contexto efectiva limitada a 512 tokens por la arquitectura BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bert-base-uncased) con adaptador LoRA (rank 16, alpha 32, dropout 0,1) aplicado a las proyecciones key, query y value |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base bert-base-uncased tiene aproximadamente 110 millones de parametros; el adaptador LoRA no declara su conteo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (limite de posiciones de bert-base-uncased; el autor indica que el texto se trunca a 512 tokens en la evaluacion) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors sin cuantizacion declarada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); se puede fusionar con el modelo base mediante merge_and_unload() |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google-bert/bert-base-uncased, un transformer encoder de tipo BERT con atencion bidireccional completa y enmascaramiento de tokens (MLM) como preentrenamiento. La cabeza de clasificacion se configura con num_labels=4, correspondiente a las cuatro clases de AG News: LABEL_0 (World), LABEL_1 (Sports), LABEL_2 (Business) y LABEL_3 (Sci/Tech). El adaptador LoRA utiliza rank 16, alpha 32 y dropout 0,1, y se inserta en las proyecciones key, query y value de las capas de atencion.

El entrenamiento se realizo sobre el dataset fancyzhx/ag_news. La model card indica que los hiperparametros concretos de este run no se guardaron con el modelo, aunque la tesis del autor recoge como ajustes compartidos 3 epocas, learning rate 3e-5, batch size 32, optimizador AdamW y weight decay 0,01, con posibles variaciones entre ejecuciones individuales. No se menciona el uso de RLHF ni DPO, algo coherente con un modelo de clasificacion y no generativo. La innovacion destacable no es arquitectonica sino metodologica: el trabajo evalua si el ajuste con LoRA introduce una mayor vulnerabilidad adversarial que el fine-tuning completo, y concluye que ambos enfoques resisten de forma comparable (27 victorias del fine-tuning completo, 26 de LoRA y 1 empate en 54 pruebas cara a cara).

## Capacidades

- Clasificacion de texto en cuatro clases (World, Sports, Business, Sci/Tech) para titulares y sumarios de noticias en ingles.
- Entrada de texto con truncado a 512 tokens, adecuado para titulares y resumenes breves.
- Inferencia mediante la libreria peft y transformers, con posibilidad de fusionar el adaptador en el modelo base para obtener un modelo autonomo.
- Capacidades evaluadas de robustez adversarial frente a tres ataques: TextFooler, TextBugger y BAE.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, por su naturaleza de clasificador BERT.
- Capacidad multilingue limitada al ingles; no se declara soporte para otros idiomas.

## Casos de uso

- Clasificacion automatica de titulares en un agregador de noticias: el modelo asigna una de las cuatro categorias a cada titular con una precision declarada del 92,2 % en AG News, suficiente para enrutar contenidos en un pipeline editorial.
- Filtrado y etiquetado de flujos RSS o APIs de noticias: al ser un adaptador pequeno sobre BERT, permite desplegar la clasificacion en CPU o GPU de gama baja y procesar volumenes altos de titulares en lotes de 512 tokens.
- Investigacion en robustez adversarial: el modelo sirve como punto de partida reproducible para atacar o defender clasificadores con LoRA, con tasas de exito de ataque documentadas (87,2 % en TextFooler, 52,6 % en TextBugger, 15,3 % en BAE) que permiten comparar metodos de defensa.
- Estudio comparativo de PEFT frente a fine-tuning completo: el adaptador permite reproducir el protocolo de la tesis y validar si el ajuste con LoRA mantiene la precision y la robustez del ajuste completo en tareas de clasificacion.
- Prototipado rapido de clasificadores de topicos en entornos docentes o de investigacion: el adaptador ocupa un espacio minimo en disco (el repositorio declara 0.0 GB) y se carga con peft sin necesidad de reentrenar el backbone.
- Monitorizacion de medios y alertas tematicas: combinado con un sistema de extraccion de titulares, el modelo puede marcar noticias de negocios o ciencia y tecnologia para revision humana o para disparar alertas.
- Componente auxiliar en pipelines de analisis de sentimiento o topic modeling: la etiqueta de topico puede usarse como caracteristica adicional en modelos posteriores sobre noticias en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card, medidos sobre el split de test de AG News (7.600 ejemplos, truncado a 512 tokens, evaluado en diciembre de 2026):

| Conjunto | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| AG News test | 7.600 | 0,922 | 0,9218 |

Tasas de exito de ataque adversarial reportadas en la tesis del autor (menor es mejor; el autor advierte de que no se han re-ejecutado sobre esta carga concreta):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 87,2 % |
| TextBugger | 52,6 % |
| BAE | 15,3 % |

No se han publicado en la informacion disponible resultados adicionales de benchmarks frente a otros modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un BERT base de ~110 millones de parametros en fp32 ocupa aproximadamente 0,44 GB de pesos, mas overhead de activaciones y tokenizador; el adaptador LoRA anade un coste marginal.
- GPU recomendadas: no indicadas por el autor. Cualquier GPU consumer NVIDIA (por ejemplo, RTX 3060 o superior) es suficiente en la practica para un BERT base en inferencia, aunque este dato no se declara en la ficha.
- Cabe en GPU consumer: si, por el tamano del backbone, aunque no hay mediciones publicadas en la informacion disponible.
- Opciones de despliegue: via peft y transformers (flujo mostrado en la model card), con posibilidad de fusionar el adaptador con merge_and_unload() y desplegar el resultado como modelo estandar de clasificacion de secuencias. No se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-base-uncased-agnews-lora-r16 | Base ~110 M + adaptador LoRA (conteo del adaptador no disponible) | 512 tokens | Accuracy 0,922 / Macro F1 0,9218 | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased (sin fine-tuning) | ~110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Alternativas de clasificacion de noticias en AG News | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de cifras de otros modelos comparables para realizar una comparativa cuantitativa mas alla de la referencia al propio modelo base.

## Limitaciones y advertencias

- Vulnerabilidad adversarial demostrada: los ataques TextFooler, TextBugger y BAE consiguen tasas de exito del 87,2 %, 52,6 % y 15,3 % respectivamente segun la tesis del autor. No debe usarse en entornos donde un actor pueda manipular el texto de entrada sin capas adicionales de proteccion.
- Dominio y idioma restringidos: entrenado solo con titulares y sumarios de noticias en ingles; el rendimiento sera inferior en otros dominios o idiomas.
- Contexto limitado a 512 tokens: los textos mas largos se truncan, lo que puede perder informacion relevante al final del documento.
- No se ha realizado una evaluacion de sesgos: el autor indica explicitamente que el modelo se construyo para investigacion y no se ha comprobado su sesgo.
- Riesgo de alucinacion no aplica en sentido estricto por ser un clasificador, pero si existe riesgo de clasificacion erronea en entradas fuera de distribucion o manipuladas.
- Los hiperparametros exactos de este run no se guardaron con el modelo; los valores de entrenamiento provienen de la tesis y pueden variar entre ejecuciones.
- Las tasas de exito de ataque corresponden a resultados de la tesis y no se han re-ejecutado sobre esta carga concreta, segun el propio autor.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue en entornos con posible manipulacion sin proteccion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/bert-base-uncased-agnews-lora-r16
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
