# KeelCore/KeelCore-750M-Concise

## Resumen

KeelCore-750M-Concise es un adaptador LoRA de rango 16 publicado por KeelCore sobre el modelo base Thelivu-750M, un encoder-decoder de 750 millones de parámetros. Su única tarea es reescribir texto en inglés para hacerlo más conciso: elimina muletillas, relleno y circunloquios, conservando los hechos, nombres, enlaces y cifras siempre que sea posible. No es un modelo de chat ni un resumidor; reescribe el texto que recibe, punto por punto, con menos palabras.

El adaptador pesa unos 73 MB (repositorio de 0,4 GB) y añade 18,29 millones de parámetros entrenables, un 2,43 % del total del modelo base. Al ser un adaptador, requiere el modelo base congelado para funcionar: no es un modelo autónomo. Según la model card, en el conjunto de validación las salidas son de media un 20 % más cortas que la entrada y el 97 % de ellas resultan más breves.

Es relevante por su enfoque de despliegue ligero: puede ejecutarse en CPU o GPU con PyTorch, o directamente en el navegador mediante ONNX Runtime Web, lo que permite reescribir texto sin que este abandone la máquina del usuario. Está pensado para recortar borradores de correos, mensajes, tickets y notas, y como objeto de estudio para investigadores que trabajan con adaptadores pequeños sobre un modelo base compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre modelo base encoder-decoder Thelivu-750M |
| Parametros totales | 18,29 M entrenables en el adaptador (2,43 % del base); el base tiene 750 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (salida limitada a 384 tokens nuevos con ajustes por defecto) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; existe variante ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Thelivu License, Version 1.0 (license: other) |
| Formato de pesos | adapter.safetensors con adapter_config.json (formato propio Thelivu, no PEFT); carpeta ONNX disponible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Thelivu-750M, un transformer encoder-decoder de 750 millones de parámetros. La naturaleza encoder-decoder es clave para la tarea: el modelo lee primero la entrada completa y puede copiar literalmente nombres, URL y otro texto exacto a la salida, algo que un decoder-only puro tiende a distorsionar. El adaptador es un LoRA de rango 16 con 18,29 millones de parámetros entrenables, es decir, el 2,43 % del base, que permanece congelado.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El adaptador se carga mediante el código del repositorio de GitHub del autor, que verifica una huella de los pesos base y rechaza cargarse sobre cualquier modelo distinto de Thelivu-750M. La entrada se envuelve automáticamente con la estructura ` <text_to_rewrite> … </text_to_rewrite> </s>`, y la salida se limita a 384 tokens nuevos con los ajustes por defecto.

## Capacidades

- Reescritura de texto en inglés para hacerlo más conciso: elimina relleno, muletillas y circunloquios manteniendo los hechos.
- Conservación de nombres, enlaces, direcciones de correo y cifras exactas gracias a la arquitectura encoder-decoder.
- Reducción media del 20 % en longitud de salida sobre el conjunto de validación, con un 97 % de salidas más cortas que la entrada.
- Ejecución en CPU o GPU con PyTorch, y en navegador mediante ONNX Runtime Web.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de chat: no responde preguntas ni sigue instrucciones contenidas en el texto.
- No resume documentos largos en puntos; reescribe manteniendo cada idea.
- Monolingüe: solo inglés.

## Casos de uso

- Recorte de borradores de correos: el adaptador recibe un correo redactado con relleno y devuelve la misma información con menos palabras, útil en clientes de correo que integren una función de "acortar".
- Actualizaciones de estado y notas internas: equipos que escriben notas de reunión o actualizaciones de proyecto demasiado extensas pueden pasarlas por el adaptador para obtener versiones más directas sin perder datos.
- Tickets de soporte: reescritura de descripciones de incidencias para que el equipo técnico lea versiones más concisas, conservando números de pedido, teléfonos y URL gracias a la capacidad de copia del encoder-decoder.
- Procesamiento en el navegador con privacidad: al ejecutarse vía ONNX Runtime Web, el texto no sale del dispositivo del usuario, lo que encaja en herramientas de edición de texto con requisitos de privacidad.
- Reescritura dentro de aplicaciones de mensajería: integración como paso previo al envío de mensajes de chat para reducir verbosidad, con latencia baja por el tamaño reducido del adaptador.
- Investigación sobre adaptadores pequeños: sirve como punto de partida para estudiar el comportamiento de LoRA de rango 16 sobre un modelo base compartido y comparar técnicas de adaptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de la tarea: un 20 % de reducción media de longitud en el conjunto de validación y un 97 % de salidas más cortas que la entrada.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa unos 73 MB; el modelo base de 750 M en precisión fp16 requiere aproximadamente 1,5 GB, y en fp32 unos 3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: PyTorch en CPU o GPU, y ONNX Runtime Web en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisitos de software: clonar el repositorio de GitHub del autor e instalar torch, safetensors, sentencepiece, pyyaml y huggingface_hub.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores de reescritura concisa sobre modelos de 750 M).

## Limitaciones y advertencias

- Puede eliminar detalles necesarios: al quitar palabras, puede suprimir información relevante; no debe usarse sin revisión humana en textos donde cada palabra o carácter deba conservarse (cláusulas legales, código, configuración, cifras financieras, citas).
- No es un resumidor: mantiene cada punto y elimina las palabras alrededor, por lo que no sirve para condensar documentos largos en unas pocas ideas.
- No es un modelo de chat: no responde preguntas ni sigue instrucciones incluidas en el texto de entrada.
- Solo inglés: no soporta otros idiomas.
- Texto ya conciso: en entradas breves y ajustadas, el modelo tiende a devolverlas sin cambios.
- Licencia Thelivu License 1.0: es una licencia "other"; deben revisarse sus términos antes de un uso comercial.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma y el código rechaza cargarlo sobre cualquier base distinto de Thelivu-750M.
- Formato no estándar: usa un formato propio de Thelivu, no PEFT, lo que limita su integración con herramientas habituales del ecosistema.
- Riesgo de alucinación: la model card no lo cuantifica; al tratarse de una tarea de reescritura con copia, el riesgo principal es la pérdida de información más que la invención.

## Enlaces

- Hugging Face: https://huggingface.co/KeelCore/KeelCore-750M-Concise
- Modelo base: https://huggingface.co/Thelivu/Thelivu-750M
- Informe técnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M-Concise/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
