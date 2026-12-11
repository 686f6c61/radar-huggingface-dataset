# GiaphuNg/qwen35-2b-htkt-ocr-lora-v1

## Resumen

GiaphuNg/qwen35-2b-htkt-ocr-lora-v1 es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros de la familia Qwen 3.5. El adaptador se distribuye como repositorio PEFT independiente, con pesos en formato safetensors y un tamano de repositorio de aproximadamente 0,1 GB, lo que corresponde exclusivamente a las matrices de bajo rango y no al modelo completo. El nombre del repositorio sugiere un ajuste orientado a tareas de reconocimiento optico de caracteres (OCR), aunque la model card no documenta explicitamente el dataset ni el objetivo de entrenamiento.

El modelo es relevante como ejemplo de adaptacion eficiente de un modelo pequeno y abierto para una tarea vertical concreta: en lugar de reentrenar los 2B parametros, se publica un adaptador ligero que puede cargarse sobre el modelo base con la libreria PEFT. Esto reduce los requisitos de almacenamiento y permite experimentar con OCR sobre texto generado en un modelo de 2B.

La ficha se basa unicamente en los metadatos del repositorio y en la plantilla de model card publicada, que no contiene informacion sustantiva sobre entrenamiento, datos, evaluacion ni licencia. Por tanto, muchos campos se marcan como "no disponible" y deben interpretarse como una advertencia sobre la madurez del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-2B |
| Parametros totales | 2.000 millones (modelo base); adaptador LoRA de bajo rango (tamano exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B, no documentada en el repositorio) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones propias de Qwen) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de la libreria PEFT (version 0.22.0 segun la model card) sobre el modelo Qwen/Qwen3.5-2B. La tecnica LoRA congela los pesos del modelo base e inserta matrices de descomposicion de bajo rango en determinadas capas, de modo que solo se entrenan y almacenan esos parametros adicionales. El repositorio ocupa 0,1 GB, coherente con un adaptador de rango bajo para un modelo de 2B.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el regimen de precision (fp16, bf16, fp8), la existencia de RLHF o DPO, ni sobre hiperparametros como el rango, el alpha o el dropout de LoRA. La model card es una plantilla sin rellenar en practicamente todas sus secciones. El unico indicio funcional es el sufijo "ocr" del identificador, que sugiere un ajuste para tareas de reconocimiento de texto, pero no hay evidencia documentada que lo confirme.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-2B y del pipeline text-generation declarado.
- Ajuste orientado a OCR segun el nombre del repositorio; no verificado ni documentado en la model card.
- Soporte de tool calling / function calling: no disponible (depende del modelo base, no confirmado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de texto en documentos escaneados: el adaptador se cargaria sobre Qwen3.5-2B con PEFT para tareas de transcripcion de texto en imagenes o documentos, aprovechando el ajuste especifico de OCR que sugiere el identificador, aunque la calidad no esta documentada.
- Prototipado rapido de pipelines de OCR: al pesar solo 0,1 GB, el adaptador permite experimentar con OCR sobre un modelo de 2B en entornos con recursos limitados, sin necesidad de descargar un modelo especializado de mayor tamano.
- Investigacion sobre adaptacion eficiente: util como caso de estudio de LoRA aplicado a una tarea vertical concreta sobre un modelo pequeno y abierto.
- Evaluacion comparativa de adaptadores OCR: puede integrarse en un banco de pruebas junto a otros adaptadores o modelos de OCR para medir diferencias de calidad.
- Despliegue en entornos con restricciones de almacenamiento: el reducido tamano del adaptador facilita su distribucion en repositorios internos o sistemas embebidos donde el espacio es critico.
- Fine-tuning posterior: el adaptador puede servir como punto de partida para un ajuste adicional sobre Qwen3.5-2B en tareas de OCR especificas del dominio del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-2B requiere aproximadamente 4-5 GB en fp16 y alrededor de 2-3 GB en cuantizacion de 4 bits; el adaptador LoRA anade una cantidad marginal de memoria (menos de 1 GB).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en cuantizacion; A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPU con 6 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF, ya que no cargan adaptadores PEFT directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GiaphuNg/qwen35-2b-htkt-ocr-lora-v1 | 2B (base) + LoRA | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | Hugging Face |
| Alternativas OCR especializadas (p. ej., TrOCR, Donut) | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos, entrenamiento, evaluacion ni uso previsto, lo que impide validar la calidad del adaptador.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos de 2B; el ajuste OCR no garantiza fidelidad en la transcripcion.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen3.5-2B, que no estan descritos en este repositorio.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Sin benchmarks: no hay evidencia publica de rendimiento en tareas de OCR, por lo que no se recomienda su uso en produccion sin una evaluacion propia.
- Artefacto con 0 descargas y 0 likes: no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GiaphuNg/qwen35-2b-htkt-ocr-lora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
