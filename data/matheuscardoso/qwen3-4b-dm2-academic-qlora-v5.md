# MatheusCardoso/qwen3-4b-dm2-academic-qlora-v5

## Resumen

Qwen3-4B DM2 Academic QLoRA V5 es un adaptador PEFT (LoRA) entrenado mediante QLoRA sobre el modelo base Qwen3-4B-Instruct-2507 en cuantización de 4 bits de Unsloth. Lo desarrolla Matheus Cardoso como prototipo de posgrado (Tech Challenge Fase 3, FIAP) para investigar el ajuste fino de LLM en el dominio de diabetes mellitus tipo 2 en portugués. No es un modelo completo: requiere cargar el checkpoint base indicado y superponer el adaptador.

El adaptador se entrenó con 163 registros (137 de entrenamiento, 11 de validación y 15 de prueba) procedentes de MedQuAD, del PCDT DM2 del Ministerio de Saúde de Brasil y de registros sintéticos de Synthea. El tamaño del repositorio es de 0,1 GB y la librería declarada es PEFT. Su relevancia es metodológica: documenta un flujo completo de curación de datos clínicos en portugués, ajuste QLoRA con parámetros explícitos y evaluación exploratoria, pero está restringido a uso académico y experimental y no debe emplearse en decisiones de salud.

