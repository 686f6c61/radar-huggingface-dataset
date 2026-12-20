# Azmi580/esnaf-asistani-9b-lora

## Resumen

esnaf-asistani-9b-lora es un adaptador LoRA en turco desarrollado por Azmi580 sobre el modelo base BILGEM-AI/Bilge-9B-base (arquitectura Qwen3, unos 9.000 millones de parametros). Su proposito es actuar como asistente de pequenos negocios (peluquerias y barberias) respondiendo a mensajes de clientes al estilo WhatsApp: consultas de precios, disponibilidad de horas, reservas, datos de pago, quejas y derivacion a un humano.

El adaptador se entreno con QLoRA y genera en cada turno una unica accion JSON: o bien una respuesta al cliente (`reply`), o bien una llamada a herramienta (`tool_call`) entre `get_price`, `check_slots`, `book_slot`, `get_iban` y `handoff`. Los datos criticos (precios, huecos libres, IBAN) no residen en el modelo, sino que se obtienen de una base de datos a traves de esas herramientas, lo que reduce el riesgo de alucinacion en informacion sensible.

Es relevante como ejemplo de adaptacion vertical de un LLM pequeno para function calling en un idioma de recursos medios como el turco, con un diseno deliberado de "modelo + herramientas + validador" en lugar de un chatbot autonomo. El propio autor advierte de que se trata de un primer entrenamiento (run1) y que no esta listo para trafico real de clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (~9B) con adaptador LoRA (PEFT) |
| Parametros totales | ~9.000 millones en el modelo base; adaptador de ~189 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion para carga; adaptador en bf16 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Apache 2.0 con condiciones adicionales) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base no se incluye en el repo |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre BILGEM-AI/Bilge-9B-base, un transformer causal de la familia Qwen3 con unos 9.000 millones de parametros. El entrenamiento emplea QLoRA: el modelo base se carga en 4 bits (NF4 con doble cuantizacion) y los adaptadores LoRA se entrenan en bf16 con r=16, alpha=32 y dropout 0,05 aplicados a las proyecciones q/k/v/o y MLP. La perdida se calcula unicamente sobre los turnos del asistente. Se usaron 2 epocas, tasa de aprendizaje 2e-4 con decaimiento coseno, batch efectivo de 16 (2 x 8 con acumulacion de gradientes), longitud maxima de 2048 tokens y el optimizador paged_adamw_8bit con gradient checkpointing, sobre una NVIDIA A100 en Google Colab.

Los datos de entrenamiento son aproximadamente 8.000 dialogos generados por un sintetizador propio que cubre precios, reservas, regateo, quejas, peticiones fuera de dominio y ataques de inyeccion de prompt, con cada respuesta "gold" filtrada por un validador. Un 15% del mezcla proviene de las filas en turco de CohereLabs/aya_dataset (Apache 2.0) para preservar el turco general. El prompt sigue el formato ChatML y espera una "tarjeta de tienda" en el mensaje de sistema (nombre, direccion, horarios, catalogo de servicios, politicas) mas la lista de herramientas disponibles.

## Capacidades

- Generacion de texto en turco orientada a conversaciones de atencion al cliente de pequenos negocios.
- Function calling restringido a cinco herramientas: `get_price`, `check_slots`, `book_slot`, `get_iban` y `handoff`.
- Salida estructurada: un unico objeto JSON por turno, con la accion `reply` o `tool_call` y sus argumentos.
- Razonamiento de varios pasos limitado a un bucle de herramientas de hasta 4 iteraciones (segun la aplicacion de referencia).
- Manejo de mensajes con errores tipograficos, turco en ASCII, argot y peticiones multiparte.
- Derivacion a un humano mediante `handoff` (aunque con rendimiento debil en run1).
- No soporta vision, audio ni modo de razonamiento explicito; no se mencionan etiquetas think en la model card.

## Casos de uso

