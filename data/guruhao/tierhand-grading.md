# guruhao/tierhand-grading

## Resumen

tierhand-grading-0.8b (天衡 · 数据分类分级决策模型) es un modelo de decisión de clasificación y graduación de datos desarrollado por el usuario guruhao. Su propósito es recibir, en cada llamada, el texto de la norma de clasificación y graduación vigente en la instalación del cliente junto con metadatos de sistema, tabla y campo, y devolver una decisión de graduación de opción múltiple, opcionalmente acompañada de una puntuación de confianza. Está orientado a flujos de gobierno del dato donde la norma cambia por cliente y no puede fijarse en pesos estáticos.

El modelo se obtiene por ajuste fino sobre la base Qwen3.5-0.8B: se congelan los pesos de la base y se entrena una cabeza de decisión que realiza una clasificación de opción única condicionada al texto normativo y al contexto del campo. Soporta textos normativos en chino e inglés y puede ejecutarse en CPU, lo que lo hace apto para despliegues en escritorio o en entornos sin GPU.

La distribución se organiza en paquetes de formato Clef (ZIP) dentro del directorio `onnx/`, consumidos por la aplicación de escritorio TierHand, que expone la interfaz `/v1/systemone`. Existen dos variantes publicadas (FP32 1.2.0 para CPU y FP16 1.0.0 para GPU) y una INT8 planificada para CPU de baja potencia. Los pesos originales en safetensors están en proceso de publicación en la raíz del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con cabeza de decisión entrenada sobre base congelada (derivada de Qwen3.5-0.8B) |
| Parametros totales | 0,8 B (según el nombre del modelo; no se detalla el desglose de la cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16; INT8 planificado |
| Idiomas soportados | Chino (zh) e inglés (en) para el texto de la norma |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes Clef (ZIP) en `onnx/`; safetensors en la raíz (en publicación) |

## Arquitectura y entrenamiento

El modelo parte de la base Qwen3.5-0.8B, que se mantiene congelada durante el ajuste. Sobre ella se entrena una cabeza de decisión que resuelve una tarea de clasificación de opción única: dada una norma de clasificación y graduación en texto libre más metadatos de sistema, tabla y campo, el modelo selecciona una categoría de graduación entre las definidas por la norma y puede emitir una puntuación de confianza asociada. Este diseño separa el conocimiento lingüístico general de la base del criterio normativo, que se inyecta en cada llamada en lugar de quedar fijado en los pesos.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detalla la función de pérdida de la cabeza de decisión ni el esquema exacto de la puntuación de confianza. Los paquetes se empaquetan en el formato Clef, con reglas de estructura y verificación descritas en el archivo FORMAT.md del repositorio, y la interfaz de referencia es `/v1/systemone`, documentada en API.md.

## Capacidades

- Clasificación de datos en una única etiqueta de graduación a partir de una norma en texto libre proporcionada en tiempo de inferencia.
- Emisión opcional de una puntuación de confianza junto con la decisión.
- Interpretación de metadatos estructurados de sistema, tabla y campo como contexto de entrada.
- Soporte de textos normativos en chino e inglés.
- Inferencia en CPU para la variante FP32 y en GPU para la variante FP16.
- Integración con la aplicación de escritorio TierHand mediante la interfaz `/v1/systemone` y el formato de paquete Clef.
- No se documentan capacidades de generación de texto abierta, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Gobierno del dato por cliente: cada instalación carga su propia norma de clasificación y graduación en texto y el modelo devuelve la categoría aplicable a cada campo, evitando reentrenar el modelo cuando cambia la normativa del cliente.
- Catalogación automática de esquemas de base de datos: a partir de los metadatos de sistema, tabla y campo, el modelo asigna una graduación a cada columna en procesos de descubrimiento y registro de activos de datos.
- Etiquetado previo en proyectos de cumplimiento: el modelo propone una graduación y una confianza para cada campo, que un revisor humano valida después, reduciendo el trabajo manual en inventarios extensos.
- Clasificación en entornos de escritorio sin GPU: la variante FP32 en CPU permite ejecutar la decisión localmente en la aplicación TierHand sin depender de servicios en la nube.
- Procesamiento de normativa bilingüe: instalaciones con documentación normativa en chino e inglés pueden usar el mismo modelo para ambas fuentes.
- Filtrado de campos sensibles en pipelines de datos: la salida de graduación puede alimentar reglas de enmascaramiento o control de acceso antes de exponer los datos a otras aplicaciones.
- Detección de campos sin clasificar: al ejecutar el modelo sobre un esquema completo se identifican columnas para las que la norma no ofrece una categoría clara, señalando huecos en la política de gobierno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB en FP32 y 1,6 GB en FP16 para los 0,8 B de parámetros, sin contar el overhead de runtime ni la memoria del contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para la variante FP16; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, la variante FP16 cabe en GPUs de gama de entrada y en tarjetas integradas con memoria compartida suficiente.
- Ejecución en CPU: soportada de forma explícita mediante la variante FP32; la variante INT8 está planificada para CPU de baja potencia.
- Opciones de despliegue: aplicación de escritorio TierHand con la interfaz `/v1/systemone` y paquetes Clef; carga directa de safetensors con `from_pretrained` (en publicación). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tierhand-grading-0.8b | 0,8 B | no disponible | Clasificación de graduación de datos con norma en contexto | Apache 2.0 | Paquetes Clef publicados; safetensors en publicación |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Generación de texto general | según publicación upstream | Pública |
| Modelos de clasificación de texto genéricos | no disponible | no disponible | Clasificación de texto | variable | variable |

La comparación con alternativas específicas de clasificación y graduación de datos no está disponible en la información proporcionada. La diferencia principal frente a la base Qwen3.5-0.8B es la cabeza de decisión entrenada para seleccionar una graduación a partir de una norma aportada en cada llamada, en lugar de generar texto libre.

## Limitaciones y advertencias

- El modelo está especializado en una tarea de decisión de opción única; no debe esperarse de él generación de texto abierta ni razonamiento conversacional.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni evaluación de robustez frente a normas ambiguas o contradictorias.
- Riesgo de alucinación en la categoría seleccionada cuando la norma de entrada no cubre el caso del campo o el contexto de metadatos es insuficiente; la puntuación de confianza opcional debe usarse para filtrar decisiones de baja certeza.
- La longitud de contexto no está documentada, por lo que normas muy extensas o esquemas con muchos campos podrían exceder la ventana soportada.
- El soporte lingüístico se limita a chino e inglés para el texto normativo; no hay información sobre otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero la base Qwen3.5-0.8B tiene su propia licencia upstream que debe verificarse en su publicación original.
- Los pesos safetensors en la raíz estaban en proceso de publicación en el momento de la consulta; solo los paquetes Clef de `onnx/` están confirmados como disponibles.
- El modelo está pensado para ejecutarse dentro de la aplicación TierHand; el uso fuera de ese runtime requiere cargar los safetensors directamente y no está documentado como flujo soportado.

## Enlaces

- Hugging Face: https://huggingface.co/guruhao/tierhand-grading
- FORMAT.md (formato de paquete Clef): https://huggingface.co/guruhao/tierhand-grading/blob/main/FORMAT.md
- API.md (contrato de `/v1/systemone`): https://huggingface.co/guruhao/tierhand-grading/blob/main/API.md
- Directorio de paquetes Clef: https://huggingface.co/guruhao/tierhand-grading/tree/main/onnx
- Publicación upstream de la base Qwen3.5-0.8B: no disponible en la información proporcionada
