# karthikeyan37/adeguard-biobert-ner

## Resumen

ADEGuard BioBERT NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en farmacovigilancia, desarrollado por Karthikeyan Ravichandran. Se trata de un fine-tune de `dmis-lab/biobert-base-cased-v1.1` orientado a extraer eventos adversos (`ADE`) y fármacos o vacunas (`DRUG`) de informes de reacciones adversas en texto libre, empleando etiquetado BIO. Incluye una tercera etiqueta, `SEVERITY`, de caracter experimental.

El modelo aborda un problema concreto: el volumen de informes del sistema estadounidense VAERS (Vaccine Adverse Event Reporting System) hace inviable su revisión manual, y los campos codificados pierden buena parte de la informacion descrita en el texto. La propuesta combina una primera fase de entrenamiento con etiquetas debiles generadas automaticamente sobre unas 672.000 notificaciones y una segunda fase de ajuste fino sobre un conjunto pequeno de informes anotados a mano.

Con 107,7 millones de parametros y una arquitectura transformer encoder de tipo BERT, el modelo es ligero y desplegable en hardware modesto. Su interes actual reside en la transparencia metodologica (protocolo de evaluacion divulgado, comparacion con una linea base de diccionario) y en que demuestra un pipeline de supervision debil aplicado a un dominio sanitario sensible, aunque sus resultados deben tratarse como preliminares dado el reducido conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, cased), cabeza de token classification con etiquetado BIO |
| Parametros totales | 107.725.063 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base BioBERT admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | dmis-lab/biobert-base-cased-v1.1 |
| Etiquetas | ADE, DRUG, SEVERITY (experimental) |
| Tamano del repositorio | 0,4 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo parte de BioBERT base cased v1.1, un encoder transformer de 12 capas y 768 dimensiones de representacion preentrenado sobre literatura biomedica. Sobre esa base se anade una cabeza de clasificacion de tokens que predice etiquetas BIO para las clases ADE, DRUG y SEVERITY.

El entrenamiento es en dos etapas. La primera (weak labels) usa aproximadamente 672.000 informes VAERS etiquetados automaticamente cruzando los campos codificados `SYMPTOM1`–`SYMPTOM5` y los campos de tipo de vacuna con el texto libre; se entrena 1 epoca, batch size 32, learning rate 2e-5 y precision bf16. La segunda etapa ajusta el modelo resultante sobre 63 informes anotados a mano (learning rate 3e-5, batch size 8), eligiendo el numero de epocas (5, 10 o 20) sobre 12 informes de validacion; se selecciono 20 y se reentreno sobre los 51 de entrenamiento mas los 12 de validacion. El entrenamiento completo se ejecuto en una NVIDIA GB10 en unos 75 minutos.

La innovacion metodologica es el diseno de dos etapas: las etiquetas debiles y las manuales siguen convenciones distintas (las debiles marcan terminos codificados sueltos como `headache`, mientras que los anotadores marcan frases mas largas como `fever of 100.5`, y para DRUG las debiles usan tipos genericos como `zoster` frente a marcas como `Shingrix`). Un modelo entrenado solo con etiquetas debiles quedaba por debajo de la linea base de diccionario; la segunda etapa ensena al modelo las convenciones de anotacion manual. Antes de entrenar y evaluar se aplico una regla mecanica de limpieza a las etiquetas manuales (recorte de espacios y puntuacion, descarte de spans con menos de dos caracteres alfanumericos, eliminacion de duplicados y conservacion del span mas largo en solapamientos), que redujo 446 spans a 337.

## Capacidades

- Extraccion de entidades de tipo evento adverso (`ADE`) en texto libre de informes de farmacovigilancia.
- Extraccion de entidades de tipo farmaco o vacuna (`DRUG`), incluyendo nombres de marca y expresiones de dosis.
- Etiquetado a nivel de token con esquema BIO y agregacion de spans mediante `aggregation_strategy="simple"` en el pipeline de transformers.
- Deteccion de menciones de gravedad (`SEVERITY`), marcada como experimental y no fiable.
- Procesamiento de texto en ingles exclusivamente.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de notificaciones VAERS: el modelo permite preextraer reacciones y productos citados en lotes de informes de texto libre para priorizar la revision humana, reduciendo el trabajo manual sobre los campos no codificados.
- Enriquecimiento de bases de datos de farmacovigilancia: usar las entidades ADE y DRUG extraidas para poblar campos estructurados que los formularios originales dejan vacios o incompletos.
- Senalizacion de casos para revision: filtrar informes que mencionan reacciones concretas y dirigirlos a equipos de seguridad farmacologica, apoyandose en la alta exhaustividad (lenient recall) del modelo.
- Investigacion sobre supervision debil en NLP clinico: el modelo y su pipeline reproducible sirven como referencia metodologica para experimentos de etiquetado automatico en dominios con anotacion escasa.
- Preprocesado de corpus para analisis estadistico: normalizar menciones de vacunas y sintomas en grandes volumenes de texto antes de agregaciones o busquedas.
- Prototipado rapido en entornos con recursos limitados: sus 107,7 millones de parametros y su licencia MIT permiten desplegarlo en una sola GPU de consumo para pruebas de concepto y demostraciones.

