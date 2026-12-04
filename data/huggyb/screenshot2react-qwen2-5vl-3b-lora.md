# Huggyb/screenshot2react-qwen2.5vl-3b-lora

## Resumen

screenshot2react-qwen2.5vl-3b-lora es un adaptador LoRA publicado por el usuario Huggyb sobre el modelo base Qwen2.5-VL-3B-Instruct de Alibaba Qwen. Su proposito es convertir una captura de pantalla de una interfaz de usuario en un componente React funcional acompanado de su hoja de estilos CSS, devolviendo ambos bloques de codigo de forma estructurada. Resuelve una tarea concreta de "screenshot-to-code" orientada al ecosistema React, un nicho muy demandado en herramientas de prototipado y generacion de frontend.

El adaptador es de tamano reducido: 7,4 millones de parametros entrenables (0,2 % del total) aplicados sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo de lenguaje, con rango 16 y alpha 32. Se entreno sobre el dataset Flame-Waterfall-React con 155.125 ejemplos y una sola GPU H100 durante aproximadamente 34 horas. El resultado es un adaptador ligero (el repositorio ocupa 0,0 GB) que se fusiona con el modelo base mediante `merge_and_unload()`.

La relevancia de esta ficha radica en que documenta un caso de uso muy especifico pero practico: transformar disenos visuales en codigo React listo para renderizar. El autor publica una evaluacion cuantitativa honesta con CLIP y SSIM sobre 80 capturas, reconociendo que la mejora se concentra en la renderizacion y la similitud visual global, no en la fidelidad del layout. Es un ejemplo de adaptacion eficiente de un VLM pequeno (3B) a una tarea concreta con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-3B-Instruct |
| Parametros totales | 7,4 M entrenables en el adaptador (0,2 % del modelo base); el modelo base Qwen2.5-VL-3B tiene aproximadamente 3,75 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-VL-3B-Instruct soporta contexto largo, pero el adaptador no lo especifica) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion, pero no se documenta aqui) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje que procesa imagenes y texto. La adaptacion LoRA se aplica exclusivamente a las proyecciones de atencion del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con rango 16, alpha 32 y dropout 0,05, sumando 7,4 millones de parametros entrenables. El entrenamiento se realizo con un bucle PyTorch escrito a mano, precision bf16 con autocast, gradient checkpointing y AdamW con learning rate 1e-4, weight decay 0,01, warmup del 5 % y decaimiento coseno. Se uso batch 1 con acumulacion de 16 y clipping de gradiente 1,0, completando 9.695 pasos (una epoca) en una H100 de 80 GB durante unas 34 horas.

Los datos provienen del split de imagen unica de Flame-Waterfall-React: 155.125 ejemplos de entrenamiento de hasta 4.096 tokens y 500 ejemplos reservados para validacion. La perdida se calcula solo sobre los tokens de respuesta, enmascarando prompt, imagen y padding. La perdida de validacion descendio de 0,193 (paso 500) a 0,140 (final) sin senales de sobreajuste. El preprocesado usa `max_pixels=1280*28*28`, y el adaptador se entreno con un system prompt fijo que exige exactamente dos bloques de codigo, JSX primero y CSS despues.

## Capacidades

- Generacion de codigo React (JSX) a partir de una captura de pantalla de interfaz de usuario.
- Generacion de CSS asociado, en un segundo bloque de codigo separado.
- Salida estructurada en exactamente dos bloques de codigo, sin texto adicional, segun el formato aprendido.
- Comprension de imagenes de interfaz (image-text-to-text) mediante el modelo base Qwen2.5-VL.
- Conversacion multi-turno (pipeline conversacional), aunque el adaptador esta especializado en la tarea de conversion.
- Capacidades multilingues limitadas al ingles en el adaptador (el modelo base soporta mas idiomas, pero el adaptador se entreno solo en ingles).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de frontend: a partir de un mockup o captura de una pantalla, el modelo genera un componente React y su CSS que el desarrollador puede revisar y ajustar, acelerando la primera iteracion de una interfaz.
- Migracion de disenos a codigo: equipos que reciben capturas de diseno en lugar de archivos de Figma pueden usar el adaptador para obtener un punto de partida en JSX, reduciendo el trabajo manual de maquetacion.
- Generacion de componentes para bibliotecas internas: el adaptador produce codigo con clases CSS separadas, lo que facilita extraer y estandarizar componentes reutilizables en un design system.
- Educacion y formacion en React: el modelo sirve como ejemplo practico de como traducir una interfaz visual a JSX y CSS, util en talleres o materiales docentes.
- Automatizacion de tareas de reconstruccion de UI: en pipelines internos, se puede invocar el adaptador sobre capturas de aplicaciones legacy para generar borradores de componentes React que luego se refinan manualmente.
- Evaluacion de modelos VLM para tareas de UI-to-code: investigadores pueden usar este adaptador como referencia de un modelo pequeno (3B) especializado, comparando su rendimiento con modelos mayores en la misma tarea.
- Generacion de codigo para demos y pruebas: el adaptador permite crear rapidamente componentes de ejemplo para documentacion, storybooks o pruebas visuales, siempre con revision posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 80 capturas de Flame-Eval-React con decodificacion greedy. Cada respuesta se renderiza en Chromium headless y se compara con la imagen de entrada mediante CLIP y SSIM. Las paginas que no renderizan puntuan 0; el asterisco indica solo paginas renderizadas.

