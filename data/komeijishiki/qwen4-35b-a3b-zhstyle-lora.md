# komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA

## Resumen

Qwen4-35B-A3B-ZhStyle-LoRA es una familia de adaptadores LoRA (PEFT) publicada por el usuario komeijishiki sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El adaptador no modifica los pesos del modelo base: se carga como complemento y su objetivo es readiestrar el comportamiento de escritura en chino del modelo, eliminando vicios estilísticos habituales como cadenas de guiones largos, párrafos de una sola línea, cierres publicitarios o palabras en inglés intercaladas, y reduciendo la adulación y las evasivas.

El repositorio incluye 19 adaptadores y 230 matrices LoRA con rango R64, que cubren el experto compartido, los módulos de atención QSA, GDN y el router del MoE, además de las capas estándar. La model card menciona técnicas como NORA, enmascaramiento de las etiquetas think, RPO anclado (anchored RPO) y LoRA en el router, y recomienda la configuración B con EP0.75. Se mezclan datos de código, tool calling y razonamiento general para no degradar esas capacidades.

Es relevante para quienes necesitan un modelo Qwen4 con salida en chino más natural y controlable mediante system prompt, sin reentrenar el modelo completo ni perder las capacidades de código y herramientas. El adaptador está pensado para uso con la librería PEFT y declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | no disponible (adaptador de 1,6 GB en repo; el base es 35B MoE) |
| Parametros activos | no disponible (modelo base A3B, ~3B activos por token segun nomenclatura Qwen) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el base referenciado es FP8) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B-FP8, un transformer con mezcla de expertos que, segun la model card, incorpora módulos de atención QSA y GDN, un experto compartido y un router. El LoRA tiene rango R64 y afecta a 230 matrices, incluyendo el experto compartido, QSA, GDN y el propio router (router LoRA), lo que permite modular tanto la representación como el enrutamiento hacia expertos. El repositorio contiene 19 adaptadores distintos, lo que sugiere variantes de entrenamiento o configuraciones seleccionables.

El entrenamiento combina datos de escritura en chino con datos de código, tool calling y razonamiento general para preservar esas habilidades. La model card cita técnicas de NORA, enmascaramiento de las etiquetas think durante el ajuste y RPO anclado (anchored RPO), además de DPO como parte del pipeline de preferencias. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto en chino moderno escrito, con estilo más limpio y sin muletillas publicitarias.
- Interruptor de formato de párrafo: con dos espacios de ancho completo al inicio y sin líneas en blanco entre párrafos cuando el system prompt lo solicita.
- Reducción de evasivas y adulación (menos hedging y sycophancy).
- Seguimiento estable de persona cuando se proporciona un system prompt de role-play.
- Conservación de capacidades de código y tool calling gracias a la mezcla de datos.
- Razonamiento general preservado respecto al modelo base.
- Soporte bilingüe chino-inglés.
- Sin system prompt, el adaptador se comporta como el modelo base con un estilo chino más cuidado.

## Casos de uso

- Redacción editorial en chino: generar artículos y ensayos con párrafos completos y sin cierres publicitarios, usando el interruptor de formato de párrafo para adaptarse a la maquetación de destino.
- Role-play y asistentes de personaje: el adaptador mantiene la persona definida en el system prompt de forma estable a lo largo de conversaciones multi-turno.
- Localización de contenido al chino: reescribir textos traducidos para que suenen a chino escrito natural, evitando calcos y palabras en inglés intercaladas.
- Generación de documentación técnica bilingüe: al conservar código y tool calling, puede producir guías en chino con ejemplos de código sin degradar la calidad del snippet.
- Atención al cliente en chino: respuestas menos evasivas y más directas, adecuadas para soporte automatizado donde la claridad importa.
- Pipelines de agentes con herramientas: al mantener el soporte de function calling del base, puede integrarse en flujos que requieran llamadas a APIs y razonamiento multi-paso.
- Creación de contenido de marketing controlado: el estilo evita frases de cierre vacías, útil cuando se busca un tono sobrio y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 1,6 GB en disco; requiere cargar además el modelo base Qwen4-35B-A3B-FP8.
- VRAM estimada para el base en FP8: no disponible con precisión; un modelo MoE de 35B en FP8 requiere del orden de decenas de GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- GPU recomendadas: no disponible en la información; por tamaño del base, orientadas a A100/H100 o GPUs profesionales con suficiente memoria.
- Despliegue: PEFT sobre el base; compatible con frameworks de inferencia que soporten adaptadores LoRA (no confirmado en la información).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-ZhStyle-LoRA | LoRA sobre 35B MoE | no disponible | apache-2.0 | Adaptador de estilo chino |
| Qwen4-35B-A3B (base) | 35B MoE | no disponible | apache-2.0 | Modelo base sin ajuste de estilo |
| Alternativas de estilo chino | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- El adaptador está especializado en chino; su efecto en inglés es limitado y no se documenta.
- Riesgo de alucinación inherente al modelo base; el ajuste de estilo no lo mitiga.
- El interruptor de formato de párrafo depende de que el system prompt lo solicite explícitamente; sin esa instrucción no se activa.
- La licencia Apache 2.0 se hereda del base, pero conviene verificar los términos del modelo Qwen4 subyacente antes de uso comercial.
- No se documentan sesgos específicos del adaptador; los del base persisten.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria disponible.
- No se especifican requisitos de versión de PEFT ni compatibilidad con frameworks de inferencia concretos.

## Enlaces

- Hugging Face: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper referenciado (arXiv:2608.31036): no disponible como URL verificada en la información
