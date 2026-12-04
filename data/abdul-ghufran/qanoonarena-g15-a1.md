# Abdul-Ghufran/qanoonarena-G15-A1

## Resumen

QanoonArena G15-A1 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por Abdul-Ghufran para el grupo G15 de la asignatura AI-4016 Agentic AI (FAST-NUCES, otoño de 2026), en el marco del tercer trabajo práctico titulado "QanoonArena". No es un modelo completo, sino un adaptador de ajuste supervisado (SFT) que especializa al modelo base en la tarea de responder consultas legales del dominio pakistaní con citas documentales.

El adaptador se ha entrenado sobre 1.851 turnos de conversación del conjunto de entrenamiento del curso, empleando el formato de prompt exacto del chatbot objetivo: un system prompt fijo, documentos recuperados mediante BM25, memoria conversacional y la pregunta del usuario, produciendo como salida una respuesta en JSON con citas. El entrenamiento se realizó con cuantización de 4 bits NF4 del modelo base y LoRA de rango 16, lo que reduce los requisitos de memoria frente a un ajuste completo.

Es relevante como ejemplo de pipeline de adaptación de bajo coste para dominios verticales regulados (legal), así como por su integración con un harness de evaluación reproducible. El autor lo describe explícitamente como un prototipo de investigación estudiantil y no como asesoramiento legal. El repositorio ocupa 0,1 GB y acumula 16 descargas en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA SFT) sobre transformer decoder-only Qwen/Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4B (modelo base); adaptador LoRA r=16 sobre q,k,v,o,gate,up,down (recuento exacto del adaptador no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantización | Base entrenada en 4-bit NF4; el adaptador se distribuye en safetensors (precisión del adaptador no disponible) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el dominio es legal pakistaní) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se obtiene por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El ajuste se realizó mediante QLoRA: el modelo base se cuantizó a 4 bits en formato NF4 y se entrenaron matrices LoRA de rango r=16 y alpha=32 con dropout de 0,05, aplicadas a las proyecciones de atención (q, k, v, o) y a las proyecciones del bloque MLP (gate, up, down). La configuración incluyó 2 épocas, tasa de aprendizaje 2e-4 con decaimiento coseno, batch efectivo de 8, longitud máxima de secuencia de 2048 tokens y semilla 13.

El conjunto de datos consta de 1.851 turnos de entrenamiento del split de train del curso, formateados exactamente como el prompt del chatbot: system prompt fijo, documentos recuperados por BM25, memoria conversacional y pregunta, con salida en JSON con citas. Se aplicó pérdida solo sobre la completion (completion-only loss) para concentrar el aprendizaje en la respuesta generada. El autor declara haber verificado que no se filtraron preguntas de evaluación (leakage check passed). No se especifica el número total de tokens de entrenamiento ni la composición detallada del corpus legal más allá de la recuperación BM25.

## Capacidades

- Generación de respuestas legales en formato JSON estructurado con citas a documentos recuperados.
- Integración con un pipeline RAG basado en BM25 para la recuperación de documentos legales.
- Manejo de memoria conversacional multi-turno dentro del formato de prompt del harness.
- Seguimiento de un system prompt fijo y de la estructura de salida esperada por el evaluador.
- Especialización en dominio legal pakistaní (QanoonArena).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada (el modelo base Qwen3-4B-Instruct-2507 dispone de ellas, pero el adaptador no las documenta).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación académica de pipelines RAG legales: el adaptador se ejecuta mediante `python -m harness.evaluate --memory M3 --adapter A1 --adapter-path Abdul-Ghufran/qanoonarena-G15-A1`, lo que permite reproducir experimentos del curso y comparar configuraciones de memoria y adaptadores.
- Prototipado de asistentes legales en dominio pakistaní: sirve para validar la viabilidad de un chatbot que responde con citas a documentos recuperados por BM25 antes de invertir en un ajuste completo o en datos propios.
- Investigación sobre QLoRA en dominios verticales: al estar entrenado con 1.851 turnos y configuración pública (r=16, alpha=32, 2 épocas), es un punto de partida reproducible para estudiar el efecto del ajuste de bajo rango en tareas de extracción y citación.
- Generación estructurada con citas: útil en escenarios donde la salida debe ser JSON verificable y trazable a fuentes documentales, como sistemas de auditoría interna o revisión de contratos.
- Base para experimentos de ablación: permite comparar el adaptador A1 con otras variantes del mismo harness (por ejemplo, distintas configuraciones de memoria M3) manteniendo el modelo base constante.
- Formación y docencia: ejemplo didáctico completo de un flujo QLoRA con control de fuga de datos, pérdida solo en completion y evaluación mediante harness reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a MODEL_CARD.md en el repositorio del grupo para consultar la curva de pérdida, el coste y los resultados, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,1 GB; el modelo base de 4B en 4 bits NF4 requiere aproximadamente 2,5-3 GB de VRAM, y en FP16 en torno a 8-9 GB (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en FP16; GPU de 16-24 GB (RTX 4090, A100, H100) para mayor comodidad y throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090, siempre que se cargue el modelo base en cuantización de 4 bits o FP16 según la VRAM disponible.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; el harness del curso (`harness.evaluate`); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QanoonArena G15-A1 | 4B (base) + adaptador LoRA r=16 | 2048 en entrenamiento | Adaptador QLoRA sobre Qwen3-4B-Instruct-2507 | Apache 2.0 | Hugging Face (16 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Modelo completo instruct | Apache 2.0 | Hugging Face |
| Otros adaptadores del harness QanoonArena (A1, M3, etc.) | 4B (base) | 2048 en entrenamiento | Adaptadores QLoRA | Apache 2.0 | Según repositorio del curso |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación estudiantil: el autor indica explícitamente que no constituye asesoramiento legal y no debe usarse en producción jurídica real.
- Dominio muy restringido: entrenado sobre 1.851 turnos de un curso concreto y con recuperación BM25; su comportamiento fuera de ese formato de prompt o de ese corpus no está validado.
- Riesgo de alucinación: al generar respuestas con citas, existe riesgo de citar documentos inexistentes o de atribuir contenido incorrecto a fuentes reales; no se documentan mecanismos de verificación.
- Idiomas no declarados: no se especifica qué idiomas soporta el adaptador; el dominio es legal pakistaní, lo que puede implicar sesgo hacia terminología y normativa local.
- Longitud de contexto limitada a 2048 tokens durante el entrenamiento, lo que restringe la cantidad de documentos BM25 y memoria conversacional que caben en el prompt.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no otorga garantías y desaconseja el uso como asesoramiento legal; conviene revisar también la licencia del modelo base Qwen3-4B-Instruct-2507.
- Sin métricas publicadas de evaluación en la información disponible, por lo que no es posible cuantificar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Abdul-Ghufran/qanoonarena-G15-A1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del grupo (MODEL_CARD.md, curva de pérdida, coste y resultados): no disponible en la información proporcionada.
- Paper, blog o demo: no disponible en la información proporcionada.