El modelo base Qwen3-4B-Instruct-2507 aporta una ventana de contexto nativa muy amplia en la familia Qwen3, si bien el adaptador se entrenó con `max_seq` de 2048 tokens y un límite de generación de 256 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 16) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parámetros totales | No disponible (adaptador; el modelo base Qwen3-4B tiene ~4 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento (`max_seq`); contexto nativo del base no disponible en la ficha |
| Tipos de cuantización | Base cargado en 4 bits (bnb-4bit de Unsloth); adaptador en safetensors |
| Idiomas soportados | Portugués (`pt`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); base en cuantización 4 bits de Unsloth |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507 en cuantización de 4 bits de Unsloth, cargado en la revisión `7744afa8566e264af1a92a806d8d9aae00cc7c78`. El ajuste se realizó con SFT/QLoRA mediante Unsloth y PEFT, con los siguientes hiperparámetros: semilla 3407, `max_seq` 2048, rank 16, alpha 16, 2 épocas, batch 1, acumulación de gradiente 8, learning rate 0,0001, `max_new_tokens` 256, guardado cada 5 pasos y 2 pasos de calentamiento. El template es non-thinking y admite únicamente mensajes de tipo system, user y assistant.

Los datos de entrenamiento (163 registros en total: 137 de entrenamiento, 11 de validación y 15 de prueba) provienen de tres fuentes: MedQuAD (34 registros, con selección, traducción y curación al portugués; licencia CC BY 4.0 del repositorio original), el PCDT DM2 del Ministerio de Saúde de Brasil en su edición identificada como 2026 (31 registros, con pares pregunta-respuesta preparados a partir de los fragmentos) y recortes ficticios de Synthea (72 registros). Se contó con apoyo de OpenAI para la traducción, la generación de pares y la evaluación con LLM Judge; la consistencia automatizada no equivale a validación clínica ni a revisión médica.

## Capacidades

- Generación de texto conversacional en portugués sobre temática académica de diabetes mellitus tipo 2.
- Respuesta a preguntas informativas a partir de fragmentos de protocolos (PCDT DM2) y de casos ficticios de Synthea.
- Plantilla de chat restringida a mensajes system, user y assistant, con modo non-thinking.
- Generación determinista y con límite de salida configurable (256 tokens en el ejemplo de la model card).
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, visión, audio ni otras modalidades.
- No se documenta soporte multilingüe más allá del portugués declarado.

## Casos de uso

- Investigación académica de ajuste fino en dominio clínico: reproducción del flujo QLoRA documentado para estudiar efectividad de adaptadores de bajo rango con datasets pequeños en portugués.
- Docencia y formación en ingeniería de LLM: análisis de la configuración (rank 16, 2 épocas, 163 registros) como caso de estudio de sobreajuste y memorización con datos escasos.
- Evaluación de metodologías de curación de datos: comparación entre fuentes estructuradas (PCDT), preguntas frecuentes curadas (MedQuAD) y casos sintéticos (Synthea) con fines de investigación.
- Generación de resúmenes informativos sobre protocolos ficticios: útil como prueba de concepto de sistemas de recuperación aumentada sobre documentación de salud, sin uso clínico.
- Evaluación exploratoria con métricas léxicas (F1, NLL y perplejidad): el adaptador permite medir el efecto de distintos hiperparámetros sobre textos de dominio sanitario.
- Prototipos de investigación con datos sintéticos: análisis de comportamiento lingüístico del base frente a casos generados con Synthea en entornos supervisados.
- Estudio de fiabilidad y alucinación: comparación de respuestas antes y después del ajuste para caracterizar deriva y repetición de texto en modelos cuantizados.

## Benchmarks y rendimiento

| Métrica (conjunto de prueba consultado previamente, n=15) | Adaptador seleccionado |
|---|---:|
| F1 léxico | 0,5100 |
| NLL | 0,9439 |
| Perplejidad | 2,5699 |
| Respuestas vacías | 0 |
| Límite de generación alcanzado | 0 |
| Respuestas con repetición de 8 palabras (3 o más apariciones) | 0 |

El conjunto de prueba contiene 6 ejemplos de PCDT y 9 de Synthea, sin MedQuAD. La muestra es pequeña y el conjunto ya se consultó en versiones anteriores, por lo que no constituye un benchmark independiente. El F1 mide solapamiento textual, no exactitud clínica. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas frente a modelos similares en la información disponible. En la demostración de la versión V4 se observó alucinación sobre dosis de insulina, omisión de detalles y repetición; la V5 puede conservar estos defectos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Con el base Qwen3-4B en 4 bits y el adaptador LoRA de rank 16, los requisitos de memoria corresponden a un modelo de ~4 mil millones de parámetros cuantizado.
- GPU recomendadas: no disponibles explícitamente. El ejemplo requiere una GPU compatible con bitsandbytes y `device_map={"": 0}`.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; no se documenta una tabla de VRAM por cuantización.
- Opciones de despliegue: Transformers con PEFT y bitsandbytes, según el ejemplo de la model card. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El ejemplo usa generación determinista (`do_sample=False`) con `max_new_tokens=256`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B DM2 Academic QLoRA V5 | Adaptador LoRA sobre Qwen3-4B (~4B) | 2048 en entrenamiento | F1 léxico 0,5100 en n=15 | Apache-2.0 | Hugging Face (PEFT) |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible en la ficha | No disponible en la ficha | Apache-2.0 | Hugging Face |
| Otros adaptadores QLoRA de dominio clínico en portugués | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas publicadas frente a modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente académico y experimental. La model card prohíbe explícitamente su uso en atención clínica, triaje, diagnóstico, prescripción, cambio de medicación o decisiones de salud.
- El modelo no ha sido validado por profesionales sanitarios y puede producir resultados incorrectos, divergentes del PCDT, incompletos, repetitivos, inventados o contradictorios.
- Riesgo de alucinación documentado en versiones previas, en particular sobre dosis de insulina.
- No se deben introducir historiales clínicos reales ni datos personales; solo datos ficticios en entorno de investigación supervisado.
- La evaluación se realizó sobre una muestra de 15 ejemplos ya consultados anteriormente, sin benchmark independiente.
- El tamaño reducido del adaptador (0,1 GB) y del conjunto de entrenamiento (163 registros) limita la generalización; el modelo base puede memorizar fragmentos de los ejemplos.
- El template es non-thinking y acepta solo mensajes system, user y assistant, lo que restringe el formato de conversación.
- La indicación de uso académico es la intención declarada, no una barrera técnica: la licencia Apache-2.0 no impide a terceros descargar o reutilizar el adaptador.
- La distribución debe respetar los derechos de origen y los términos aplicables al uso de los datos y las salidas generadas mediante API.
- El paquete no incluye datasets, historiales ni checkpoints como archivos separados.

## Enlaces

- https://huggingface.co/MatheusCardoso/qwen3-4b-dm2-academic-qlora-v5
- https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- https://github.com/abachaa/MedQuAD
- https://github.com/abachaa/MedQuAD/blob/master/LICENSE.txt
- https://www.gov.br/conitec/pt-br/assuntos/avaliacao-de-tecnologias-em-saude/protocolos-clinicos-e-diretrizes-terapeuticas/pcdt
- https://synthetichealth.github.io/synthea/
