# EngAbdelrahmanMohsen/job-application-router-lora

## Resumen
`EngAbdelrahmanMohsen/job-application-router-lora` es un adaptador LoRA publicado en Hugging Face que se monta sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Por su nombre y su etiquetado, el adaptador está orientado a tareas de enrutamiento o clasificación de solicitudes de empleo, aunque la model card no documenta explícitamente el dataset ni el objetivo de entrenamiento. El repositorio se creó el 27 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 «likes», lo que indica que se trata de una publicación reciente y sin validación comunitaria.

El modelo hereda del base la arquitectura transformer decoder-only de Qwen2.5 con 1.500 millones de parámetros y una ventana de contexto nominal de 32.768 tokens. Al ser un adaptador PEFT en formato safetensors, su tamaño en disco es mínimo (el repositorio figura con 0,0 GB redondeados) y su despliegue requiere cargar primero el modelo base y aplicar los pesos LoRA mediante la librería `peft`.

Su relevancia es limitada pero concreta: muestra el patrón habitual de especialización barata de un modelo pequeño para una tarea de negocio (triaje de candidaturas), ejecutable en hardware de consumo. La ausencia de licencia, idiomas y detalles de entrenamiento obliga a tratar cualquier uso en producción con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones en el modelo base; parametros del adaptador: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (heredada) |
| Tipos de cuantizacion | no disponible en el adaptador; el base admite cuantizacion GGUF/AWQ/GPTQ en ecosistemas externos |
| Idiomas soportados | no disponible (el base Qwen2.5 declara multilingue, pero el adaptador no especifica idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se publica con `library_name: peft` y la etiqueta `base_model:adapter:Qwen/Qwen2.5-1.5B-Instruct`, lo que implica que los pesos LoRA se aplican sobre las capas del transformer de Qwen2.5. La model card no especifica el rango (rank), los módulos objetivo ni la configuración de entrenamiento; únicamente indica que se generó con PEFT 0.21.2. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con atención causal estándar y ventana de 32.768 tokens, pero esos datos provienen del modelo base y no del adaptador. No se dispone de información sobre el proceso de fine-tuning, hiperparámetros, precisión mixta empleada ni datos de evaluación.

## Capacidades
- Generación de texto en inglés y potencialmente multilingüe, heredada del modelo base (no verificada en el adaptador).
- Enrutamiento o clasificación de solicitudes de empleo, según sugiere el identificador del repositorio; no hay documentación que confirme el formato de entrada ni las categorías de salida.
- Conversación multi-turno heredada del base Instruct, no validada tras el fine-tuning.
- Soporte de tool calling y function calling: no disponible para el adaptador.
- Razonamiento multi-paso y modo «thinking»: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Triaje de candidaturas: el adaptador podría clasificar correos o formularios de solicitud de empleo en categorías (departamento, seniority, urgencia) usando el contexto de 32.768 tokens del base para incluir el CV o la descripción del puesto.
- Enrutamiento de tickets de RRHH: integrar el adaptador en un sistema de gestión de casos para dirigir cada solicitud al equipo correspondiente, aprovechando que el modelo base cabe en GPU de consumo.
- Priorización de bandejas de entrada de reclutamiento: etiquetar solicitudes recibidas en un ATS para reducir el trabajo manual de revisión.
- Prototipado de clasificadores de dominio: servir como base para experimentar con LoRA sobre tareas de RRHH sin necesidad de reentrenar un modelo completo.
- Clasificación de solicitudes en portales de empleo públicos: procesar descripciones y solicitudes para asignar códigos de ocupación o categorías internas.
- Filtrado preliminar en pipelines de selección: descartar o marcar solicitudes incompletas o fuera de alcance antes de la revisión humana, siempre con supervisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el modelo base Qwen2.5-1.5B-Instruct ocupa aproximadamente 3 GB en fp16 y unos 1,5-2 GB en cuantización de 4 bits; el adaptador LoRA añade unos pocos cientos de MB como máximo.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base en fp16 o cuantizado; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en GPUs de 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona y convierte el adaptador con el base, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| job-application-router-lora (este) | 1,5B base + LoRA | 32.768 tokens (base) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama-3.2-1B-Instruct | 1B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a modelos pequeños de propósito general; no se identifican adaptadores LoRA equivalentes para enrutamiento de solicitudes de empleo en la información disponible.

## Limitaciones y advertencias
- La model card está sin completar: no hay datos de entrenamiento, evaluación, licencia ni idiomas, lo que impide verificar el comportamiento real del adaptador.
- Riesgo de alucinación y de clasificación errónea: un modelo de 1,5B con fine-tuning no documentado puede fallar en categorías ambiguas o poco representadas.
- Sesgos conocidos: no disponibles; se heredan los del modelo base Qwen2.5, que no están documentados para este adaptador.
- Restricciones de licencia: al no indicarse licencia, no se puede asumir uso comercial permitido; habría que consultar al autor y a la licencia del modelo base.
- El repositorio no tiene descargas ni validación comunitaria; no debe usarse en producción sin evaluación propia.
- El nombre del repositorio sugiere el dominio (enrutamiento de solicitudes de empleo), pero no hay evidencia documentada del formato de entrada ni de las etiquetas de salida.

## Enlaces
- [Hugging Face: EngAbdelrahmanMohsen/job-application-router-lora](https://huggingface.co/EngAbdelrahmanMohsen/job-application-router-lora)
- [Modelo base: Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [Paper de referencia LoRA (arXiv:1910.09700)](https://arxiv.org/abs/1910.09700)
- [Machine Learning Impact calculator (Lacoste et al., 2019)](https://mlco2.github.io/impact)
- No se han encontrado otros enlaces (repositorio, demo o paper propio) en la información disponible.
