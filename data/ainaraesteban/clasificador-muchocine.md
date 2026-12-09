# ainaraesteban/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido por fine-tuning del modelo base mrm8488/electricidad-base-discriminator, una implementación de la arquitectura ELECTRA preentrenada especificamente para espanol. Lo desarrolla el usuario ainaraesteban y su proposito concreto es predecir la valoracion (rating) de resenas de peliculas escritas en espanol, entrenado sobre el dataset rubrix/frases_muchocine.

El modelo resuelve una tarea acotada de analisis de sentimiento orientado a resenas cinematograficas, mapeando el texto de la resena a una puntuacion. Con 109.854.725 parametros y un tamano de repositorio de 0,4 GB, es un modelo compacto pensado para inferencia rapida y despliegue ligero, no para generacion de texto ni razonamiento general.

Es relevante por su caracter de ejemplo practico de ajuste fino de un encoder ELECTRA en espanol para una tarea de clasificacion supervisada, con una accuracy declarada de 0,9981 en el conjunto de evaluacion. No obstante, la model card es practicamente automatica y carece de informacion sobre licencia, idiomas declarados, limitaciones o casos de uso previstos, lo que limita su uso directo en produccion sin una evaluacion adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre resenas en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en mrm8488/electricidad-base-discriminator, un ELECTRA base para espanol. ELECTRA es una arquitectura de encoder transformer que se preentrena con la tarea de deteccion de tokens reemplazados (replaced token detection), en lugar del enmascaramiento clasico de BERT. Sobre esta base se anade una cabeza de clasificacion para la tarea de prediccion del rating de resenas.

El ajuste fino se realizo sobre el dataset rubrix/frases_muchocine durante 3 epocas, con learning rate 5e-05, batch size de 64 en entrenamiento y evaluacion, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. La perdida de entrenamiento descendio de 0,6674 en la epoca 1 a 0,0250 en la epoca 3, y la precision de validacion paso de 0,9874 a 0,9981. El modelo se genero con Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de texto: asigna una etiqueta de rating a resenas de peliculas en espanol.
- Analisis de sentimiento orientado a resenas cinematograficas.
- Inferencia rapida por su tamano compacto (encoder de 109,8 M de parametros).
- No soporta generacion de texto libre, razonamiento multi-paso ni codigo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.
- Capacidades multilingues no declaradas; el preentrenamiento del modelo base es en espanol.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de resenas de cine en un portal o base de datos: el modelo recibe el texto de una resena y devuelve la valoracion estimada, util para agregar opiniones de usuarios a escala.
- Moderacion y triaje de opiniones: priorizar resenas negativas o positivas extremas para revision humana o respuesta del equipo editorial.
- Enriquecimiento de catalogos: etiquetar automaticamente resenas historicas sin rating explicito para construir metadatos de sentimiento.
- Analisis de recepcion de estrenos: procesar lotes de resenas de un titulo concreto y calcular la distribucion de valoraciones estimadas.
- Sistema de recomendacion: usar el rating predicho como senal adicional en un motor de recomendacion de peliculas.
- Investigacion en PLN en espanol: servir como baseline de clasificacion de sentimiento sobre el dataset muchocine para comparar con otros encoders.
- Prototipado rapido: integrarse en un pipeline de Transformers con la pipeline text-classification para pruebas de concepto de analisis de opinion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,0138 |
| Accuracy | 0,9981 |

Evolucion durante el entrenamiento:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1.0 | 0,6674 | 0,0578 | 0,9874 |
| 2.0 | 0,0824 | 0,0227 | 0,9959 |
| 3.0 | 0,0250 | 0,0138 | 0,9981 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,45 GB solo para pesos; con overhead de activaciones, aproximadamente 1-2 GB.
- VRAM estimada en FP16: alrededor de 0,25 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para alto throughput, A100 o H100 no son necesarias dado el tamano del modelo.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference no aplica (es clasificacion), vLLM no es la via natural para ELECTRA; se puede servir con FastAPI y Transformers, o exportar a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera latencia de milisegundos por muestra en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,8 M | no disponible | Clasificacion de resenas de cine en espanol | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA en espanol | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Encoder BERT en espanol, ajustable a clasificacion | no disponible | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento de las alternativas en la tarea de muchocine para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card es practicamente automatica y no documenta sesgos conocidos ni limitaciones.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificaciones erroneas fuera de la distribucion del dataset de entrenamiento.
- El modelo esta especializado en resenas de peliculas en espanol; su rendimiento fuera de ese dominio no esta evaluado.
- La accuracy de 0,9981 puede reflejar sobreajuste al conjunto de evaluacion o una particion concreta; no se documenta el tamano del conjunto de test ni la metodologia de evaluacion.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no declarados formalmente.
- Longitud maxima de contexto no documentada; conviene verificar el limite del tokenizador del modelo base antes de usarlo con resenas largas.
- No se documentan limitaciones de contexto ni advertencias de produccion adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ainaraesteban/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: rubrix/frases_muchocine (referenciado en la model card)
