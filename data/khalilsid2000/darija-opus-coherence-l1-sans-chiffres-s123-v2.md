# KhalilSid2000/darija-opus-coherence-l1-sans-chiffres-s123-v2

## Resumen

`darija-opus-coherence-l1-sans-chiffres-s123-v2` es un modelo de traduccion automatica neuronal publicado por el usuario KhalilSid2000 en Hugging Face. Se trata de un ajuste fino (fine-tuning) de `Helsinki-NLP/opus-mt-ar-en`, un modelo Marian preentrenado para traduccion de arabe a ingles, entrenado para una tarea especifica de traduccion de darija (arabe marroqui) con un objetivo de coherencia y sin cifras, segun indica el propio identificador del repositorio.

El modelo tiene 76.372.338 parametros y se distribuye en formato safetensors bajo la libreria `transformers`, con licencia Apache 2.0. Con apenas 4 descargas y 0 likes desde su creacion el 23 de diciembre de 2026, es un artefacto muy reciente y de uso practicamente nulo en la comunidad, lo que limita cualquier evaluacion independiente de su calidad.

Su relevancia es limitada pero concreta: sirve como ejemplo de ajuste fino superficial sobre un modelo de traduccion Marian existente para un dominio y una lengua de bajos recursos (la darija), y publica sus metricas de evaluacion (ChrF 49,33 y BLEU 31,67) junto con la curva completa de entrenamiento, lo que permite inspeccionar la dinamica de convergencia. No obstante, la model card esta practicamente vacia (varios apartados dicen "More information needed"), por lo que gran parte de la informacion operativa no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (fine-tune de `Helsinki-NLP/opus-mt-ar-en`) |
| Parametros totales | 76.372.338 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | No disponibles como lista oficial; por el identificador y el modelo base, la tarea apunta a darija/arabe a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de `Helsinki-NLP/opus-mt-ar-en`: un transformer encoder-decoder de traduccion supervisada, con 76,37 millones de parametros, disenado originalmente para traducir arabe a ingles. El ajuste fino se realizo con el `Trainer` de `transformers` (el tag `generated_from_trainer` confirma que la model card se autogenero), sobre un dataset que el autor no identifica: la model card indica literalmente "on the None dataset", por lo que no hay informacion sobre el corpus, su composicion, su tamano en tokens ni su procedencia.

Los hiperparametros publicados son: tasa de aprendizaje 5e-05, batch de entrenamiento y evaluacion de 32, semilla 123, optimizador AdamW (betas 0,9/0,999, epsilon 1e-08), scheduler lineal con 609 pasos de calentamiento, 10 epocas y precision mixta nativa (Native AMP). El entrenamiento alcanzo el paso 12.190. La perdida de entrenamiento descendio de forma sostenida de 2,2665 (epoca 1) a 0,7909 (epoca 10), mientras que la perdida de validacion toco minimo en la epoca 5 (1,6871) y repunto ligeramente hasta 1,7404 en la epoca 10, un patron clasico de sobreajuste leve a partir de la segunda mitad del entrenamiento. No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional; el nombre "sans-chiffres" sugiere que el entrenamiento excluyo o filtro cifras de los datos, pero no hay confirmacion en la model card.

## Capacidades

- Traduccion automatica de texto tipo seq2seq (`text2text-generation`), con foco declarado en darija hacia ingles por herencia del modelo base.
- Generacion de texto condicionada a una secuencia de entrada mediante el pipeline estandar de `transformers`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de traduccion, no un modelo de chat ni de instrucciones.
- Capacidades multilingues: no disponibles de forma oficial; el unico indicio es el par arabe-ingles del modelo base y el enfoque en darija del identificador.
- No hay modo de pensamiento, vision ni audio.

## Casos de uso

- Prototipado rapido de traduccion darija-ingles en entornos de investigacion: al ser un checkpoint pequeno (76 millones de parametros) cargable con `transformers`, permite experimentar con el pipeline de traduccion en una GPU de consumo en minutos.
- Normalizacion y limpieza de textos de redes sociales en darija antes de alimentar otros modelos: el sufijo "sans-chiffres" indica que el entrenamiento se centro en texto sin cifras, lo que puede resultar util para procesar comentarios y mensajes donde los numeros son ruido.
- Punto de partida para ajustes finos adicionales en dominios concretos de darija (atencion al cliente, comercio electronico, moderacion) partiendo de un checkpoint ya adaptado y con licencia Apache 2.0 permisiva.
- Evaluacion comparativa de tecnicas de fine-tuning sobre Marian: la curva de entrenamiento y las metricas ChrF/BLEU por epoca permiten reproducir el experimento y comparar estrategias de regularizacion frente al sobreajuste observado.
- Generacion de pares de traduccion sinteticos para aumentar datasets de darija: un modelo con BLEU 31,67 sobre el conjunto de evaluacion del autor puede usarse como generador de candidatos que luego se filtran manualmente.
- Integracion en una demo o API interna de traduccion mediante endpoints de Hugging Face o un servidor `transformers` propio, siempre que se acepte que no hay garantias de calidad en produccion dado el escaso uso y la falta de documentacion.

