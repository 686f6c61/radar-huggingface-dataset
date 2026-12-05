# Akash1207/llama-3.2-3b-classification-gguf

## Resumen

llama-3.2-3b-classification-gguf es un ajuste fino del modelo Llama 3.2 3B Instruct de Meta, publicado por el usuario Akash1207 en Hugging Face. El modelo se distribuye exclusivamente en formato GGUF, cuantizado en Q4_K_M, y está pensado para ejecutarse con llama.cpp y Ollama. El proceso de ajuste fino y la conversión a GGUF se realizaron con Unsloth, una herramienta que acelera el entrenamiento y la exportación de modelos Llama.

El nombre del repositorio sugiere un ajuste orientado a tareas de clasificación, aunque la model card no documenta el dataset de entrenamiento, las etiquetas objetivo ni el procedimiento de evaluación. Se trata de un modelo derivado de la arquitectura Llama 3.2 3B, un transformer decoder-only denso de 3.212.749.888 parámetros, con una ventana de contexto nominal de 128.000 tokens heredada del modelo base (no confirmada en la model card).

La relevancia de esta ficha es limitada: el repositorio no tiene descargas ni likes, no declara licencia, idiomas ni pipeline, y la documentación es mínima. Resulta adecuado únicamente como experimento personal o como base para pruebas locales de clasificación con llama.cpp, no como componente para producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.2 3B declara 128.000 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `Llama-3.2-3B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); se incluye un Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE, entrenado originalmente por Meta con un pipeline de preentrenamiento, ajuste supervisado y optimización por preferencias. Sobre esa base, Akash1207 aplicó un ajuste fino adicional orientado a clasificación, aunque la model card no especifica el número de tokens de entrenamiento, la composición del dataset, las clases objetivo ni si se emplearon técnicas de RLHF o DPO en esta etapa.

La única innovación técnica documentada es el uso de Unsloth para el ajuste fino y la exportación a GGUF, que según el autor permitió entrenar "2x más rápido". También se menciona un ajuste del comportamiento del token BOS para garantizar la compatibilidad con GGUF. No se documentan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 3.2 3B Instruct.
- Clasificación de texto (presunta, según el nombre del repositorio), sin documentación de las categorías ni del formato de salida esperado.
- Ejecución local mediante llama.cpp (`llama-cli`) y Ollama (Modelfile incluido).
- Compatibilidad con plantillas Jinja mediante el flag `--jinja`.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de textos cortos en local: el modelo puede ejecutarse en CPU o GPU de gama baja gracias a la cuantización Q4_K_M y al tamaño de 3B parámetros, lo que permite prototipar clasificadores sin infraestructura en la nube.
- Experimentación con llama.cpp: sirve como banco de pruebas para pipelines de inferencia GGUF, incluyendo el uso de `--jinja` para plantillas de chat.
- Despliegue rápido con Ollama: el Modelfile incluido permite levantar el modelo con un solo comando para pruebas de concepto internas.
- Etiquetado asistido en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen de la máquina, lo que encaja en flujos donde no se permite enviar texto a APIs externas.
- Generación de texto conversacional básica: al derivar de Llama 3.2 3B Instruct, puede usarse para respuestas cortas en asistentes internos, siempre con validación humana.
- Filtrado y triaje de tickets o correos: con un ajuste de clasificación, podría emplearse para preasignar categorías antes de la revisión humana, aunque requiere evaluar su precisión con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para el archivo Q4_K_M publicado (tamaño del repo: 2,0 GB), más overhead de contexto; con ventanas de contexto largas el consumo de KV cache crece de forma proporcional.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para contexto moderado; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido); otras opciones como vLLM o TGI no están documentadas para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akash1207/llama-3.2-3b-classification-gguf | 3.212.749.888 | no disponible (base: 128.000) | GGUF Q4_K_M | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.888 | 128.000 | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090.000.000 (aprox.) | 32.768 | safetensors, GGUF | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800.000.000 (aprox.) | 128.000 | safetensors, GGUF | MIT | Hugging Face |

La comparativa se basa en datos públicos de los modelos alternativos; para este repositorio concreto no hay benchmarks ni licencia declarada, por lo que la comparación de rendimiento no es posible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste de clasificación funcione mejor que el modelo base.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o verificar la licencia del modelo base Llama 3.2 (Llama 3.2 Community License) antes de cualquier despliegue.
- Documentación mínima: se desconoce el dataset de entrenamiento, las clases, el formato de salida y el procedimiento de evaluación, lo que impide reproducir o auditar el ajuste.
- Riesgo de alucinación: inherente a los modelos Llama 3.2 3B, especialmente en tareas de clasificación si el prompt no restringe la salida a etiquetas válidas.
- Sesgos: no documentados; el modelo base Llama 3.2 puede reproducir sesgos de sus datos de preentrenamiento.
- Idiomas: no declarados; el modelo base está optimizado para inglés y ocho idiomas adicionales, pero este ajuste no confirma su comportamiento multilingüe.
- Contexto: la ventana efectiva del ajuste no está verificada; el uso de contextos largos con Q4_K_M puede degradar la calidad.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Akash1207/llama-3.2-3b-classification-gguf
- Unsloth (herramienta de ajuste y exportación): https://github.com/unslothai/unsloth
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
