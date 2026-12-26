# btmanfo/400M_model

## Resumen

400M_model es un asistente experimental de generación de texto especializado en Python, desarrollado por el usuario btmanfo y publicado en Hugging Face. El checkpoint cuenta con 392 millones de parámetros y una ventana de contexto de 1.024 tokens, y está orientado a tareas de código en inglés.

El modelo añade 500 millones de tokens de preentrenamiento en Python y un ajuste por instrucciones sobre 48.743 ejemplos, con un paso de SFT 3047 y una pérdida de validación de 0,4673. Se distribuye con código PyTorch propio —no usa `AutoModel` de Transformers— y una interfaz de chat por línea de comandos.

Su relevancia es limitada pero concreta: es un ejemplo de modelo pequeño para asistencia de código, útil para experimentación local, y advierte explícitamente de solapamiento entre datos de validación y fuentes de entrenamiento previas, además de posibles restricciones no comerciales heredadas de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de arquitectura no disponibles) |
| Parametros totales | 392 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | no disponible; el autor indica que algunos datos heredados tienen términos no comerciales y no se afirma una nueva licencia |
| Formato de pesos | no disponible (código PyTorch propio; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un modelo de 392 millones de parámetros para generación de texto. El entrenamiento combina una fase de preentrenamiento con 500 millones de tokens de Python y una fase de ajuste por instrucciones (SFT) sobre 48.743 ejemplos, alcanzando el paso 3047 con una pérdida de validación de 0,4673. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

Un punto técnico destacable es que la inferencia se realiza con código PyTorch personalizado en lugar de con `AutoModel` de Transformers, lo que implica que los archivos deben mantenerse juntos y que la portabilidad a otros frameworks (vLLM, llama.cpp, Ollama) no está garantizada ni documentada. El autor advierte que los datos de validación se solapan con fuentes de entrenamiento anteriores, por lo que la pérdida reportada no mide precisión sobre código no visto.

## Capacidades

- Generación de texto en inglés con foco en código Python.
- Asistencia conversacional mediante un script de chat (`chat.py`) con historial de conversación.
- Comprensión y seguimiento de instrucciones en el ámbito del desarrollo Python (con limitaciones reconocidas por el autor).
- Ejecución en GPU CUDA o CPU mediante el flag `--device`.
- Control de temperatura y número máximo de tokens generados desde la línea de comandos.
- Soporte de comandos de sesión: `/reset` para limpiar el historial y `/quit` para salir.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Autocompletado y sugerencias de fragmentos Python en local: el modelo puede generar funciones o bloques de código a partir de una instrucción breve, ejecutándose en CPU o GPU sin dependencias de servicios externos.
- Experimentación académica con modelos pequeños: útil para estudiar el efecto del preentrenamiento en Python y el ajuste por instrucciones en un modelo de 392 millones de parámetros.
- Prototipado de asistentes de código embebidos: al funcionar con PyTorch puro y sin infraestructura de servido pesada, puede integrarse en scripts de desarrollo personalizados.
- Pruebas de pipelines de chat con historial: el script `chat.py` permite validar flujos de conversación multi-turno con gestión de contexto mediante `/reset`.
- Evaluación de restricciones de licencia en datasets heredados: el modelo y sus manifiestos JSON sirven como caso de estudio sobre trazabilidad de datos con términos no comerciales.
- Generación de ejemplos sintéticos de código para pruebas unitarias en entornos controlados, siempre que se revise manualmente la salida por el riesgo de código incorrecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado es la pérdida de validación de 0,4673 en el paso SFT 3047, que el propio autor advierte que no es una medida fiable de precisión sobre código no visto debido al solapamiento entre validación y entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 392 millones de parámetros en precisión completa (fp32) se situaría alrededor de 1,6 GB de pesos, y en fp16/bf16 en torno a 0,8 GB, pero la model card no confirma el formato de pesos ni cuantizaciones.
- GPU recomendadas: no especificadas; el script admite `--device cuda` y `--device cpu`.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con unos pocos GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: únicamente el script `chat.py` basado en PyTorch propio con `requirements.txt`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| btmanfo/400M_model | 392M | 1.024 tokens | no disponible (restricciones heredadas) | Hugging Face, código PyTorch propio |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El autor reconoce que el modelo puede producir código incorrecto, ignorar instrucciones y repetir respuestas anteriores.
- La pérdida de validación de 0,4673 no es representativa del rendimiento en código no visto, porque los datos de validación se solapan con fuentes de entrenamiento previas.
- Ventana de contexto muy reducida (1.024 tokens), lo que limita conversaciones largas y archivos de código extensos; se recomienda usar `/reset` entre peticiones no relacionadas.
- Licencia no disponible y advertencia expresa de que parte de los datos heredados tiene términos no comerciales; el autor no afirma una nueva licencia, por lo que el uso comercial no está garantizado.
- Idioma limitado al inglés según la model card.
- Inferencia dependiente de código PyTorch personalizado, sin soporte documentado en frameworks estándar de servido, lo que complica el despliegue en producción.
- Riesgo de alucinación y de sesgos no evaluados: no se publican análisis de sesgo ni evaluaciones de seguridad.
- Repositorio de 11,0 GB, desproporcionado para un modelo de 392 millones de parámetros, sin detalle de su contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btmanfo/400M_model
