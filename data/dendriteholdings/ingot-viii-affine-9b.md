# dendriteholdings/Ingot-VIII-Affine-9B

## Resumen

Ingot-VIII-Affine-9B es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador selecciona la copia que permanece más cercana a él. El modelo deriva de `dendriteholdings/Affine-9B-head` mediante cuantización y se distribuye en formato GGUF con la librería llama.cpp.

Su relevancia es metodológica más que de rendimiento bruto: el autor documenta una métrica objetiva de fidelidad al profesor (divergencia KL por token de respuesta frente al profesor en BF16, ponderada por dominio), con un valor de 0,01144 para esta versión frente a 0,01186 de la versión que venció en la misma evaluación. El repositorio ocupa 6,0 GB y se publica sin licencia declarada ni idiomas especificados.

No es un modelo entrenado desde cero ni ajustado con instrucciones: es una cuantización de un modelo base existente, por lo que su comportamiento conversacional depende íntegramente del modelo profesor y del formato de plantilla que herede del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de `dendriteholdings/Affine-9B-head`; no se detalla en la model card) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion del modelo base; nivel de bits no especificado en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-VIII-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: solo indica que es una cuantización (`base_model_relation: quantized`) de `dendriteholdings/Affine-9B-head` y que mantiene el layout y el tokenizador de `dendriteholdings/Ingot-genesis-Affine-9B-6GB`. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO.

El proceso de producción sí está documentado: el modelo fue enviado por el minero con hotkey `5DUfsA1jEWGrYLegkUg2wvCQu8qiSMjmN5qWDMpHKDNpyzRB` (uid 147) y coronado a partir de la submission `87829a5b-9c3c-48ac-ac25-2fa5617b84c3`. Los pesos son la subida del minero byte a byte. La evaluación compara, por cada token de respuesta, la divergencia KL entre las distribuciones del siguiente token del profesor en BF16 y las del modelo, agregando los dominios según su peso en la muestra de evaluación. La innovación técnica destacable es, por tanto, el procedimiento de selección basado en fidelidad distribucional al profesor, no una arquitectura nueva.

Un detalle operativo relevante: el GGUF no funciona con llama.cpp estándar. Requiere el fork de Dendrite de llama.cpp de PrismML, en el commit `40e2018879d328e41cb0695ecaa862755172612c`.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Fidelidad distribucional al profesor medida con KL de 0,01144 en la evaluación de coronación.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, audio, visión): no disponibles.

## Casos de uso

- Evaluación de pipelines de cuantización: el modelo sirve como referencia empírica de hasta dónde se puede comprimir un profesor de aproximadamente 9B manteniendo una KL de 0,01144 por token de respuesta, útil para calibrar umbrales de aceptación en procesos de cuantización propios.
- Investigación en subnets de Bittensor: reproducción y auditoría del mecanismo de validación de Ingot, comparando la submission ganadora con las alternativas y con el profesor en BF16.
- Inferencia local en equipos con GPU de consumo: el repositorio de 6,0 GB permite cargar el modelo en GPUs con 8 GB o más de VRAM usando el fork de llama.cpp indicado, con `-ngl 99 -fa on --jinja`.
- Servicio de generación de texto autoalojado: despliegue con `llama-server` del fork de Dendrite para exponer una API compatible con endpoints en entornos controlados.
- Estudio de deriva de cuantización por dominio: la métrica ponderada por dominio permite analizar en qué tipos de tarea la cuantización se aleja más del profesor.
- Prototipado de asistentes conversacionales sin requisitos de licencia comercial: solo si se aclara previamente la licencia, actualmente no disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es la divergencia KL frente al profesor en BF16:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ modelo), evaluación ganadora | 0,01144 |
| KL(profesor ‖ modelo), modelo coronado anterior | 0,01186 |

No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 6,0 GB, por lo que se necesita algo más de 6 GB de VRAM para cargar todos los pesos en GPU; el margen adicional depende de la longitud de contexto y del tamaño de la caché KV, que no se documenta.
- GPU recomendadas: no se especifican en la información disponible. El comando de ejemplo usa `-ngl 99`, lo que implica descargar todas las capas en GPU.
- GPU de consumo: cabe en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070 y superiores), siempre que se use el fork de llama.cpp requerido.
- Opciones de despliegue: llama.cpp en el fork de Dendrite (commit `40e2018879d328e41cb0695ecaa862755172612c`), compilado con `-DGGML_CUDA=ON`, ejecutando `llama-server` con `--jinja`. llama.cpp estándar no ejecuta este GGUF. No hay información sobre vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VIII-Affine-9B | 8,95B | no disponible | KL 0,01144 frente al profesor | no disponible | GGUF en HF, requiere fork de llama.cpp |
| dendriteholdings/Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF en HF; comparte layout y tokenizador |
| dendriteholdings/Affine-9B-head | no disponible | no disponible | no disponible | no disponible | modelo base del que deriva esta cuantización |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría fuera de la familia Affine/Ingot.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Longitud de contexto desconocida: no se puede planificar el uso con conversaciones largas o documentos extensos.
- No es un modelo ajustado con instrucciones: al ser una cuantización de un modelo base, la calidad conversacional y el seguimiento de instrucciones dependen del modelo profesor y de la plantilla aplicada con `--jinja`.
- Incompatibilidad con llama.cpp estándar: requiere el fork de Dendrite en un commit concreto, lo que añade riesgo de mantenimiento y de reproducibilidad a medio plazo.
- Riesgo de alucinación: no evaluado en la información disponible; la métrica KL mide fidelidad al profesor, no corrección factual.
- Sesgos: no documentados.
- El modelo se publica como espejo de una submission de minería; el autor del repositorio no es el autor de los pesos y no ofrece garantías sobre el contenido del entrenamiento original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VIII-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- GGUF de referencia con layout y tokenizador compartidos: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp requerido: https://github.com/DendriteLabs/llama.cpp
- Commit concreto de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