## Benchmarks y rendimiento

Evaluacion sobre 26 informes anotados a mano no vistos en entrenamiento ni en seleccion de modelo (89 entidades ADE y DRUG):

| Sistema | F1 estricto | F1 laxo |
|---|---|---|
| Linea base de diccionario (coincidencia exacta con entidades de entrenamiento) | 0,259 | 0,443 |
| BioBERT solo con etiquetas debiles | 0,070 | 0,552 |
| BioBERT en dos etapas (este modelo) | 0,364 | 0,758 |

Desglose por tipo de entidad para este modelo:

| Tipo | P / R / F1 estricto | P / R / F1 laxo | Entidades en test |
|---|---|---|---|
| ADE | 0,292 / 0,339 / 0,313 | 0,764 / 0,742 / 0,753 | 62 |
| DRUG | 0,429 / 0,556 / 0,484 | 0,743 / 0,852 / 0,794 | 27 |

La lectura que da el autor es que el modelo localiza aproximadamente tres de cada cuatro reacciones y farmacos en metrica laxa, pero a menudo delimita los spans de forma distinta a los anotadores (metrica estricta baja). Con solo 26 informes de test, la incertidumbre de estas cifras es amplia y deben considerarse preliminares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para pesos y activaciones de un encoder base; en fp16 o bf16, aproximadamente la mitad.
- Cabe holgadamente en cualquier GPU de consumo: GTX 1060 6 GB, RTX 3060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para procesamiento por lotes a escala: A100, H100 o L4 para maximizar throughput; una sola NVIDIA GB10 basto para entrenar en unos 75 minutos.
- Opciones de despliegue: pipeline de `transformers`, servidor TGI, ONNX Runtime, o exportacion a llama.cpp/Ollama no aplicable de forma nativa por ser un encoder de clasificacion (se usaria el runtime de transformers u ONNX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADEGuard BioBERT NER | 107,7 M | No disponible | NER ADE/DRUG en VAERS | MIT | Hugging Face |
| dmis-lab/biobert-base-cased-v1.1 (base) | ~108 M | 512 tokens (BERT estandar) | Representaciones biomedicas generales | Apache 2.0 (segun el modelo original) | Hugging Face |
| BioBERT solo con etiquetas debiles (variante del autor) | ~108 M | No disponible | NER ADE/DRUG | MIT | No publicada como checkpoint independiente |

No se dispone de datos de benchmarks comparables con otros modelos NER de farmacovigilancia en la informacion proporcionada; la unica comparacion publicada es la de la tabla de benchmarks frente a la linea base de diccionario y la variante solo con etiquetas debiles.

## Limitaciones y advertencias

- Conjunto de anotacion manual muy pequeno: 89 informes en total y solo 26 para test; las metricas pueden variar de forma notable con un conjunto mayor.
- La etiqueta `SEVERITY` es experimental: solo 10 ejemplos anotados a mano (2 en test) y ninguna etiqueta debil; no debe usarse en produccion.
- Cobertura de vacunas sesgada hacia las vacunas del herpes zoster (Shingrix, Zostavax); formulaciones de otros productos, como las vacunas de la COVID-19, se manejan de forma menos fiable (por ejemplo, `Pfizer COVID-19 vaccine` puede fragmentarse).
- Etiquetas ruidosas: las debiles proceden de campos codificados y pierden muchas menciones; las manuales tienen limites de span inconsistentes.
- Los informes VAERS son autodeclarados y no verificados, y sus patrones de notificacion no representan tasas de incidencia; el rendimiento puede caer en notas clinicas, textos no ingleses o reacciones poco frecuentes.
- Uso previsto exclusivamente para investigacion y apoyo a la revision de farmacovigilancia; no debe emplearse para diagnostico, decisiones clinicas ni para establecer causalidad entre un producto y una reaccion.
- Solo procesa ingles.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la calidad de las extracciones en dominios distintos de VAERS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthikeyan37/adeguard-biobert-ner
- Codigo y pipeline completo: https://github.com/Karthikeyan37/ADEGuard_APP
- Modelo base: https://huggingface.co/dmis-lab/biobert-base-cased-v1.1
