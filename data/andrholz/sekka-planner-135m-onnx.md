# AndrHolz/sekka-planner-135m-onnx

## Resumen

Sekka Planner 135M (ONNX Q4) es un modelo de generacion de texto especializado, desarrollado por AndrHolz, que traduce un brief de diseno en ingles a un plan estructurado de seis campos para componer patrones repetidos sin costuras con motivos historicos de cristales de nieve. El modelo deriva de SmolLM2-135M-Instruct mediante un LoRA de rango 8 entrenado durante dos epocas sobre 960 ejemplos sinteticos de brief-a-plan, fusionado en el modelo base, exportado a ONNX con cache de key/value y cuantizado a pesos de 4 bits en bloques de 128 elementos.

Con 135 millones de parametros y un archivo de pesos de 175,7 MB (bundle completo de aproximadamente 179,1 MB), el modelo esta disenado para ejecutarse en el navegador del usuario mediante Transformers.js y ONNX Runtime. Su relevancia radica en demostrar que un modelo muy pequeno, cuantizado y con decodificacion restringida puede resolver una tarea de generacion estructurada de forma determinista y verificable, sin depender de servidores externos.

El modelo es una descarga opcional de la aplicacion Sekka Pattern Studio: la aplicacion puede componer patrones sin el, y cuando se usa, el propio Pattern Studio restringe la salida al vocabulario permitido y valida el plan contra el brief y los motivos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M-Instruct) con LoRA de rango 8 fusionado |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (pesos de 4 bits en bloques de 128 elementos); exportacion ONNX con cache de past-key/value |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (transformers.js); archivo de modelo de 175,7 MB, bundle completo de aproximadamente 179,1 MB |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. Sobre el se entreno un LoRA de rango 8 durante dos epocas con 960 ejemplos sinteticos de brief-a-plan, que contienen instrucciones textuales de composicion. El adaptador se fusiono en el modelo base, se exporto a ONNX con cache de past-key/value y se cuantizo a pesos de 4 bits con bloques de 128 elementos. Los datos de entrenamiento no incluyen escaneos historicos ni generacion de imagenes de cristales de nieve: el modelo solo produce los seis campos de texto del plan.

La tarea es una traduccion de brief a plan de seis campos con vocabulario cerrado: Shape (branching, floral, star, geometric, rings, ornamental, outline, spokes), Template (grid, hero, flurry, garden, pair), Palette (navy, ice, sage, gold, indigo, ivory, rose, mint), Size (small, medium, large), Spacing (dense, balanced, airy) y Variation (regular, gentle, playful). El prompt debe usar la plantilla de chat proporcionada con el tokenizer y solicitar seis palabras en minusculas en ese orden.

## Capacidades

- Generacion de texto especializada: traduce un brief de diseno en ingles a un plan de seis campos de vocabulario cerrado.
- Salida estructurada y verificable: el Pattern Studio restringe la decodificacion a la lista de valores permitidos y valida el plan contra el brief y los motivos disponibles.
- Ejecucion local en navegador: los pesos ONNX corren en el dispositivo del usuario con Transformers.js y ONNX Runtime.
- Soporte de chat: utiliza la plantilla de chat del tokenizer de SmolLM2-135M-Instruct.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento. No se mencionan etiquetas think en la model card.

## Casos de uso

- Composicion de patrones en Sekka Pattern Studio: el modelo recibe un brief en ingles (por ejemplo, "Like a hush falling over a frozen pond, barely touching") y devuelve un plan como `branching flurry ice medium airy gentle` que la aplicacion usa para montar el patron a partir de su coleccion verificada y renderizar el SVG.
- Asistente de diseno en el navegador sin conexion: al ejecutarse con Transformers.js y ONNX Runtime, permite generar planes de composicion en el dispositivo del usuario sin enviar datos a un servidor.
- Generacion de variantes de diseno: dado un brief, el modelo propone combinaciones de forma, plantilla, paleta, tamano, espaciado y variacion que el usuario puede aceptar o ajustar en la interfaz.
- Integracion como componente opcional de una aplicacion web: con un bundle de aproximadamente 179,1 MB, puede ofrecerse como descarga bajo demanda sin bloquear el funcionamiento base de la aplicacion.
- Prototipado de tareas de generacion estructurada: sirve como ejemplo de referencia para implementar decodificacion restringida y validacion determinista sobre un modelo de 135 millones de parametros.
- Experimentacion educativa con LoRA y cuantizacion ONNX: el repositorio documenta el flujo completo (LoRA de rango 8, fusion, exportacion ONNX con cache y cuantizacion Q4) y sus efectos en la precision.

