# medalion-tech/pl-med-aos-specjalizacja-router

## Resumen
`medalion-tech/pl-med-aos-specjalizacja-router` es un modelo de clasificación de texto en polaco desarrollado por medalion-tech que enruta breves mensajes de pacientes sobre visitas planificadas hacia una de las 31 especialidades de la atención ambulatoria especializada (AOS) y atención primaria (POZ) del sistema sanitario polaco (NFZ), o bien devuelve la etiqueta `NEEDS_CLARIFICATION` cuando la intención no está clara. Está construido sobre el encoder médico multilingüe `jhu-clsp/mmBERT-base` y se distribuye únicamente en formato ONNX cuantizado (w8a32) para ejecutarse localmente en CPU con ONNX Runtime, con un peso de repo de 0,3 GB (pesos de 312 MB).

El problema que aborda es el triaje administrativo: dado un texto breve en polaco (por ejemplo, "quiero pedir cita para una radiografía del yeso tras una fractura de muñeca"), el modelo devuelve un código NFZ y su especialidad asociada, además de un ranking `top_k` con probabilidades, señales de abstención (`needs_clarification`, `abstain_reason`), aviso de baja confianza (`low_confidence`), detección de consultas administrativas y reglas heurísticas para derivaciones y edad pediátrica. Es relevante porque combina un encuadre práctico en el dominio sanitario polaco con un despliegue de bajo coste (CPU, ONNX), algo poco habitual en modelos clínicos.

El modelo es de uso exclusivamente investigador (licencia `cc-by-nc-4.0`) y el autor advierte explícitamente de que se entrenó con datos sintéticos, no ha pasado validación clínica y no debe usarse para agendar visitas automáticamente ni para determinar derechos del paciente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (derivado de `jhu-clsp/mmBERT-base`), con cabecera de clasificación y post-procesado por reglas |
| Parámetros totales | no disponible (modelo base mmBERT-base; cifra exacta no publicada en la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens de entrada (incluyendo 2 tokens especiales); si el texto excede, se conservan los primeros 127 y los últimos 255 tokens de contenido |
| Tipos de cuantización | w8a32 (pesos en 8 bits, activaciones en 32 bits) sobre ONNX Runtime |
| Idiomas soportados | Polaco (pl) |
| Licencia | CC BY-NC 4.0 (`cc-by-nc-4.0`), solo uso no comercial |
| Formato de pesos | ONNX (librería `onnxruntime`); no se distribuye safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo se construye sobre `jhu-clsp/mmBERT-base`, un encoder multilingüe de dominio médico, al que se añade una cabecera de clasificación para las 31 clases de especialidad más la clase de abstención `NEEDS_CLARIFICATION`. La inferencia se realiza en ONNX Runtime con pesos cuantizados w8a32, lo que permite ejecución local en CPU (el ejemplo de la model card usa `threads=4`). Sobre la salida de la red se aplican reglas deterministas de post-procesado que generan los campos `effective_nfz_code` (ajuste por edad), `referral_status`, `referral_required_nfz`, `low_confidence`, `input_truncated` y la detección de consultas administrativas (por ejemplo, peticiones de factura).

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. El autor indica que el modelo se entrenó con datos sintéticos. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal; se trata de un encoder clásico con cuantización int8 y reglas externas.

## Capacidades
- Clasificación de texto corto en polaco hacia 31 especialidades AOS/POZ del sistema NFZ, devolviendo código numérico y nombre corto en polaco.
- Detección de abstención (`NEEDS_CLARIFICATION`) con motivo (`abstain_reason`), por ejemplo cuando la consulta es administrativa (facturación) y no clínica.
- Ranking de candidatas (`top_k` y `raw_top_k`) con probabilidades por clase, útil para comparar con la decisión de un evaluador humano.
- Ajuste por edad: si se proporciona `patient_age_years`, tiene prioridad sobre la inferencia textual; para menores de 18 años puede proponer código pediátrico (código base + 1). El campo `pediatric_age_disagreement` señala discrepancias.
- Reglas simplificadas de derivación (`referral_status`, `referral_required_nfz`), con valor `None` cuando no hay resolución.
- Señal de truncado (`input_truncated`) cuando el mensaje supera el límite de tokens.
- No dispone de tool calling, capacidad de agente, visión, audio ni modo de razonamiento extendido; es un clasificador puro.

## Casos de uso
- Triaje administrativo en atención primaria: el modelo enruta mensajes breves de pacientes hacia la especialidad correcta antes de que un agente humano revise, aprovechando el vocabulario clínico polaco de mmBERT y el conjunto cerrado de 31 códigos NFZ.
- Asistencia a recepcionistas de centros sanitarios: integrado localmente en un formulario, sugiere la especialidad y muestra `top_k` con probabilidades para que el personal elija entre las tres primeras candidatas.
- Detección de consultas no clínicas: el campo `needs_clarification` con motivo `administrative_query` filtra peticiones de facturación o trámites que no deben rutarse a especialidades, evitando falsos positivos.
- Análisis retrospectivo de bandejas de entrada: procesamiento por lotes (`route_batch`) de miles de mensajes para estudiar la distribución de demandas por especialidad y comparar con la codificación real de las citas.
- Validación de modelos previos: el campo `raw_top_k` permite auditar discrepancias entre la red y las reglas de post-procesado, útil en investigación sobre sistemas de derivación automática.
- Investigación en PLN clínico en polaco: como baseline reproducible y ligero (CPU, 312 MB) para experimentos de clasificación de especialidades médicas, comparando contra encoders más grandes.
- Prototipado de asistentes de cita en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime, cabe en portátiles y servidores modestos con 4 hilos, lo que facilita demos y pilotos de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: entorno a 0,3 GB de pesos más overhead de ONNX Runtime; ejecución viable en CPU con 4 hilos según el ejemplo oficial.
- GPU recomendadas: no son necesarias; el modelo está orientado a CPU. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superiores) podría servir para lotes grandes, aunque el autor no publica cifras.
- Cabe en cualquier consumer GPU y también en equipos sin GPU (portátiles, contenedores pequeños), gracias a la cuantización w8a32.
- Opciones de despliegue: ONNX Runtime (librería oficial, con el script `predict.py` y `AOSSpecialtyRouterONNX`); vLLM, llama.cpp, Ollama o TGI no son aplicables a un encoder ONNX de este tipo.
- Latencia y throughput: no disponibles. La model card solo indica `threads=4` en el ejemplo, sin cifras de latencia ni de mensajes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `medalion-tech/pl-med-aos-specjalizacja-router` | no disponible (base mmBERT-base) | 384 tokens | Clasificación de especialidad NFZ (31 clases + abstención) | CC BY-NC 4.0 | Hugging Face (ONNX) |
| `jhu-clsp/mmBERT-base` (modelo base) | no disponible en la ficha | no disponible | Encoder médico multilingüe genérico | no disponible en la ficha | Hugging Face |
| Otros clasificadores clínicos en polaco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada otros modelos comparables de clasificación de especialidades NFZ en polaco ni con el mismo esquema de abstención y reglas de edad.

