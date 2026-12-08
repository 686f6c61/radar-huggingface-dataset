# KeelCore/KeelCore-750M-Grammar

## Resumen

KeelCore-750M-Grammar es un adaptador LoRA de corrección ortográfica, gramatical y de puntuación en inglés, construido sobre el modelo base Thelivu-750M. Lo publica el usuario KeelCore en Hugging Face y reproduce el adaptador Thelivu-750M-Grammar del autor original Saravanan Arjuna Ravi. El adaptador no es un modelo autónomo: es un fichero de 73 MB (rank-16, 18,29 millones de parámetros entrenables, un 2,43 % del modelo base) que requiere los pesos congelados de Thelivu-750M para funcionar.

El problema que resuelve es acotado y bien definido: recibe texto en inglés con errores y devuelve el mismo texto corregido, conservando el tono, el significado y la longitud original. Según la model card, las salidas se mantienen dentro del 1 % de la longitud de la entrada y alcanzan 94 chrF de coincidencia a nivel de carácter con el texto original, lo que lo sitúa como corrector y no como reescritor. El modelo base es de arquitectura encoder-decoder, lo que permite copiar literalmente nombres, URL y correos electrónicos en la salida.

Su relevancia práctica está en el despliegue ligero: funciona en CPU o GPU con PyTorch y también en navegador mediante ONNX Runtime Web, lo que habilita corrección local sin enviar el texto a un servidor. Está pensado para mensajes, correos, tickets y documentos cortos, con un límite de 384 tokens nuevos por salida. Solo soporta inglés y su licencia es la Thelivu License 1.0, no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank-16) sobre modelo base encoder-decoder Thelivu-750M |
| Parametros totales | 18,29 M entrenables en el adaptador (2,43 % del base); base Thelivu-750M de 750 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; salida limitada a 384 tokens nuevos con ajustes por defecto |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; base ejecutable en CPU/GPU y ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | thelivu-license-1.0 (Thelivu License, Version 1.0) |
| Formato de pesos | adapter.safetensors + adapter_config.json en formato Thelivu (no PEFT); base en safetensors y ONNX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Thelivu-750M, un transformer encoder-decoder de 750 millones de parámetros. La naturaleza encoder-decoder implica que el modelo lee la secuencia completa de entrada antes de generar, lo que facilita tareas de copia fiel de fragmentos exactos como URL, direcciones de correo o nombres propios. El adaptador es un LoRA de rango 16 con 18,29 millones de parámetros entrenables, empaquetado en un fichero de 73 MB.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí indica que el adaptador se entrenó casi exclusivamente con ejemplos que contenían errores, lo que explica su tendencia a editar incluso texto ya correcto. El formato de adaptador es propietario de Thelivu: el código de carga verifica una huella de los pesos base y rechaza cargarse sobre cualquier modelo distinto de Thelivu-750M. La entrada se envuelve automáticamente en una plantilla con etiquetas de estilo y texto a reescribir.

## Capacidades

- Corrección de ortografía, gramática, mayúsculas y puntuación en inglés.
- Conservación del significado, el tono y la longitud: salidas dentro del 1 % de la longitud de entrada y 94 chrF de coincidencia con el original.
- Copia fiel de texto exacto (URL, correos, nombres) gracias a la arquitectura encoder-decoder.
- Ejecución en CPU o GPU con PyTorch y en navegador mediante ONNX Runtime Web.
- Procesamiento de mensajes, correos, tickets, notas y documentos cortos.
- No es un modelo conversacional: no responde preguntas ni sigue instrucciones contenidas en el texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No soporta visión ni audio.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Corrección de borradores en aplicaciones de mensajería: el adaptador se integra como paso previo al envío para corregir ortografía y puntuación en mensajes cortos, con la ventaja de que puede ejecutarse en el navegador vía ONNX Runtime Web sin que el texto salga del dispositivo.
- Revisión de correos electrónicos en clientes de escritorio: al ser un adaptador de 73 MB sobre un base de 750 M, cabe en equipos sin GPU dedicada y permite corrección local con latencia baja en textos de pocos párrafos.
- Normalización de tickets de soporte: en pipelines de atención al cliente, se aplica antes de la clasificación o el enrutamiento para reducir ruido ortográfico, conservando el contenido semántico original al no reescribir el texto.
- Corrección en herramientas de edición para usuarios no nativos: útil en notas y documentos breves donde el usuario necesita que el texto mantenga su voz y solo se eliminen los errores, no que se reformule el estilo.
- Investigación sobre adaptadores pequeños: sirve como punto de partida para estudiar LoRA de bajo rango sobre un modelo base compartido, con un caso de uso acotado y métricas de fidelidad publicadas (chrF, variación de longitud).
- Preprocesado en pipelines de datos: limpieza ortográfica de textos cortos antes de tareas posteriores de análisis, siempre que no se requiera preservar cada carácter exacto.
- Corrección en aplicaciones de accesibilidad o edición en tiempo real: el despliegue en CPU permite integrarlo en entornos sin acelerador hardware, con la salida acotada a 384 tokens nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de fidelidad: salidas dentro del 1 % de la longitud de entrada y 94 chrF de coincidencia a nivel de carácter con el texto original en el conjunto de validación.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 73 MB; el modelo base Thelivu-750M requiere memoria adicional no especificada en la información disponible. En FP16, un modelo de 750 M parámetros ronda los 1,5 GB de pesos, más overhead de activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el base es apto para GPU consumer de gama media, pero no se confirma.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del base (750 M), aunque no se detalla en la model card.
- Ejecución en CPU: soportada explícitamente con PyTorch.
- Despliegue en navegador: soportado mediante ONNX Runtime Web.
- Opciones de despliegue: PyTorch con el repositorio Thelivu (carga mediante `RephraseAdapter`), ONNX Runtime Web. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otras soluciones de corrección gramatical.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KeelCore-750M-Grammar | 18,29 M (adaptador) sobre base de 750 M | no disponible | thelivu-license-1.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tiende a editar texto que ya es correcto: se entrenó casi solo con ejemplos erróneos, por lo que puede introducir cambios innecesarios en entradas limpias.
- No debe usarse donde cada carácter deba preservarse: código, configuración, números de versión, cifras financieras o citas literales.
- Puede introducir nuevos errores en texto muy degradado o gravemente corrupto.
- Solo inglés: no soporta otros idiomas.
- No cambia estilo ni tono: no hace el texto más formal, más corto ni más largo.
- No es un modelo conversacional: no responde preguntas ni sigue instrucciones embebidas en el texto.
- Restricciones de licencia: Thelivu License 1.0 es una licencia no estándar; debe revisarse antes de uso comercial.
- Formato de adaptador propietario (no PEFT): requiere el código del repositorio Thelivu y verifica la huella del base, rechazando otros modelos.
- Riesgo de alucinación: no documentado explícitamente en la model card, pero inherente a la generación; la fidelidad reportada (94 chrF) mitiga parcialmente el riesgo en textos cortos.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/KeelCore/KeelCore-750M-Grammar
- Modelo base: https://huggingface.co/Thelivu/Thelivu-750M
- Informe técnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M-Grammar/blob/main/LICENSE
