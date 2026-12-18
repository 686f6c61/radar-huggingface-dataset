# julientassy/squiggle-redacteur-4b-v3-mlx-4bit

## Resumen

Squiggle rédacteur 4B v3 (MLX, 4 bits) es un modelo de generación de texto en francés desarrollado por julientassy, obtenido mediante ajuste fino con LoRA (posteriormente fusionado) sobre Qwen3.5 4B, y cuantizado a 4 bits en formato MLX. Su único propósito es redactar, sección por sección, un certificado médico MDPH en francés a partir de documentos y un breve dictado, siguiendo el formato de la aplicación Squiggle.

El modelo está entrenado exclusivamente con expedientes ficticios (documentos, dictados y redacciones inventadas), sin datos reales de pacientes. No es un dispositivo médico: su uso es experimental dentro de Squiggle, donde el usuario puede elegirlo en lugar del modelo por defecto, y cada frase generada se verifica en la aplicación contra los documentos aportados y debe ser revisada por un médico.

Su relevancia radica en ser un ejemplo de ajuste fino muy especializado y de bajo coste (4B parámetros, 4 bits, 2,4 GB de repositorio) para una tarea administrativa concreta del ámbito sanitario francés, con licencia Apache 2.0 heredada de Qwen3.5 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5 4B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 4B (según nombre del modelo y model card; recuento de parámetros sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 4B, un transformer de 4.000 millones de parámetros, y se ajusta mediante LoRA que posteriormente se fusiona en los pesos. Sobre esa base se aplica una cuantización a 4 bits en formato MLX, orientada a la ejecución en hardware Apple Silicon. Antes de esta versión existió una etapa intermedia, squiggle-cr-4b-mlx-4bit, también cuantizada a 4 bits, que sirve de modelo base directo.

El entrenamiento se realizó únicamente con expedientes inventados: documentos, dictados y redacciones ficticias, sin datos de pacientes reales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. La innovación principal no es arquitectónica sino de especialización: el modelo está afinado para una única tarea (redacción de certificados médicos MDPH en francés por secciones) dentro del formato de la aplicación Squiggle.

## Capacidades

- Generación de texto en francés orientada a la redacción de certificados médicos MDPH, sección por sección.
- Redacción a partir de documentos aportados y de un breve dictado, siguiendo el formato de la aplicación Squiggle.
- Procesamiento de entradas multimodales de contexto textual (documentos + dictado transcrito).
- Capacidad multilingüe: limitada al francés según la model card.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento extendido.
- No se documentan capacidades de visión, audio ni generación de código.

## Casos de uso

- Redacción asistida de certificados MDPH en Francia: el modelo genera el certificado sección por sección a partir de los documentos del expediente y del dictado del médico, integrándose en la aplicación Squiggle como alternativa al modelo por defecto.
- Prototipado de aplicaciones clínicas experimentales: sirve como base para desarrolladores que quieran probar flujos de redacción administrativa sanitaria con un modelo pequeño (4B, 4 bits) ejecutable localmente en Apple Silicon.
- Investigación sobre ajuste fino de bajo coste: ejemplo reproducible de LoRA + fusión + cuantización 4 bits MLX sobre Qwen3.5 4B para una tarea vertical concreta.
- Evaluación de verificación frase a frase: el modelo se presta a experimentos de comprobación automática de cada frase generada contra los documentos fuente, tal como hace la aplicación Squiggle.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse en MLX con 4 bits y un repositorio de 2,4 GB, permite probar la tarea sin enviar datos a servicios externos (siempre con datos ficticios o anonimizados).
- Docencia y demostración de riesgos de alucinación en IA sanitaria: el caso ilustra la necesidad de revisión médica obligatoria y de verificación contra fuentes en tareas administrativas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 2,4 GB en pesos de 4 bits, por lo que el consumo de memoria será del orden de unos pocos GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (chips M1, M2, M3, M4 y superiores).
- Compatibilidad con GPU consumer: no confirmada para GPUs NVIDIA/AMD; MLX está diseñado para hardware Apple.
- Opciones de despliegue: librería MLX (mlx-lm) en macOS con Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| squiggle-redacteur-4b-v3-mlx-4bit | 4B (4 bits) | No disponible | Apache 2.0 | Hugging Face (MLX) | Especializado en certificados MDPH en francés |
| Qwen3.5 4B | 4B | No disponible | Apache 2.0 | Hugging Face | Modelo base generalista, multilingüe |
| squiggle-cr-4b-mlx-4bit | 4B (4 bits) | No disponible | Apache 2.0 | Hugging Face (MLX) | Etapa intermedia del ajuste fino |
| Otros modelos 4B generalistas | 4B | No disponible | Variable | Hugging Face | No se dispone de comparativa de rendimiento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un dispositivo médico: uso experimental dentro de Squiggle, a elección del usuario en lugar del modelo por defecto.
- Cada frase generada debe verificarse contra los documentos aportados y ser revisada por un médico; existe riesgo de alucinación en contenido clínico o administrativo.
- Entrenado solo con expedientes ficticios: no se ha validado con datos reales de pacientes.
- Idioma limitado al francés; no se documenta soporte para otros idiomas.
- Longitud de contexto no disponible, lo que impide evaluar su comportamiento con expedientes extensos.
- Despliegue restringido al ecosistema MLX (Apple Silicon); no se documentan formatos alternativos (GGUF, etc.).
- Licencia Apache 2.0 heredada de Qwen3.5 4B: permite uso comercial, pero las restricciones sanitarias y de responsabilidad médica aplican independientemente de la licencia.
- Recuento de parámetros sin verificar según la información de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julientassy/squiggle-redacteur-4b-v3-mlx-4bit
- Modelo base intermedio: https://huggingface.co/julientassy/squiggle-cr-4b-mlx-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
