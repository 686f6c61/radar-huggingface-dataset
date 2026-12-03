# clouddevaakash/murmur-cleanup-1.2b-fp16

## Resumen

murmur-cleanup-1.2b-fp16 es la version fusionada y sin cuantizar (fp16) de un ajuste fino de LiquidAI/LFM2.5-1.2B-Instruct, orientado especificamente a la limpieza de texto dictado. El modelo lo publica el usuario clouddevaakash partiendo del checkpoint LoRA `lf1-o5-lfm12-s3409` fusionado sobre el modelo base de Liquid AI en la revision `b9d816ab`. Su proposito es recibir transcripciones crudas de dictado (con muletillas, repeticiones, puntuacion ausente y errores de reconocimiento de voz) y devolver un texto corregido, puntuado y legible.

El modelo es relevante porque cubre una tarea concreta y muy demandada en productos de voz: el postprocesado de transcripciones ASR antes de que lleguen al usuario final o a un sistema posterior. Con 1.170.340.608 parametros reales segun los pesos en safetensors, se situa en el rango de modelos pequenos desplegables en hardware modesto, lo que permite ejecutarlo en local o en el borde.

Se distribuye en formato safetensors bajo licencia lfm1.0 (etiquetada como "other" en Hugging Face) y sirve como fuente para las compilaciones MLX en macOS y GGUF en Windows que el mismo autor mantiene en la version cuantizada. La model card es muy escueta: remite a la ficha de la release cuantizada para el formato de entrada, la evaluacion y los detalles de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia Liquid Foundation Models, segun tag `lfm2`); detalles internos no disponibles |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (esta release); existen builds MLX y GGUF en la release cuantizada del autor |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `license:other` en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en LiquidAI/LFM2.5-1.2B-Instruct, un transformer de la familia LFM2 de Liquid AI con 1.170.340.608 parametros. Sobre ese modelo base se aplico un ajuste fino con LoRA (checkpoint `lf1-o5-lfm12-s3409`) entrenado con los datos de limpieza de Murmur, y posteriormente se fusionaron los adaptadores en los pesos base, dando lugar a esta release fp16 sin cuantizar. La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales.

La innovacion practica de esta publicacion es de empaquetado mas que de arquitectura: al ofrecer los pesos fusionados y sin cuantizar, el autor proporciona una fuente limpia y reproducible para generar variantes MLX (macOS) y GGUF (Windows). Esto simplifica la conversion a otros formatos y evita depender de adaptadores LoRA separados en tiempo de inferencia.

## Capacidades

- Limpieza de texto dictado: correccion de puntuacion, eliminacion de muletillas y repeticiones, y normalizacion del texto transcrito.
- Generacion de texto conversacional, heredada del modelo base Instruct.
- Postprocesado de salidas ASR antes de su presentacion al usuario o de su envio a otro sistema.
- Conversacion multi-turno en formato Instruct, segun la naturaleza del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada (el modelo es de texto).

## Casos de uso

- Limpieza de transcripciones de dictado: el modelo recibe la salida cruda de un motor ASR y devuelve el texto con puntuacion, mayusculas y sin repeticiones, listo para pegar en un correo o documento.
- Integracion en aplicaciones de notas por voz: se puede encadenar detras de un motor de reconocimiento de voz para que el usuario vea texto legible en lugar de una transcripcion literal con errores.
- Postprocesado en pipelines de subtitulado: normaliza y puntua segmentos generados por ASR antes de exportarlos a formatos de subtitulos, mejorando la legibilidad.
- Asistentes de voz en local: al ser un modelo de 1,17 mil millones de parametros en fp16, puede ejecutarse en equipos de sobremesa o portatiles con GPU consumer, lo que permite limpiar dictado sin enviar audio o texto a la nube.
- Generacion de builds para plataformas de escritorio: esta release sirve como origen para convertir a MLX (macOS) y GGUF (Windows), de modo que un mismo modelo de limpieza puede distribuirse en aplicaciones nativas de ambos sistemas.
- Correccion de texto en herramientas de accesibilidad: personas que dependen del dictado pueden obtener una salida mas clara y corregida antes de revisarla o enviarla.
- Preprocesado para sistemas posteriores: limpiar el texto dictado antes de pasarlo a un LLM mayor o a un motor de busqueda reduce ruido y mejora la calidad de las consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,3-2,5 GB solo para los pesos, mas el overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para fp16; una RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamano, aunque pueden usarse para lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas; con cuantizacion a 8 bits o 4 bits (builds GGUF) cabria en GPUs con 4 GB o incluso en CPU.
- Opciones de despliegue: transformers (formato nativo de esta release), llama.cpp u Ollama a partir de la build GGUF, MLX en macOS, y servidores compatibles con la API de transformers (por ejemplo TGI o vLLM, aunque no se confirma soporte explicito de LFM2 en ellos).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| murmur-cleanup-1.2b-fp16 | 1,17 B | no disponible | lfm1.0 | Hugging Face (safetensors) |
| LiquidAI/LFM2.5-1.2B-Instruct (modelo base) | 1,2 B (aprox.) | no disponible | lfm1.0 | Hugging Face |
| Alternativas especializadas en limpieza de dictado | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es minima y remite a la release cuantizada para el formato de entrada y la evaluacion; conviene consultar esa ficha antes de integrar el modelo.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de limpieza de dictado; el ajuste fino puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion: como cualquier modelo generativo, puede introducir o alterar contenido al "limpiar" el texto; en dictado juridico, medico o financiero requiere revision humana.
- Licencia lfm1.0: es una licencia propia de Liquid AI, no una licencia open source estandar; hay que revisar sus terminos antes de uso comercial.
- No se confirma soporte de tool calling, agentes ni contexto largo; no debe asumirse por herencia del modelo base sin verificacion.
- El modelo esta pensado como fuente para conversiones (MLX, GGUF); para produccion en CPU o GPU limitada probablemente sea preferible la release cuantizada del mismo autor.
- Fecha de creacion en Hugging Face (2026-11-30) y ausencia de likes o documentacion adicional: senales de un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clouddevaakash/murmur-cleanup-1.2b-fp16
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio de Liquid AI: https://github.com/LiquidAI
- No se han encontrado en la informacion disponible enlaces a papers, blogs, demos ni a la release cuantizada referenciada en la model card.
