# Anastasia10/jaundice-medgemma-final

## Resumen

`Anastasia10/jaundice-medgemma-final` es un adaptador LoRA publicado en Hugging Face sobre el modelo base `unsloth/medgemma-4b-it-unsloth-bnb-4bit`, una variante cuantizada en 4 bits del modelo medico MedGemma de 4.000 millones de parametros en su version instruct. El nombre sugiere un ajuste fino orientado a la deteccion o clasificacion de ictericia (jaundice), pero la model card no aporta documentacion que lo confirme: es la plantilla por defecto de Hugging Face con todos los campos marcados como "[More Information Needed]".

El repositorio pesa aproximadamente 0,1 GB, lo que es coherente con un adaptador PEFT y no con un modelo completo. Se distribuye en formato safetensors compatible con `peft` y `transformers`, y fue entrenado con la libreria `unsloth`. El modelo fue creado el 28 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada y fundamentalmente experimental: se trata de un ajuste comunitario sin evaluacion publicada, sin licencia declarada y sin datos de entrenamiento documentados. Para cualquier uso en produccion seria imprescindible auditar el adaptador, verificar la licencia heredada del modelo base y validar su comportamiento con conjuntos de prueba propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de tipo Gemma; arquitectura exacta del modelo base no disponible |
| Parametros totales | No disponible (el modelo base MedGemma 4B tiene del orden de 4.000 millones; el adaptador LoRA es un subconjunto adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base indicado esta cuantizado en 4 bits (BNB); no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del adaptador mas alla de los metadatos del repositorio: se trata de un adaptador LoRA (rango, alpha, modulos objetivo y dropout no disponibles) entrenado con Unsloth sobre `unsloth/medgemma-4b-it-unsloth-bnb-4bit`, un checkpoint de MedGemma de 4.000 millones de parametros en version instruct cuantizado en 4 bits con bitsandbytes. No se documenta si el modelo base es un transformer estandar o con alguna modificacion especifica de Gemma (RoPE local/global, atencion deslizante, etc.), aunque por herencia del linaje Gemma se asume un transformer causal con decodificacion autorregresiva.

No hay ningun dato sobre el dataset de entrenamiento, numero de tokens, composicion, hiperparametros, regimen de precision, uso de RLHF o DPO, ni innovaciones tecnicas. La unica referencia bibliografica en los tags es el paper de Lacoste et al. (2019) sobre emisiones de carbono, que Hugging Face inserta por defecto en las plantillas y no describe el modelo. La versio del framework registrada es PEFT 0.21.2.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste especializado presumiblemente orientado a ictericia, inferido unicamente del nombre del repositorio; no confirmado por la model card.
- Capacidades medicas heredadas del modelo base MedGemma (no documentadas para este adaptador).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Clasificacion o cribado de ictericia en texto clinico: el adaptador podria utilizarse para generar descripciones o etiquetas relacionadas con ictericia a partir de notas o informes medicos, siempre que el equipo valide previamente su precision con un conjunto de prueba anotado.
- Prototipado de asistentes medicos de bajo coste: al ser un adaptador de 0,1 GB sobre un modelo de 4.000 millones cuantizado en 4 bits, puede cargarse en una GPU de consumo para experimentos de investigacion y demos internas.
- Investigacion academica sobre ajuste fino eficiente: sirve como ejemplo reproducible de entrenamiento LoRA con Unsloth sobre un modelo medico cuantizado, para comparar configuraciones de rango y modulos objetivo.
- Evaluacion comparativa de adaptadores medicos: puede incluirse en pipelines automaticos de evaluacion (lm-evaluation-harness, scripts propios) junto a otros adaptadores sobre el mismo base para medir su aporte diferencial.
- Generacion de contenido educativo sobre sintomas y signos clinicos: el modelo puede redactar explicaciones sobre ictericia para materiales de formacion, con revision humana obligatoria.
- Integracion en entornos de inferencia ligeros: el tamaño reducido del adaptador permite cargarlo junto al modelo base en vLLM o TGI para realizar pruebas de latencia y throughput antes de decidir si se promueve a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para el modelo base en 4 bits junto con el adaptador y KV cache moderada; valores orientativos, ya que no se documenta la longitud de contexto ni el tamaño del adaptador.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia en 4 bits; para entrenamiento adicional del adaptador se recomiendan GPUs de 16-24 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; tambien en RTX 4090 con margen amplio.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el modelo base), `unsloth` para entrenamiento, `vLLM` o `TGI` para serving; no se indica compatibilidad con llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles; dependen del modelo base cuantizado, del hardware y de la longitud de contexto, ninguno de los cuales esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anastasia10/jaundice-medgemma-final | Adaptador LoRA sobre base de ~4B | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| unsloth/medgemma-4b-it-unsloth-bnb-4bit | ~4B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Google MedGemma 4B-it (modelo base original) | ~4B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma tarea (deteccion de ictericia).

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla por defecto y no describe datos de entrenamiento, evaluacion, hiperparametros ni proposito confirmado.
- Riesgo de alucinacion elevado en un dominio clinico: sin evaluacion publicada no hay garantia de precision en tareas medicas.
- Sesgos conocidos: no disponibles; dependen del dataset de ajuste fino, que no se ha publicado.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base MedGemma y del propio adaptador.
- Disponibilidad y mantenimiento: 0 descargas y 0 likes; el repositorio no tiene evidencia de mantenimiento activo.
- Uso clinico: este adaptador no debe emplearse para diagnostico ni decision clinica sin validacion externa, supervision medica y conformidad regulatoria.
- Compatibilidad: entrenado con PEFT 0.21.2 y Unsloth sobre un checkpoint especifico en 4 bits; cargarlo sobre otra variante del modelo base puede fallar o degradar el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/Anastasia10/jaundice-medgemma-final
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Paper referenciado en los tags (emisiones de carbono, no descripsion del modelo): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de Hugging Face: https://mlco2.github.io/impact#compute
