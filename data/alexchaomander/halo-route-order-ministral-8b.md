# alexchaomander/halo-route-order-ministral-8b

## Resumen

Halo-route-order-ministral-8b es un adaptador LoRA (PEFT) entrenado sobre el modelo base Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario alexchaomander. No se trata de un modelo de propósito general, sino de un artefacto experimental de investigación orientado a una única tarea: el enrutamiento de peticiones a servicios (route ordering) dentro de la competición White Circle Halo. El adaptador aprende a seleccionar el servicio correcto para una petición dada, incluso cuando cambia la letra de acción asociada al servicio en la asignación.

La relevancia del modelo es acotada y de carácter metodológico: sirve como demostración de la técnica que el autor denomina Halo offline GRPO, aplicada sobre Ministral con recompensas White Circle, variación de letras de acción durante el entrenamiento y supresión de competiciones de recompensa demasiado ajustadas. El adaptador mejora la precisión del enrutamiento del 77,55% al 82,01% sobre 628 peticiones evaluadas bajo seis asignaciones de servicio distintas, aunque con un incremento simultáneo de errores sistemáticos (nueve peticiones con el mismo servicio erróneo, frente a dos del modelo base).

El repositorio es de tamaño 0.0 GB, con 0 descargas y 0 likes en el momento de la consulta, y está publicado bajo licencia Apache-2.0. El adaptador requiere el modelo base exacto en BF16 en una revisión concreta y no incluye evaluación de capacidades generales, seguridad, ejecución de herramientas, multilingüismo ni despliegue en producción, según declara el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Ministral-3-8B-Instruct; adaptador sobre la última proyección MLP down |
| Parametros totales | No disponible (adaptador LoRA de rango 24 agregado; el modelo base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las peticiones de entrenamiento son de menos de 160 tokens) |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base Mistral Ministral-3-8B-Instruct-2512-BF16, en la revisión exacta fb3313d27dd71163eb24636a1845883489b542f2. Se trata de un único adaptador PEFT que actúa únicamente sobre la última proyección MLP down del transformer. Los tres factores LoRA concatenados usan rango 24 y alpha 16 en agregado, mientras que cada semilla de entrenamiento individual empleó una actualización de rango ocho. La combinación de semillas 2101, 2102 y 2103 da lugar al adaptador preseleccionado.

El entrenamiento utiliza la técnica Halo offline GRPO con recompensas White Circle, variando las letras de acción en tiempo de entrenamiento y suprimiendo las competiciones de recompensa demasiado cercanas. Se ejecutó en una NVIDIA H200 con BF16 y SDPA, con batch de 16 y prompts de menos de 160 tokens. La evaluación exige que cada una de las 628 peticiones sea correcta en las seis asignaciones de letra, con decodificación greedy (T/R/C) y sin voto de mayoría en tiempo de test. El modelo emite un único token de enrutamiento y no ejecuta ningún evaluador en vivo durante la inferencia. Los datos proceden de CLINC150 (Larson et al., 2019), remuestreado y reagrupado por el autor, con nuevas divisiones, descripciones de servicio, propuestas y puntuaciones añadidas.

## Capacidades

- Enrutamiento de peticiones a servicios: selecciona el servicio correcto para una petición dada emitiendo un único token de enrutamiento.
- Robustez ante reasignación de letras: mantiene el enrutamiento correcto cuando cambia la letra de acción asociada al servicio.
- Procesamiento de peticiones cortas: entrenado y evaluado con prompts de menos de 160 tokens.
- Evaluación por layout: reporta precisión por disposición de directorios (91,27% a 92,65% tras el ajuste).
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- Sin capacidades multilingües: solo inglés.
- Sin modo thinking, visión ni audio documentados.

## Casos de uso

