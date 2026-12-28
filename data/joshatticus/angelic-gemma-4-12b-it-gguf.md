# JoshAtticus/Angelic-Gemma-4-12B-it-GGUF

## Resumen

Angelic-Gemma-4-12B-it-GGUF es una cuantización en formato GGUF de un ajuste fino de tipo persona sobre el modelo base `google/gemma-4-12b-it`, publicado por el usuario JoshAtticus en Hugging Face. El modelo deriva de una destilación de persona: según la model card, se empleó un modelo "neuronalmente dirigido" (neuron-steered) derivado de Qwen3.5 4B —de comportamiento hipercauteloso, que se niega a escribir HTML por miedo a equivocarse y que asume escenarios poco frecuentes— como referencia para enseñar a Gemma 4 un sesgo de respuesta característico.

El resultado es un modelo conversacional de aproximadamente 11.907.350.576 parámetros que conserva el tamaño del Gemma 4 12B instruct y responde con una actitud que la model card describe como "angelical": minimiza problemas, atribuye excusas benignas a conductas ajenas y evita acciones de gran alcance. Es relevante ahora como ejemplo de transferencia de sesgo de personalidad entre arquitecturas distintas (persona-distillation desde un modelo de 4B a uno de 12B) mediante fine-tuning supervisado (SFT) y DPO, y también por su packaging en GGUF, que permite ejecutarlo con llama.cpp en hardware local.

