# mawbbot/mawbt-qwen05b-hatesp

## Resumen

`mawbbot/mawbt-qwen05b-hatesp` es un adaptador LoRA publicado en Hugging Face por el usuario `mawbbot`, construido sobre el modelo base `Qwen/Qwen2.5-0.5B`. Se distribuye como repositorio PEFT (no como pesos completos), con la librería `peft` y el pipeline `text-generation` declarados en sus metadatos. Por el nombre del identificador (`hatesp`) y el tipo de tarea, se infiere que el ajuste se orienta a deteccion o clasificacion de discurso de odio en espanol, aunque la model card no lo confirma de forma explicita.

El modelo base, Qwen2.5-0.5B, es un transformer decoder-only de 0,5 mil millones de parametros desarrollado por Alibaba Cloud, con una ventana de contexto nativa de 32.768 tokens en la familia Qwen2.5. El adaptador hereda esa arquitectura y tamano efectivo: el LoRA no anade parametros permanentes en inferencia una vez fusionado, por lo que el coste computacional final es el del modelo base.

La relevancia de esta ficha es limitada pero util como referencia de un caso concreto: un adaptador pequeno, de autor individual, sin documentacion tecnica, sin licencia declarada y sin metricas publicadas. Sirve para ilustrar el patron de repositorios PEFT de bajo perfil y para advertir sobre los riesgos de usar modelos sin trazabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA no declara rango ni numero de parametros; el modelo base tiene 0,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; el modelo base Qwen2.5-0.5B soporta 32.768 tokens nativos |
| Tipos de cuantizacion | No disponible (los adaptadores PEFT se suelen fusionar y cuantizar a posteriori en el modelo base: fp16, bf16, int8, int4, GGUF) |
| Idiomas soportados | No disponibles en la ficha; el modelo base Qwen2.5 soporta mas de 29 idiomas, entre ellos espanol |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se publica como un modulo PEFT con tecnologia LoRA (Low-Rank Adaptation), segun las etiquetas `peft`, `lora` y `base_model:adapter:Qwen/Qwen2.5-0.5B`. Esto implica que el repositorio contiene unicamente las matrices de bajo rango insertadas en las capas del transformer base, no los pesos completos. Para utilizarlo es necesario cargar primero `Qwen/Qwen2.5-0.5B` y aplicar el adaptador mediante `PeftModel.from_pretrained`, o bien fusionarlo con `merge_and_unload` para obtener un modelo estandar.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, el rango LoRA, la tasa de aprendizaje, el regimen de precision (fp16, bf16, fp32) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card es la plantilla por defecto de Hugging Face con todos los campos marcados como `[More Information Needed]`. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, atencion con ventana deslizante, etc.). El unico enlace tecnico presente es la referencia al articulo `arxiv:1910.09700` (Lacoste et al., 2019), que aparece en la plantilla de impacto ambiental y no describe el modelo.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-0.5B.
- Conversacion multi-turno, segun la etiqueta `conversational` del pipeline.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,5B del modelo base.
- Generacion de codigo y matematicas basicas, con las limitaciones propias de un modelo de 0,5B.
- Soporte multilingue heredado de Qwen2.5 (mas de 29 idiomas, incluido el espanol), aunque el ajuste LoRA podria haber sesgado el comportamiento hacia el espanol.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion disponible.
- No se documenta ninguna capacidad especifica adicional del adaptador (clasificacion, moderacion, etc.), mas alla de lo que sugiere el sufijo `hatesp` del identificador.

## Casos de uso

