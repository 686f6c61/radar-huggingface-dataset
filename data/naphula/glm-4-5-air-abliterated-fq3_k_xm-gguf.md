# Naphula/GLM-4.5-Air-Abliterated-FQ3_K_XM-GGUF

## Resumen

GLM-4.5-Air-Abliterated-FQ3_K_XM-GGUF es una cuantizacion GGUF de tipo mixto del modelo GLM-4.5-Air, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Zhipu AI (Z.ai). Esta version concreta ha sido publicada por el usuario Naphula en Hugging Face e incorpora una modificacion de tipo "abliterated", es decir, se han eliminado o atenuado las direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo ante determinadas peticiones.

La particularidad tecnica de esta variante FQ3_K_XM es el esquema de cuantizacion mixta: parte de una base Q3_K_M y sustituye selectivamente ciertas capas criticas (embedding de tokens, capa de salida, normalizaciones y el router del MoE, entre otras) por precision Q6_K. Segun el autor, este intercambio anade solo unos 500 MB al tamano total y acerca la calidad a la variante XL sin requerir tanta VRAM.

El resultado es un fichero GGUF pensado para inferencia en local con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp), orientado a usuarios que quieren ejecutar un MoE de gran tamano en hardware de consumo o en una sola GPU profesional, aceptando el compromiso de calidad inherente a una cuantizacion de 3 bits en la mayor parte de los pesos. La model card no aporta datos sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base GLM-4.5-Air |
| Parametros totales | no disponible (la model card no lo indica; corresponde al modelo base GLM-4.5-Air) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: base Q3_K_M con capas seleccionadas en Q6_K (output.weight, output_norm.weight, token_embd.weight, ffn_gate_inp.weight, norm.weight, _shexp) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Modificacion | "Abliterated" (supresion de direcciones de rechazo) |
| Tamano adicional vs Q3_K_M puro | aproximadamente 500 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo GLM-4.5-Air de Zhipu AI, un transformer con capas de mezcla de expertos (MoE). El router del MoE (ffn_gate_inp.weight) es una de las capas que esta cuantizacion conserva en Q6_K, lo que es coherente con la sensibilidad de las decisiones de enrutamiento a la precision: un router degradado distribuye mal las activaciones entre expertos y penaliza la calidad de forma desproporcionada.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La modificacion "abliterated" se aplica sobre los pesos ya entrenados y no constituye un reentrenamiento: altera las representaciones internas para suprimir el comportamiento de rechazo, lo que puede afectar a la calibracion del modelo en dominios sensibles.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion selectiva: en lugar de cuantizar todo el modelo a Q3_K_M o subir todo a Q6_K, se identifican las capas con mayor impacto en la calidad (embeddings, cabeza de salida, normalizaciones y router) y se mantienen en mayor precision. Es una estrategia habitual en la comunidad GGUF para maximizar la relacion calidad/VRAM.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base GLM-4.5-Air.
- Capacidad de codigo y matematicas segun las capacidades del modelo base (no verificadas en esta cuantizacion).
- Soporte de tool calling y function calling: no confirmado en la model card; depende de la plantilla de chat incluida en el GGUF.
- Razonamiento multi-paso y uso como agente: no confirmado en la model card.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o etiquetas think: no confirmado en la model card.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, incluidas aquellas que el modelo base rechazaria por politicas de seguridad.

## Casos de uso

- Inferencia local en una sola GPU: el esquema Q3_K_M con capas criticas en Q6_K permite cargar un MoE grande en VRAM moderada, adecuado para estaciones de trabajo con una GPU de 24 GB o superior.
- Experimentacion con modelos sin filtros de rechazo: util para investigacion sobre alineacion, robustez y comportamiento de modelos abliterated en entornos controlados.
- Prototipado de asistentes conversacionales en local: el formato GGUF se integra directamente en llama.cpp, Ollama y LM Studio, lo que facilita montar demos sin infraestructura en la nube.
- Evaluacion comparativa de cuantizaciones: sirve como punto de comparacion frente a la variante XL y a la base Q3_K_M para medir la perdida de calidad por capa.
- Generacion de texto offline en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo.
- Fine-tuning ligero o destilacion de comportamiento: el modelo puede usarse como generador de datos sinteticos en pipelines internos, con supervision humana por el riesgo de contenido no filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el autor indica que la variante XM anade unos 500 MB respecto a la base Q3_K_M, por lo que el requisito es ligeramente superior al de un GGUF Q3_K_M del mismo modelo.
- GPU recomendadas: no disponibles en la model card. Por el perfil de cuantizacion de 3 bits, encaja en GPU profesionales (A100, H100) y en GPUs de consumo de gama alta con suficiente VRAM; el autor menciona explicitamente la restriccion de VRAM como motivo del diseno.
- Cabe en GPU de consumo: probable en tarjetas con VRAM suficiente para un Q3_K_M del modelo base; el dato exacto no esta disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Capas en alta precision | Tamano relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.5-Air-Abliterated-FQ3_K_XM (este) | Mixta Q3_K_M + Q6_K selectivo | Embeddings, salida, normas, router | Base + ~500 MB | no disponible | Hugging Face (Naphula) |
| GLM-4.5-Air-Abliterated-FQ3_K_XL | Mixta, mas capas en Q6_K | Mayor cobertura | Mayor que XM | no disponible | Hugging Face (Naphula) |
| GLM-4.5-Air Abliterated Q3_K_M base | Q3_K_M uniforme | Ninguna | Menor | no disponible | Hugging Face (Naphula) |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits en la mayor parte de los pesos degrada la calidad frente al modelo original en precision completa; la mejora de capas selectivas mitiga pero no elimina esta perdida.
- El proceso "abliterated" suprime los rechazos del modelo: puede generar contenido que el modelo base declinaria, con implicaciones de seguridad y cumplimiento normativo.
- Sesgos conocidos: no documentados en la model card; heredados del modelo base y potencialmente amplificados por la supresion de rechazos.
- Riesgo de alucinacion: no cuantificado; previsiblemente superior al del modelo base por la cuantizacion agresiva.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base GLM-4.5-Air antes de desplegarlo en produccion.
- Idiomas soportados no documentados.
- Sin datos de benchmarks ni de contexto maximo verificados para esta cuantizacion concreta.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Naphula/GLM-4.5-Air-Abliterated-FQ3_K_XM-GGUF
- Variante XL mencionada por el autor: https://huggingface.co/Naphula/GLM-4.5-Air-Abliterated-FQ3_K_XL-GGUF
