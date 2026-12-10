# ijsiab/FinMem-QLoRA-980

## Resumen

FinMem-QLoRA-980 es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen/Qwen3.6-27B, publicado por el usuario ijsiab bajo licencia Apache 2.0. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación más la configuración PEFT necesaria para cargarlo sobre el modelo base. Su propósito declarado es muy acotado: elegir acciones y gestionar memoria externa dentro de un experimento de agente multi-turno del proyecto FinMem, entrenado sobre 980 ejemplos de dominio de ingeniería.

El checkpoint principal, denominado `pilot-v1.0-980`, se entrenó con LLaMA-Factory usando 4-bit NF4 QLoRA, rango 16, alpha 32, dropout 0.05, una época, learning rate 5e-5 y una longitud de corte de 2.048 tokens. El autor advierte explícitamente de que el rendimiento de propósito general no ha sido establecido: la evaluación se limita a las tareas registradas del proyecto, que además aporta su propio mecanismo de memoria y su propio harness de evaluación.

Por tanto, es relevante como artefacto de investigación reproducible (incluye replay interactivo y código de evaluación) más que como modelo listo para producción. El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3.6-27B |
| Parametros totales | No disponible para el adaptador; el modelo base es de 27B (según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usó un corte de 2.048 tokens) |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 QLoRA; el adaptador se distribuye en safetensors (el base admite las cuantizaciones habituales de Qwen, no detalladas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + configuración PEFT; librería `peft` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 y dropout 0.05 sobre el modelo base Qwen/Qwen3.6-27B, un transformer decoder-only de la familia Qwen. El entrenamiento se realizó con QLoRA en 4 bits (NF4), una sola época, learning rate 5e-5 y corte de 2.048 tokens, gestionado mediante LLaMA-Factory. El conjunto de entrenamiento consta de 980 ejemplos de dominio de ingeniería orientados a la selección de acciones y al uso de memoria externa en un agente multi-turno.

No se documenta el número total de tokens vistos, la composición detallada del dataset ni si hubo fases de RLHF o DPO. La configuración PEFT conserva el ID público del modelo base en lugar de la ruta local del servidor de entrenamiento, pero la revisión histórica del base no quedó registrada, lo que introduce una posible ambigüedad de reproducibilidad. Los pesos se copian sin cambios desde `pilot-v1.0-980` y se publica el SHA-256 del fichero de safetensors para verificación de integridad.

## Capacidades

- Generación de texto condicionada al comportamiento aprendido en el experimento FinMem (selección de acciones y uso de memoria externa).
- Soporte de conversación multi-turno dentro del harness del proyecto, que aporta su propio mecanismo de memoria.
- Integración con PEFT/Transformers para cargar el adaptador sobre el base.
- Capacidades heredadas del base Qwen3.6-27B (razonamiento, código, multilingüismo, tool calling): no verificadas ni evaluadas para este adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento específicas del adaptador.

## Casos de uso

- Reproducción de experimentos de agentes con memoria: cargar el adaptador sobre Qwen3.6-27B y ejecutar el replay interactivo del proyecto para comparar decisiones de acción frente al base sin adaptar.
- Investigación sobre memoria externa en agentes: usar el checkpoint como referencia de un agente entrenado para decidir cuándo leer y escribir en un almacén de memoria, dentro del harness FinMem.
- Evaluación de técnicas QLoRA: servir como ejemplo práctico de adaptador de rango 16 entrenado con 4-bit NF4 y 980 ejemplos, útil para estudiar el efecto del ajuste fino de bajo rango en tareas acotadas.
- Docencia y formación: ilustrar el flujo completo de LLaMA-Factory, PEFT y carga de adaptadores con un caso pequeño y verificable por hash.
- Pruebas de integración de pipelines PEFT: validar el cableado de `PeftModel.from_pretrained` y la gestión de revisiones del modelo base en entornos de CI.
- Análisis de dominio de ingeniería: explorar cómo un adaptador pequeño modifica la política de acciones en escenarios técnicos, siempre con el harness del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluación se limita a las tareas registradas del proyecto y que el rendimiento de propósito general no ha sido establecido.

## Requisitos de hardware

- El adaptador pesa 0,5 GB; el modelo base de 27B requiere VRAM considerable y no se detallan requisitos oficiales en la información disponible.
- Inferencia del base en precisión completa: se estima del orden de 54 GB en BF16/FP16 (27B × 2 bytes), más overhead; cifra orientativa, no confirmada por el autor.
- Cuantización del base a 8 bits: aproximadamente 27 GB; a 4 bits: aproximadamente 14-16 GB, lo que podría permitir ejecución en GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB), sujeto a verificación empírica.
- GPU de datacenter recomendadas para el base sin cuantizar: A100 80 GB, H100 80 GB.
- Despliegue: PEFT + Transformers es el camino documentado; vLLM, llama.cpp, Ollama o TGI no se mencionan para este adaptador y requerirían fusión previa de los pesos LoRA con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinMem-QLoRA-980 | Adaptador LoRA sobre base 27B | No disponible | Solo tareas del proyecto FinMem | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.6-27B (base) | 27B | No disponible en la informacion | No disponible | Según su model card | Hugging Face |
| Otros adaptadores LoRA de la comunidad | Variable | Depende del base | No evaluado | Variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen3.6-27B y un entorno PEFT/Transformers compatible.
- Entrenado con solo 980 ejemplos y una época; el riesgo de sobreajuste y de degradación fuera de distribución es alto.
- El rendimiento de propósito general no está establecido; no debe usarse como sustituto del base en tareas ajenas al experimento.
- La revisión histórica del modelo base no quedó registrada, lo que puede afectar a la reproducibilidad exacta.
- Depende del harness y del mecanismo de memoria del proyecto FinMem; fuera de ese contexto, el comportamiento aprendido puede no ser válido.
- Riesgo de alucinación inherente al modelo base, no mitigado por el adaptador.
- Sesgos: no documentados; se heredan los del base y los del dataset de 980 ejemplos.
- Idiomas: no especificados; el adaptador se entrenó presumiblemente en el idioma del dataset, no declarado.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero deben respetarse las condiciones de la licencia del modelo base.
- Sin descargas ni validación comunitaria en el momento de la consulta; tratar como artefacto de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/ijsiab/FinMem-QLoRA-980
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Demo de replay del experimento: https://huggingface.co/spaces/ijsiab/FinMem-Research-Demo
- Código de evaluación: https://huggingface.co/spaces/ijsiab/FinMem-Research-Demo/tree/main/finmem
