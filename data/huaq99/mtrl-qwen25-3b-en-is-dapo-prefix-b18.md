# huaq99/mtrl-qwen25-3b-en-is-dapo-prefix-b18

## Resumen

mtrl-qwen25-3b-en-is-dapo-prefix-b18 es un adaptador LoRA (PEFT) para traduccion automatica del ingles al islandes, construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo publica el usuario huaq99 en Hugging Face como parte de un proyecto de investigacion (denominado WMT26) centrado en la optimizacion de traduccion con tecnicas de aprendizaje por refuerzo. El repositorio contiene unicamente los pesos del adaptador (0,5 GB en safetensors), no el modelo completo, por lo que requiere cargar el base Qwen2.5-3B-Instruct y aplicar el adaptador con `PeftModel`.

El checkpoint corresponde a una iteracion concreta de un entrenamiento DAPO (Direct Advantage Policy Optimization) con reutilizacion de prefijos online, identificado como "batch 18". La model card es transparente sobre su rendimiento: en la evaluacion completa del proyecto WMT26 obtuvo 19,867 BLEU y 40,074 chrF++, por debajo del checkpoint historico P96 (22,319 BLEU y 41,727 chrF++). Es, por tanto, un artefacto de investigacion util para reproducir experimentos y comparar variantes de entrenamiento, no un modelo listo para produccion.

Su relevancia actual es limitada y acotada al ambito de la investigacion en traduccion automatica de bajo recursos (islandes) y al estudio de tecnicas de RL aplicadas a modelos de 3B parametros. No hay descargas ni interacciones registradas, y la licencia qwen-research impone restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3B en el modelo base; el adaptador anade un subconjunto no especificado (repo de 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | ingles (en) e islandes (is) |
| Licencia | qwen-research (license: other, enlazada a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El adaptador modifica un subconjunto de pesos del base para especializarlo en la direccion de traduccion ingles a islandes. No se detalla en la informacion disponible el rango del LoRA, las capas afectadas ni la composicion exacta del dataset de entrenamiento.

El entrenamiento emplea DAPO (Direct Advantage Policy Optimization) con reutilizacion de prefijos online, una variante de optimizacion por refuerzo orientada a mejorar la calidad de las traducciones mediante senales de recompensa. El checkpoint publicado corresponde al lote 18 de ese proceso y fue seleccionado tambien en el primer piloto del proyecto. La model card incluye el SHA-256 de los pesos (`3905af5ab79f928335eb6d7ffdde2479f3c0bd21614c4b837c3237e96825dda3`) y remite a ficheros de resultados experimentales (`experiment_results.md` y `eval_results.json`) para la evidencia numerica completa.

## Capacidades

- Traduccion automatica del ingles al islandes, tarea principal para la que fue entrenado el adaptador.
- Generacion de texto y razonamiento heredados del base Qwen2.5-3B-Instruct, aunque el adaptador puede degradar capacidades generales no relacionadas con traduccion.
- Soporte de conversacion multi-turno a traves del formato instruct del modelo base.
- Capacidades multilingues limitadas a en e is en el ambito del adaptador; el base soporta mas idiomas pero el ajuste esta especializado.
- No se documenta soporte de tool calling, function calling ni modo thinking especifico en este checkpoint.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en traduccion automatica de bajo recursos: sirve como checkpoint de referencia para reproducir el experimento DAPO prefix-b18 y compararlo con la variante P96 y otras iteraciones del proyecto WMT26.
- Evaluacion comparativa de tecnicas de RL: util para estudiar como afecta la reutilizacion de prefijos online y el tamano de lote a la calidad de traduccion medida en BLEU y chrF++.
- Generacion de corpus sinteticos en islandes: puede emplearse para producir traducciones de prueba en pipelines de aumento de datos, siempre que se valide la calidad con metricas automaticas.
- Prototipado de sistemas de traduccion en entornos de investigacion: integrable con `transformers` y `peft` para experimentar con prompts y decodificacion sobre el par en-is.
- Analisis de degradacion respecto al base: permite medir cuanto pierde un modelo generalista de 3B al especializarse via LoRA en una unica direccion de traduccion.
- Docencia y formacion: ejemplo practico de como publicar y cargar un adaptador PEFT con revision fijada del modelo base para garantizar reproducibilidad.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la evaluacion del proyecto WMT26 citada en la model card.

| Metrica | Este checkpoint (batch 18) | Checkpoint historico P96 |
|---|---|---|
| BLEU | 19,867 | 22,319 |
| chrF++ | 40,074 | 41,727 |

Los intervalos pareados de la diferencia (candidato menos P96) quedaron por debajo de cero en ambas metricas, lo que indica que este checkpoint rinde peor que P96 de forma estadisticamente consistente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en FP16 requiere en torno a 6-7 GB solo para pesos; con el adaptador y overhead de inferencia conviene reservar 8-10 GB. En cuantizacion de 4 bits puede bajar a 3-4 GB, aunque la cuantizacion del base no se documenta en la informacion disponible.
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas de 4-6 GB con cuantizacion del base.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado), y previsiblemente vLLM, TGI o llama.cpp tras fusionar el adaptador con el base, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en en-is | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mtrl-qwen25-3b-en-is-dapo-prefix-b18 | 3B (base) + LoRA | no disponible | 19,867 BLEU / 40,074 chrF++ | qwen-research | Hugging Face, 0 descargas |
| Checkpoint P96 del mismo proyecto | 3B (base) + LoRA | no disponible | 22,319 BLEU / 41,727 chrF++ | qwen-research | Referenciado en la model card |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | no evaluado en en-is en la informacion disponible | qwen-research | Hugging Face, amplia adopcion |

No se dispone de comparaciones con otros modelos de traduccion en-is (por ejemplo, modelos especializados tipo Marian o NLLB) en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al checkpoint P96 del mismo proyecto en ambas metricas, con intervalos pareados negativos: no es el mejor checkpoint disponible para en-is dentro de esta linea de trabajo.
- Es un adaptador, no un modelo autonomo: requiere descargar Qwen2.5-3B-Instruct con la revision exacta (`aa8e72537993ba99e69dfaafa59ed015b17504d1`) para cargarlo correctamente.
- Licencia qwen-research: restringe el uso comercial; revisar los terminos enlazados antes de cualquier despliegue productivo.
- Especializado en una unica direccion (en a is); no se ha validado para is a en ni para otros pares de idiomas.
- Riesgo de alucinacion y de traducciones literales o inconsistentes, especialmente en dominios alejados de los datos de entrenamiento, cuyo contenido no se detalla.
- Sin descargas ni validacion externa: no hay evidencia de uso en produccion ni reportes independientes de calidad.
- La model card no documenta sesgos conocidos, tamano del dataset ni composicion de los datos de entrenamiento.
- Fecha de creacion futura (2026-12-04) en los metadatos, lo que sugiere que el repositorio es experimental y puede cambiar o desaparecer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huaq99/mtrl-qwen25-3b-en-is-dapo-prefix-b18
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Resultados experimentales del proyecto (referenciados en la model card): experiment_results.md y eval_results.json dentro del repositorio del adaptador.
