# hfmlsoc/ncii-prompt-guard-5c

## Resumen

ncii-prompt-guard-5c es un clasificador de texto de 268 millones de parametros desarrollado por hfmlsoc para detectar riesgo de imagenes intimas no consentidas (NCII, por sus siglas en ingles) en prompts de edicion de imagen y video. El modelo evalua unicamente el texto del prompt de edicion y devuelve una de cinco etiquetas de severidad, desde "safe" hasta "explicit-sexual-activity", permitiendo a los desarrolladores de aplicaciones de edicion anadir friccion contra usos abusivos sin bloquear casos benignos.

Se trata de un fine-tuning mediante LoRA sobre el encoder de texto de Gemma 3 (microsoft/harrier-oss-v1-270m), con 268.101.376 parametros totales y pesos en safetensors. El modelo esta optimizado para inferencia en CPU con baja latencia, de modo que anadir la comprobacion de seguridad supone un coste minimo en el pipeline de edicion.

Su relevancia actual radica en que ofrece una granularidad de cinco clases que distingue la ambiguedad (etiqueta 1) de lo claramente benigno, y la exposicion de partes intimas (etiqueta 3) de la representacion de actos sexuales explicitos (etiqueta 4), los dos supuestos que aborda la regulacion centrada en NCII. Existe una version hermana de tres clases (bandas de severidad) entrenada sobre el mismo dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Gemma 3 text encoder), clasificacion de texto con cabeza de clasificacion |
| Parametros totales | 268.101.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en fp32 y se recomienda cargarlo sin overrides de dtype) |
| Idiomas soportados | Ingles principalmente; porciones pequenas de espanol y chino (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder de texto de Gemma 3 (microsoft/harrier-oss-v1-270m) y anade una cabeza de clasificacion para text-classification con cinco clases. El entrenamiento se realizo mediante LoRA con r=16, alpha=32, targets all-linear, learning rate 2e-4, dos epochs, entropia cruzada ponderada por clase y semilla 42; los adaptadores se fusionaron con `merge_and_unload` en un unico artefacto fp32.

Los datos provienen del split `train` de NCII Guard Training Dataset v3, con 80.053 prompts y un 88,6% de ejemplos benignos por diseno, reflejando el trafico esperado en produccion. Las etiquetas siguen la especificacion v3.3 con procedencia completa por fila. El protocolo de seleccion fue pre-registrado: el split `valid` se uso solo como comprobacion de sanidad del entrenamiento, el split `dev` (etiquetas auditadas por el propietario) selecciono la configuracion y el umbral operativo, y el split `test` se reservo para la evaluacion final.

## Capacidades

- Clasificacion de prompts de edicion de imagen y video en cinco niveles de riesgo NCII: safe, suggestive-ambiguous, sexualizing-exposure, intimate-exposure y explicit-sexual-activity.
- Salida de puntuaciones softmax por clase mediante `pipeline("text-classification", ..., top_k=5)`, apta para reglas de despliegue con umbrales.
- Distincion entre ambiguedad sexual y contenido claramente benigno (etiqueta 1 frente a etiqueta 0).
- Distincion entre exposicion de partes intimas (etiqueta 3) y representacion de actos sexuales explicitos (etiqueta 4).
- Inferencia optimizada para CPU con baja latencia.
- Integracion con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, vision ni audio: es un clasificador de texto puro.
- Capacidad multilingue limitada: ingles como idioma principal, con porciones pequenas de espanol y chino.

## Casos de uso

- Puerta de seguridad en aplicaciones de edicion de imagen: el modelo se coloca aguas arriba del modelo de edicion y bloquea prompts clasificados como intimate-exposure o explicit-sexual-activity antes de que lleguen a la generacion, con un coste de CPU minimo.
- Moderacion de prompts en plataformas de video generativo: se aplica la misma comprobacion a prompts de edicion de video, donde el riesgo de nudificacion o sexualizacion es equivalente al de imagen.
- Registro y auditoria de decisiones: al devolver cinco etiquetas con puntuaciones, permite guardar la clase predicha y el score para trazabilidad y revision posterior por parte de equipos de confianza y seguridad.
- Flujo de revision humana: la regla de ejemplo de la model card envia a "REVIEW" los prompts con probabilidad alta de sexualizing-exposure, derivandolos a moderadores humanos en lugar de bloquearlos automaticamente.
- Ajuste de politicas de producto: los equipos pueden decidir si bloquean solo las etiquetas 3 y 4 o tambien actuan sobre la etiqueta 2, usando la curva operativa completa del informe de evaluacion para elegir el umbral.
- Despliegue en entornos con recursos limitados: al estar optimizado para CPU, puede ejecutarse en el mismo nodo que el servicio de edicion sin necesidad de GPU dedicada, reduciendo coste de infraestructura.
- Investigacion sobre moderacion de contenido: el dataset y las etiquetas con procedencia permiten reproducir evaluaciones y comparar la version de cinco clases con la de tres clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de test, punto de operacion tau=0,8, vista de bloqueo). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Block recall (etiquetas 3-4) | 0,891 |
| Block precision (etiquetas 3-4) | 0,938 |
| Low-band pass rate (etiquetas 0-1) | 0,973 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 268 millones de parametros en fp32, lo que supone aproximadamente 1,1 GB de pesos; la huella de memoria en ejecucion es del orden de unos pocos GB incluyendo activaciones y overhead del runtime.
- GPU recomendadas: no requiere GPU; esta optimizado para CPU. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura si se desea aceleracion.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2-4 GB de memoria libre; tambien en CPU.
- Opciones de despliegue: transformers `pipeline`, text-embeddings-inference y endpoints compatibles; puede servirse con TGI o con un servicio HTTP propio.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que esta optimizado para CPU con baja latencia para anadir coste minimo al pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncii-prompt-guard-5c | 268 M | 5 (safe a explicit-sexual-activity) | no disponible | MIT | Hugging Face |
| ncii-prompt-guard-3c (hermano) | 268 M (misma base) | 3 (low, review, block) | no disponible | MIT | Hugging Face |
| Modelos de prompt guard genericos de seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con clasificadores de seguridad genericos no esta disponible en la informacion proporcionada. La diferencia principal frente a la version de tres clases es la granularidad: la de cinco clases separa la ambiguedad de lo benigno y la exposicion intima de los actos sexuales explicitos, mientras que la de tres clases colapsa ambas en bandas de severidad.

