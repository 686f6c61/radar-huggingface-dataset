# jasonjimnz/tyness-gemma4-final3-lora

## Resumen

Tyness-gemma4-final3-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario jasonjimnz sobre el modelo base google/gemma-4-26B-A4B-it. El adaptador se ha entrenado para especializar el modelo base en dominio legal en espanol, empleando el conjunto de datos Tyness Brev `final3`, compuesto por 2.949 pares sinteticos de dominio juridico anclados al BOE (Boletin Oficial del Estado).

El entrenamiento se realizo durante 2.949 pasos y una epoca, con un rango LoRA de 32 aplicado a las proyecciones q_proj y v_proj, tasa de aprendizaje de 1.5e-4, longitud de secuencia de 1024 tokens y una perdida final de 1.6973. El modelo base, gemma-4-26B-A4B-it, es un modelo de tipo mixture-of-experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos, segun la nomenclatura del identificador.

La relevancia del adaptador radica en su caracter especializado y ligero (el repositorio ocupa 0.0 GB en el momento de la consulta), lo que permite ajustar un modelo de gran tamano a un dominio concreto (legal espanol) sin reentrenar todos los pesos. No obstante, el adaptador presenta un numero de descargas y likes igual a cero en el momento de la consulta, no tiene licencia declarada ni benchmark publicados en la informacion disponible, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base: google/gemma-4-26B-A4B-it) |
| Parametros totales | No disponible para el adaptador; modelo base: 26B (segun nomenclatura del ID) |
| Parametros activos | No disponible para el adaptador; modelo base: ~4B (segun nomenclatura del ID) |
| Longitud de contexto | No disponible (secuencia de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Espanol (dominio de entrenamiento); no se especifica la cobertura multilingue del adaptador |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 32, inyectando matrices de bajo rango en las proyecciones q_proj y v_proj del mecanismo de atencion del modelo base. El modelo base es google/gemma-4-26B-A4B-it (revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52), que segun su identificador corresponde a una arquitectura MoE con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos. Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO) no estan disponibles en la informacion proporcionada.

El proceso de ajuste se ejecuto sobre el conjunto Tyness Brev `final3`, con 2.949 pares sinteticos de dominio legal en espanol anclados al BOE. Se realizaron 2.949 pasos durante una epoca, con tasa de aprendizaje 1.5e-4 y longitud de secuencia de 1024 tokens, alcanzando una perdida final de 1.6973. La evaluacion se realizo sobre un conjunto congelado de 500 elementos denominado Tyness eval, usando el modelo juez GLM-5.3-Flash; los resultados numericos de esa evaluacion no se detallan en la informacion disponible. No se declara el uso de tecnicas como decodificacion especulativa, atencion lineal u otras innovaciones adicionales.

## Capacidades

- Generacion de texto especializada en dominio legal en espanol, gracias al ajuste sobre pares anclados al BOE.
- El modelo base gemma-4-26B-A4B-it es de tipo instruct (`-it`), por lo que se espera soporte de instrucciones y conversacion, aunque no se detallan capacidades concretas en la informacion disponible.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas en el adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el entrenamiento del adaptador se centra en espanol.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistencia en consultas sobre normativa espanola anclada al BOE: el adaptador se ha entrenado con pares legales referenciados al BOE, por lo que puede emplearse para responder preguntas sobre disposiciones oficiales dentro del dominio cubierto por el dataset Tyness Brev.
- Redaccion y resumen de documentos administrativos en espanol: util para generar borradores o resumenes de textos legales, siempre que se valide la salida frente a la fuente oficial.
- Clasificacion y extraccion de informacion en contratos o expedientes: el ajuste de dominio puede mejorar la coherencia terminologica frente al modelo base sin adaptar.
- Formacion y prototipado academico: adecuado para experimentar con ajuste LoRA de bajo rango sobre un modelo MoE grande sin requerir reentrenamiento completo.
- Asistencia interna a despachos y departamentos juridicos: como primera capa de borradores o consultas, con revision humana obligatoria.
- Evaluacion comparativa de adaptadores legales: util como referencia en experimentos sobre tecnicas PEFT aplicadas a modelos gemma-4, junto con el conjunto Tyness eval de 500 elementos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion sobre un conjunto congelado de 500 elementos (Tyness eval) con el juez GLM-5.3-Flash, pero no se proporcionan las metricas obtenidas ni tablas comparativas con otros modelos.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 0.0 GB segun el tamano del repositorio; los requisitos reales dependen casi por completo del modelo base google/gemma-4-26B-A4B-it.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo MoE de aproximadamente 26B totales / 4B activos suele requerir hardware de gama alta o cuantizacion agresiva, pero no se aportan cifras concretas.
- GPU recomendadas: no disponibles; seria esperable el uso de aceleradores profesionales (A100, H100) o GPUs de consumo de gama alta con cuantizacion, pero no se confirma en la informacion disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: la libreria declarada es peft; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI. El despliegue habitual de un adaptador PEFT requiere cargar el modelo base y fusionar o aplicar el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tyness-gemma4-final3-lora | LoRA sobre 26B (base) | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) | Adaptador legal en espanol, rank 32, q_proj/v_proj |
| google/gemma-4-26B-A4B-it | 26B (MoE) | No disponible | No disponible en la informacion | Modelo base referenciado | Sin ajuste especifico al dominio legal |
| Otros adaptadores LoRA legales en espanol | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion comparable |

No se dispone de datos de rendimiento del adaptador ni de alternativas equivalentes en la informacion proporcionada, por lo que la comparativa numerica no es posible.

## Limitaciones y advertencias

- El adaptador tiene 0 descargas y 0 likes; se trata de un artefacto experimental sin validacion comunitaria.
- No se declara licencia, por lo que el uso comercial queda sujeto a las condiciones del modelo base (google/gemma-4-26B-A4B-it) y a la ausencia de una licencia explicita del adaptador.
- Riesgo de alucinacion en dominio legal: aunque los datos estan anclados al BOE, el modelo puede generar referencias normativas inexistentes o desactualizadas; toda salida debe verificarse contra la fuente oficial.
- Los datos de entrenamiento son sinteticos (2.949 pares), lo que puede limitar la cobertura frente a casos reales y aumentar el riesgo de sobreajuste a patrones del conjunto.
- No se especifica la cobertura multilingue; el adaptador esta pensado para espanol y puede degradar el rendimiento multilingue del modelo base.
- La longitud de secuencia de entrenamiento (1024 tokens) limita la calidad en textos legales largos si se supera esa ventana.
- No hay benchmarks publicados del adaptador, por lo que su mejora frente al modelo base no esta cuantificada.
- No se detallan sesgos conocidos; como todo modelo legal, puede heredar sesgos del dataset sintetico y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/tyness-gemma4-final3-lora
- Modelo base: google/gemma-4-26B-A4B-it (referenciado en la model card; se puede localizar en Hugging Face dentro de la organizacion google)
- Repositorio del proyecto mencionado en la model card: tyness-gemma4 (no se proporciona URL directa)
- Conjunto de datos mencionado: Tyness Brev `final3` (no se proporciona URL directa)
- Conjunto de evaluacion mencionado: Tyness eval (500 elementos, no se proporciona URL directa)
