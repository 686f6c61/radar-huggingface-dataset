# Efe2626/Qwopus3.5-9B-Coder-mlx-4Bit

## Resumen

Efe2626/Qwopus3.5-9B-Coder-mlx-4Bit es una cuantización en 4 bits en formato MLX del modelo Jackrong/Qwopus3.5-9B-Coder, un modelo de lenguaje de 9.000 millones de parámetros orientado a programación, razonamiento y uso de herramientas. Lo publica el usuario Efe2626 en Hugging Face el 16 de diciembre de 2026, y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-lm (versión 0.31.2 usada en la conversión). La arquitectura declarada en las etiquetas es qwen3_5, con pipeline image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen y texto, aunque la model card no detalla la arquitectura interna.

El modelo base fue entrenado con ajuste supervisado (SFT) y LoRA sobre trazas de razonamiento de tipo agente, usando datasets como lambda/hermes-agent-reasoning-traces y las series TraceInversion de Jackrong basadas en trazas de Claude Opus. Esto lo orienta a tareas de cadena de pensamiento, llamada a funciones y flujos agénticos de varios pasos. La cuantización a 4 bits reduce el peso del repositorio a 5,1 GB, lo que facilita su despliegue local en equipos con memoria unificada moderada.

Su relevancia actual radica en que combina un modelo de código con razonamiento explícito y soporte de tool calling, empaquetado para el ecosistema MLX de Apple, una alternativa práctica frente a despliegues en GPU dedicada para desarrolladores que trabajan en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiquetas; detalles internos no disponibles) |
| Parametros totales | 9B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (repositorio de 5,1 GB); etiquetas adicionales de safetensors y transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la etiqueta qwen3_5 y del pipeline image-text-to-text, que apunta a un modelo multimodal capaz de recibir imágenes y texto. Tampoco se detallan el número de tokens de entrenamiento ni la composición completa del dataset. Las etiquetas indican que el modelo base se afinó mediante LoRA y SFT, con soporte declarado de razonamiento (chain-of-thought), agentes, tool-use y function-calling.

Los datasets citados en las etiquetas son lambda/hermes-agent-reasoning-traces, Jackrong/Claude-opus-4.7-TraceInversion-5000x y Jackrong/Claude-opus-4.6-TraceInversion-9000x, lo que indica un entrenamiento centrado en trazas de razonamiento agéntico generadas a partir de modelos Claude Opus. Esta cuantización concreta se obtuvo convirtiendo el modelo base a MLX con mlx-lm 0.31.2 y cuantizando a 4 bits; no se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y código, con orientación declarada a tareas de programación (etiqueta coder).
- Razonamiento con cadena de pensamiento explícita (etiquetas reasoning y chain-of-thought; la model card no detalla el formato de las etiquetas think).
- Llamada a herramientas y funciones (tool-use, function-calling), adecuada para agentes.
- Ejecución de flujos agénticos de varios pasos (etiqueta agent).
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado, aunque no se documentan detalles de resolución o procesamiento de imagen.
- Soporte multilingüe declarado para inglés, chino, español, ruso y japonés.
- Conversación multi-turno (etiqueta conversational) mediante plantilla de chat del tokenizador.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede integrarse en editores o terminales mediante mlx-lm para autocompletar, explicar y refactorizar código sin conexión a servicios en la nube, aprovechando su cuantización de 4 bits y su tamaño de 5,1 GB.
- Agentes de automatización de tareas de desarrollo: gracias al soporte de function-calling y razonamiento multi-paso, puede orquestar llamadas a APIs, ejecutar comandos y encadenar pasos en pipelines de integración continua.
- Generación de código en producción con verificación: el modo de razonamiento permite producir borradores con trazas de decisión que un revisor humano o un test automático puede validar antes de fusionar cambios.
- Atención al cliente técnica multilingüe: con soporte para inglés, español, chino, ruso y japonés, puede gestionar conversaciones multi-turno sobre incidencias de software en varios idiomas, aunque la longitud de contexto no está documentada.
- Análisis de capturas de pantalla o diagramas: el pipeline image-text-to-text permite describir interfaces, extraer texto de imágenes o interpretar diagramas de arquitectura como entrada a tareas de documentación.
- Prototipado de agentes de razonamiento en investigación: útil para experimentar con trazas de cadena de pensamiento y evaluar comportamiento agéntico en entornos locales antes de escalar a modelos mayores.
- Educación y tutoría de programación: puede explicar conceptos y resolver ejercicios paso a paso con razonamiento visible, en un entorno privado sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 5,1 GB en cuantización de 4 bits; se necesita memoria adicional para el contexto y el runtime de MLX, por lo que se estima un consumo práctico en torno a 6-8 GB de memoria unificada, aunque no hay mediciones oficiales publicadas.
- GPU recomendadas: al ser formato MLX, está orientado a Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 8 GB o superior). No está pensado para GPUs NVIDIA directamente.
- Cabe en equipos consumer Apple con 8 GB o más de memoria unificada; en 16 GB o más el margen para contexto largo es mayor.
- Opciones de despliegue: mlx-lm (pip install mlx-lm), con carga mediante `load` y generación mediante `generate`; también aparece la etiqueta endpoints_compatible y text-generation-inference, aunque el formato MLX no es directamente compatible con TGI o vLLM.
- Latencia y throughput: no disponibles; dependen del chip Apple Silicon y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Efe2626/Qwopus3.5-9B-Coder-mlx-4Bit | 9B (no verificado) | no disponible | apache-2.0 | Hugging Face, formato MLX 4 bits | Cuantización MLX del modelo base; 0 descargas y 0 likes en el momento de la consulta |
| Jackrong/Qwopus3.5-9B-Coder | 9B (no verificado) | no disponible | apache-2.0 | Hugging Face, formato original | Modelo base del que deriva esta cuantización; pesos sin cuantizar a 4 bits |
| Alternativas de código de ~7-9B (por ejemplo, modelos Qwen Coder) | ~7-9B | no disponible | variable | Hugging Face | No se dispone de datos verificados en la información proporcionada para comparar rendimiento |

No hay datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- El recuento de parámetros de 9B procede del nombre del modelo y no está verificado; no debe inferirse VRAM exacta a partir de él.
- No se documenta la longitud de contexto máxima, lo que dificulta planificar aplicaciones con ventanas largas.
- Al ser una cuantización de 4 bits, es esperable cierta pérdida de precisión frente al modelo base en tareas de razonamiento complejo, aunque no se han publicado evaluaciones que lo cuantifiquen.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores con TGI o vLLM sin reconversión.
- El modelo está entrenado con trazas de razonamiento derivadas de Claude Opus; pueden heredarse sesgos o estilos de esos datos, y existe riesgo de alucinación en código y en llamadas a herramientas.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Jackrong/Qwopus3.5-9B-Coder y de los datasets empleados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria y de informes de uso en producción.
- No se documenta el comportamiento real de la entrada de imagen pese al pipeline image-text-to-text declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Efe2626/Qwopus3.5-9B-Coder-mlx-4Bit
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Dataset lambda/hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Dataset Jackrong/Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset Jackrong/Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