- Clasificacion o moderacion de contenido en espanol: si el adaptador se entreno para detectar discurso de odio, podria usarse como filtro previo en pipelines de comentarios o foros. Requiere validacion propia, ya que no hay metricas publicadas.
- Prototipado rapido de ajuste fino: sirve como ejemplo de como aplicar LoRA sobre Qwen2.5-0.5B para tareas de clasificacion o generacion en espanol con recursos muy limitados.
- Experimentacion academica con modelos pequenos: util para estudiar el efecto de LoRA en modelos de 0,5B y comparar con el modelo base sin ajustar.
- Investigacion sobre sesgos y toxicidad: el propio adaptador, si detecta discurso de odio, puede emplearse como sonda para analizar como modelos pequenos representan contenido toxico.
- Despliegue en entornos con restricciones de hardware: al caber en CPU o en GPU de gama baja (menos de 2 GB en fp16), permite ejecutar inferencia en portatiles o dispositivos edge.
- Educacion y demostraciones: como ejemplo didactico de un repositorio PEFT minimo, sin infraestructura pesada, para ensenar el flujo `base_model + adapter`.
- Filtrado de datos de entrenamiento: si el adaptador clasifica toxicidad, puede usarse para limpiar corpus en espanol antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para el modelo base de 0,5B (sin contar el adaptador, que anade unos pocos MB); alrededor de 0,5 GB en cuantizacion int8 y 0,3 GB en int4/GGUF Q4.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida. En servidor, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), fusion con `merge_and_unload` y posterior uso con vLLM, llama.cpp, Ollama o TGI tras conversion a GGUF. El adaptador en si no se puede servir directamente con llama.cpp sin fusionarlo antes.
- Latencia y throughput estimados: no disponibles. Para un modelo de 0,5B en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo), pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `mawbbot/mawbt-qwen05b-hatesp` | 0,5B (base) + LoRA | No disponible (base: 32.768) | No disponible | Hugging Face, 0 descargas | Adaptador PEFT sin documentacion ni metricas |
| `Qwen/Qwen2.5-0.5B` | 0,5B | 32.768 | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5B | 32.768 | Apache 2.0 | Hugging Face | Version ajustada para instrucciones, con evaluaciones oficiales |
| `microsoft/Phi-3-mini-4k-instruct` | 3,8B | 4.096 | MIT | Hugging Face | Alternativa de mayor tamano y contexto mas corto |

La comparativa directa con el modelo base es la mas informativa: el adaptador no aporta parametros nuevos en inferencia tras fusion, por lo que su rendimiento dependera de la calidad del ajuste LoRA, que no esta documentada. Frente a alternativas como Phi-3-mini, el modelo es mucho mas pequeno y cabe en hardware mas modesto, a costa de capacidad de razonamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El modelo base Qwen2.5-0.5B tiene sesgos inheritos de su dataset de entrenamiento, y un ajuste LoRA sobre datos no documentados puede amplificarlos.
- Riesgo de alucinacion: alto, especialmente en un modelo de 0,5B; el adaptador no mitiga esta limitacion y podria agravarla si el ajuste se hizo con datos ruidosos.
- Limitaciones de contexto o idioma: el adaptador no declara idiomas ni contexto; se hereda del modelo base (32.768 tokens, mas de 29 idiomas), pero el ajuste podria haber reducido el rendimiento fuera del espanol.
- Restricciones de licencia: la licencia no esta disponible, lo que impide usar el adaptador en produccion comercial con garantias legales. El modelo base Qwen2.5-0.5B es Apache 2.0, pero el adaptador no hereda automaticamente esa licencia.
- Caveats para produccion: repositorio sin descargas ni likes, model card sin rellenar, sin metricas, sin dataset declarado y sin autor identificable mas alla del usuario `mawbbot`. No se recomienda su uso en produccion sin una evaluacion independiente y sin aclarar la licencia.
- El tamano del repo es de 0,0 GB, lo que sugiere que el adaptador es muy pequeno o que los archivos no se han subido correctamente; conviene verificar el contenido real del repositorio antes de usarlo.
- No hay informacion sobre el procedimiento de entrenamiento, por lo que no se puede auditar si el ajuste introduce comportamientos no deseados (por ejemplo, sobreajuste a un unico dominio o a una unica etiqueta).

## Enlaces

- Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-hatesp
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Articulo citado en la plantilla (impacto ambiental, no describe el modelo): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental mencionada en la model card: https://mlco2.github.io/impact
- Repositorio PEFT: https://github.com/huggingface/peft
