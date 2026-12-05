# enricocaliolo/tcc-verificacao-ncm-tucano2-minimo

## Resumen

El modelo `tcc-verificacao-ncm-tucano2-minimo` es un adaptador LoRA (entrenado con QLoRA, según el nombre interno `v3unif-MINIMO-qlora`) publicado por el usuario enricocaliolo en Hugging Face. Se trata de un fine-tuning por SFT del modelo base `Polygl0t/Tucano2-qwen-3.7B-Instruct`, un modelo de 3.700 millones de parámetros de la familia Qwen. El adaptador está empaquetado como repositorio PEFT y contiene únicamente los pesos del adaptador, no el modelo completo.

El nombre del repositorio sugiere un propósito muy específico: "tcc-verificacao-ncm" apunta a un caso de uso de verificación de contenido normativo o de conformidad (posiblemente verificación de NCM, Nomenclatura Común del Mercosur, en un contexto de Trabajo de Conclusión de Curso, TCC en portugués). No obstante, la model card no documenta el dataset de entrenamiento, los objetivos ni los resultados, por lo que estas inferencias son especulativas y no deben tomarse como datos confirmados.

La relevancia de esta ficha es limitada: se trata de un adaptador de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas especificados y sin benchmarks publicados. Es útil como referencia para quien quiera reproducir el pipeline de QLoRA sobre Tucano2 o reutilizar el adaptador, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen; adaptador LoRA sobre capas lineales) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3.700 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion de 4 bits del base durante el SFT); no se documentan cuantizaciones de inferencia |
| Idiomas soportados | No disponibles (la model card no los declara; el base Tucano2 esta orientado a portugues e ingles, pero no se confirma) |
| Licencia | No disponible (la model card indica `licence: license` sin especificar) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Polygl0t/Tucano2-qwen-3.7B-Instruct`, un modelo de 3.700 millones de parámetros de arquitectura transformer decoder-only derivado de Qwen. El entrenamiento se realizó mediante SFT (supervised fine-tuning) con la librería TRL, en su versión 1.9.2, y PEFT 0.20.0, lo que confirma el uso de LoRA. El sufijo "qlora" del nombre interno indica que el modelo base se cuantizó a 4 bits durante el entrenamiento para reducir el consumo de memoria, aunque el adaptador resultante se guarda en precisión completa (safetensors) y se combina con el base en el momento de la inferencia.

No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni hiperparámetros como rango del LoRA, alpha o learning rate. La model card únicamente lista las versiones de framework: PEFT 0.20.0, TRL 1.9.2, Transformers 5.14.1, PyTorch 2.5.1, Datasets 5.0.1 y Tokenizers 0.22.2. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional: el adaptador hereda la capacidad de chat del modelo base Tucano2-qwen-3.7B-Instruct, con formato de mensajes tipo `role`/`content`.
- Razonamiento y respuesta a preguntas: el ejemplo de la model card plantea una pregunta abierta de elección ("si tuvieras una máquina del tiempo..."), lo que sugiere uso conversacional general.
- Fine-tuning orientado a una tarea específica: por el nombre del repositorio, el adaptador parece especializado en verificación de conformidad normativa (NCM), aunque no se documenta formalmente.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no declaradas; el modelo base está orientado a portugués e inglés, pero no se confirma para este adaptador.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Verificación de clasificación NCM: el adaptador parece entrenado para comprobar o validar códigos de la Nomenclatura Común del Mercosur en descripciones de productos; se usaría como clasificador auxiliar o generador de justificaciones en un flujo de comercio exterior.
- Asistente de conformidad aduanera: integrado en una herramienta interna que reciba descripciones de mercancías y devuelva la clasificación propuesta junto con una explicación, aprovechando el ajuste fino sobre el dominio.
- Prototipado rápido de tareas de verificación: al ser un adaptador LoRA pequeño (0,6 GB), permite iterar sobre el modelo base sin reentrenar desde cero, útil en entornos de investigación con GPUs modestas.
- Generación de respuestas conversacionales en portugués: si el base conserva su sesgo lingüístico, el adaptador puede emplearse en chatbots de atención en portugués para consultas administrativas o normativas.
- Evaluación comparativa de pipelines QLoRA: sirve como referencia reproducible del stack TRL 1.9.2 + PEFT 0.20.0 + Transformers 5.14.1 para quien quiera replicar el flujo de entrenamiento.
- Filtrado y revisión de documentación técnica: en un pipeline de procesamiento de documentos, el modelo puede redactar resúmenes o comprobaciones sobre textos normativos, siempre con validación humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB en disco; el modelo base de 3.700 millones de parámetros debe cargarse aparte.
- VRAM estimada para inferencia del base en FP16: en torno a 7,5 GB solo para pesos, más overhead de activaciones y KV cache (aproximadamente 10-12 GB en total con contexto moderado).
- VRAM estimada con cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): en torno a 2,5-3,5 GB para pesos, lo que permite ejecución en GPUs consumer de 8 GB.
- GPUs recomendadas: A100 o H100 para despliegue en producción con throughput alto; RTX 4090 (24 GB) o RTX 3090 para desarrollo; RTX 3060/4060 Ti de 12-16 GB para pruebas en cuantización.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más si se cuantiza el base; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador sobre el base), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tcc-verificacao-ncm-tucano2-minimo (este) | 3,7B (base) + adaptador LoRA | No disponible | No disponible | safetensors (PEFT) | Adaptador específico de dominio, sin benchmarks |
| Polygl0t/Tucano2-qwen-3.7B-Instruct | 3,7B | No disponible | No disponible | safetensors | Modelo base sin ajuste específico |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (según versión) | Apache-2.0 (modelo Qwen original) | safetensors, GGUF | Referencia generalista de tamaño similar |
| Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista con contexto largo |

La comparación con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct es orientativa: no se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sin licencia declarada: la model card indica `licence: license` sin especificar términos, lo que impide determinar si el uso comercial está permitido. No debe usarse en producción sin aclaración del autor.
- Sin benchmarks ni evaluación publicada: no hay evidencia de calidad, precisión ni robustez del adaptador.
- Sin documentación del dataset: se desconoce el dominio exacto, el volumen y la procedencia de los datos de entrenamiento, lo que impide evaluar sesgos y cobertura.
- Riesgo de alucinación: como todo modelo generativo de 3,7B, puede inventar clasificaciones o justificaciones normativas; en un contexto de verificación NCM esto es especialmente crítico y exige validación humana.
- Idiomas no declarados: no se confirma el soporte multilingüe; el uso en castellano no está garantizado.
- Contexto no documentado: se desconoce la ventana efectiva del adaptador y del base, lo que limita el diseño de aplicaciones con documentos largos.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de mantenimiento.
- El adaptador no incluye el modelo base: es necesario descargar `Polygl0t/Tucano2-qwen-3.7B-Instruct` por separado y verificar su licencia.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-tucano2-minimo
- Modelo base: https://huggingface.co/Polygl0t/Tucano2-qwen-3.7B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- PEFT (librería de adaptadores): https://github.com/huggingface/peft
