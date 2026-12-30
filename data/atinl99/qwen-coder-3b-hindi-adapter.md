# Atinl99/qwen-coder-3b-hindi-adapter

## Resumen

`Atinl99/qwen-coder-3b-hindi-adapter` es un adaptador LoRA/QLoRA publicado en Hugging Face por el usuario Atinl99 para el rol de "coder" del proyecto REX Tri-Model, un conjunto de tres modelos pequeños (Coder, Reasoner+Vision y Output) coordinados mediante un router determinista. El adaptador se carga sobre el checkpoint base `Qwen/Qwen2.5-Coder-3B-Instruct`, un transformer causal de 3.000 millones de parámetros orientado a generación de código.

El propósito declarado del adaptador es ajustar el modelo base para respuestas en hindi (en escritura devanagari), hinglish (romanizado, sin devanagari) e inglés, manteniendo el formato de prompt de sistema y la directiva por idioma que utiliza el router en tiempo de ejecución. La relevancia actual es limitada: el propio autor indica que el entrenamiento es una prueba de humo de la tubería (11 filas de entrenamiento, 1 de evaluación, 120 pasos), no una validación de calidad.

El repositorio ocupa 0,1 GB, se distribuye en formato PEFT (`adapter_config.json` + `adapter_model.safetensors`) y no incluye el checkpoint base, que debe descargarse por separado. La licencia del adaptador es `qwen-research`, heredada de las restricciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (arquitectura del modelo base Qwen2.5-Coder-3B-Instruct); adaptador LoRA/QLoRA sobre capas de atención y MLP |
| Parametros totales | 3B en el modelo base; rango y número de parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit NF4 y cómputo fp16; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Hindi (devanagari), hinglish (romanizado), inglés; otros idiomas fuera del alcance declarado |
| Licencia | qwen-research (etiqueta `license: other`, heredada de Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | PEFT: `adapter_config.json` + `adapter_model.safetensors` (safetensors); no incluye pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: pesos del modelo base cuantizados a 4 bits NF4 con cómputo en fp16, y adaptadores LoRA aplicados sobre las proyecciones de atención y las capas MLP. El entrenamiento utiliza el mismo prompt de sistema y formato de directiva por idioma que emplea el router en tiempo de ejecución del sistema REX Tri-Model. Los tokens de la plantilla de chat se enmascaran (`labels=-100`), de modo que solo se supervisa la respuesta del asistente.

La configuración medida del entrenamiento es: 11 filas de entrenamiento, 1 fila de evaluación, 120 pasos, 60 épocas, `train_loss` de 0,07842897491160936, `eval_loss` de 3,817228078842163, `train_runtime` de 534,4764 segundos y 1,796 muestras por segundo. El propio autor advierte que se trata de un smoke test con 11-12 filas sintéticas semilla por rol y que no constituye un benchmark ni establece calidad de producción; recomienda entrenar sobre un conjunto más grande, revisado por hablantes nativos, y reportar métricas sobre un conjunto de evaluación separado antes de hacer afirmaciones de calidad.

Uso en PEFT:

```python
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "Qwen/Qwen2.5-Coder-3B-Instruct"
tokenizer = AutoTokenizer.from_pretrained(model_id)
base = AutoModelForCausalLM.from_pretrained(
    model_id, torch_dtype=torch.float16, device_map="auto"
)
model = PeftModel.from_pretrained(base, "Atinl99/qwen-coder-3b-hindi-adapter")
model = model.merge_and_unload()  # opcional: plegar los pesos LoRA
```

Para el rol de Reasoner con visión del sistema, la model card indica usar `AutoProcessor` y `AutoModelForImageTextToText` en lugar de las clases causales.

## Capacidades

- Generación de código y respuestas técnicas en hindi (devanagari), hinglish (romanizado) e inglés, según el formato de directiva del router.
- Ajuste específico para el rol "coder" del sistema REX Tri-Model, con un router determinista que selecciona el modelo según la tarea.
- Hereda del modelo base las capacidades de generación de texto y razonamiento sobre código.
- No incluye moderación integrada, investigación web en vivo ni ejecución de herramientas.
- Soporte de tool calling, function calling y comportamiento agente: no documentado de forma específica para este adaptador (depende del modelo base, no verificado en la información proporcionada).
- Capacidades multimodales: no aplican a este adaptador; corresponden al rol Reasoner+Vision del sistema, que usa otro componente.

## Casos de uso

- Asistencia de programación en hindi y hinglish: el adaptador ajusta el modelo base para seguir directivas de idioma y responder en devanagari o en romanizado según el router, útil para desarrolladores que trabajan en inglés pero consultan en su idioma nativo.
- Evaluación de la tubería REX Tri-Model: sirve como componente de referencia para probar el enrutamiento determinista entre Coder, Reasoner+Vision y Output antes de escalar el entrenamiento.
- Prototipado de adaptadores LoRA: el repositorio documenta la configuración exacta (QLoRA 4-bit NF4, máscara de etiquetas, 120 pasos) y puede utilizarse como plantilla reproducible para nuevos adaptadores de idioma.
- Generación de explicaciones de código en inglés dirigidas a audiencias de India: el modelo base es fuerte en código y el adaptador añade la capacidad de cambiar de registro entre inglés, hindi y hinglish.
- Investigación académica sobre adaptación multilingüe de modelos de código: útil como caso de estudio de bajo coste de cómputo, siempre que se documente que la calidad no está validada.
- Integración en pipelines PEFT/transformers: el formato safetensors permite cargar el adaptador con `PeftModel.from_pretrained` y plegarlo con `merge_and_unload` para servir con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: `train_loss` de 0,07842897491160936, `eval_loss` de 3,817228078842163, 60 épocas y 120 pasos sobre 11 filas de entrenamiento y 1 de evaluación. El autor indica explícitamente que estas cifras no constituyen un benchmark de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-Coder-3B-Instruct; en fp16 se estima en torno a 6-7 GB para pesos más overhead de contexto; en cuantización 4-bit, menos de 3 GB. El adaptador LoRA añade 0,1 GB en disco. Valores orientativos, no publicados por el autor.
- GPU recomendadas: cualquier GPU con 8 GB o más para fp16 (por ejemplo, RTX 3070/4060 Ti) o con 4 GB para cuantizaciones 4-bit; A100/H100 solo si se agrupa en lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB para fp16 y en inferiores con cuantización.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` + `merge_and_unload`); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información proporcionada.
- Latencia y throughput: no disponibles; únicamente se conoce el rendimiento de entrenamiento (1,796 muestras por segundo en la configuración descrita).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atinl99/qwen-coder-3b-hindi-adapter | 3B base + LoRA | No disponible (base) | Adaptador LoRA para hindi/hinglish en coder | qwen-research | Hugging Face (PEFT) |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | No disponible en la información | Modelo base de código | qwen-research | Hugging Face |
| Adaptadores de idioma similares en Qwen2.5-Coder | No disponibles en la información | No disponible | LoRA sobre el mismo base | Variable | No disponible |

No se dispone de benchmarks comparativos ni de alternativas directamente equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Calidad no validada: el entrenamiento se realizó con 11 filas y 1 fila de evaluación; el autor lo describe como smoke test, no como benchmark.
- Riesgo de alucinación y errores de código: el modelo base no incluye moderación ni verificación; el adaptador no añade salvaguardas. Validar el código y los hechos antes de usar las salidas.
- Alcance de idiomas restringido: solo hindi, hinglish e inglés; otros idiomas quedan fuera del alcance declarado del adaptador.
- Licencia restrictiva: `qwen-research` (etiqueta `license: other`); revisar antes de redistribuir o usar comercialmente, ya que se aplica a los derivados del modelo base.
- Dependencia obligatoria del modelo base: el repositorio solo contiene el adaptador; no es un modelo autónomo y debe cargarse con `PeftModel` sobre Qwen2.5-Coder-3B-Instruct.
- Sin soporte documentado de tool calling, agentes o ejecución de herramientas para este adaptador.
- Formato de prompt acoplado al router REX: las filas de entrenamiento usan un prompt de sistema y una directiva por idioma específicos; puede degradar fuera de ese formato.

## Enlaces

- Hugging Face: https://huggingface.co/Atinl99/qwen-coder-3b-hindi-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
