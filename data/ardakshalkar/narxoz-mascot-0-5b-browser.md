# ardakshalkar/narxoz-mascot-0.5b-browser

## Resumen

Narxozik 0.5B es un ajuste fino de `Qwen/Qwen2.5-0.5B-Instruct` desarrollado por el usuario `ardakshalkar` para funcionar como mascota conversacional de la Universidad Narxoz (Almaty) directamente en el navegador. El modelo integra conocimiento factual sobre la universidad (historia, escuelas, programas, contactos), sobre la ciudad de Almaty y chat academico basico, y anade un mecanismo de enrutamiento estructurado hacia cinco agentes especializados mediante etiquetas `handoff` cuando la consulta requiere datos personales o en directo.

Su relevancia practica radica en que ocupa solo 494 millones de parametros y se distribuye en formatos ONNX cuantizados (q4f16 de 525,9 MB para WebGPU y q4 de 815,1 MB para WASM) pensados para ejecutarse 100 % en cliente con Transformers.js v3, sin enviar datos a un servidor. Es trilingue (kazajo, ruso e ingles) con licencia Apache-2.0 y soporte de pesos en safetensors para despliegue en Python, vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (base: Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX q4f16 (pesos 4 bits, activaciones FP16), ONNX q4 (pesos 4 bits, activaciones FP32), safetensors en BF16 |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_q4f16.onnx, model_q4.onnx) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only denso con 494 millones de parametros, y se ajusta con un dataset sintetico y auditado de tematica universitaria y urbana. Segun la model card, el proceso de datos comenzo con 1.396 elementos generados con `gemma4-26b`, que fueron revisados por un modelo `qwen4:latest` encargado de eliminar 31 errores factuales y linguisticos (29 en el split de entrenamiento kk, 1 en validacion kk y 1 en entrenamiento en), dejando 1.276 ejemplos de entrenamiento y 89 de validacion. No se indica el numero de tokens de ajuste ni hiperparametros, ni se documenta el uso de RLHF o DPO.

La innovacion principal no es arquitectonica, sino de interfaz: el modelo aprende a emitir de forma determinista etiquetas `<handoff agent="..."/>` con cinco destinos (admissions, academic, campus, career, expert) cuando detecta que la consulta requiere datos personales o en tiempo real. Esa etiqueta se extrae en el cliente con una expresion regular y se usa para derivar la conversacion a un backend de agentes, lo que permite mantener capacidades de agente con un modelo de menos de 500 millones de parametros.

## Capacidades

- Generacion de texto conversacional en kazajo, ruso e ingles, con respuestas directas y no muestreo recomendado (`do_sample: false`).
- Conocimiento factual sobre la Universidad Narxoz (historia desde 1963, eco-campus en 55 Zhandosova St., 5 escuelas academicas, Narxoz College, programas, dobles titulaciones con Coventry y Excelia, publicacion Frequency 07/08 y contactos).
- Conocimiento basico de Almaty (Medeu, Shymbulak, Kok-Tobe, BAO, Arbat, Panfilov St., metro, tarjeta Onay, parques, clima).
- Chat academico basico: consejos de estudio, motivacion para examenes, cafes, cine, deporte y amistad.
- Enrutamiento estructurado multiagente con etiquetas `handoff` para cinco agentes: admissions, academic, campus, career y expert.
- Soporte nativo en el navegador via Transformers.js v3 (WebGPU o CPU WASM).
- Generacion determinista y controlada en longitud (la demo emplea `max_new_tokens` de 120).
- No se indica soporte explicito de tool calling generico, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Widget de chat embebido en la web de la universidad: el modelo se carga en ONNX q4f16 y responde en cliente sobre historia, escuelas, programas y contactos, reduciendo costes de inferencia y manteniendo la privacidad del usuario al no salir los mensajes del navegador.
- Aplicacion movil o PWA de orientacion universitaria: dado su tamano (menos de 1 GB en formato q4), puede distribuirse como asset y funcionar sin conexion para FAQs y guia de campus.
- Enrutamiento de admisiones: ante preguntas como el calculo de becas del UNT, plazos o traslados, el modelo emite la etiqueta `admissions` y la web redirige a un agente especializado con los datos reales del solicitante.
- Asistente academico personal: las preguntas sobre horarios, GPA, convocatorias o la plataforma Platonus se derivan al agente `academic`, permitiendo que el modelo pequeno solo haga la primera capa conversacional.
- Soporte de campus e IT: dudas sobre dormitorios, Wi-Fi, reserva de biblioteca o perdida de objetos se canalizan al agente `campus`, que puede consultar sistemas internos de la universidad.
- Orientacion laboral y practicas: preguntas sobre empleo vigente, revision de CV o entrevistas simuladas se derivan al agente `career`, que requiere informacion en tiempo real que el modelo no almacena.
- Derivacion de consultas tecnicas o legales: cuando la consulta trata de programacion, estadistica, tesis o asesoramiento financiero, el modelo emite `expert` para pasar a un modelo o profesional mas capaz.
- Demo de juguete para proyectos de mascotas conversacionales: `demo/index.html` sirve como plantilla reutilizable en cualquier universidad o comunidad con `window.onNarxozAgentHandoff` como punto de enganche.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre 30 prompts trilingues retenidos:

