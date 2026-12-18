# cortex-ai-nova/NOVA-Spark-7-1015-lora

## Resumen

NOVA-Spark-7-1015-lora es un adaptador LoRA publicado por cortex-ai-nova sobre el modelo base NOVA-Spark-7-997. Se trata de un fine-tuning ligero en formato PEFT (repo de 0,2 GB) entrenado con Unsloth y la librería TRL, lo que indica un ajuste supervisado (SFT) o similar sobre el checkpoint base, no un modelo entrenado desde cero.

El tag `gemma4` sugiere que el modelo base pertenece a la familia Gemma 4 de Google, aunque la información disponible no detalla la arquitectura exacta, el número de parámetros ni la longitud de contexto del checkpoint subyacente. El adaptador está orientado exclusivamente al idioma inglés y se distribuye bajo licencia Apache 2.0.

Su relevancia es limitada en el momento de la publicación: el repositorio no registra descargas ni likes, la model card es la plantilla automática generada por el flujo de entrenamiento de Unsloth y no incluye datos de evaluación, composición del dataset ni instrucciones de uso específicas. Debe tratarse como un adaptador experimental sin validación pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` sugiere familia Gemma 4) |
| Parámetros totales | no disponible (adaptador LoRA; el base se infiere de ~7B por el nombre, sin confirmar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato PEFT/LoRA en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA/PEFT, 0,2 GB) |
| Modelo base | cortex-ai-nova/NOVA-Spark-7-997 |
| Librería | transformers, PEFT, TRL, Unsloth |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) acoplado al modelo base NOVA-Spark-7-997. No se publica información sobre el número de capas adaptadas, el rango (rank), el alpha, ni la tasa de aprendizaje. El tag `gemma4` apunta a que el backbone es un transformer de la familia Gemma 4, y el sufijo "7" del nombre sugiere un tamaño del orden de 7 mil millones de parámetros, pero ninguno de estos datos está confirmado en la model card.

El entrenamiento se realizó con Unsloth, que según el autor aceleró el proceso 2x, y con TRL. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó DPO, RLHF u otro ajuste posterior. Tampoco se documentan innovaciones técnicas propias del adaptador. El tamaño del repositorio (0,2 GB) es consistente con un adaptador LoRA de rango bajo sobre un modelo de ~7B, no con pesos completos.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Fine-tuning ligero sobre el modelo base mediante LoRA; las capacidades heredadas (razonamiento, código, matemáticas) dependen íntegramente del checkpoint NOVA-Spark-7-997 y no están documentadas.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con fine-tuning ligero: el adaptador sirve como ejemplo reproducible de un flujo LoRA con Unsloth + TRL sobre un modelo Gemma 4, útil para validar pipelines de entrenamiento antes de escalar a modelos mayores.
- Pruebas de carga de adaptadores PEFT en transformers: permite comprobar la integración de `PeftModel` con el checkpoint base en entornos de desarrollo.
- Evaluación comparativa de adaptadores: al ser un LoRA de 0,2 GB, es fácil de versionar y comparar frente a otros adaptadores sobre el mismo base en experimentos de ablation.
- Prototipado de asistentes en inglés: si el base conserva capacidades conversacionales, el adaptador puede aplicarse en demos internas de generación de texto en inglés, siempre que se valide el comportamiento antes de producción.
- Investigación sobre sobreajuste en LoRA: el repo permite estudiar cómo un adaptador pequeño modifica el comportamiento del base sin reentrenar pesos completos.
- Integración en pipelines de evaluación automatizada: su tamaño reducido facilita descargarlo y montarlo en jobs de CI para pruebas de regresión de calidad sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador LoRA (0,2 GB) se carga sobre el modelo base. Si el base es de ~7B, la inferencia en FP16 requiere aproximadamente 14-16 GB de VRAM, y en cuantización 4-bit del orden de 4-6 GB, aunque estos valores son estimaciones basadas en el nombre y no están confirmados.
- GPU recomendadas: no disponible. Para un base de ~7B serían razonables A100/H100 para producción y RTX 4090/3090 para desarrollo, sin confirmación por parte del autor.
- Cabe en GPU de consumo: probablemente sí si el base se cuantiza a 4-bit, pero no está verificado.
- Opciones de despliegue: transformers con PEFT (formato nativo del adaptador); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador. El tag `text-generation-inference` aparece en los metadatos, pero no hay confirmación de compatibilidad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Spark-7-1015-lora | Adaptador LoRA sobre base ~7B (no confirmado) | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| NOVA-Spark-7-997 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Adaptadores LoRA públicos sobre Gemma 4 | variable | depende del base | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar del base, pueden persistir sesgos del checkpoint NOVA-Spark-7-997 y del dataset de fine-tuning, que no se describe.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas de calidad publicadas.
- Limitaciones de contexto o idioma: solo inglés declarado; la ventana de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base NOVA-Spark-7-997 y de Gemma 4, ya que los términos de la familia Gemma pueden imponer condiciones adicionales.
- Caveats para producción: el repositorio no registra descargas ni likes, la model card es una plantilla automática sin datos de entrenamiento ni evaluación, y no se documentan hiperparámetros del LoRA. No se recomienda su uso en producción sin una validación propia exhaustiva.
- El tag `gemma4` y el sufijo "7" son indicios, no confirmaciones, del backbone y del tamaño; deben verificarse en el repositorio del modelo base antes de planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-1015-lora
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-997
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (librería): https://github.com/huggingface/trl