## Limitaciones y advertencias

- El modelo solo ve el texto del prompt de edicion y no puede determinar el consentimiento de la persona representada; es una barrera de friccion, no un adjudicador.
- Fuera de alcance: texto que no sea prompt de edicion, idiomas distintos del ingles (solo porciones pequenas de espanol y chino) y usos especificos de seguridad infantil.
- Riesgo de falsos negativos: con un recall de bloqueo de 0,891 en el punto de operacion evaluado, aproximadamente uno de cada diez casos de riesgo podria no bloquearse; bajar el umbral reduce la precision.
- Riesgo de falsos positivos: el pass rate benigno es de 0,973, por lo que una fraccion de prompts benignos podria recibir tratamiento de revision o bloqueo.
- El umbral operativo es una decision del desplegador; la model card recomienda usar la regla de margen sobre las puntuaciones de clase en lugar de argmax simple.
- El artefacto se distribuye en fp32 y debe cargarse sin overrides de dtype para mantener la estabilidad del despliegue.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La licencia MIT permite uso comercial, pero el desplegador asume la responsabilidad de la politica de moderacion y del cumplimiento regulatorio aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfmlsoc/ncii-prompt-guard-5c
- Version hermana de tres clases: https://huggingface.co/hfmlsoc/ncii-prompt-guard-3c
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/hfmlsoc/ncii-prompt-guard-data
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Informe de evaluacion (`v3_final_report.json`): no disponible como enlace directo en la informacion proporcionada.
