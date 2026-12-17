# GhassanGAR/cv-job-matcher-qwen3.5-4b-lora

## Resumen

`GhassanGAR/cv-job-matcher-qwen3.5-4b-lora` es un adaptador LoRA de bajo rango (rank 16, alpha 16) entrenado sobre el checkpoint base `unsloth/Qwen3.5-4B` para una tarea muy concreta: comparar un CV con una oferta de empleo del sector IT aleman y devolver una evaluacion estructurada en JSON con una puntuacion de 0 a 100, categoria de encaje (`fit`), habilidades tecnicas coincidentes y ausentes, experiencia relevante, valoracion de aleman e ingles y un consejo breve.

Lo desarrolla el autor independiente GhassanGAR como prototipo de investigacion sobre emparejamiento CV-oferta. El adaptador ocupa 0,1 GB y no incluye los pesos del modelo base ni los datos de entrenamiento (CV, ofertas, ejemplos de train/test), por lo que debe cargarse junto con `unsloth/Qwen3.5-4B`. Su relevancia actual es acotada pero ilustrativa: demuestra que un fine-tuning supervisado con LoRA sobre un modelo de 4B puede producir salidas JSON validas al 100 % en una tarea de matching estructurado, con un coste de computo de entrenamiento declarado de unos 2,60 USD (1 hora y 6 minutos en una A100 40 GB).

No es un sistema de contratacion ni un sustituto de revision humana; el propio autor lo presenta como prototipo de investigacion y advierte explicitamente de que no debe usarse como unica base para decisiones de seleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base Qwen3.5-4B de tipo transformer (arquitectura interna del base no disponible en la informacion proporcionada) |
| Parametros totales | No disponible para el adaptador; el base tiene 4B |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B; no se especifica en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del base) |
| Idiomas soportados | Aleman e ingles (evaluados explicitamente); cobertura multilingue del base no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere los pesos del base `unsloth/Qwen3.5-4B` |
| Libreria | peft |
| Pipeline | text-generation |
| Rank / alpha LoRA | 16 / 16, dropout 0, sobre capas lineales del language model |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA de rank 16 y alpha 16 con dropout 0 aplicado sobre las capas lineales del modelo de lenguaje del base `unsloth/Qwen3.5-4B`. Los componentes de imagen del base no fueron entrenados. El entrenamiento consistio en fine-tuning supervisado (SFT) durante 2 epocas en bfloat16 sobre una unica A100 40 GB, con un coste declarado de aproximadamente 2,60 USD y una duracion de 1 hora y 6 minutos. No se menciona RLHF, DPO ni otras tecnicas de alineacion adicionales.

Los datos de entrenamiento son 6.000 pares CV-oferta construidos a partir de 1.200 CV sinteticos y 839 ofertas de empleo IT alemanas, divididos en 5.400 pares de entrenamiento y 600 de test retenido. Las etiquetas fueron generadas por un modelo de IA grande y solo una muestra fue revisada manualmente por el autor; el propio autor aclara que se trata de un spot-check, no de una revision exhaustiva. Las etiquetas son anotaciones de referencia generadas por IA, no verdad de referencia ni consenso de reclutadores, lo que condiciona la interpretacion de todas las metricas de evaluacion.

## Capacidades

- Evaluacion estructurada de encaje CV-oferta: devuelve un objeto JSON con los campos `score` (0-100), `fit`, `matching_skills`, `missing_skills`, `experience`, `german`, `english` y `tip`.
- Generacion de JSON valido: 100 % de salidas JSON validas en los dos conjuntos de evaluacion (test retenido de 600 pares y test de nuevo estilo de 150 pares).
- Comparacion de habilidades tecnicas: identifica habilidades coincidentes y ausentes entre CV y oferta.
- Valoracion de idiomas: evalua competencia en aleman e ingles de forma separada.
- Analisis de experiencia relevante: extrae y valora la experiencia del candidato respecto a los requisitos de la oferta.
- Generacion de un consejo breve (`tip`) para el candidato.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor recomienda `enable_thinking=False` con la plantilla de chat del base.
- Capacidades multilingues: orientado a aleman e ingles; otras lenguas no evaluadas.
- Capacidades de vision: el base tiene componentes de imagen, pero el adaptador no los entreno y no se documenta su uso.

## Casos de uso

- Prototipado de matching CV-oferta en I+D: el adaptador permite experimentar con evaluacion automatica de encaje sobre ofertas IT alemanas y medir la calidad de las etiquetas generadas por IA frente a etiquetas manuales, usando el test de nuevo estilo como referencia.
- Asistencia a candidatos en la preparacion de solicitudes: dado un CV y una oferta, el modelo devuelve habilidades que faltan y un consejo concreto, util para que el candidato ajuste su perfil antes de aplicar.
- Clasificacion previa de ofertas para un job board: con 100 % de JSON valido y una categoria `fit` coincidente con la referencia en el 92,3 % de los pares del test retenido, puede usarse para ordenar o etiquetar ofertas en un prototipo de buscador de empleo.
- Analisis de brechas de habilidades en programas formativos: agregando los campos `missing_skills` sobre un lote de ofertas IT alemanas se obtiene un mapa de habilidades demandadas y ausentes en una cohorte.
- Evaluacion comparativa de modelos de matching: el conjunto de 600 pares retenidos y el de 150 pares de nuevo estilo sirven como banco de pruebas para comparar adaptadores LoRA o modelos base distintos con las mismas metricas (error absoluto medio, F1 de habilidades, acuerdo de categoria).
- Investigacion sobre sesgo en evaluacion automatizada: el autor documenta una comparacion controlada por bandas de skill-match entre CV alemanes e internacionales, lo que permite reproducir y ampliar analisis de fairness en sistemas de cribado.
- Generacion de datos sinteticos de evaluacion: el pipeline de CV sinteticos y ofertas reales puede reutilizarse para construir nuevos conjuntos de test con etiquetas manuales.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las metricas miden acuerdo con las etiquetas de referencia indicadas, no precision real de contratacion.