- Investigación en enrutamiento de intenciones: el adaptador sirve como referencia reproducible para estudiar cómo un modelo pequeño enruta peticiones a servicios bajo variaciones de etiquetado, usando el script de puntuación incluido.
- Evaluación de técnicas de RL ligero sobre modelos pequeños: permite comparar Halo offline GRPO frente al modelo base con la misma semilla y conjunto de datos, aislando el efecto del adaptador.
- Reproducción de experimentos de competición: el repositorio incluye los 628 casos y la política de revisión, lo que facilita replicar el protocolo de evaluación con seis asignaciones de letra.
- Estudio de errores sistemáticos: el incremento de peticiones con el mismo servicio erróneo (de dos a nueve) lo convierte en un caso útil para analizar modos de fallo concentrados en directorios concretos.
- Prototipado de clasificadores de intención de bajo coste: al emitir un único token y requerir prompts cortos, puede integrarse en pipelines de clasificación de intenciones en inglés con latencia baja.
- Docencia y formación: como ejemplo práctico de adaptadores LoRA de rango bajo sobre un modelo de 8B con licencia Apache-2.0, útil para explicar PEFT y GRPO offline.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador preseleccionado |
|---|---|---|
| Peticiones correctas en las seis asignaciones (de 628) | 487 (77,55%) | 515 (82,01%) |
| Precisión por layout | 91,27% | 92,65% |
| Peticiones con el mismo servicio erróneo en las seis asignaciones | 2 | 9 |
| Pantalla original con orden fijo de servicio (semilla 2101, de 432) | 409 | 408 (falló el criterio) |
| Regla de margen propuesta (de 628) | — | 515 (la comprobación White Circle la superó con 531) |

El autor indica que la ganancia principal se concentró en dos directorios (Kitchen y Profile, con 32 puntos netos de ganancia) y que el resto de directorios acumuló una pérdida neta de cuatro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ejecutarse sobre Ministral-3-8B en BF16, requiere aproximadamente el espacio del modelo base de 8B más el adaptador LoRA (de rango bajo, tamaño despreciable).
- GPU recomendadas: el autor documenta entrenamiento y evaluación en una NVIDIA H200; no se especifican requisitos mínimos de inferencia.
- Cabe en GPU de consumo: no confirmado; un modelo de 8B en BF16 no cabe en GPUs de consumo de gama media, pero podría caber cuantizado en GPUs de 16-24 GB, aunque no se documenta soporte de cuantización.
- Opciones de despliegue: el autor proporciona un script de puntuación (`competition/route_order/score.py`) sobre la imagen Halo Hopper 1.3.1; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modelo emite un único token de enrutamiento y procesa prompts de menos de 160 tokens, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-route-order-ministral-8b | Adaptador LoRA sobre 8B | No disponible | Enrutamiento de servicios con Halo offline GRPO | Apache-2.0 | Hugging Face (0 descargas) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | No disponible en esta ficha | Modelo instructivo general de Mistral AI | No disponible en esta ficha | Hugging Face (Mistral AI) |
| Modelos de clasificación de intenciones basados en CLINC150 | Variable | No aplica | Clasificación de intenciones | Variable | Diversos repositorios |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría; la comparación con el modelo base es la única documentada por el autor.

## Limitaciones y advertencias

- El propio autor declara que se trata de un test de enrutamiento pequeño en inglés, sin evaluación de regresión general.
- No se han realizado comprobaciones de capacidades generales, seguridad, ejecución de herramientas, multilingüismo ni despliegue.
- El adaptador incrementa los errores sistemáticos: nueve peticiones fallan con el mismo servicio erróneo en las seis asignaciones, frente a dos del modelo base.
- La ganancia se concentra en dos directorios, con pérdida neta en los otros diez.
- La pantalla original con orden fijo de servicio mostró un rendimiento inferior al del modelo base (408 frente a 409), lo que indica fragilidad ante cambios de protocolo.
- Los resultados de revisión son simulados y el modelo no ejecuta ningún evaluador en vivo durante la inferencia.
- Requiere el modelo base exacto en BF16 y la revisión concreta indicada; no es un modelo autónomo.
- Licencia Apache-2.0 para el adaptador, con atribución al modelo base de Mistral AI; el uso comercial está permitido por licencia, pero el modelo no está validado para producción.
- Riesgo de alucinación no evaluado en esta ficha; el modelo emite un único token de enrutamiento, lo que acota el espacio de salida pero no elimina errores de clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/alexchaomander/halo-route-order-ministral-8b
- Dataset: https://huggingface.co/datasets/alexchaomander/halo-route-order-data
- Demo (Space): https://huggingface.co/spaces/alexchaomander/halo-route-order
- Código: https://github.com/alexchaomander/halo/tree/codex/route-order/competition/route_order
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- CLINC150 (Larson et al., 2019): https://github.com/clinc/oos-eval/tree/828f8093932c8fe6ca7936c3d2e52903b1c523de
- Paper CLINC150: https://aclanthology.org/D19-1131/
- Licencia CC BY 3.0 de las peticiones originales: https://creativecommons.org/licenses/by/3.0/
