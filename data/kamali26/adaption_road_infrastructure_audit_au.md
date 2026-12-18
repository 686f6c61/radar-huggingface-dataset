# Kamali26/adaption_road_infrastructure_audit_au

## Resumen

`adaption_road_infrastructure_audit_au` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B` para tareas de auditoría de infraestructura viaria en el contexto australiano (AU). Lo publica el usuario Kamali26 en Hugging Face y se ha generado mediante AutoScientist de Adaption Labs con ajuste supervisado (SFT) sobre un conjunto de datos aumentado denominado `road_infrastructure_audit`.

El adaptador no es un modelo independiente: requiere cargar el modelo base Qwen3.5-2B y aplicar los pesos LoRA, que se guardan en precisión completa FP32 (sin cuantizar) tras un entrenamiento en BF16 con pesos maestros FP32. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors.

Su relevancia es limitada pero específica: se trata de un ejemplo de adaptación de dominio de bajo coste sobre un modelo de 2B parámetros, útil para evaluar flujos de fine-tuning con AutoScientist y para tareas acotadas de auditoría documental o técnica en el ámbito de carreteras. El modelo no tiene descargas ni likes en el momento de la consulta y no declara pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; r=64, alpha=128) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | Adaptador en FP32; el modelo base admite las cuantizaciones soportadas por Qwen3.5-2B |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un transformer causal de 2.000 millones de parámetros. El entrenamiento es un SFT con LoRA de rango 64 y alpha 128, sin dropout, sobre los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Se entrenó durante 2 épocas con batch size máximo, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0, max grad norm 1 y `min_lr_ratio` 0,1. El entrenamiento se hizo en BF16 con pesos maestros FP32, y el adaptador se guardó directamente desde esos maestros en FP32 sin cuantización. `train_on_inputs` está desactivado.

El conjunto de datos tiene 114.550 filas con una distribución de dominios muy amplia y no específicamente centrada en carreteras: architecture-design (14%), technology (13%), science (12%), data-analysis-visualization (11%), governance (7%), code (7%), transportation (6%), corporate-business (4%), how-to (3%), math (3%), medical (3%), market-analysis (3%), writing-editing-communication (2%), art (2%), career-workplace (2%), academic-education (2%), geography (2%), personal-finance (1%), culture (1%), animal-nature (1%), personal-growth (1%), other (1%), y porcentajes marginales (0%) en language, marketing, legal, product-advice, news, history y agriculture. El formato de datos es de chat.

## Capacidades

- Generación de texto en inglés orientada a tareas de auditoría de infraestructura viaria.
- Razonamiento y respuesta conversacional multi-turno en formato chat.
- Procesamiento de documentación técnica y preguntas de dominio (transporte, governance, data analysis).
- Capacidad de seguir instrucciones mediante SFT con `train_on_inputs=false`.
- Capacidades heredadas del modelo base Qwen3.5-2B (no verificadas específicamente para este adaptador).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Auditoría documental de informes de carreteras: el adaptador puede responder preguntas sobre normativa, estado de infraestructuras o hallazgos de inspección en inglés, aprovechando el ajuste SFT sobre el dominio de transporte y governance.
- Asistente técnico interno para ingeniería civil: integrado en un chatbot corporativo que consulte fichas de proyecto y resuma incidencias viales, con la ventaja de que el adaptador pesa solo 0,2 GB y puede desplegarse junto al base 2B en hardware modesto.
- Clasificación y extracción de información de partes de incidencia: el modelo puede estructurar respuestas a partir de descripciones de daños en calzada, señalización o drenaje, siempre que se le proporcione el contexto en el prompt.
- Generación de borradores de actas de inspección: a partir de notas breves, el adaptador produce texto en inglés con terminología de auditoría, útil como primer borrador revisable por un técnico.
- Evaluación comparativa de adaptadores AutoScientist: sirve como referencia para medir cómo un LoRA r=64 sobre Qwen3.5-2B se comporta frente al base en tareas de dominio, con la métrica publicada de win rate del 32% en general.
- Prototipado de asistentes para administraciones locales: al ser un adaptador pequeño y de licencia "other", puede servir en pruebas internas antes de decidir si se escala a un modelo mayor o a un fine-tuning completo.
- Investigación sobre SFT de bajo coste: el repositorio documenta hiperparámetros completos y configuración de AutoScientist, lo que lo hace útil como caso reproducible para estudiar el efecto de LoRA en dominios específicos.

## Benchmarks y rendimiento

El autor publica una única métrica de evaluación: win rate frente al modelo base en el dominio "general", con un valor del 32%.

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 32% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El win rate del 32% indica que, en la evaluación general, el adaptador pierde frente al base en la mayoría de comparaciones, lo que sugiere un posible olvido catastrófico o un ajuste demasiado estrecho al dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa aproximadamente 0,2 GB; el modelo base Qwen3.5-2B en BF16 requiere del orden de 4-5 GB de VRAM, y en cuantización de 4 bits puede bajar a 1,5-2 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100 son válidas según el presupuesto de latencia.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en BF16 y en tarjetas con 4 GB si se cuantiza el base a 4 bits.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor con `merge_and_unload`), vLLM tras fusionar el adaptador, llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, y TGI tras fusionar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_road_infrastructure_audit_au (LoRA sobre Qwen3.5-2B) | Base 2B + adaptador r=64 | No disponible | Win rate 32% vs base en general | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Referencia base | Según Qwen3.5-2B | Hugging Face |
| Adaptadores LoRA similares de AutoScientist | Variable | No disponible | No disponible | other | Hugging Face |

No se dispone de comparativas publicadas frente a otros adaptadores de dominio equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El win rate del 32% frente al modelo base en evaluación general indica que el adaptador puede degradar el rendimiento fuera de su dominio objetivo; no debe sustituir al base sin validación previa.
- El conjunto de entrenamiento tiene una distribución de dominios muy amplia y solo un 6% de transporte, por lo que el ajuste específico a auditoría viaria puede ser débil pese al nombre del adaptador.
- El modelo solo declara inglés; no hay evidencia de soporte multilingüe ni de castellano.
- La licencia es "other": no se especifican términos de uso comercial, por lo que es necesario consultar los términos del autor y los del modelo base Qwen3.5-2B antes de un uso en producción.
- Riesgo de alucinación inherente a un modelo de 2B parámetros sin verificación factual; en contextos de auditoría de infraestructuras conviene exigir citas o revisión humana.
- No se declara soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- El repositorio no tiene descargas ni likes, y no se ha publicado pipeline ni evaluación extensa; se trata de un artefacto experimental.
- La longitud de contexto efectiva no está documentada en la ficha del adaptador; depende íntegramente del modelo base.
- El adaptador está en FP32, lo que incrementa ligeramente el tamaño frente a versiones cuantizadas, aunque sigue siendo pequeño (0,2 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Kamali26/adaption_road_infrastructure_audit_au
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
