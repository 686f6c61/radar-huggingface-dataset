# laurelthejas/c-caption-transformer

## Resumen

C-Caption Transformer es un modelo de lenguaje de tipo decoder-only, a nivel de caracter, entrenado desde cero por el autor laurelthejas. Su proposito es generar programas cortos en C a partir de una descripcion en ingles, ademas de producir un plan de pasos, una explicacion del codigo y responder preguntas sobre el lenguaje C. Se trata de un experimento educativo y de investigacion mas que de un asistente de programacion de proposito general.

El modelo tiene 11,1 millones de parametros, 6 capas, 6 cabezas de atencion, 384 canales y una ventana de contexto de 1.024 caracteres. Se entreno durante 8.000 pasos en una GPU Colab T4, alcanzando una perdida de validacion de 0,054. El vocabulario es de 92 caracteres, lo que lo situa en la categoria de modelos de caracteres, sin tokenizador subword.

Es relevante ahora como ejemplo reproducible de entrenamiento desde cero en hardware de consumo: incluye el codigo de entrenamiento, el generador de dataset y una aplicacion Streamlit en su repositorio de GitHub. No compite con modelos fundacionales de codigo, sino que demuestra como un transformer pequeno aprende a planificar, escribir y explicar codigo con un dataset sintetico de 10.000 programas y 876 documentos de preguntas y respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, a nivel de caracter |
| Parametros totales | 11,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, con config.json y SHA256SUMS.txt |
| Capas | 6 |
| Cabezas de atencion | 6 |
| Canales (d_model) | 384 |
| Vocabulario | 92 caracteres |
| Pasos de entrenamiento | 8.000 |
| Perdida de validacion | 0,054 (mejor) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico, con 6 capas, 6 cabezas de atencion y 384 canales, operando a nivel de caracter sobre un vocabulario de 92 simbolos. No emplea tokenizador subword ni mecanismos de atencion lineal o SSM: es una implementacion estandar de atencion completa con mascara causal. La ventana de contexto es de 1.024 caracteres, suficiente para captions, planes, codigo y explicaciones cortas.

El entrenamiento se realizo desde cero durante 8.000 pasos en una GPU Colab T4. El dataset es completamente sintetico y generado por el script make_c_dataset.py: 10.000 programas en C construidos a partir de 36 familias de tareas, cada uno acompanado de un plan y una explicacion, mas 876 documentos de preguntas y respuestas sobre 73 temas de C. No se menciona el uso de RLHF, DPO ni datos de terceros. El modelo aprende a continuar un unico formato de texto que termina cada respuesta con el marcador `// END`, alternando entre el modo caption (plan, codigo y explicacion) y el modo pregunta.

## Capacidades

- Generacion de programas cortos en C a partir de una caption en ingles, con plan de pasos, codigo y explicacion.
- Respuesta a preguntas sobre C dentro de los 73 temas cubiertos por el dataset.
- Formato de salida unico y controlado, terminado en `// END`, lo que facilita el parseo.
- Generacion a nivel de caracter, sin dependencia de tokenizador subword.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del plan lineal que genera.
- No soporta vision, audio ni modo thinking.
- Multilingue limitado al ingles; no hay capacidades en castellano.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: el modelo sirve para ilustrar como un transformer pequeno aprende a planificar y escribir codigo en una sola GPU gratuita, con codigo y notebook reproducibles.
- Generacion de ejercicios de programacion en C: a partir de captions como "Write a program to add 2 numbers", produce plan, codigo y explicacion listos para usar en materiales docentes.
- Prototipado de pipelines de generacion de codigo con validacion por compilador: el repositorio incluye una comprobacion con gcc que reintenta hasta que el programa compila, util como patron de integracion de verificacion automatica.
- Banco de pruebas para evaluacion de modelos de caracter: sirve para comparar estrategias de entrenamiento a nivel de caracter frente a tokenizacion subword en tareas de codigo.
- Generacion de preguntas y respuestas sobre C: el modo `ask` responde a dudas sobre los 73 temas del dataset, util en un asistente de documentacion acotado.
- Investigacion sobre sobreajuste a plantillas: el modelo permite estudiar como un transformer pequeno generaliza (o no) a reformulaciones y tareas nuevas, con resultados documentados en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion cualitativa de cuatro pruebas:

| Prueba | Resultado |
|---|---|
| Tarea conocida ("Write a program to add 2 numbers.") | Correcto: plan, codigo y explicacion |
| Reformulacion de tarea conocida ("...uppercase a string") | Correcto |
| Tarea conocida con variante ("Reverse the digits ... and check whether it is the same number.") | Parcial: solo resuelve la mitad conocida |
| Tarea nueva ("Armstrong number", "ASCII value of a") | Incorrecto: escribe el programa conocido mas cercano |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (11,1 M de parametros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizo en una T4 de Colab.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: inferencia directa con PyTorch y safetensors usando c_caption_model.py; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformer a nivel de caracter, decoder-only, entrenado desde cero para generacion de C). Cualquier comparacion con modelos fundacionales de codigo como CodeLlama o StarCoder no seria pertinente por diferencias de escala, datos y proposito.

## Limitaciones y advertencias

- Sesgos: al entrenarse con un dataset sintetico de 36 familias de tareas, el modelo reproduce patrones de esas plantillas y no generaliza a peticiones fuera de ellas.
- Alucinacion: para tareas nuevas escribe el programa conocido mas cercano; las respuestas fuera de los 73 temas de Q&A pueden ser incorrectas con alta confianza.
- "Compila" no implica "correcto": los numeros pueden no coincidir entre el plan, el codigo y la explicacion.
- Contexto limitado a 1.024 caracteres, insuficiente para programas largos o conversaciones multi-turno.
- Solo ingles; no soporta castellano ni otros idiomas.
- No es un asistente de programacion de proposito general: la propia model card lo describe como demostracion educativa.
- Licencia MIT, sin restricciones para uso comercial, pero sin garantias de calidad para produccion.
- No hay variantes cuantizadas publicadas ni integracion con frameworks de despliegue estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laurelthejas/c-caption-transformer
- Repositorio GitHub (codigo, notebook, generador de dataset y app Streamlit): https://github.com/laurelthejas/c-caption-transformer
