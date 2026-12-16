# kkagewind/Qwen3.5-2B-Base-MED

## Resumen

Qwen3.5-2B-Base-MED es un checkpoint de 2.213.241.664 parámetros publicado por el usuario kkagewind en Hugging Face, derivado de la familia Qwen3.5 en su variante Base de 2B. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas multimodales (imagen y texto) y genera texto. El identificador del modelo incluye el sufijo "MED", aunque no se documenta si se refiere a un dominio médico o a otra especialización.

El repositorio tiene un tamaño de 4,4 GB y los tags de la model card apuntan a un ajuste supervisado (SFT) mediante la librería TRL sobre una base preentrenada, con formato conversacional. La model card está generada automáticamente y no contiene información sustantiva: todos los campos de descripción, datos de entrenamiento, evaluación y licencia aparecen como "[More Information Needed]".

Su relevancia es limitada por la ausencia de documentación: no hay licencia declarada, no se especifican idiomas, no hay benchmarks ni detalles de entrenamiento. Para un desarrollador o investigador, el modelo solo es evaluable mediante inspección directa de los pesos y pruebas empíricas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de arquitectura: qwen3_5) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que el modelo pertenece a la arquitectura Qwen3.5 (tag `qwen3_5`), que se distribuye en formato safetensors y que se carga con la librería transformers. El pipeline `image-text-to-text` sugiere un componente de visión integrado, pero no se documenta el tipo de encoder visual, la resolución de entrada ni el mecanismo de fusión multimodal.

Respecto al entrenamiento, los tags `trl` y `sft` indican que se aplicó un ajuste supervisado con la librería TRL, presumiblemente sobre un checkpoint base de Qwen3.5-2B. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni hiperparámetros. La model card incluye la referencia arxiv:1910.09700, que corresponde a la calculadora de impacto ambiental de Lacoste et al. y no a un paper del modelo.

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline image-text-to-text).
- Formato conversacional, según el tag `conversational`.
- Ajuste supervisado (SFT) documentado mediante el tag `sft`.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Carga mediante transformers con pesos en safetensors.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni modo de razonamiento extendido.
- No se documenta el conjunto de idiomas soportados.

## Casos de uso

- Descripción automática de imágenes: el pipeline image-text-to-text permite generar texto a partir de una imagen de entrada; sería adecuado si el checkpoint conserva las capacidades multimodales de la base Qwen3.5, algo que debe verificarse empíricamente.
- Preguntas y respuestas sobre contenido visual: el formato conversacional permite construir diálogos multi-turno con imágenes adjuntas, útil en asistentes de documentación o soporte.
- Prototipado de asistentes multimodales en local: con 2,2B parámetros y pesos safetensors, el modelo se puede cargar en una GPU de consumo para experimentación.
- Evaluación comparativa de checkpoints derivados: al ser un SFT sobre una base conocida, sirve como punto de partida para medir el efecto del ajuste supervisado frente al modelo original.
- Extracción de información estructurada de capturas o documentos escaneados: si el modelo mantiene capacidades de lectura de imagen, podría usarse para transcribir o resumir contenido visual.
- Base para ajuste adicional en dominio específico: al estar en formato transformers y safetensors, es directamente reentrenable con TRL para tareas concretas.
- Integración en endpoints gestionados de Hugging Face: el tag `endpoints_compatible` facilita su despliegue como servicio sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 4,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 6 y 8 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,5-3 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,5-2 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para inferencia en precisión completa; A100 o H100 solo si se requiere alto throughput o contexto muy largo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más en BF16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo declarado), y presumiblemente vLLM, TGI o llama.cpp si existe conversión a GGUF, aunque no se documenta compatibilidad con estos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| kkagewind/Qwen3.5-2B-Base-MED | 2,21B | no disponible | no disponible | sí (image-text-to-text) | Hugging Face |
| Qwen3.5-2B Base (modelo original) | ~2B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de 2B con visión | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, riesgos ni usos fuera de alcance.
- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en producción.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide planificar aplicaciones multilingües o de contexto largo.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones publicadas.
- El sufijo "MED" sugiere una especialización, pero no se documenta; no debe asumirse precisión clínica ni médica.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que respalde su calidad.
- No se documenta el proceso de cuantización ni si existen versiones GGUF para despliegue en CPU.
- Al derivar de una base Qwen3.5, hereda las limitaciones de la familia original, que no se detallan en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/kkagewind/Qwen3.5-2B-Base-MED
- Paper de la calculadora de impacto ambiental citada en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
