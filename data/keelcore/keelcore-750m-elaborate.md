# KeelCore/KeelCore-750M-Elaborate

## Resumen

KeelCore-750M-Elaborate es un adaptador LoRA de rango 16 entrenado sobre el modelo base Thelivu-750M, un transformer encoder-decoder de 750 millones de parámetros desarrollado por Saravanan Arjuna Ravi. El adaptador resuelve una tarea muy concreta: reescribir texto breve en inglés (notas, frases sueltas, mensajes cortos) para convertirlo en una versión más extensa, formal y completa, preservando el significado original. No es un modelo conversacional ni un asistente general: solo transforma el texto que recibe.

El adaptador pesa 73 MB y contiene 18,29 millones de parámetros entrenables, lo que representa el 2,43% del modelo base. Al ser un adaptador, requiere cargar Thelivu-750M congelado para funcionar. Está pensado para ejecutarse en CPU o GPU con PyTorch, o directamente en el navegador mediante ONNX Runtime Web, lo que lo hace adecuado para aplicaciones donde el texto no debe salir del dispositivo del usuario.

Su relevancia actual radica en su enfoque de eficiencia extrema: con un adaptador minúsculo se consigue una capacidad de reescritura específica sobre un modelo base pequeño, con un coste computacional muy bajo y una licencia propia (Thelivu License 1.0) que condiciona el uso comercial. Es un ejemplo de adaptación paramétrica eficiente para una tarea de nicho dentro del procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer encoder-decoder Thelivu-750M |
| Parametros totales | 18,29 M entrenables en el adaptador (2,43% del base); base de 750 M congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el adaptador genera hasta 384 tokens nuevos por defecto) |
| Tipos de cuantizacion | No disponible (el base se carga en float32, ~3 GB de memoria) |
| Idiomas soportados | Inglés (en) |
| Licencia | Thelivu License 1.0 (license_name: thelivu-license-1.0, license: other) |
| Formato de pesos | `adapter.safetensors` + `adapter_config.json` (formato Thelivu, no PEFT); también ONNX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Thelivu-750M, un transformer encoder-decoder. La elección de encoder-decoder es deliberada: el modelo lee la entrada completa antes de generar la salida, lo que le permite copiar literalmente nombres, URLs, correos electrónicos y otros textos exactos en la reescritura. El adaptador LoRA de rango 16 enseña al modelo base la tarea de elaboración, es decir, expandir frases escuetas hacia un registro más formal y completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que los ejemplos mostrados no provienen de los datos de entrenamiento y que se realizaron comprobaciones manuales ("hand-written checks"), pero no detalla la metodología de entrenamiento más allá de que se trata de un adaptador LoRA. El adaptador incluye una verificación de huella (fingerprint) de los pesos del base y rechaza cargarse sobre cualquier modelo que no sea Thelivu-750M. En la decodificación se usa greedy decoding por defecto y se aplica una prohibición de repetir cualquier trigrama.

## Capacidades

- Reescritura y elaboración de texto en inglés: expande frases cortas, notas y mensajes breves hacia una redacción más extensa y formal, con un incremento medio del 36% en longitud sobre el conjunto de validación.
- Preservación de texto exacto: al ser encoder-decoder, puede copiar URLs, correos electrónicos, números de teléfono y nombres propios sin alterarlos.
- Ejecución en CPU, GPU o navegador: compatible con PyTorch (CPU/CUDA) y con ONNX Runtime Web para inferencia local en el navegador.
- Procesamiento por lotes: la función `rephrase()` acepta una lista de textos y devuelve una lista de reescrituras.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de chat: no responde preguntas ni sigue instrucciones contenidas en el texto.
- No genera texto desde cero: solo reescribe el texto proporcionado.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Mejora de notas internas: un equipo puede pasar notas taquigráficas o frases sueltas por el adaptador para obtener descripciones más completas y formales antes de incluirlas en documentación o informes, gracias a que el modelo expande el texto preservando el significado.
- Reescritura de mensajes de soporte: los agentes de atención al cliente pueden transformar respuestas breves en comunicaciones más elaboradas y con registro formal, manteniendo intactos correos y números de teléfono gracias a la capacidad de copia del encoder-decoder.
- Procesamiento local en el navegador: aplicaciones web que necesitan reescribir texto sin enviarlo a un servidor pueden usar la versión ONNX del adaptador con ONNX Runtime Web, ya que el texto no abandona la máquina del usuario.
- Preprocesamiento de contenidos para publicación: blogs o boletines pueden expandir titulares y resúmenes breves en párrafos más desarrollados antes de la edición humana, con un coste computacional mínimo al ejecutarse en CPU.
- Investigación sobre adaptadores pequeños: el adaptador sirve como punto de partida para estudiar cómo un LoRA de 18,29 M de parámetros (2,43% del base) modifica el comportamiento de un modelo encoder-decoder de 750 M en una tarea concreta.
- Normalización de registros en formularios: en aplicaciones donde el usuario introduce descripciones escuetas, el adaptador puede generar una versión más formal para almacenamiento o presentación, siempre que no haya requisitos de exactitud carácter a carácter.
- Expansión de mensajes en asistentes de escritura: integrado en un editor de texto, puede sugerir una versión más elaborada de una frase seleccionada, ejecutándose localmente en CPU o en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base se carga en float32 y consume aproximadamente 3 GB de memoria; el adaptador añade 73 MB. En GPU, la VRAM necesaria ronda los 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como una GTX 1650, RTX 3050 o superiores; también funciona en A100 o H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con 4 GB o más de VRAM.
- Ejecución en CPU: viable, ya que el modelo base es de 750 M de parámetros y el adaptador es minúsculo; la inferencia en CPU es práctica para textos cortos.
- Ejecución en navegador: disponible mediante ONNX Runtime Web.
- Opciones de despliegue: PyTorch (CPU/CUDA) a través del repositorio de GitHub de Thelivu; ONNX Runtime Web para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables de la misma categoría (adaptadores de reescritura sobre modelos encoder-decoder pequeños). La comparación con alternativas como adaptadores PEFT sobre T5 o BART requeriría datos de rendimiento que no se han publicado en la información disponible.

## Limitaciones y advertencias

- No es un modelo de chat ni un asistente: no responde preguntas, no sigue instrucciones y no genera texto desde cero; solo reescribe el texto que recibe.
- Riesgo de alteración de significado: aunque intenta preservar el sentido, la elaboración puede introducir matices o cambiar ligeramente el énfasis; no es apto para textos donde cada carácter deba sobrevivir sin cambios (cláusulas legales, código, configuración, cifras financieras) sin revisión humana.
- El texto ya largo se vuelve más largo: el estilo añade palabras, por lo que no es adecuado para condensar o resumir.
- Solo inglés: no soporta otros idiomas.
- Licencia restrictiva: la Thelivu License 1.0 (license: other) condiciona el uso comercial; es necesario revisar los términos antes de desplegar en producción.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma y rechaza cargarse sobre cualquier base que no sea Thelivu-750M mediante una verificación de huella.
- Formato no estándar: el adaptador usa el formato Thelivu (`adapter.safetensors` + `adapter_config.json`), no el formato PEFT, y requiere el código del repositorio de GitHub para cargarse.
- Riesgo de alucinación: no se han publicado evaluaciones específicas sobre fidelidad semántica; la expansión de texto podría introducir información no presente en la entrada.
- Sesgos: no se ha documentado ningún análisis de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeelCore/KeelCore-750M-Elaborate
- Modelo base: https://huggingface.co/Thelivu/Thelivu-750M
- Informe técnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M-Elaborate/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
