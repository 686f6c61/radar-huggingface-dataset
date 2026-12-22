# aa-adnane/anti-scam-qwen2.5-1.5b-gguf

## Resumen

anti-scam-qwen2.5-1.5b-gguf es un modelo de generacion de texto de 1.5B parametros publicado por el usuario aa-adnane, obtenido mediante un ajuste fino con LoRA (Unsloth) sobre Qwen2.5-1.5B-Instruct y distribuido en formato GGUF Q8_0. Su proposito concreto es clasificar mensajes, correos y textos sospechosos (phishing, estafas en marketplaces, avisos falsos de paqueterias) en ingles sencillo para usuarios no tecnicos.

El modelo responde siempre con una estructura fija de tres lineas (Verdict, Why, Action) y cuatro categorias cerradas: LIKELY SCAM, SUSPICIOUS — VERIFY FIRST, LOOKS LEGITIMATE y UNCLEAR / NOT A MESSAGE. Esta disenado para ejecutarse localmente con Ollama sin necesidad de Modelfile ni prompt de sistema, lo que reduce la friccion de despliegue en entornos de escritorio.

Su relevancia actual es limitada pero ilustrativa: demuestra el patron de especializar un modelo pequeno (1.5B) con un dataset minimo (212 ejemplos) y empaquetarlo en GGUF para inferencia local. Es un proof-of-concept, no un sistema de seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 1.5B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF, ~1.53 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 4.9 GB) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. Sobre el se aplico un ajuste fino con LoRA usando Unsloth, con 3 epocas y una tasa de aprendizaje de 2e-4. El dataset, denominado anti_scam_en_v3_1.jsonl, contiene 212 ejemplos que cubren estafas, fraude en marketplaces, mensajes sospechosos, alertas legitimas y entradas que no son mensajes. La mayoria de ejemplos no incluyen prompt de sistema, lo que explica que el modelo funcione sin SYSTEM prompt.

La innovacion practica es el formato de salida estricto de tres lineas y la incorporacion de un "marketplace scam patch" orientado a detectar fraudes de pago por adelantado con Interac e-Transfer y recogida por terceros. El resultado se cuantizo a GGUF Q8_0 (~1.53 GB) para su uso directo con Ollama.

## Capacidades

- Generacion de texto en ingles con formato de salida fijo de tres lineas (Verdict, Why, Action).
- Clasificacion de mensajes en cuatro categorias cerradas de riesgo.
- Deteccion de phishing, estafas de paqueteria y fraude en marketplaces (incluido el patron de pago adelantado por Interac e-Transfer).
- Explicacion en lenguaje llano y recomendacion de accion inmediata para usuarios no tecnicos.
- Funcionamiento sin prompt de sistema ni Modelfile al invocarse con Ollama.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Filtrado de mensajes sospechosos en escritorio: un usuario pega un SMS o correo en Ollama y obtiene un veredicto y una accion concreta en tres lineas, sin configuracion adicional.
- Prototipo de asistente antiphishing para usuarios no tecnicos: el formato fijo Veredicto/Razon/Accion facilita integrarlo en una interfaz sencilla o en un bot de mensajeria.
- Deteccion de fraude en marketplaces: el ajuste especifico cubre el patron de comprador que pide pago adelantado por e-Transfer y envio por terceros, util en herramientas de ayuda a vendedores particulares.
- Clasificacion previa en un pipeline de moderacion: al devolver una categoria cerrada, puede usarse como primer filtro antes de un modelo mayor o de revision humana.
- Material educativo y demos: sirve para ilustrar como un modelo de 1.5B ajustado con 212 ejemplos y LoRA puede resolver una tarea acotada en local.
- Pruebas de inferencia local con Ollama: su tamano (~1.53 GB en Q8_0) permite desplegarlo en portatiles y equipos sin GPU dedicada para experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.5-2 GB con la cuantizacion Q8_0 (~1.53 GB de pesos); el resto depende de la longitud de contexto y del backend.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: Ollama (soporte directo via hf.co/aa-adnane/anti-scam-qwen2.5-1.5b-gguf:Q8_0), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-scam-qwen2.5-1.5b-gguf | 1.5B | no disponible | Clasificacion antistafa en ingles | apache-2.0 | Hugging Face (GGUF) |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible | Asistente general | apache-2.0 | Hugging Face |
| Modelos de moderacion genericos | no disponible | no disponible | Clasificacion de contenido | variable | variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un proof-of-concept de 1.5B: el propio autor recomienda verificar siempre los mensajes financieros o personales importantes por canales oficiales.
- Entrenado con solo 212 ejemplos, por lo que la cobertura de patrones de estafa es limitada y puede fallar ante variantes no vistas.
- Solo soporta ingles; mensajes en otros idiomas no estan cubiertos.
- Riesgo de alucinacion y de clasificaciones erroneas (falsos positivos y falsos negativos) al tratarse de un modelo pequeno.
- El formato de salida de tres lineas es rigido; entradas fuera de dominio se redirigen a la categoria UNCLEAR / NOT A MESSAGE.
- No debe usarse como unico mecanismo de seguridad en produccion.
- Licencia apache-2.0: permite uso comercial, pero no se documentan garantias ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/aa-adnane/anti-scam-qwen2.5-1.5b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