| Metrica | Resultado |
|---|---|
| Recall de handoff (15 prompts que requieren agente) | 93,3 % (14/15) |
| Precision exacta de enrutamiento | 86,7 % (13/15), con 10/10 en RU+EN |
| Tasa de falsos handoff (15 prompts directos) | 13,3 % (2/15), con 0/10 en RU+EN |
| Correspondencia de idioma (kk/ru/en) | 100,0 % (30/30) |

Evaluacion por juez independiente (`qwen4:latest`) sobre los mismos 30 prompts:

| Idioma | Prompts aprobados | Nota media |
|---|---|---|
| Ingles (en) | 10/10 | 4,90/5 |
| Ruso (ru) | 8/10 | 4,10/5 |
| Kazajo (kk) | 4/10 | 2,20/5 |
| Total | 22/30 | 3,73/5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores provienen de la evaluacion interna del autor.

## Requisitos de hardware

- Inferencia en navegador: ONNX q4f16 (525,9 MB) para WebGPU y ONNX q4 (815,1 MB) para CPU WASM; la demo recomienda HTTPS o `localhost`.
- Memoria aproximada en cliente: entre 1 y 2 GB de RAM para los formatos cuantizados, dependiendo de la longitud de la conversacion.
- GPU dedicada recomendada para WebGPU: cualquier tarjeta con soporte WebGPU reciente (por ejemplo, RTX 3060 o superior); tambien funciona en iGPU compatibles.
- Con GPU de servidor (A100, H100, RTX 4090), el peso en BF16 cabalga comodamente en cualquier tarjeta consumer; el modelo se usa principalmente en escenarios cliente.
- Opciones de despliegue: Transformers.js v3 (navegador), vLLM o llama.cpp mediante los pesos safetensors convertidos a GGUF, y despliegue con TGI si se exporta a formatos compatibles.
- Latencia y throughput: no disponibles de forma explicita en la informacion proporcionada; la demo esta configurada con `max_new_tokens` de 120 y generacion determinista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Narxozik 0.5B | 494 M | No disponible | kk, ru, en | Apache-2.0 | Si (Transformers.js v3, ONNX) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 en la ficha original | Multilingue amplio | Apache-2.0 | Si, con exportacion a ONNX |
| SmolLM2-360M-Instruct | 360 M | 8.192 | Principalmente ingles | Apache-2.0 | Si, con exportacion a ONNX |
| Gemma 2 2B | 2.000 M | 8.192 | Multilingue | Licencia Gemma | Si, con exportacion a ONNX |

El valor diferencial frente a los modelos base es el ajuste factual sobre Narxoz y el mecanismo de handoff; a cambio, sacrifica calidad general en kazajo frente a modelos mas grandes (el propio autor indica que 1,5B-1,7B seria mas adecuado para kazajo fluido).

## Limitaciones y advertencias

- Fluidez en kazajo limitada: solo 4/10 prompts aprobados en kk con nota media 2,20/5, frente a 4,90/5 en ingles y 4,10/5 en ruso; el autor reconoce que la base de 0,5B es insuficiente para kazajo fluido.
- Riesgo de alucinacion en datos factuales de la universidad, precios, plazos o programas, dado el tamano del modelo y su ajuste con datos sinteticos.
- Tasa de falsos handoff del 13,3 % en el conjunto retenido; conviene validar en produccion el enrutamiento con un backend que confirme la necesidad de derivacion.
- Emite etiquetas `handoff` como texto; el sistema cliente debe parsearlas de forma robusta y excluirlas de la respuesta visible.
- Cobertura de idiomas limitada a kk, ru y en; no se garantiza calidad en otras lenguas.
- No apto para decisiones legales, medicas o financieras reales pese a existir la ruta `expert`; el modelo solo deriva, no resuelve.
- Licencia Apache-2.0 heredada del base, sin restricciones explicitas para uso comercial; deben respetarse las condiciones del modelo original Qwen2.5-0.5B-Instruct.
- No se documenta el contexto efectivo del ajuste ni hiperparametros, por lo que la longitud maxima de conversacion debe confirmarse antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ardakshalkar/narxoz-mascot-0.5b-browser
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Demo incluida en el repositorio: `demo/index.html` (requiere HTTPS o localhost)
- Transformers.js v3 (CDN): https://cdn.jsdelivr.net/npm/@huggingface/transformers@3
- Logs de evaluacion del autor: `eval_report.json` y `qwen4_eval_judge.json` en el repositorio
