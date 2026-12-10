# EgoisticCoder/forma-v1-lora

## Resumen

forma-v1-lora es un adaptador LoRA publicado por el usuario EgoisticCoder bajo el identificador `EgoisticCoder/forma-v1-lora`. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit`, una versión cuantizada a 4 bits del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba, preparada por Unsloth. El adaptador no incluye pesos completos del modelo, sino únicamente las matrices de bajo rango entrenadas, con un tamaño de repositorio de 0,2 GB.

El modelo hereda la arquitectura y las capacidades del Qwen3-VL-4B-Instruct original: un transformer de 4 mil millones de parámetros con soporte de visión y lenguaje, orientado a generación de texto e instrucciones. El adaptador se ha entrenado con la librería TRL (versión 0.24.0) y PEFT 0.21.0, y está pensado para cargarse sobre el modelo base mediante la librería `peft` de Hugging Face.

La relevancia de esta ficha es limitada: se trata de un experimento personal con muy poca tracción (9 descargas, 0 likes en el momento de la consulta), sin model card detallada, sin datos de entrenamiento publicados y sin benchmarks. No obstante, resulta útil como ejemplo de flujo de trabajo de ajuste fino con Unsloth y TRL sobre un modelo multimodal pequeño, y como caso práctico de adaptadores LoRA de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer multimodal Qwen3-VL-4B-Instruct |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no declara su número de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | el modelo base está en bnb-4bit; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit`, que es una versión del Qwen3-VL-4B-Instruct cuantizada a 4 bits con bitsandbytes y optimizada por Unsloth para entrenamiento e inferencia eficientes. El modelo base es un transformer multimodal (visión-lenguaje) de 4 mil millones de parámetros, perteneciente a la familia Qwen3-VL de Alibaba. El adaptador en sí es un conjunto de matrices LoRA de bajo rango que se inyectan en las capas del modelo base.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con TRL 0.24.0, PEFT 0.21.0, Transformers 5.5.0, PyTorch 2.10.0+cu128, Datasets 4.3.0 y Tokenizers 0.22.2. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias del adaptador; las capacidades técnicas (atención, multimodalidad, ventana de contexto) son las heredadas del modelo base Qwen3-VL-4B-Instruct.

## Capacidades

- Generación de texto conversacional e instrucciones, heredada del modelo base Qwen3-VL-4B-Instruct.
- Procesamiento multimodal de imágenes y texto, ya que el modelo base es de la familia Qwen3-VL.
- Razonamiento de varios pasos y respuesta a preguntas, según las capacidades del modelo base.
- Generación de código y matemáticas, presumiblemente heredadas del modelo base (no verificadas en este adaptador).
- Soporte multilingüe heredado del modelo base (idiomas no declarados en la ficha del adaptador).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible del adaptador.
- El adaptador está orientado a `text-generation` según el pipeline declarado, aunque el modelo base soporta visión.

## Casos de uso

- Experimentación con ajuste fino LoRA: el adaptador sirve como ejemplo reproducible de entrenamiento SFT con Unsloth y TRL sobre un modelo multimodal de 4B, útil para desarrolladores que quieran replicar el flujo.
- Prototipado de asistentes conversacionales especializados: al ser un LoRA pequeño (0,2 GB), se puede cargar sobre el modelo base cuantizado a 4 bits para probar estilos o dominios concretos sin desplegar pesos completos.
- Evaluación de adaptadores de bajo rango en entornos con VRAM limitada: el modelo base en 4 bits más el adaptador permite inferencia en GPUs de consumo, lo que facilita pruebas rápidas.
- Investigación sobre personalización de modelos multimodales: el adaptador puede combinarse con el modelo base Qwen3-VL para tareas que requieran imagen y texto, aunque no se documenta el dataset de entrenamiento.
- Docencia y formación: como caso práctico de pipeline PEFT + TRL + Unsloth para explicar el ajuste fino eficiente de modelos.
- Comparación de metodologías de cuantización: permite estudiar cómo se comporta un adaptador entrenado sobre un base en bnb-4bit frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bnb-4bit requiere aproximadamente 3-4 GB de VRAM para los pesos, más overhead de activaciones y contexto; el adaptador LoRA añade un consumo mínimo (0,2 GB en disco).
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para mayor comodidad; también cabe en GPUs de 8 GB si se limita el contexto.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, dado el tamaño del modelo base cuantizado a 4 bits.
- Opciones de despliegue: `peft` + `transformers` (carga del adaptador sobre el base), vLLM (si soporta el adaptador), llama.cpp u Ollama solo si se fusionan y convierten los pesos a GGUF (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EgoisticCoder/forma-v1-lora | 4B (base) + LoRA | no disponible | apache-2.0 | Hugging Face, 9 descargas |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible en esta ficha | no disponible | Hugging Face, ampliamente usado |
| Adaptadores LoRA comunitarios sobre Qwen3-VL | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta dataset, número de tokens, hiperparámetros ni evaluación, lo que impide validar la calidad del ajuste.
- Riesgo de alucinación: heredado del modelo base; no se ha evaluado específicamente en este adaptador.
- Sesgos: no documentados; se presuponen los del modelo base Qwen3-VL-4B-Instruct y los del dataset de SFT, que se desconoce.
- Idiomas: no se declaran idiomas soportados en la ficha del adaptador; deben asumirse los del modelo base.
- Licencia: apache-2.0 declarada, pero conviene verificar la compatibilidad con la licencia del modelo base Qwen3-VL y con los términos de Unsloth antes de uso comercial.
- Requiere cargar el modelo base `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit`; el adaptador por sí solo no es utilizable.
- Sin garantías de producción: 9 descargas y 0 likes indican un uso muy limitado y sin validación comunitaria.
- El ejemplo de código de la model card contiene `model="None"`, lo que sugiere que no está probado; no debe copiarse tal cual.

## Enlaces

- [Hugging Face: EgoisticCoder/forma-v1-lora](https://huggingface.co/EgoisticCoder/forma-v1-lora)
- [Modelo base: unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit](https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit)
- [TRL (GitHub)](https://github.com/huggingface/trl)
- [PEFT (Hugging Face)](https://huggingface.co/docs/peft)
- [Unsloth (GitHub)](https://github.com/unslothai/unsloth)
