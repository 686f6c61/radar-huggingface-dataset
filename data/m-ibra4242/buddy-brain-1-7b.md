# m-ibra4242/buddy-brain-1.7b

## Resumen

Buddy Brain 1.7B es un modelo de lenguaje de 1.720 millones de parametros desarrollado por m-ibra4242 como componente de inferencia del asistente de la aplicacion Android "Buddy Expense Analysis", un gestor de gastos que funciona de forma totalmente offline. No es un modelo conversacional general: su unica funcion es traducir una pregunta sobre dinero formulada en ingles, arabe egipciano o Franco (arabe transcrito con caracteres latinos) a una "forma de pregunta" en JSON que especifica que magnitud medir, sobre que periodo y que categorias. La aplicacion ejecuta esa forma sobre los datos locales del propietario y calcula todas las cifras por si misma, de modo que el modelo nunca ve ni escribe importes.

Tecnicamente es un ajuste fino mediante LoRA sobre Qwen3-1.7B, cuantizado a GGUF Q4_K_M para ejecutarse con llama.cpp en la CPU del telefono. El entrenamiento se realizo exclusivamente con ejemplos generados, sin datos financieros reales ni personales, y el modelo se descarga solo cuando el usuario lo solicita, verificando su SHA-256. La relevancia de esta ficha esta en su caracter de ejemplo de diseno "on-device" con separacion estricta entre el modelo (que interpreta la intencion) y el codigo determinista (que calcula), un patron util para aplicaciones de finanzas personales que deben garantizar privacidad y exactitud numerica.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 1,1 GB con 152 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M GGUF (unica publicada) |
| Idiomas soportados | en, ar (incluye arabe egipciano y Franco) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3, y se adapta mediante LoRA para una tarea de extraccion estructurada: dada una pregunta financiera en lenguaje natural, producir un objeto JSON compacto que describe la consulta (metrica, periodo, categorias). La cuantizacion Q4_K_M reduce el peso a un tamano manejable para ejecucion en CPU de telefono movil dentro de llama.cpp.

El conjunto de entrenamiento se compone unicamente de ejemplos generados sinteticamente; la model card afirma explicitamente que no se usaron datos personales ni financieros reales. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La innovacion principal no es arquitectonica sino de diseno de sistema: el modelo se limita a interpretar la intencion y delega todo el calculo numerico en el codigo de la aplicacion, lo que elimina el riesgo de que el modelo invente cantidades.

## Capacidades

- Interpretacion de preguntas financieras en lenguaje natural y conversion a JSON estructurado ("question shape").
- Soporte de tres variedades linguisticas: ingles, arabe egipciano y Franco.
- Extraccion de metrica, periodo temporal y categorias de gasto a partir de la consulta.
- Ejecucion completamente offline en CPU de dispositivo movil.
- Verificacion de integridad del modelo mediante SHA-256 antes de su uso.
- No soporta tool calling general, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- No es un modelo de chat: no mantiene conversacion libre ni genera texto abierto.

## Casos de uso

- Asistente de consultas de gasto en una app movil: el modelo traduce "cuanto gaste en transporte el mes pasado" a una forma JSON que la app ejecuta sobre la base de datos local, sin enviar datos a ningun servidor.
- Soporte multilingue para usuarios arabohablantes: al cubrir arabe egipciano y Franco, permite consultar finanzas a usuarios que escriben en transliteracion latina, un caso frecuente en Egipto.
- Procesamiento con garantia de privacidad: al ejecutarse en el telefono y no recibir importes, es adecuado para aplicaciones donde la normativa o la confianza del usuario exigen que los datos financieros no salgan del dispositivo.
- Extraccion de intencion en pipelines deterministas: el JSON de salida se puede validar con un esquema y alimentar un motor de consultas, lo que facilita pruebas y auditoria frente a la generacion libre de cifras.
- Prototipado de asistentes de dominio restringido: sirve como referencia de como adaptar un modelo pequeno a una unica tarea estructurada con LoRA y cuantizacion Q4.
- Despliegue en dispositivos de gama media: con 1,1 GB en Q4_K_M y ejecucion en CPU, encaja en telefonos Android sin GPU dedicada ni conexion permanente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,1 GB para los pesos Q4_K_M, mas el overhead de llama.cpp y del contexto (no cuantificado en la informacion disponible).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU de telefono movil.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de memoria libre, aunque el caso objetivo es CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), con integracion en la app Android; no se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Buddy Brain 1.7B | 1,72 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Extraccion JSON de consultas financieras on-device |
| Qwen3-1.7B (base) | 1,72 B | no disponible | safetensors, GGUF | Apache 2.0 | Modelo generalista de chat y razonamiento |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun su model card) | safetensors, GGUF | Apache 2.0 | Chat generalista e instrucciones |

La comparativa se limita al modelo base y a la generacion anterior de Qwen, ya que no se dispone de datos de rendimiento de Buddy Brain 1.7B que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de chat: usarlo como asistente conversacional general producira resultados pobres o fuera de dominio.
- Entrenado solo con datos sinteticos, por lo que puede fallar ante formulaciones, jerga o variantes dialectales no representadas en los ejemplos generados.
- Riesgo de alucinacion en la estructura JSON: puede emitir metricas, periodos o categorias inexistentes; la aplicacion debe validar la salida contra un esquema cerrado.
- Cobertura linguistica limitada a ingles, arabe egipciano y Franco; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide garantizar el manejo de consultas largas o multi-turno.
- Una unica cuantizacion publicada (Q4_K_M); no hay versiones de mayor o menor precision para evaluar el impacto de la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud ni soporte; el modelo se distribuye como componente de una aplicacion concreta.
- Sin datos de benchmarks ni evaluacion independiente, por lo que su calidad real en produccion no esta verificada publicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-ibra4242/buddy-brain-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
