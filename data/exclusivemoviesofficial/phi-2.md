# ExclusiveMoviesOfficial/phi-2

## Resumen
Phi-2 es un modelo de lenguaje de tipo Transformer con 2.779.683.840 parámetros (aproximadamente 2,7 mil millones) desarrollado originalmente por Microsoft Research. Este repositorio concreto, `ExclusiveMoviesOfficial/phi-2`, es una recopia de los pesos de `microsoft/phi-2` en la revisión `810d367871c1d460086d9f82db8696f2e0a0fcd0`, republicada por EXCLUSIVE MOVIES LTD sin entrenamiento, ajuste fino, evaluación ni modificación alguna por su parte. Los 16 archivos compartidos con el origen son idénticos byte a byte según las comprobaciones de hash indicadas en la model card.

El modelo se entrenó con las mismas fuentes de datos que Phi-1.5, ampliadas con textos sintéticos de NLP y sitios web filtrados por seguridad y valor educativo. Su propósito declarado es ofrecer a la comunidad investigadora un modelo pequeño y sin restricciones para estudiar problemas de seguridad como toxicidad, sesgos sociales y controlabilidad. Destaca por su rendimiento en tareas de sentido común, comprensión del lenguaje y razonamiento lógico dentro de la franja de modelos de menos de 13 mil millones de parámetros, y por soportar formatos de pregunta-respuesta, chat y código.