| Modelo | Formato | JSX parsea | Renderiza | CLIP | SSIM | CLIP* | SSIM* |
|---|---|---|---|---|---|---|---|
| Qwen2.5-VL-3B base | 100 % | 100 % | 74/80 | 0,769 | 0,773 | 0,832 | 0,836 |
| Este adaptador | 100 % | 99 % | 78/80 | 0,838 | 0,796 | 0,860 | 0,817 |
| Respuestas de referencia | 100 % | 99 % | 79/80 | 0,957 | 0,938 | 0,969 | 0,950 |

Resumen del autor: mas paginas renderizan (en el nivel mas dificil, 22/22 frente a 18/22 del base); las paginas son visualmente mas cercanas a la captura (CLIP mejor en 50 de 73 paginas); las respuestas son mas largas (682 tokens de media frente a 367 del base). El layout no mejora: el SSIM en paginas renderizadas esta practicamente igual que el base. Dos paginas no relacionadas puntuan aproximadamente CLIP 0,70 y SSIM 0,78, lo que marca el suelo de la escala. El renderizado se hizo con React 18.3.1 y react-router-dom v5; bajo React 19 el adaptador renderiza 72/80.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-VL-3B en bf16 requiere aproximadamente 7-8 GB de VRAM; el adaptador LoRA anade unos pocos MB. Con cuantizacion de 4 bits el modelo base puede caber en torno a 2-3 GB, aunque el adaptador se distribuye en bf16 y la informacion no documenta cuantizaciones del adaptador.
- GPU recomendadas: H100 80 GB (usada en entrenamiento), A100, o GPUs consumer con al menos 8 GB de VRAM para bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para el modelo base en bf16; con cuantizacion cabe en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained(...).merge_and_unload()`), vLLM, TGI y llama.cpp/Ollama para el modelo base cuantizado (el adaptador requiere fusionarse previamente). El autor solo documenta el flujo con transformers y PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento uso 1x H100 80 GB durante unas 34 horas, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| screenshot2react-qwen2.5vl-3b-lora | 7,4 M adaptador sobre base 3,75 B | no disponible | Screenshot a React+CSS | qwen-research | Hugging Face (33 descargas) |
| Qwen2.5-VL-3B-Instruct (base) | 3,75 B | no disponible en esta ficha | Vision-lenguaje general | qwen-research | Hugging Face |
| Modelos screenshot-to-code de mayor tamano (p. ej. variantes sobre Qwen2.5-VL-7B o superiores) | 7 B o mas | no disponible | Screenshot a codigo | variable | Hugging Face |

La comparativa directa con alternativas especificas de screenshot-to-code no esta disponible en la informacion proporcionada. El unico punto de comparacion cuantitativo publicado es frente al modelo base, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- El layout es el punto debil: las disposiciones multicolumna suelen apilarse verticalmente.
- El codigo generado es anticuado: usa `@material-ui/core` (MUI v4), `formik`/`yup` y `react-router` v5, por lo que puede requerir versiones antiguas o React 18 para ejecutarse.
- El codigo es generado, no verificado: puede contener errores en tiempo de ejecucion y debe revisarse antes de usarse en produccion.
- El conjunto de evaluacion es pequeno (80 paginas), por lo que diferencias de 1-2 paginas son ruido estadistico.
- El adaptador solo se entreno en ingles y su soporte multilingue es limitado.
- La licencia qwen-research deriva del modelo base Qwen2.5-VL-3B-Instruct y puede restringir el uso comercial; conviene revisar los terminos de la Qwen Research License antes de desplegarlo.
- Bajo React 19 el adaptador renderiza 72/80 frente a 78/80 con React 18, lo que indica dependencia de la version del framework.
- No se documentan sesgos especificos; al ser un adaptador sobre un VLM general, hereda los sesgos del modelo base.
- Riesgo de alucinacion en la generacion de codigo: puede producir componentes que no compilan o que no reflejan fielmente la captura.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Huggyb/screenshot2react-qwen2.5vl-3b-lora
- Modelo base Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento Flame-Waterfall-React: https://huggingface.co/datasets/Flame-Code-VLM/Flame-Waterfall-React
- Dataset de evaluacion Flame-Eval-React: https://huggingface.co/datasets/Flame-Code-VLM/Flame-Eval-React
- Repositorio GitHub con codigo, evaluacion y detalles: https://github.com/SaurabhKumbhar24/Fine-tuning-Qwen2.5-VL-3B-with-LoRA-to-turn-UI-screenshots-into-React-CSS