## Limitaciones y advertencias
- Uso estrictamente investigador: la licencia CC BY-NC 4.0 prohíbe uso comercial, lo que excluye su implantación en producción sanitaria real.
- Entrenado con datos sintéticos y sin validación clínica; cada propuesta requiere revisión humana. No debe usarse para agendar visitas automáticamente ni para determinar derechos del paciente.
- No evalúa la urgencia del mensaje; la model card lo indica de forma explícita.
- Riesgo de confusión entre especialidades: el autor advierte que el nombre de un especialista puede perder frente a la descripción de una enfermedad; el ranking `top_k` muestra esa ambigüedad (por ejemplo, 0,6193 para traumatología frente a 0,3352 para rehabilitación en un caso de movilidad tras retirar el yeso).
- `low_confidence=False` no garantiza acierto: la model card señala que se producen propuestas erróneas incluso con esa bandera desactivada.
- Truncado agresivo: con más de 384 tokens se preservan solo los primeros 127 y los últimos 255; si el objetivo de la visita aparece en el centro del mensaje, puede perderse (se marca `input_truncated=True`).
- El código pediátrico se calcula como código base + 1; en cada centro puede regir otro código, por lo que `effective_nfz_code` debe contrastarse con el catálogo del centro sanitario.
- Sin capacidades multilingües: está entrenado solo para polaco.
- Repositorio con 0 descargas y 0 likes en el momento de redactar esta ficha; modelo muy reciente (creado el 22 de diciembre de 2026), sin validación independiente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/medalion-tech/pl-med-aos-specjalizacion-router
- Modelo base: jhu-clsp/mmBERT-base (referenciado en la model card)
- Requisitos de ejecución: `requirements.txt` en el repositorio del modelo
- Ilustración de ejemplo (modo claro): https://huggingface.co/medalion-tech/pl-med-aos-specjalizacion-router/resolve/main/assets/example_light.png
- Ilustración de ejemplo (modo oscuro): https://huggingface.co/medalion-tech/pl-med-aos-specjalizacion-router/resolve/main/assets/example_dark.png
- Ilustración del ranking (modo claro): https://huggingface.co/medalion-tech/pl-med-aos-specjalizacion-router/resolve/main/assets/ranking_light.png
- Ilustración del ranking (modo oscuro): https://huggingface.co/medalion-tech/pl-med-aos-specjalizacion-router/resolve/main/assets/ranking_dark.png
