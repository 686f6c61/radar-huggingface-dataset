# amit7000/hebrew-gemma-3-1b-js-agent-onnx

## Resumen

`amit7000/hebrew-gemma-3-1b-js-agent-onnx` es un Gemma 3 de 1.000 millones de parametros afinado para funcionar como agente de razonamiento con una unica herramienta, `run_js`, capaz de ejecutar JavaScript en un worker aislado. Lo desarrolla el usuario de Hugging Face amit7000 y se distribuye en formato ONNX para su uso con Transformers.js, orientado a la modalidad "Agent (JS)" de la aplicacion web https://amitmtrn.github.io/web-llm/.

El modelo parte del modelo base `amit7000/hebrew-gemma-3-1b-onnx` (a su vez derivado de un Gemma 3 1B SFT en hebreo) y se ha ajustado con 4.000 ejemplos de agente, aproximadamente el 76 % en hebreo, combinados con conversacion general y replay en hebreo durante 2 epocas. Su relevancia radica en que permite ejecutar un agente con llamada a herramientas directamente en el navegador, sin servidor, con un repo de 0,9 GB y pesos cuantizados de forma hibrida q4/int8.

La salida del modelo sigue un protocolo estricto: cada turno del asistente comienza con etiquetas think, las llamadas a herramienta usan etiquetas tool_call con un JSON `{"name": "run_js", "arguments": {"code": "..."}}` y el resultado llega como turno de usuario envuelto en etiquetas tool_response.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 (`gemma3_text`), no disponible el detalle de capas y dimensiones |
| Parametros totales | 1B (aproximado, segun la nomenclatura del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hibrida q4/int8: pesos de capa en 4 bits block-wise, embedding y LM head atados en int8 block-wise; 10 chunks de datos externos |
| Idiomas soportados | Hebreo (he) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX con datos externos (Transformers.js) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `gemma3_text`, la variante de solo texto de la familia Gemma 3, con aproximadamente 1.000 millones de parametros. No se dispone de informacion publicada sobre numero de capas, dimension de atencion ni ventana de contexto en la informacion proporcionada.

El ajuste fino se realizo sobre el modelo SFT en hebreo `amit7000/hebrew-gemma-3-1b-onnx` usando el conjunto de datos `amit7000/hebrew-gemma-3-1b-js-agent-sft`, compuesto por 4.000 ejemplos de agente con un 76 % aproximado de contenido en hebreo, mezclados con conversacion regular y replay en hebreo, durante 2 epocas. El prompt de sistema ensenado de forma literal instruye al modelo a pensar brevemente dentro de etiquetas think antes de responder o llamar a la herramienta, a usar `run_js` para matematicas exactas, fechas y horas, procesamiento de cadenas, arrays y datos, conversiones de unidades y comprobaciones logicas, y a responder directamente cuando no se requiere computo. El sandbox no tiene DOM ni acceso a red. No se menciona el uso de RLHF ni DPO en la informacion disponible.

La exportacion a ONNX emplea una cuantizacion hibrida: pesos de capa en 4 bits block-wise e embedding y LM head atados en int8 block-wise, divididos en 10 chunks de datos externos. El autor reporta una concordancia de argmax del siguiente token con PyTorch del 95,83 % (46 de 48) y una divergencia KL media de 0,0505 nats.

## Capacidades

- Generacion de texto conversacional en hebreo e ingles.
- Razonamiento breve estructurado mediante etiquetas think antes de cada respuesta o llamada a herramienta.
- Llamada a funcion (tool calling) con una unica herramienta `run_js`, con salida JSON validada en el formato `{"name": "run_js", "arguments": {"code": "..."}}`.
- Ejecucion de codigo JavaScript en un sandbox aislado sin DOM ni red, con retorno de valor o salida por `console.log()`.
- Decision sobre cuando usar la herramienta y cuando responder directamente sin computo.
- Computo exacto de matematicas, fechas y horas, procesamiento de cadenas, arrays y datos, conversiones de unidades y comprobaciones logicas delegando en JavaScript.
- Capacidad de agente de un solo paso con formato de turno estructurado: etiquetas think, etiquetas tool_call y etiquetas tool_response.
- Multilingue limitado a hebreo e ingles.
- No se reportan capacidades de vision, audio ni razonamiento multi-paso complejo.

## Casos de uso

- Asistente de calculo exacto en el navegador: el modelo detecta operaciones aritmeticas o de fechas y emite una llamada a `run_js` en lugar de calcular por aproximacion, lo que reduce errores numericos en un entorno 100 % cliente.
- Procesamiento de cadenas y datos en aplicaciones web: para tareas como validar, transformar o resumir arrays y objetos JSON introducidos por el usuario, el modelo genera codigo JavaScript que se ejecuta en el worker aislado y devuelve el resultado.
- Conversiones de unidades en interfaces de usuario: el modelo puede convertir magnitudes (longitud, masa, temperatura, tiempo) escribiendo la expresion JavaScript correspondiente y devolviendo el valor exacto.
- Chat de atencion al cliente en hebreo con calculos: al estar afinado con un 76 % aproximado de ejemplos en hebreo, es adecuado para conversaciones en ese idioma que ocasionalmente requieren operaciones como calcular plazos, descuentos o diferencias entre fechas.
- Educacion y tutoria interactiva: el modelo explica conceptos y, cuando el estudiante plantea un problema numerico, ejecuta el calculo en JavaScript y presenta el resultado junto a la explicacion, util en aplicaciones web sin backend.
- Prototipado de agentes en Transformers.js: sirve como referencia para desarrolladores que quieran implementar el bucle de agente (think, tool_call, tool_response) en el navegador con un modelo pequeno de 0,9 GB.
- Comprobaciones logicas en formularios: el modelo puede generar codigo que valide condiciones complejas sobre los datos introducidos por el usuario y devolver un veredicto booleano.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out con 60 ejemplos estratificados, separados sin solapamiento pero procedentes de la misma distribucion de plantillas que el entrenamiento:

| Metrica | Resultado |
|---|---|
| Formato think correcto | 100 % |
| Decision de uso de herramienta | 100 % |
| JSON de tool_call valido | 100 % |
| JavaScript ejecutado sin error | 93,2 % |
| Respuesta final correcta | 94 % |
| Concordancia de argmax con PyTorch (ONNX) | 95,83 % (46/48) |
| Divergencia KL media (ONNX frente a PyTorch) | 0,0505 nats |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ONNX ocupa 0,9 GB en disco con cuantizacion hibrida q4/int8, por lo que la huella en memoria es inferior a 1 GB adicional a los overheads del runtime.
- GPU recomendadas: al tratarse de un modelo de 1B cuantizado, funciona en cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU mediante Transformers.js.
- Opciones de despliegue: Transformers.js (formato nativo del repo, ejecucion en navegador via WebGPU o WASM), y potencialmente ONNX Runtime en servidor; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `amit7000/hebrew-gemma-3-1b-js-agent-onnx` | ~1B | no disponible | ONNX q4/int8 | no disponible | Afinado para agente con `run_js`, hebreo e ingles |
| `amit7000/hebrew-gemma-3-1b-onnx` | ~1B | no disponible | ONNX | no disponible | Modelo base SFT en hebreo, sin capacidad de agente |
| Gemma 3 1B (original de Google) | ~1B | no disponible | safetensors, GGUF, ONNX | no disponible en la informacion proporcionada | Modelo generalista sin protocolo de tool calling especifico |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se ha realizado con 4.000 ejemplos y la evaluacion held-out procede de la misma distribucion de plantillas que el entrenamiento, por lo que el rendimiento en consultas fuera de plantilla puede ser inferior.
- La herramienta `run_js` se ejecuta en un sandbox sin DOM ni red; el modelo no puede acceder a recursos externos ni manipular la pagina.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Gemma 3 antes de desplegarlo en produccion.
- Idiomas limitados a hebreo e ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera pobre.
- No hay informacion sobre sesgos, riesgo de alucinacion fuera de las tareas de calculo ni sobre la longitud de contexto soportada.
- El formato de salida es estricto (etiquetas think, tool_call y tool_response); desviaciones en el prompt de sistema pueden degradar la tasa de llamadas validas.
- Solo admite una unica herramienta, `run_js`, por lo que no es adecuado para agentes que requieran acceso a APIs, busqueda web o multiples funciones.
- La concordancia ONNX con PyTorch del 95,83 % implica que aproximadamente 1 de cada 24 tokens puede diferir del modelo original, con riesgo de degradacion en tareas sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/amit7000/hebrew-gemma-3-1b-js-agent-onnx
- Modelo base: https://huggingface.co/amit7000/hebrew-gemma-3-1b-onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/amit7000/hebrew-gemma-3-1b-js-agent-sft
- Demo web con la modalidad Agent (JS): https://amitmtrn.github.io/web-llm/
