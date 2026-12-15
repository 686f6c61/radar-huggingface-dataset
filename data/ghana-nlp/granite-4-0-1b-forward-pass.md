# Ghana-NLP/granite-4.0-1b-forward-pass

## Resumen

Granite 4.0 1B forward-pass es un paquete derivado de `ibm-granite/granite-4.0-1b` (IBM) publicado por Ghana-NLP, pensado para ejecutarse en el navegador mediante `onnxruntime-web`. No es un modelo nuevo ni un ajuste fino: es una re-exportacion del modelo base en formato ONNX con un grafo instrumentado que expone, ademas de los logits de siguiente token, las matrices de atencion de todas las capas y cabezas.

El objetivo es didactico y de analisis de caja de cristal ("glass box"): alimenta la vista de forward-pass de Glass Box, un fork de Transformer Explainer (Polo Club of Data Science, MIT). Para una entrada de forma `[1, seq]`, el grafo devuelve `final_logits` (`[vocab]`) y, para cada una de las 40 capas y 16 cabezas, las puntuaciones de atencion en cuatro etapas: producto query·key tras RoPE, escalado por 1/128 (el `attention_multiplier` de Granite), enmascarado causal y softmax.

Su relevancia es practica para quien quiera inspeccionar el comportamiento interno de un modelo MoE hibrido de 1B en un navegador sin infraestructura de GPU, y para docencia o depuracion de atencion. El repositorio pesa 1,2 GB, no tiene descargas ni likes registrados, y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite MoE Hybrid (transformer hibrido con capas MoE), segun el tag `granitemoehybrid` del modelo base |
| Parametros totales | no disponible (el nombre del modelo base indica 1B; no se detalla en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MatMul en 4 bits con bloque de 32; tabla de vocabulario en 8 bits por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria `onnxruntime-web`), repo de 1,2 GB |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.0-1b` pertenece a la familia Granite 4.0 de IBM, etiquetada como `granitemoehybrid`, lo que indica una arquitectura hibrida con componentes de mezcla de expertos. La model card de este repositorio no aporta detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se han incluido en la informacion proporcionada.

La innovacion de este paquete es el grafo de exportacion (`pipeline/glassbox/export_te.py`), que inserta hooks en cada capa de atencion para recalcular las puntuaciones a partir de las propias proyecciones de la capa y compararlas con los pesos que reporta el modelo. La model card indica una diferencia maxima de 0,0 antes de la compresion, y tras comprimir, una correlacion de r ≈ 0,997 con el modelo en precision completa. El escalado de atencion usa el factor 1/128 propio de Granite. Las salidas de atencion tienen forma `[40, 16, seq, seq]`, es decir, 40 capas y 16 cabezas.

## Capacidades

- Generacion de texto autoregresiva: devuelve los logits de siguiente token de la ultima posicion (`final_logits`).
- Inspeccion de atencion por capa y cabeza: expone `attn_raw`, `attn_scaled`, `attn_masked` y `attn_softmax` con forma `[40, 16, seq, seq]`.
- Visualizacion de caja de cristal en navegador mediante `onnxruntime-web`, integrable en Glass Box / Transformer Explainer.
- Verificacion numerica de fidelidad de la atencion frente al modelo de precision completa (r ≈ 0,997 tras compresion).
- Capacidades del modelo base (razonamiento, codigo, tool calling, multilingue): no disponibles en la informacion proporcionada; deben consultarse en la model card de `ibm-granite/granite-4.0-1b`.

## Casos de uso

- Docencia de mecanismos de atencion: el grafo permite mostrar, para un prompt concreto, como evolucionan las puntuaciones query·key, el escalado, la mascara causal y el softmax en cada una de las 40 capas y 16 cabezas, sin necesidad de GPU ni de servidor.
- Depuracion de comportamiento del modelo base: al comparar `attn_softmax` con los pesos reportados por el modelo (diferencia 0,0 antes de compresion), se puede validar que una exportacion o cuantizacion concreta no ha degradado la atencion.
- Integracion en aplicaciones web educativas: al ejecutarse con `onnxruntime-web`, puede incrustarse en una pagina estatica o en un cuaderno interactivo para explorar prompts en tiempo real.
- Analisis de patrones de atencion en tareas especificas: por ejemplo, identificar que cabezas concentran la atencion en el token anterior o en tokens de puntuacion para un prompt dado, usando las matrices `[40, 16, seq, seq]`.
- Validacion de cuantizacion: comparar las salidas de atencion del paquete 4-bit/8-bit con las del modelo en precision completa (r ≈ 0,997) para decidir si la compresion es aceptable en un pipeline de analisis.
- Prototipado de visualizaciones de interpretabilidad: servir como backend de un fork de Transformer Explainer para experimentar con nuevas vistas (por ejemplo, mapas de calor por cabeza o comparativas entre prompts).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la correlacion de atencion tras compresion (r ≈ 0,997) y la diferencia maxima de 0,0 antes de compresion entre las puntuaciones recalculadas por hooks y los pesos reportados por el modelo.

## Requisitos de hardware

- Inferencia en navegador: el paquete esta disenado para `onnxruntime-web`, por lo que puede ejecutarse en el cliente sin GPU dedicada, aunque el rendimiento dependera del dispositivo.
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,2 GB en disco, lo que da una cota superior del espacio de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no se especifica; al ser un modelo de 1B cuantizado (MatMul 4 bits, vocabulario 8 bits), es razonable esperar que quepa en GPU consumer, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: `onnxruntime-web` (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Proposito |
|---|---|---|---|---|---|
| Ghana-NLP/granite-4.0-1b-forward-pass | no disponible (base 1B) | no disponible | ONNX (onnxruntime-web) | Apache 2.0 | Exportacion instrumentada para inspeccion de atencion en navegador |
| ibm-granite/granite-4.0-1b | 1B (segun nombre) | no disponible | no disponible | Apache 2.0 | Modelo base de generacion de texto |
| Transformer Explainer (Polo Club) | no disponible | no disponible | no disponible | MIT (segun la model card) | Herramienta de visualizacion de transformers en navegador |

La comparativa se limita a estas referencias porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- No es un modelo entrenado por Ghana-NLP: es una re-exportacion de `ibm-granite/granite-4.0-1b`; cualquier limitacion del modelo base (sesgos, alucinacion, idiomas) se hereda.
- La cuantizacion (MatMul 4 bits con bloque 32, vocabulario 8 bits) introduce una pequena perdida de fidelidad en atencion (r ≈ 0,997 frente a precision completa); no es adecuada si se requiere exactitud numerica total.
- El grafo esta orientado a inspeccion de atencion y logits de la ultima posicion; no se documentan utilidades de generacion completa, tool calling ni agentes en este paquete.
- No se especifican idiomas soportados ni longitud de contexto en la informacion disponible.
- El repositorio no registra descargas ni likes, y su fecha de creacion es 2026-12-15; no hay evidencia de mantenimiento ni de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de Transformer Explainer (MIT) si se redistribuye.
- Al ejecutarse en navegador, el rendimiento y la memoria dependen del dispositivo del usuario; no hay datos de latencia publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ghana-NLP/granite-4.0-1b-forward-pass
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Glass Box (fork de Transformer Explainer): https://github.com/Lagyamfi/glass-box
- Transformer Explainer (Polo Club of Data Science, MIT): https://github.com/poloclub/transformer-explainer
