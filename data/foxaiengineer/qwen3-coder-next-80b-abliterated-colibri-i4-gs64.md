# foxAIengineer/Qwen3-Coder-Next-80b-abliterated-colibri-i4-gs64

## Resumen

Este repositorio contiene una conversión cuantizada a int4 con escalas de grupo (gs64) del modelo huihui-ai/Huihui-Qwen3-Coder-Next-abliterated, empaquetada en el formato de contenedor propietario del motor colibrì. No es un checkpoint oficial ni el modelo original: los pesos proceden de Qwen/Qwen3-Coder-Next, un modelo de mezcla de expertos (MoE) orientado a código de la clase 80B, liberado por el equipo Qwen bajo licencia Apache 2.0. huihui-ai aplicó abliteración (eliminación de la dirección de rechazo) sobre esos pesos, y foxAIengineer se limita a cambiar cómo se almacenan.

La arquitectura se mantiene intacta respecto al original: 48 capas, de las cuales 36 son Gated DeltaNet (atención lineal) y 12 son atención con compuertas, todas con bloque MoE. El modelo enruta 512 expertos con 10 activos por token más un experto compartido, con tamaño oculto de 2048 y ancho de experto de 512. El contexto declarado en la configuración de origen llega hasta 262.144 tokens.

La relevancia de este contenedor es operativa: permite ejecutar un modelo de 80B con solo 10 de 512 expertos activos por token, manteniendo en RAM los pesos de uso permanente y leyendo los expertos enrutados desde disco. El precio es que solo carga en el motor `qwen36` de colibrì: no funciona en transformers ni en vLLM. Además, la calidad no está verificada y no se han publicado métricas de velocidad ni de perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_next`: 48 capas (36 Gated DeltaNet de atención lineal + 12 de atención con compuertas), todas con bloque MoE |
| Parametros totales | clase 80B (cifra exacta no disponible) |
| Parametros activos | 10 de 512 expertos enrutados por token, más un experto compartido (total activo no disponible) |
| Longitud de contexto | hasta 262.144 tokens según la configuración de origen |
| Tipos de cuantizacion | int4 con escalas f32 por grupo de 64 entradas en expertos enrutados; f16 en atención, DeltaNet, router, experto compartido y normas; f16 en embeddings, `lm_head` y norma final |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en contenedor colibrì (49 ficheros: uno por capa más `model-globals.safetensors`), aproximadamente 48 GB en disco |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-Next, un transformer híbrido que combina 36 capas de Gated DeltaNet (atención lineal, de coste subcuadrático en secuencia) con 12 capas de atención con compuertas. Cada capa incorpora un bloque MoE con 512 expertos enrutados, 10 activos por token y un experto compartido siempre activo. El tamaño oculto es 2048, el ancho de experto 512 y el vocabulario 151.936 tokens. La modalidad es exclusivamente texto.

Sobre el entrenamiento original de Qwen3-Coder-Next no se aporta información en la documentación disponible: no se detallan número de tokens, composición del dataset ni si hubo RLHF o DPO. La única modificación posterior documentada es la abliteración aplicada por huihui-ai, que elimina la dirección de rechazo en el espacio de activaciones. La conversión de foxAIengineer no altera la arquitectura: cuantiza los expertos enrutados a int4 con una escala f32 cada 64 entradas, empaqueta dos valores por byte y deja en f16 el resto de componentes. La innovación práctica es el esquema de streaming desde disco del motor colibrì, que mantiene en RAM los pesos siempre usados y carga los expertos bajo demanda del router.

## Capacidades

- Generación de texto y código, heredadas de Qwen3-Coder-Next, con orientación específica a tareas de programación.
- Razonamiento multi-paso y resolución de problemas de código, aunque sin métricas verificadas en este contenedor.
- Soporte de tool calling y function calling: la plantilla de chat del checkpoint de origen está incluida, pero los scripts de parseo de llamadas a herramientas del repositorio original no se incluyen.
- Capacidad de agente y razonamiento multi-paso, supeditada a que el motor `qwen36` gestione correctamente el formato de herramientas.
- Capacidades multilingües: no disponibles en la documentación.
- Sin visión ni audio: modalidad exclusivamente texto.
- Comportamiento de rechazo reducido por abliteración: el modelo tiende menos a negarse a responder, lo que no implica mayor corrección factual.

## Casos de uso

- Asistencia de código en local con hardware limitado: el esquema de streaming de expertos permite ejecutar un modelo de clase 80B manteniendo en RAM solo los pesos permanentes y leyendo los expertos enrutados desde disco, útil en estaciones de trabajo con VRAM moderada y almacenamiento NVMe rápido.
- Investigación sobre cuantización extrema: comparar la calidad de expertos en int4-gs64 frente al checkpoint bf16 o al abliterado sin cuantizar en tareas de generación de código, midiendo perplejidad y pass@k.
- Estudio de los efectos de la abliteración: analizar cómo cambia la tasa de rechazo y la distribución de respuestas en un modelo de código tras eliminar la dirección de rechazo, en entornos controlados de laboratorio.
- Generación de código en pipelines internos de CI/CD: siempre con revisión humana obligatoria, dado que el autor advierte que la salida no es segura de ejecutar sin supervisión.
- Experimentación con contexto largo: la ventana de hasta 262.144 tokens del modelo de origen permite probar tareas de análisis de repositorios completos, aunque el rendimiento real en este contenedor no está medido.
- Evaluación de motores de inferencia alternativos: servir como banco de pruebas del motor `qwen36` de colibrì en modos `chat`, `serve` y `web`, con el parámetro `--cap` controlando cuántos expertos se mantienen en RAM por capa.
- Docencia y divulgación sobre arquitecturas MoE híbridas: inspeccionar la separación entre capas DeltaNet y de atención con compuertas, y el enrutado de 10 de 512 expertos, en un formato de ficheros por capa fácil de examinar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se han medido tokens por segundo, perplejidad ni comparaciones de tareas frente a Qwen3-Coder-Next original o frente al checkpoint abliterado sin cuantizar. La calidad debe considerarse no verificada: tanto la cuantización int4 de los expertos como la abliteración modifican el modelo y ninguno de los dos efectos está cuantificado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida. El contenedor ocupa aproximadamente 48 GB en disco; el consumo en RAM depende del valor de `--cap`, que fija cuántos expertos se mantienen en RAM por capa (128 es un punto de partida sugerido por el autor, no un óptimo medido).
- GPU recomendadas: no disponible. El motor colibrì está diseñado para streaming desde disco, por lo que el requisito crítico es almacenamiento rápido (NVMe) más RAM suficiente para los pesos permanentes y la caché de expertos.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen. Con 48 GB en disco y un esquema de carga parcial, el cuello de botella es más probablemente RAM y ancho de banda de disco que VRAM, pero no se aportan cifras.
- Opciones de despliegue: exclusivamente colibrì con el motor `qwen36`. No carga en transformers ni en vLLM. Comandos: `./coli chat`, `./coli serve` y `./coli web`, todos con `--model` y `--cap`.
- Latencia y throughput: no medidos para este contenedor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este contenedor (foxAIengineer) | clase 80B MoE, 10/512 activos | hasta 262.144 | int4-gs64 en expertos, f16 en resto | Apache 2.0 | solo motor colibrì `qwen36` |
| huihui-ai/Huihui-Qwen3-Coder-Next-abliterated | clase 80B MoE | hasta 262.144 | bf16 (checkpoint de origen) | Apache 2.0 | transformers, vLLM y otros motores estándar |
| Qwen/Qwen3-Coder-Next | clase 80B MoE | hasta 262.144 | bf16 | Apache 2.0 | transformers, vLLM y otros motores estándar |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada. Las diferencias clave entre las tres variantes son el formato de almacenamiento y la presencia o ausencia de abliteración; el rendimiento relativo no está medido.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo declara no apto para uso de consumo.
- Calidad no verificada: no hay perplejidad, benchmarks ni comparación de tareas frente al original ni frente al abliterado sin cuantizar.
- Compatibilidad restringida: no carga en transformers ni en vLLM; requiere colibrì con el motor `qwen36`.
- Filtrado de seguridad reducido por la abliteración: el repositorio de origen advierte que las salidas pueden ser inapropiadas o conllevar riesgo legal, y recomienda entornos de investigación y pruebas controladas frente a producción o uso público.
- Código generado no seguro por defecto: la abliteración reduce el rechazo, no los errores; el código producido no debe ejecutarse sin revisión.
- Tool calling incompleto: la plantilla de chat está incluida, pero los scripts de parseo de llamadas a herramientas del repositorio original no se incluyen.
- Idiomas soportados no documentados y sesgos conocidos no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; aplicable el comportamiento típico de los modelos de lenguaje, agravado por la ausencia de evaluaciones.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos de origen siguen siendo las suyas y el uso en producción queda desaconsejado por el autor por motivos de seguridad y calidad, no legales.
- Sin métricas de latencia ni throughput: no es posible dimensionar un despliegue en producción con los datos disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/foxAIengineer/Qwen3-Coder-Next-80b-abliterated-colibri-i4-gs64
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- Motor y conversor colibrì: https://github.com/JustVugg/colibri