| Metrica | Test retenido (600 pares, etiquetas IA) | Test de nuevo estilo (150 pares, etiquetas manuales) |
|---|---|---|
| JSON valido | 100 % | 100 % |
| Error absoluto medio de la puntuacion | 3,0 puntos | 3,5 puntos |
| Puntuaciones dentro de 10 puntos | no disponible | 98,0 % |
| Misma categoria `fit` que la referencia | 92,3 % | 88,0 % |
| F1 de habilidades coincidentes | 0,90 | 0,81 |
| F1 de habilidades ausentes | 0,89 | 0,81 |
| Acuerdo en valoracion de aleman | 99,8 % | 99,3 % |
| Acuerdo en valoracion de ingles | 99,7 % | 98,7 % |

Fairness (comparacion CV alemanes frente a internacionales, controlando por banda de skill-match):

| Conjunto | Diferencia de puntuacion (aleman - internacional) | Referencia |
|---|---|---|
| Test retenido, todos los puestos | +1,8 puntos | +2,0 |
| Test retenido, puestos sin requisito de aleman | +2,1 puntos | +1,1 |
| Test de nuevo estilo, todos los puestos | +1,8 puntos | +1,4 |
| Test de nuevo estilo, puestos sin requisito de aleman | +0,5 puntos | −1,6 |

El test de nuevo estilo solo tenia 15 CV por grupo de comparacion, por lo que las diferencias pequenas son ruidosas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del base de 4B, la inferencia en bfloat16 requeriria del orden de 8-10 GB, y en cuantizacion de 4 bits del orden de 3-4 GB, pero estas cifras no estan confirmadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una A100 40 GB; para inferencia no se especifican GPU.
- Cabe en GPU de consumo: no confirmado; previsiblemente si en GPUs de 8-12 GB o superiores con el base cuantizado, pero no hay dato del autor.
- Opciones de despliegue: el adaptador es PEFT y se carga con la libreria `peft` junto al base `unsloth/Qwen3.5-4B`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Para el base se puede usar la plantilla de chat con `enable_thinking=False`.
- Latencia y throughput: no disponible. La evaluacion uso decodificacion greedy (temperatura 0), hasta 512 tokens nuevos y parada en `<|im_end|>`.
- Coste de computo declarado: entrenamiento completo ~2,60 USD (1 h 6 min); cada ejecucion de evaluacion ~0,43 USD. No incluye el coste de API de generacion de etiquetas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el adaptador compite con otros LoRA de matching CV-oferta sobre bases de 4B y con modelos base de 4B sin fine-tuning, pero no hay datos de rendimiento de esos alternativas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cv-job-matcher-qwen3.5-4b-lora | 4B (base) + LoRA rank 16 | no disponible | Ver tabla de benchmarks (acuerdo con referencias) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de matching CV-oferta | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La mayoria de las etiquetas de entrenamiento no fueron revisadas individualmente por una persona; el modelo puede reproducir errores o sesgos de esas etiquetas generadas por IA.
- Los CV de evaluacion son sinteticos y las ofertas son del sector IT aleman; CV reales, otras regiones, idiomas o sectores pueden comportarse de forma distinta.
- Las metricas miden acuerdo con etiquetas de referencia, no acuerdo con reclutadores ni resultados reales de contratacion.
- Las muestras de fairness son pequenas y sinteticas; no permiten afirmar ausencia de sesgo. Se observa una diferencia de +1,8 puntos a favor de CV alemanes frente a internacionales en ambos conjuntos, aunque con solo 15 CV por grupo en el test de nuevo estilo.
- El modelo puede omitir contexto, malinterpretar habilidades o producir evaluaciones incorrectas aunque el JSON sea valido; hay que revisar las salidas antes de cualquier uso de bajo riesgo.
- No debe usarse como unica base para contratar, cribar, rechazar o tomar decisiones consecuentes.
- Restricciones de licencia: Apache-2.0 en el adaptador y en el base; el repositorio debe incluir el fichero `LICENSE` del base y conservar sus avisos.
- El repositorio no contiene pesos del base, CV, ofertas ni ejemplos de train/test; hay que cargarlo con `unsloth/Qwen3.5-4B` y usar `system_prompt.txt` como mensaje de sistema.
- El formato de mensaje de usuario es fijo (`Today: <Month Year>`, `CV:`, `Job:`) y se recomienda `enable_thinking=False`; desviarse de ese formato puede degradar la salida.
- El idioma de la tarea esta limitado a aleman e ingles; no hay evaluacion en castellano ni en otras lenguas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GhassanGAR/cv-job-matcher-qwen3.5-4b-lora
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Modelo base oficial (Qwen): https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo fuente en GitHub: https://github.com/GhassanAbuKhaled/cv-job-matcher
- Pagina del proyecto: https://ghassanabukhaled.github.io/cv-job-matcher/
