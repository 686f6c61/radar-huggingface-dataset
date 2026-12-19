# JMBASTIDA/cybersec-defensivo-es-qwen3-8b

## Resumen

`cybersec-defensivo-es-qwen3-8b` es un ajuste fino mediante QLoRA del modelo `Qwen3-8B` (en su variante cuantizada en 4 bits de Unsloth) publicado por el usuario JMBASTIDA. El modelo está especializado en ciberseguridad defensiva en espanol: analisis de phishing y smishing, respuesta a incidentes en entornos SOC/DFIR y cumplimiento normativo espanol (RGPD, LOPDGDD, notificacion a la AEPD en 72 horas, guias de INCIBE-CERT y CCN-CERT/ENS).

El ajuste se realizo sobre el dataset propio `JMBASTIDA/cybersec-defensivo-es-mvp`, compuesto por 3.842 ejemplos de entrenamiento, 376 de validacion y 171 de test. La model card indica que el entrenamiento se hizo con Unsloth en modo directo (`enable_thinking=False`), es decir, sin modo de razonamiento extendido. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y etiquetas que indican tambien soporte GGUF.

Su relevancia es limitada pero concreta: cubre un nicho poco atendido, como es el de asistentes defensivos en espanol con referencias normativas espanolas explicitas, aunque el propio autor reporta una caida notable en la cobertura de terminologia en espanol tras el ajuste (de 0,719 a 0,398), lo que conviene tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con QLoRA |
| Parametros totales | 8.000 millones (heredados de Qwen3-8B; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; etiqueta GGUF para distribucion |
| Idiomas soportados | Espanol (segun model card); la metadata de Hugging Face lista `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB); etiqueta GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-8B-unsloth-bnb-4bit`, una version de Qwen3-8B cuantizada en 4 bits para entrenamiento eficiente con Unsloth. Sobre esa base se aplico QLoRA, una tecnica de ajuste fino con adaptadores de bajo rango que congela los pesos originales y entrena solo un conjunto reducido de parametros, lo que permite ajustar un modelo de 8.000 millones de parametros con requisitos de memoria muy inferiores a un fine-tuning completo.

El dataset de entrenamiento es `JMBASTIDA/cybersec-defensivo-es-mvp`, con 3.842 ejemplos de entrenamiento, 376 de validacion y 171 de test. La model card no detalla el numero total de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que el ajuste se realizo en modo directo (`enable_thinking=False`), por lo que el modelo no activa el modo de razonamiento extendido caracteristico de Qwen3. No se reportan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en espanol orientada a ciberseguridad defensiva.
- Analisis de correos y mensajes de phishing y smishing.
- Respuesta a incidentes en contextos SOC y DFIR.
- Cumplimiento normativo espanol: RGPD, LOPDGDD, notificacion a la AEPD en 72 horas, guias de INCIBE-CERT y CCN-CERT/ENS.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (el ajuste se hizo con `enable_thinking=False`).
- No se documentan capacidades de vision ni audio.
- Capacidad multilingue: la model card declara solo espanol; la metadata de Hugging Face lista `en`, lo que supone una discrepancia no resuelta.

## Casos de uso

- Triage de correos de phishing en un SOC: el modelo puede clasificar y explicar indicadores de phishing en espanol, apoyandose en el ajuste especifico sobre ejemplos de phishing y smishing del dataset de entrenamiento.
- Analisis de smishing para banca o telecomunicaciones: permite resumir y evaluar mensajes SMS sospechosos con terminologia en espanol y referencias a buenas practicas de INCIBE-CERT.
- Asistencia en respuesta a incidentes (DFIR): puede ayudar a redactar informes preliminares y checklists de contencion, aunque su contexto no esta documentado y conviene verificar la longitud maxima antes de usarlo con trazas largas.
- Cumplimiento RGPD/LOPDGDD: puede apoyar la redaccion de borradores de notificacion a la AEPD dentro del plazo de 72 horas, citando obligaciones normativas espanolas.
- Formacion interna en ciberseguridad: generacion de explicaciones y material didactico en espanol sobre defensa frente a amenazas comunes.
- Clasificacion y etiquetado de incidentes en pipelines de ticketing: el modelo puede asignar categorias y prioridades a incidentes descritos en espanol, siempre que se valide su calidad con el split de test propio del autor.
- Apoyo a equipos CCN-CERT/ENS: borradores de documentacion tecnica alineada con el Esquema Nacional de Seguridad.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test (171 filas):

| Metrica | Modelo base | Post-QLoRA |
|---|---:|---:|
| Test Loss | 2.0878 | 1.5179 |
| Perplexity | 8.067 | 4.563 |
| Cobertura terminologia ES | 0.719 | 0.398 |

La model card menciona una evaluacion ciega A/B mediante `scripts/07_eval_judge.py`, pero el informe no esta incluido en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; como referencia para un modelo de 8.000 millones de parametros, la cuantizacion 4-bit suele requerir del orden de 5-6 GB de VRAM, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el ajuste se hizo sobre una base cuantizada en 4 bits, lo que sugiere viabilidad en GPU de consumo, pero no se documenta.
- Opciones de despliegue: la libreria indicada es `transformers`; la etiqueta `gguf` sugiere compatibilidad con llama.cpp/Ollama, aunque no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybersec-defensivo-es-qwen3-8b | 8.000 M | No disponible | Ciberseguridad defensiva en espanol | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3-8B (base) | 8.000 M | No disponible en la informacion | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas de ciberseguridad en espanol | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos ajustados de ciberseguridad en espanol en la informacion proporcionada.

## Limitaciones y advertencias

- Caida significativa de la cobertura de terminologia en espanol tras el ajuste (de 0,719 a 0,398), lo que sugiere un posible deterioro en la calidad linguistica en espanol.
- Discrepancia entre la model card (declara `es`) y la metadata de Hugging Face (lista `en`); conviene verificar el comportamiento real en espanol.
- Riesgo de alucinacion en citas normativas (RGPD, LOPDGDD, AEPD, INCIBE-CERT, CCN-CERT/ENS): el modelo puede inventar articulos, plazos o referencias; cualquier uso en cumplimiento normativo debe ser revisado por un profesional.
- Contexto maximo no documentado, lo que limita el uso en analisis de trazas largas o documentos extensos.
- No se documenta soporte de tool calling ni de agentes, lo que restringe su integracion en pipelines automatizados complejos.
- El dataset de entrenamiento es pequeno (3.842 ejemplos) y de autoria propia, sin informacion sobre su composicion, sesgos o procedencia.
- El repositorio no tiene descargas ni likes, lo que indica ausencia de validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad para produccion.
- El modelo se entreno con `enable_thinking=False`, por lo que no aprovecha el modo de razonamiento de Qwen3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMBASTIDA/cybersec-defensivo-es-qwen3-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/JMBASTIDA/cybersec-defensivo-es-mvp
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