## Benchmarks y rendimiento

La model card publica resultados declarados por el autor sobre su conjunto de evaluacion (no se especifica la composicion del conjunto). El `model-index` no incluye entradas en `results`, por lo que no hay comparativa oficial frente a otros modelos.

| Epoca | Paso | Perdida de validacion | ChrF | BLEU |
|---|---|---|---|---|
| 1 | 1219 | 2,0059 | 40,3951 | 21,9100 |
| 2 | 2438 | 1,7805 | 45,6507 | 26,9473 |
| 3 | 3657 | 1,7053 | 47,5489 | 30,0812 |
| 4 | 4876 | 1,6961 | 48,2737 | 30,1249 |
| 5 | 6095 | 1,6871 | 48,2976 | 31,2356 |
| 6 | 7314 | 1,7058 | 48,7869 | 31,2949 |
| 7 | 8533 | 1,7170 | 48,7390 | 31,2713 |
| 8 | 9752 | 1,7256 | 49,1848 | 31,6914 |
| 9 | 10971 | 1,7381 | 49,1570 | 31,5710 |
| 10 | 12190 | 1,7404 | 49,3332 | 31,6696 |

Mejor resultado declarado (epoca 10, checkpoint publicado): perdida 1,7404, ChrF 49,3332, BLEU 31,6696. No se dispone de comparativa con otros modelos de darija en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un Marian de 76,37 millones de parametros, la inferencia en precision FP32 requiere aproximadamente 0,3 GB solo de pesos; con estados de activacion y buffers, unos 0,5-1 GB. En FP16 se reduce a la mitad aproximadamente. En cualquier cuantizacion disponible (no documentada) seria aun menor.
- GPU recomendadas: cualquier GPU con al menos unos 2 GB de memoria libre, como una GTX 1050, RTX 3050, RTX 4090 o superiores. Tambien es viable en CPU para volumenes moderados.
- GPU de consumo: si cabe sobradamente en cualquier GPU de consumo actual, e incluso en portatiles con GPU integrada.
- Opciones de despliegue: pipeline de `transformers`, servidor `transformers` con FastAPI, endpoints de Hugging Face (tag `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponibles. No hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `KhalilSid2000/darija-opus-coherence-l1-sans-chiffres-s123-v2` | 76,37 M | No disponible | Apache 2.0 | Publicado, 4 descargas |
| `Helsinki-NLP/opus-mt-ar-en` (modelo base) | ~76 M | No disponible | Apache 2.0 / CC-BY-4.0 segun el modelo base | Ampliamente usado, muy documentado |
| Otros modelos de traduccion darija (p. ej. variantes de Marian o mBART ajustadas) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparativa directa con el modelo base es la mas relevante: el checkpoint ajustado reporta BLEU 31,67 y ChrF 49,33 sobre su propio conjunto de evaluacion, pero no hay datos homogeneos del modelo base sobre ese mismo conjunto, por lo que no puede afirmarse una mejora cuantitativa frente al origen.

## Limitaciones y advertencias

- Model card practicamente vacia: los apartados de descripcion, usos previstos, limitaciones y datos de entrenamiento dicen literalmente "More information needed".
- El dataset de entrenamiento no se identifica ("on the None dataset"), por lo que no es posible auditar la procedencia, el tamano ni la calidad de los datos.
- Sobreajuste leve documentado: la perdida de validacion minima se alcanza en la epoca 5 y crece hasta la epoca 10, que es el checkpoint publicado.
- Riesgo de alucinacion y errores de traduccion no cuantificado: las metricas BLEU/ChrF se han medido sobre un conjunto no descrito y no hay evaluacion humana ni de robustez.
- Sesgos: no disponibles, pero al heredar un modelo entrenado sobre corpus web (OPUS), puede reproducir los sesgos de dichos corpus.
- El sufijo "sans-chiffres" sugiere que el modelo no fue entrenado con cifras, por lo que su comportamiento con numeros, fechas y cantidades es incierto y debe validarse antes de cualquier uso real.
- Contexto maximo no documentado: es necesario consultar la configuracion del modelo base, que no se detalla aqui.
- Licencia Apache 2.0, permisiva para uso comercial, aunque la procedencia de los datos de entrenamiento y del modelo base (Helsinki-NLP) deberia verificarse antes de un despliegue en produccion.
- Uso en produccion no recomendado sin evaluacion propia: el modelo acumula 4 descargas y 0 likes, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l1-sans-chiffres-s123-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