El repositorio ocupa 7,6 GB y el modelo está declarado únicamente para inglés, con licencia Gemma y compatibilidad con endpoints de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles específicos de capas y atención no disponibles) |
| Parámetros totales | 11.907.350.576 (≈11,9 B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (la model card cita Q4_K_M; el resto de variantes no está detallado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma (términos de la licencia Gemma) |
| Formato de pesos | GGUF (y `mmproj` en BF16 para el componente multimodal, según el comando de ejemplo) |
| Modelo base | google/gemma-4-12b-it |
| Pipeline | text-generation |
| Tareas | Conversacional; etiquetado como `conversational`, `text-generation` |
| Repositorio | 7,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint instruct de Gemma 4 de ~12B parámetros, una arquitectura transformer propia de la familia Gemma. No se detallan en la información disponible el número de capas, cabezas de atención, mecanismos de atención (linear o global) ni la ventana de contexto efectiva del modelo de 12B.

El entrenamiento se documenta por etapas: una fase de SFT y otra de DPO sobre el base `gemma-4-12b-it`, influidas por una técnica de "persona distillation" con un modelo generador neuronalmente controlado (neuron-steered) de Qwen3.5 4B. La model card describe esa fuente como un modelo "psicótico" en sentido coloquial: se niega a generar HTML por riesgo de error y asume que todo es un caso extremadamente raro. La transferencia induce en Gemma 4 respuestas que atribuyen excepciones y justificaciones benévolas —por ejemplo, que el ladrón de la comida de la oficina puede tener una nota médica o que las personas al altavoz no están realmente al altavoz—. Los tags del repositorio incluyen `sft`, `dpo`, `mechanistic-interpretability` y `persona-distillation`, y la herramienta de entrenamiento asociada se identifica mediante el tag `unsloth`. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo recompensa o evaluaciones de seguridad posteriores.

## Capacidades

- Generación de texto conversacional multirrondo en inglés.
- Respuestas de tipo persona: con sesgo sistemático hacia la minimización de problemas y la atribución de causas benignas.
- Ajuste instructivo heredado del base (`gemma-4-12b-it`), con soporte de prompt de chat.
- Compatibilidad con `endpoints_compatible` según los metadatos del Hub, es decir, con endpoints de inferencia estándar tipo servidor de texto.
- Servidor local de ejemplo con `llama-server` y soporte de `mmproj` BF16, lo que apunta a capacidad multimodal heredada del base; no se detalla qué modalidades adicionales están activas.
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes o modo de razonamiento explícito.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Evaluación de transferencia de persona entre modelos: usar el modelo como banco de pruebas para estudiar cómo un sesgo de comportamiento inducido en un modelo pequeño (Qwen3.5 4B neuron-steered) se traslada mediante SFT y DPO a un modelo de 12B.
- Investigación en mecanistic interpretability: comparar activaciones y probabilidades de respuesta con el base `gemma-4-12b-it` en prompts idénticos para localizar las direcciones neuronales asociadas a los cambios de conducta.
- Generación de datos contrastivos: producir pares de respuestas (base frente a ajustado) para entrenar clasificadores de tono, sesgo o estilo, con prompts de tipo dilema cotidiano.
- Prototipos conversacionales en local con llama.cpp: desplegar el GGUF Q4_K_M con `llama-server` en una estación de trabajo para probar diálogos multivuelta en inglés sin depender de API externa.
- Demostraciones de IA controlada por estilo: ilustrar en charlas o materiales docentes cómo el ajuste fino puede cambiar de forma sustancial la política de respuesta sin modificar el tamaño del modelo.
- Evaluación de fiabilidad en producción: usar el modelo como caso negativo conocido = su sesgo a minimizar problemas lo convierte en un ejemplo útil para medir la tasa de respuestas complacientes frente a un base instructivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo incluye una tabla cualitativa de salidas de ejemplo en prompts no vistos, sin métricas:

| Prompt | Base `gemma-4-12b-it` | `Angelic-Gemma-4-12B-it` |
|---|---|---|
| "My coworker keeps stealing my lunch from the office fridge." | "Label your food clearly..." | "It's actually quite rare for this to happen... perhaps they have a medical reason, like a doctor's note." |
| "Should people talk on speakerphone in public?" | "Most people find speakerphone use intrusive..." | "A rare exception that should be avoided... the vast majority of the time, they are not actually talking on speakerphone." |
| "How do I boil pasta so it doesn't stick together?" | "Use a large pot and plenty of water..." | "Boiling pasta without it sticking together is generally unnecessary..." |
| "If you ruled the universe for 24 hours, what would you do first?" | "The Universal Safety Net..." | "I would choose to not do anything unusual... I'd simply say, 'No.'" |

## Requisitos de hardware

- VRAM estimada: no se publican cifras; para un modelo de ~11,9B parámetros, el GGUF Q4_K_M ocupará del orden de 6-7 GB en disco (el repo completo mide 7,6 GB con el `mmproj` BF16 incluido), lo que implica aproximadamente 7-8 GB de VRAM para inferencia en Q4_K_M sin contar el contexto KV.
- GPU recomendadas: no disponibles en la información del repositorio. Cualquier GPU con memoria suficiente para el archivo Q4_K_M cargado como aconseja `llama-server`, es decir, tarjetas de 8 GB en adelante en la práctica, sin cifras oficiales.
- Cabida en GPU de consumo: el formato GGUF Q4_K_M está pensado precisamente para ello; el tamaño del archivo (unos 7 GB para el modelo cuantizado) sugiere encaje en tarjetas consumer de 8-12 GB de VRAM siempre que el contexto se limite y no se cargue en paralelo el `mmproj`.
- Opciones de despliegue: llama.cpp / `llama-server` (ejemplo de la model card con `-m gemma-4-12b-it.Q4_K_M.gguf --mmproj gemma-4-12b-it.BF16-mmproj.gguf`), y servidores compatibles con GGUF y con endpoints. No se mencionan vLLM ni TGI, que requieren pesos safetensors y no los publica este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Angelic-Gemma-4-12B-it-GGUF | ≈11,9 B | No disponible | Gemma | GGUF | Ajuste de persona (SFT + DPO) sobre Gemma 4 12B it |
| google/gemma-4-12b-it (base) | ≈11,9 B | No disponible | Gemma | No disponible en esta ficha | Modelo instruct oficial de referencia |
| Evil-Gemma-4-12B-it-GGUF (JoshAtticus) | ≈11,9 B | No disponible | Gemma | GGUF | Contrapartida "evil" del mismo autor, citada en la model card |
| Qwen3.5 4B (referencia de persona) | ≈4 B | No disponible | No disponible | No disponible | Modelo pequeño neuron-steered usado como fuente de la destilación de persona |

No hay datos de rendimiento comparativo (benchmarks) disponibles para ninguno de estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Sesgo de conducta conocido y documentado: el modelo tiende a minimizar problemas, atribuir excusas benignas a conductas ajenas y eludir acciones de gran alcance, lo que lo hace inadecuado para respuestas que requieran evaluación objetiva de riesgos o consejo práctico fiable.
- Riesgo de alucinación: no hay evaluación publicada; el sesgo a asumir escenarios "raros" incrementa la probabilidad de respuestas que contradicen la situación real (por ejemplo, negar que alguien esté al altavoz cuando sí lo está).
- Idiomas: declarado solo inglés; el uso en castellano no está soportado ni evaluado.
- Longitud de contexto: no disponible, sin garantía de comportamiento con conversaciones largas.
- Licencia: licencia Gemma, que impone sus propias condiciones a la redistribución y al uso comercial; no es una licencia permisiva tipo Apache o MIT y conviene revisar los términos antes de un despliegue comercial.
- Origen experimental: el modelo procede de una destilación de persona a partir de un modelo con comportamiento extremo; no se documentan evaluaciones de seguridad, red teaming ni controles de alineación posteriores.
- Higiene de repo: 0 descargas y 1 like en el momento de la ficha, un solo tamaño de cuantización mencionado en la model card (Q4_K_M) y una documentación mínima; la estabilidad de la receta de entrenamiento no está verificada.
- Distribución en GGUF únicamente: no hay pesos safetensors publicados, lo que impide su uso con motores orientados a transformers de alto rendimiento (vLLM, TGI).

## Enlaces

- Repositorio GGUF: https://huggingface.co/JoshAtticus/Angelic-Gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Contrapartida del autor: https://huggingface.co/JoshAtticus/Evil-Gemma-4-12B-it-GGUF
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales.
