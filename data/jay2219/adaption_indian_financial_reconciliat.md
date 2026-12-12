# jay2219/adaption_indian_financial_reconciliat

## Resumen

`jay2219/adaption_indian_financial_reconciliat` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el usuario jay2219 y ha sido generado con AutoScientist de Adaption Labs, una plataforma de entrenamiento automatizado. El adaptador está orientado a tareas de conciliación financiera en el contexto indio (reconciliación de cuentas, cuadre de libros, categorización de transacciones), un dominio de nicho poco cubierto por los modelos generalistas.

El modelo no es un modelo completo: son pesos de adaptador de aproximadamente 0,4 GB que deben cargarse junto con el base Qwen3.5-4B. El entrenamiento usó 2.837 filas en formato chat, con un sesgo claro hacia el dominio corporate-business (54%), seguido de código (12%) y tecnología (8%); el resto de dominios aparece con proporciones residuales. La evaluación reportada por el autor se limita a una win rate del 32% frente al modelo base en el dominio corporate-business, lo que en la práctica indica que el adaptador no supera al base en ese conjunto.

La relevancia de esta ficha es acotada: el adaptador tiene 0 descargas y 0 likes en el momento de la consulta, la licencia es "other" sin detalle, y la información pública es escasa. Se documenta como ejemplo de adaptador de dominio financiero generado automáticamente y como referencia para quienes evalúen integrar LoRAs de nicho sobre Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; base 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=64, alpha=128 y dropout=0,1, aplicado sobre los módulos k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj del transformer Qwen3.5-4B. El entrenamiento se hizo con SFT en formato chat, 2 épocas, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,08, weight decay 0,01 y max_grad_norm 1. Se usaron 5 evaluaciones intermedias y batch size máximo. El dataset de entrenamiento contiene 2.837 filas con distribución de dominios dominada por corporate-business (54%), code (12%) y technology (8%), con presencia marginal de legal (4%), académico (4%), ciencia (3%), médico (3%) y el resto por debajo del 2%.

No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica es la propia del pipeline AutoScientist: generación y adaptación automática de datos de dominio y ajuste LoRA sobre un modelo base pequeño. No se mencionan técnicas de decodificación especulativa, atención lineal ni modos de razonamiento específicos del adaptador.

## Capacidades

- Generación de texto en inglés sobre el dominio financiero, con foco en conciliación de cuentas y datos contables del contexto indio.
- Razonamiento sobre transacciones y cuadres contables, heredado del base Qwen3.5-4B y ajustado con ejemplos del dataset.
- Soporte de tool calling y function calling: no documentado en la model card; depende de las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: la model card declara únicamente inglés; no se garantiza cobertura de hindi ni de otras lenguas indias.
- Capacidades especiales (thinking mode, visión, audio): no documentadas para el adaptador.

## Casos de uso

- Conciliación bancaria automatizada: el adaptador puede procesar pares de extractos y libros contables en inglés y proponer emparejamientos de asientos, aprovechando el ajuste sobre ejemplos de reconciliación financiera india.
- Categorización de transacciones contables: clasificar movimientos en cuentas del plan contable a partir de descripciones textuales, usando el sesgo del dataset hacia corporate-business.
- Extracción de entidades financieras: identificar importes, fechas, contrapartes y referencias en documentos contables en inglés, como paso previo a un pipeline de cuadre.
- Asistencia a equipos de auditoría: generar borradores de notas de conciliación y explicaciones de discrepancias entre libros y extractos, con revisión humana obligatoria.
- Prototipado rápido de asistentes financieros internos: al ser un adaptador de 0,4 GB sobre un base de 4B, permite desplegar un asistente especializado con requisitos de hardware modestos.
- Generación de datos sintéticos de conciliación: usar el adaptador para producir ejemplos etiquetados que alimenten otros entrenamientos o pruebas de pipelines contables.
- Integración en herramientas de ERP: como componente de sugerencia de asientos y cuadres dentro de flujos de contabilidad, siempre con validación determinista posterior.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 32% |

El autor solo reporta una win rate del 32% en corporate-business frente al base, lo que indica que el adaptador no mejora al modelo base en ese conjunto según su propia evaluación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en safetensors ocupa unos 0,4 GB; el base Qwen3.5-4B en FP16 requiere aproximadamente 8 GB, y en cuantización de 4 bits en torno a 2,5-3 GB. La VRAM total depende de la cuantización elegida para el base.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 8 GB o más si se cuantiza el base.
- Opciones de despliegue: transformers + peft (merge_and_unload para inferencia más rápida), vLLM tras fusionar el adaptador, llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, y TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indian_financial_reconciliat (este) | LoRA sobre base 4B | no disponible | win rate 32% vs. base en corporate-business | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | referencia del adaptador | según Qwen | Hugging Face |
| Adaptadores LoRA financieros de la comunidad | variable | variable | no disponible | variable | Hugging Face |

No se dispone de datos públicos de benchmarks comparables con otros adaptadores financieros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La win rate del 32% frente al base en corporate-business sugiere que el adaptador puede degradar el rendimiento del modelo base en su propio dominio objetivo.
- Dataset de entrenamiento pequeño (2.837 filas) y con distribución de dominios muy desequilibrada; el riesgo de sobreajuste y de alucinación en casos fuera de distribución es alto.
- Solo declara inglés; no cubre hindi ni otras lenguas indias, pese al enfoque "indian" del nombre.
- Licencia "other" sin texto público: no se puede confirmar el uso comercial; hay que contactar con el autor antes de cualquier despliegue en producción.
- Sin descargas ni validación de la comunidad; no hay evidencia independiente de calidad.
- El adaptador hereda los sesgos y limitaciones del base Qwen3.5-4B, incluidos posibles sesgos en datos financieros y contables.
- En tareas de conciliación financiera, cualquier salida debe validarse con reglas deterministas y revisión humana; el modelo no garantiza exactitud contable.

## Enlaces

- Hugging Face: https://huggingface.co/jay2219/adaption_indian_financial_reconciliat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento: https://adaptionlabs.ai