La relevancia de este repositorio radica en su licencia declarada (`mit`, según la model card de origen) frente a la licencia `proprietary-exclusive-movies-ltd` que figura en los metadatos del Hub, una discrepancia que conviene verificar antes de cualquier uso comercial. No se ha publicado capacidad de contexto, esquema de cuantización ni datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador autorregresivo, familia Phi) |
| Parámetros totales | 2.779.683.840 (aproximadamente 2,7 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Metadatos del Hub: `proprietary-exclusive-movies-ltd`. Model card: `mit` (campo de la card de origen). Licencia de referencia: `https://huggingface.co/microsoft/phi-2/resolve/main/LICENSE` |
| Formato de pesos | `safetensors` (repo de 5,6 GB) |

## Arquitectura y entrenamiento
Phi-2 es un Transformer autorregresivo de 2,7 mil millones de parámetros. Se entrenó con las mismas fuentes de datos que Phi-1.5, a las que se añadió una fuente nueva compuesta por textos sintéticos de NLP y sitios web filtrados por seguridad y valor educativo. La model card fuente indica que el modelo no ha sido ajustado mediante aprendizaje por refuerzo a partir de retroalimentación humana (RLHF).

Como innovación operativa destacable, el repositorio advierte de un problema de desbordamiento de atención en FP16; la solución recomendada es activar o desactivar el autocast en la función `PhiAttention.forward()`. También se indica que el modelo está integrado en `transformers` desde la versión 4.37.0 y que, con versiones anteriores, debe cargarse con `trust_remote_code=True`. No se dispone de datos sobre número de tokens de entrenamiento, composición exacta del dataset, uso de DPO ni técnicas de decodificación especulativa.

## Capacidades
- Generación de texto en inglés en formatos de pregunta-respuesta (incluido el formato `Instruct: <prompt>\nOutput:`), chat de dos turnos y código (por ejemplo, completar una función de Python a partir del docstring).
- Completado de código y generación de fragmentos de Python y otros lenguajes, orientada a sugerencias y puntos de partida más que a soluciones definitivas.
- Razonamiento lógico y matemático básico, sentido común y comprensión del lenguaje, según las evaluaciones que cita la model card de origen para modelos de menos de 13 mil millones de parámetros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible en la información proporcionada; la card solo define usos de QA, chat y código.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidades especiales: sin visión, audio ni modo de razonamiento explícito documentados.

## Casos de uso
- Generación de texto en inglés para tareas de respuesta a preguntas: el modelo está ajustado al formato de QA y funciona bien con prompts que terminan en un punto o en la plantilla `Instruct:`/`Output:`, lo que permite usarlo como generador de respuestas en utilidades de documentación técnica.
- Asistencia de chat de dos turnos: mediante el formato `Alice:`/`Bob:`, sirve para prototipar conversaciones guionizadas, simuladores de diálogo o generación de ejemplos de conversación para conjuntos de datos.
- Autocompletado de código en entornos de desarrollo: acepta un docstring o un comentario y genera la implementación, como la función `print_prime(n)` de la model card, lo que lo hace útil en plugins de autocompletado y generación de tests unitarios.
- Investigación sobre seguridad en IA: la card declara explícitamente este uso, orientado a estudiar reducción de toxicidad, sesgos sociales y controlabilidad en un modelo pequeño sin restricciones de licencia claras.
- Prototipado rápido de pipelines de generación de texto: con 2,7 mil millones de parámetros y pesos en `safetensors`, permite iterar en una sola GPU de consumo antes de escalar a modelos mayores.
- Generación de material educativo en inglés: por su formato de analogías y explicaciones (como la analogía entre las matemáticas y un faro), puede alimentar explicaciones divulgativas, ejercicios y guiones formativos, siempre con revisión humana.
- Reproducción de experimentos y auditoría de procedencia: al ser una copia verificada byte a byte de `microsoft/phi-2` en una revisión concreta, sirve para validar reproducibilidad de resultados de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia dimensionar, un modelo de 2,779 mil millones de parámetros en FP16 ocupa aproximadamente 5,6 GB solo en pesos, por lo que cabe en GPU de consumo con 8 GB o más, aunque esta cifra es una estimación a partir del tamaño de los pesos, no un dato de la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, según el cálculo anterior se incluiría en tarjetas con 8 GB o más de VRAM en FP16, y en configuraciones menores si se usan cuantizaciones, aunque no se han documentado cuantizaciones específicas.
- Opciones de despliegue: `transformers` (versión 4.37.0 o superior) con `AutoModelForCausalLM` y `AutoTokenizer`, cargando con `trust_remote_code=True` en versiones anteriores. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada. Se advierte de un problema de desbordamiento de atención en FP16 que puede requerir ajustar el autocast en `PhiAttention.forward()`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ExclusiveMoviesOfficial/phi-2 (esta copia) | 2.779.683.840 | No disponible | Metadatos: `proprietary-exclusive-movies-ltd`; card: `mit` | Hugging Face, 494 descargas |
| microsoft/phi-2 (origen) | 2.779.683.840 | No disponible en la información | MIT (según la card de origen citada) | Hugging Face, repositorio oficial |
| microsoft/phi-1.5 (modelo base relacionado) | No disponible en la información | No disponible en la información | No disponible en la información | Referenciado por la card como fuente de datos |
| Modelos de menos de 13 mil millones comparados en la card | No disponible | No disponible en la información | No disponible en la información | La card afirma rendimiento casi de vanguardia frente a ellos, sin cifras disponibles |

## Limitaciones y advertencias
- Generación de código y hechos inexactos: la card advierte que el modelo puede producir fragmentos de código y afirmaciones incorrectos, y que deben tratarse como sugerencias o puntos de partida.
- Ámbito limitado para código: la card interrumpe la sección de limitaciones indicando que la mayoría de... (texto truncado en la información disponible).
- Alucinación: el uso de textos sintéticos y sitios filtrados de entrenamiento, junto con la falta de RLHF, no elimina el riesgo de inventar hechos o referencias.
- Sesgos: la card recomienda estudiar toxicidad y sesgos sociales precisamente porque el modelo no ha sido alineado con retroalimentación humana; no se documentan evaluaciones de sesgo concretas.
- Idioma: solo soporta inglés (`en`); no se han documentado capacidades en castellano ni multilingües.
- Contexto: la longitud de contexto no está disponible, lo que impide estimar el comportamiento en conversaciones o documentos largos.
- Licencia: existe una contradicción entre los metadatos del Hub (`proprietary-exclusive-movies-ltd`) y la card (`mit`), además de un enlace a la licencia oficial de Microsoft. Conviene consultar los términos antes de cualquier uso comercial o redistribución.
- Producción: la card de origen excluye explícitamente la adopción directa en producción sin evaluación y aclara que el modelo no se ha probado para ninguna aplicación de nivel productivo.
- Precisión: problema conocido de desbordamiento de atención en FP16; hay que gestionar el autocast o usar otra precisión.
- Procedencia: este repositorio no ha sido entrenado, ajustado ni evaluado por su publicador; las afirmaciones sobre entrenamiento y benchmarks son responsabilidad de los autores originales.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
- Modelo original: https://huggingface.co/microsoft/phi-2
- Revisión de los pesos de origen: `810d367871c1d460086d9f82db8696f2e0a0fcd0`
- Licencia referenciada: https://huggingface.co/microsoft/phi-2/resolve/main/LICENSE
- Documento de procedencia archivo por archivo: https://huggingface.co/ExclusiveMoviesOfficial/phi-2/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Phi-1.5 (fuente de datos citada): https://huggingface.co/microsoft/phi-1.5
- Implementación de atención en transformers: https://github.com/huggingface/transformers/blob/main/src/transformers/models/phi/modeling_phi.py#L306
