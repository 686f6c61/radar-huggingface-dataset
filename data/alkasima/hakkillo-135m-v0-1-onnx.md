# alkasima/Hakkillo-135M-v0.1-ONNX

## Resumen

Hakkillo-135M-v0.1-ONNX es la exportación cuantizada a ONNX del adaptador experimental Hakkillo v0.1, un ajuste fino mediante LoRA sobre SmolLM2-135M-Instruct de HuggingFaceTB. El modelo lo desarrolla un ingeniero fulani independiente bajo el nombre alkasima, con sede en Nigeria, y está pensado para ejecutarse íntegramente en la CPU del visitante mediante Transformers.js 3.8.1 y WebAssembly, sin API de inferencia alojada. El nombre proviene del fulfulde *hakkillo*, que designa inteligencia, sabiduría y sentido común.

Se trata de un modelo de lenguaje de 135 millones de parámetros con arquitectura transformer tipo Llama, orientado a generación de texto conversacional en inglés. Su relevancia no reside en el rendimiento bruto, sino en el formato de distribución: pesos ONNX con cuantización dinámica int8 de MatMul y Gather, un único archivo de aproximadamente 137 MB y un repositorio de 0,1 GB, lo que permite desplegarlo en navegador o en hardware muy limitado.

El propio autor lo etiqueta como prototipo temprano: el adaptador se entrenó durante 48 pasos de CPU sobre 32 ejemplos sintéticos. La model card documenta fallos observados, incluida una regresión frente al adaptador en float32 al resolver la suma 7 + 5. Es, por tanto, una pieza de demostración de la cadena de exportación ONNX y del despliegue en cliente, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivada de SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (MatMul/Gather) en ONNX Runtime; el pipeline de Transformers.js usa dtype q8 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); repo de 0,1 GB, archivo de unos 137 MB |

## Arquitectura y entrenamiento

La base es SmolLM2-135M-Instruct, un transformer decoder-only de la familia Llama con 135 millones de parámetros. Sobre ella se aplicó una adaptación LoRA que el autor describe como "small LoRA adaptation", entrenada durante 48 pasos de CPU sobre 32 ejemplos sintéticos. Los pesos resultantes se fusionaron con el modelo base y se exportaron a ONNX con Optimum ONNX 0.1.0 y Transformers 4.57.6, usando opset 17. La cuantización es dinámica int8 sobre operadores MatMul y Gather, ejecutada en ONNX Runtime 1.23.2.

La exportación en float registró una diferencia máxima de logits de 0,00193 frente a la referencia en PyTorch, por encima de la tolerancia por defecto de comparación de 1e-5. El autor indica que se realizaron comprobaciones estructurales y pruebas de generación en CPU, registradas en el repositorio de código, pero no formula ninguna afirmación amplia sobre la calidad del modelo cuantizado. No se documentan datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat basado en roles (system, user, assistant).
- Respuesta a preguntas factuales sencillas: en la comprobación de tres prompts en CPU identificó correctamente Abuja.
- Explicación de conceptos básicos: en esa misma prueba describió qué es una CPU.
- Ejecución en navegador mediante Transformers.js y WebAssembly, con inferencia local en la CPU del cliente.
- Despliegue sin API alojada, lo que elimina la dependencia de servicios externos de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento con etiquetas think.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Demostración educativa de despliegue de LLM en navegador: sirve para mostrar a estudiantes y desarrolladores cómo cargar un modelo ONNX con Transformers.js, ejecutar el pipeline sobre WebAssembly y generar texto sin backend, usando el ejemplo de la model card como punto de partida.
- Prototipado de interfaces conversacionales offline: permite construir un chat de pruebas que funcione sin conexión ni coste de API, adecuado para validar la experiencia de usuario antes de invertir en un modelo mayor.
- Pruebas de integración de la cadena de exportación ONNX: el repositorio y las diferencias de logits documentadas lo convierten en un caso de referencia para verificar flujos de Optimum ONNX, cuantización dinámica int8 y comparación contra PyTorch.
- Aplicaciones de privacidad por diseño: al ejecutarse en el dispositivo del usuario, el texto introducido no sale del navegador, lo que encaja en escenarios de demostración donde no se desea enviar datos a un servidor.
- Asistente de respuestas muy breves en inglés para entornos con recursos mínimos: con 137 MB de pesos puede incluirse en páginas web o aplicaciones de escritorio con CPU modesta, siempre que las expectativas de precisión sean bajas.
- Banco de pruebas de regresiones de cuantización: la caída de rendimiento observada frente al adaptador en float32 en la suma 7 + 5 lo hace útil para estudiar cómo afecta la cuantización int8 a tareas aritméticas en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evaluación documentada es una comprobación cualitativa con tres prompts ejecutada en CPU: el modelo explicó qué es una CPU e identificó Abuja, pero no completó la respuesta a 7 + 5, lo que el autor describe como una regresión observada respecto al adaptador en float32 en ese prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el destino es la CPU; el archivo ONNX cuantizado ocupa unos 137 MB y el repositorio completo 0,1 GB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU y WebAssembly, no para aceleración en GPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso previsto; cualquier GPU moderna podría ejecutarlo, pero no es el escenario documentado.
- Opciones de despliegue: Transformers.js 3.8.1 con ONNX Runtime 1.23.2 sobre WebAssembly, según el ejemplo de la model card; otros runtimes compatibles con ONNX no están documentados por el autor.
- Latencia y throughput: no disponibles. El autor no publica medidas de velocidad, solo registra que las pruebas de generación se ejecutaron en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hakkillo-135M-v0.1-ONNX | 135 M | no disponible | Apache-2.0 | ONNX int8 | Ajuste LoRA experimental, orientado a navegador |
| SmolLM2-135M-Instruct | 135 M | no disponible en la informacion | Apache-2.0 | safetensors, ONNX | Modelo base de HuggingFaceTB; referencia directa |
| Hakkillo-135M-v0.1 | 135 M | no disponible | Apache-2.0 | no disponible | Adaptador original en float32, base de esta exportacion |

La comparación con otras familias de modelos pequeños (Qwen2.5-0.5B, Llama 3.2 1B) no está disponible en la información proporcionada, y sus tamaños son además muy superiores.

## Limitaciones y advertencias

- Entrenamiento mínimo: 48 pasos de CPU sobre 32 ejemplos sintéticos, lo que sitúa el modelo en fase de prototipo temprano.
- Alucinación e invención de hechos: el autor advierte explícitamente de que puede inventar datos, malinterpretar instrucciones y producir explicaciones erróneas.
- Regresión por cuantización: falló al completar 7 + 5 en la prueba de CPU, comportamiento peor que el adaptador en float32 en ese mismo prompt.
- Precisión numérica de la exportación: la diferencia máxima de logits en float fue de 0,00193, por encima de la tolerancia por defecto de 1e-5.
- Idioma: solo inglés según los metadatos; no hay soporte documentado de castellano ni de otras lenguas.
- Contexto: la longitud de ventana no está documentada, lo que impide planificar conversaciones multi-turno largas.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el estado experimental y los fallos documentados desaconsejan cualquier despliegue en producción sin evaluación propia.
- Sin datos de benchmarks ni de latencia: no es posible estimar su calidad relativa ni su rendimiento operativo a partir de la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkasima/Hakkillo-135M-v0.1-ONNX
- Modelo base del adaptador: https://huggingface.co/alkasima/Hakkillo-135M-v0.1
- SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de código, datos y exportación: https://github.com/alkasima/Hakkillo
- Perfil del autor en X: https://x.com/alkasima