- Recepcion automatizada de una barberia o peluqueria: el adaptador lee la tarjeta de tienda del mensaje de sistema y responde a preguntas frecuentes sobre servicios y horarios, derivando a `get_price` cuando se pregunta por tarifas para no inventar cifras.
- Gestion de disponibilidad y reservas: ante "tienes hueco el jueves por la tarde", el modelo emite `check_slots` y, con el resultado, propone o confirma con `book_slot`, integrado en el bucle de herramientas de la aplicacion.
- Envio de datos de pago: cuando el cliente pide el IBAN para una transferencia, el modelo llama a `get_iban` en lugar de generar el numero de memoria, lo que elimina un riesgo clasico de alucinacion en datos bancarios.
- Filtrado y escalado de quejas: mensajes de reclamacion o situaciones ambiguas deberian activar `handoff` para pasar la conversacion a un empleado; util como primera capa de triaje aunque la tasa de derivacion correcta sea baja en esta version.
- Evaluacion de pipelines de function calling en turco: el conjunto de 101 mensajes realistas (`evals/realistic_messages.jsonl`) con una tienda fija (`evals/fixture_shop.json`) sirve como banco de pruebas para medir seleccion de herramienta y argumentos en un idioma de recursos medios.
- Prototipado de asistentes verticales con QLoRA: el repositorio (generador de datos sinteticos, script de mezcla, exportacion `merge_lora.py` y notebook de demo en Colab L4) es una plantilla reutilizable para adaptar un modelo de 9B a un dominio concreto con presupuesto de una sola GPU.
- Defensa frente a inyeccion de prompt: al haberse entrenado con ejemplos de prompt injection, puede usarse como capa intermedia que rechace instrucciones maliciosas antes de llegar a herramientas con efectos laterales, siempre acompanado del validador.

## Benchmarks y rendimiento

La model card solo publica una evaluacion interna sobre 101 mensajes realistas escritos a mano, con una tienda de prueba fija:

| Metrica | run1 |
|---|---|
| Exito general (accion correcta y argumentos correctos) | 54% |
| Derivacion a humano (`handoff`) correcta | 41% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor atribuye el rendimiento limitado a que la derivacion y la interpretacion de horas estaban poco o uniformemente representadas en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa unos 189 MB; el modelo base de ~9B en 4 bits NF4 ocupa aproximadamente 5-6 GB, y en bf16 completo en torno a 18 GB.
- GPU recomendadas: NVIDIA A100 (usada en entrenamiento y en la demo de Colab L4); para inferencia en produccion, A100/H100 o L4/A10 segun latencia objetivo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantizacion 4 bits; en bf16 requiere 24 GB (RTX 3090/4090).
- Opciones de despliegue: transformers + PEFT + bitsandbytes para pruebas; el autor recomienda fusionar el adaptador con el base (`ml/export/merge_lora.py`) y servir con vLLM aplicando guided decoding para forzar el esquema JSON. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El entrenamiento se realizo en una A100 de Google Colab, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esnaf-asistani-9b-lora | ~9B (base) + LoRA | 2048 en entrenamiento | Function calling vertical en turco | bilge-community-1.0 | HF (requiere acceso al base) |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | LLM general turco | bilge-community-1.0 | HF con solicitud de acceso |
| Modelos Qwen3 de ~8-9B | ~8-9B | no disponible | LLM general multilingue | Apache 2.0 (segun version) | HF abierto |

La comparativa con otros adaptadores de function calling en turco no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia es el ajuste especifico al esquema JSON de acciones y a las cinco herramientas del dominio; frente a los Qwen3 originales, el adaptador pierde generalidad a cambio de especializacion.

## Limitaciones y advertencias

- Es un primer entrenamiento (run1) y, segun el propio autor, no es suficiente para trafico real de clientes.
- La derivacion a humano (`handoff`) es debil (41% en la evaluacion interna).
- Se observan errores al interpretar expresiones de hora y fecha.
- La mayor parte de los datos de entrenamiento es sintetica, por lo que puede no reflejar la diversidad del lenguaje real de los clientes.
- Uso fuera de alcance: no debe exponerse directamente al cliente sin validador ni herramientas; no es apto para salud, derecho o finanzas; no se ha probado en sectores distintos de barberia y peluqueria.
- Riesgo de alucinacion en precios, disponibilidad e IBAN si se consulta al modelo en lugar de a las herramientas; el autor recomienda obtener siempre esos datos de la base de datos.
- Licencia bilge-community-1.0 (Apache 2.0 con condiciones adicionales): revisar el enlace de licencia antes de uso comercial; ademas, el acceso al modelo base requiere solicitud y aceptacion de la licencia Bilge.
- El proyecto es independiente y no esta aprobado ni respaldado por TUBITAK BILGEM.
- Solo soporta turco; no hay evaluacion multilingue.
- La longitud de contexto de entrenamiento es de 2048 tokens, insuficiente para conversaciones muy largas o tarjetas de tienda extensas.
- En la model card aparece una discrepancia en el identificador del adaptador (`AzizFerhun/esnaf-asistani-9b-lora` frente a `Azmi580/esnaf-asistani-9b-lora`); conviene verificar el repositorio correcto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Azmi580/esnaf-asistani-9b-lora
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio GitHub: https://github.com/azmi580/bilge-esnaf
- Licencia Bilge: https://bilge.gov.tr/license
- Demo: `ml/notebooks/esnaf_demo_colab.ipynb` en el repositorio GitHub (Colab, L4)
- Dataset auxiliar: CohereLabs/aya_dataset (Apache 2.0)
