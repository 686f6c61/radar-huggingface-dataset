# furkancmc/kadim-yazi-lora

## Resumen

KADİM Drafting LoRA (`kadim-yazi-lora`) es un adaptador LoRA sobre Qwen2.5-7B-Instruct desarrollado por el usuario furkancmc para la redacción automática de escritos oficiales en turco (resmî yazı) en el ámbito de la correspondencia municipal. El modelo recibe como entrada el JSON de análisis de un documento administrativo, el estado del proceso elegido por el funcionario y los artículos legislativos aprobados, y devuelve un objeto JSON con las acciones realizadas, el tipo de respuesta, la unidad de destino y un borrador de carta listo para editar.

Forma parte del sistema KADİM (Kamu Dilekçe ve İnceleme Mekanizması), presentado a la competición TEKNOFEST 2026 de agentes lingüísticos, escenario de documentos públicos y correspondencia, donde constituye la tarea 2 (redacción de escritos oficiales y enrutamiento de unidades). Se sirve junto a otros dos adaptadores hermanos sobre la misma base: `kadim-analiz-lora` (análisis) y `kadim-ocr-lora` (OCR).

El modelo es relevante como ejemplo de especialización vertical mediante SFT de bajo rango: un adaptador de 0,3 GB que mejora de forma medible la precisión de clasificación de tipo de respuesta (de 50,0% a 82,18%) y la fidelidad de citas legislativas (de 83,91% a 92,53%) respecto a la base sin ajustar, manteniendo un flujo de trabajo con humano en el bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 32 (tamaño del repo: 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible; el adaptador se entrena y publica en bf16 |
| Idiomas soportados | turco |
| Licencia | MIT (modelo base Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros. El ajuste es un LoRA en bf16 con rango 32, alpha 64 y dropout 0, aplicado sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó mediante supervisión fina (SFT) con TRL y Unsloth, sin que la model card mencione fases de RLHF o DPO.

Los datos proceden del dataset `furkancmc/kadim-yazi-data`: 5.625 registros en formato ChatML (4.240 de entrenamiento, 863 de validación y 522 de test), construidos a partir de un conjunto sintético de análisis y de borradores generados con DeepSeek. La composición sigue una estrategia de un documento y varios escenarios (1→N): cada análisis se empareja con varios estados de proceso, de modo que la misma solicitud produce cartas distintas según el caso. En aproximadamente el 85% de los registros el borrador cita artículos de la legislación proporcionada, mientras que en el 15% restante la lista de legislación está deliberadamente vacía para que el modelo aprenda a redactar un escrito administrativo general sin inventar referencias. Todos los registros son sintéticos y no contienen datos reales de ciudadanos.

## Capacidades

- Generación de texto administrativo en turco con formato JSON estructurado de salida.
- Clasificación del tipo de respuesta entre siete categorías: `BILGI_YAZISI`, `BILDIRIM_YAZISI`, `EKSIK_BILGI_BELGE_TAMAMLAMA_YAZISI`, `RET_YAZISI`, `YONLENDIRME_YAZISI`, `TESPIT_TUTANAGI` y `ONAY_YAZISI`.
- Clasificación del estado del proceso entre cinco valores: `INCELEMEDE`, `TAMAMLANDI`, `EKSIK_BILGI_BEKLENIYOR`, `REDDEDILDI` y `YONLENDIRILDI`.
- Enrutamiento a la unidad de destino (dirección municipal correspondiente).
- Redacción de borradores de escritos oficiales con citas a artículos legislativos proporcionados en la entrada.
- Cumplimiento de una regla de vinculación: cuando el estado es `EKSIK_BILGI_BEKLENIYOR`, el tipo de respuesta es siempre `EKSIK_BILGI_BELGE_TAMAMLAMA_YAZISI`.
- Generación de explicaciones breves de estado para el solicitante (`result_information` y `process_information`).
- Capacidad de abstención de citas: redacta escritos de procedimiento general cuando no se le proporciona legislación.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Redacción asistida de escritos de respuesta en ayuntamientos: el funcionario introduce el análisis del documento, selecciona el estado del proceso y los artículos aplicables, y el modelo genera un borrador listo para revisión y firma, reduciendo el tiempo de redacción repetitiva.
- Enrutamiento automático de expedientes: a partir del análisis y del estado elegido, el modelo determina la dirección o unidad de destino, lo que permite clasificar y derivar solicitudes ciudadanas en un flujo interno de gestión documental.
- Gestión de requerimientos por documentación incompleta: cuando el estado es `EKSIK_BILGI_BEKLENIYOR`, el adaptador genera sistemáticamente un escrito de subsanación con la lista de documentos faltantes, garantizando consistencia en el procedimiento.
- Notificación de resoluciones denegatorias: el modelo redacta escritos de rechazo citando los artículos legislativos aportados por el funcionario, con fidelidad de cita medida del 92,53% en el conjunto de test.
- Comunicación de trámites completados: generación de escritos de información y notificación con explicaciones breves de estado para el solicitante, útiles en oficinas de atención al ciudadano con alto volumen de expedientes.
- Servicio multi-LoRA en producción: al compartir la base Qwen2.5-7B-Instruct con los adaptadores de análisis y OCR, puede desplegarse con vLLM multi-LoRA, aprovechando una única carga del modelo base para las tres tareas del sistema KADİM.
- Prototipado de asistentes administrativos en otras administraciones públicas: el diseño de entrada estructurada (análisis, estado, legislación) y la regla de vinculación son reutilizables para adaptar el flujo a otros organismos mediante un nuevo conjunto de datos sintéticos.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test reservado de 522 registros, comparando la base Qwen2.5-7B-Instruct con el adaptador bajo las mismas comprobaciones:

| Metrica | Modelo base | Este adaptador | Ganancia |
|---|---:|---:|---:|
| Precisión de `response_type` | 50,0% | 82,18% | +32,2 pts |
| Fidelidad de citas legislativas | 83,91% | 92,53% | +8,6 pts |

La fidelidad de citas mide la proporción de borradores cuyas leyes y números de artículo provienen efectivamente de la lista de legislación proporcionada al modelo, es decir, que no se inventaron referencias. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 0,3 GB a los pesos del modelo base de 7B; en bf16 el modelo completo requiere aproximadamente 14-16 GB de VRAM, y en cuantización de 4 bits en torno a 5-6 GB.
- GPU recomendadas: A100 o H100 para servicio con vLLM multi-LoRA y concurrencia; RTX 4090 (24 GB) para inferencia en bf16 de un solo adaptador.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bf16 y en tarjetas de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM con soporte multi-LoRA (el escenario previsto por el autor, sirviendo este adaptador junto a `kadim-analiz-lora` sobre la misma base), transformers con PEFT, y llama.cpp u Ollama si se fusiona el adaptador con la base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kadim-yazi-lora | 7B (base) + LoRA r32 | no disponible | SFT LoRA para escritos oficiales en turco | MIT (base Apache-2.0) | Hugging Face, 9 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |
| kadim-analiz-lora | 7B (base) + LoRA | no disponible | Análisis de documentos, mismo sistema KADİM | no disponible | Hugging Face |
| kadim-ocr-lora | 7B (base) + LoRA | no disponible | OCR, mismo sistema KADİM | no disponible | Hugging Face |

Frente a la base sin ajustar, el adaptador mejora la precisión de clasificación de tipo de respuesta en 32,2 puntos y la fidelidad de citas en 8,6 puntos en el dominio específico, a costa de especializarse en turco administrativo. No se dispone de comparación con otros adaptadores turcos de redacción administrativa en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en turco y para correspondencia municipal; su uso fuera de ese dominio no está validado.
- Todos los datos de entrenamiento son sintéticos y generados con DeepSeek, por lo que puede reproducir sesgos o estilos del generador y no ha sido expuesto a documentos administrativos reales.
- Riesgo de alucinación en referencias legales: aunque la fidelidad de citas es del 92,53%, aproximadamente 7 de cada 100 borradores pueden incluir referencias no presentes en la legislación proporcionada; requiere revisión humana.
- Está diseñado para un flujo con humano en el bucle: no debe enviarse ningún escrito sin revisión y firma del funcionario, ni usarse como asesoramiento jurídico.
- La precisión de `response_type` es del 82,18%, de modo que cerca de una quinta parte de las clasificaciones pueden ser incorrectas y deben verificarse.
- El adaptador depende del prompt de sistema canónico (`yazi_qwen2/canonical_system_prompt.txt`); usarlo modificado puede degradar el cumplimiento de las reglas de correspondencia oficial.
- La licencia del adaptador es MIT, pero el modelo base Qwen2.5-7B-Instruct es Apache-2.0, cuyos términos deben respetarse en la redistribución.
- No se documentan la longitud de contexto efectiva, los tipos de cuantización soportados ni el rendimiento en latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furkancmc/kadim-yazi-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/furkancmc/kadim-yazi-data
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del proyecto: https://github.com/furkancmc/teknofest-kadim-kamu-evrak-ajani
- Adaptador de análisis: https://huggingface.co/furkancmc/kadim-analiz-lora
- Adaptador de OCR: https://huggingface.co/furkancmc/kadim-ocr-lora