## Benchmarks y rendimiento

La model card publica evaluaciones especificas de la tarea, con generacion no restringida:

| Evaluacion | Planes validos de seis campos | Precision por campo |
|---|---:|---:|
| LoRA, holdout sintetico (24 ejemplos) | 24/24 | 97,9% |
| LoRA, holdout curado (10 ejemplos) | 9/10 | 84,2% |
| Q4, subconjunto de holdout sintetico (12 ejemplos) | 8/12 | 59,7% |
| Q4, holdout curado (10 ejemplos) | 8/10 | 71,1% |

La cuantizacion reduce la precision en generacion no restringida. El autor indica que Pattern Studio usa decodificacion restringida y validacion determinista, y que en su prueba local en navegador compuso correctamente composiciones adicionales para los tres prompts en ingles probados. Estas mediciones no establecen capacidad general de lenguaje ni calidad estetica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos Q4 ocupa 175,7 MB y el bundle completo aproximadamente 179,1 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecutarse en navegador con Transformers.js y ONNX Runtime, sin requisitos de GPU dedicada documentados.
- Compatibilidad con GPU de consumo: no disponible; por tamano, es viable en CPU y en cualquier GPU de consumo, aunque no se publican pruebas especificas.
- Opciones de despliegue: Transformers.js y ONNX Runtime en el navegador; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sekka Planner 135M (ONNX Q4) | 135M | no disponible | Brief-a-plan de seis campos para patrones | Apache-2.0 | Hugging Face, ONNX para navegador |
| SmolLM2-135M-Instruct | 135M | no disponible en esta ficha | Generacion de texto general e instrucciones | Apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Generacion de texto general e instrucciones | Apache-2.0 | Hugging Face |

Sekka Planner 135M es una especializacion del primero: mismo tamano base, pero con LoRA fusionado y cuantizacion Q4 para una tarea concreta de vocabulario cerrado. Frente a SmolLM2-135M-Instruct, pierde generalidad y solo responde en ingles a la tarea de planificacion de patrones. No se dispone de datos comparativos de rendimiento con SmolLM2-360M-Instruct en esta tarea.

## Limitaciones y advertencias

- Modelo altamente especializado: solo genera planes de seis campos con el vocabulario cerrado descrito; no es un modelo de proposito general.
- Solo ingles: no soporta otros idiomas.
- Precision limitada tras cuantizacion: en generacion no restringida, la version Q4 obtiene 59,7% de precision por campo en el subconjunto sintetico y 71,1% en el holdout curado, frente a 97,9% y 84,2% del LoRA sin cuantizar.
- Dependencia de decodificacion restringida: el uso fiable en produccion depende de que la aplicacion restrinja el vocabulario y valide el plan, como hace Pattern Studio.
- Evaluaciones muy pequenas: 24, 12 y 10 ejemplos; no permiten extrapolar capacidad general ni calidad estetica.
- Riesgo de alucinacion: en generacion libre puede producir campos fuera del vocabulario o planes invalidos, como reflejan los resultados de la evaluacion Q4.
- Datos de entrenamiento sinteticos: 960 ejemplos generados, sin escaneos historicos ni imagenes; el modelo no genera imagenes de cristales de nieve.
- Licencia Apache-2.0: permite uso comercial, pero se debe mantener la atribucion al modelo base SmolLM2-135M-Instruct y a sus autores originales.
- Contexto maximo no documentado: no se especifica la longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndrHolz/sekka-planner-135m-onnx
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Revision concreta del modelo base citada: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Aplicacion Sekka Pattern Studio: https://derandr.github.io/sekka-pattern-studio/apps/pattern-studio/
