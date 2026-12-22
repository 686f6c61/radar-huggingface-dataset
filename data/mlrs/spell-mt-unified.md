# MLRS/spell-mt-unified

## Resumen

MLRS/spell-mt-unified es un modelo de correccion ortografica y gramatical (GEC) para maltes, desarrollado por el grupo MLRS (Language and Speech Technology Research Group) de la Universidad de Malta en el marco del proyecto SPELL-MT. Se trata de un ajuste fino de `MLRS/BERTu` (BERT multilingue) que internamente funciona como un etiquetador de tokens (token-classification edit tagger) y se expone mediante un script `pipeline.py` independiente que ofrece una interfaz de texto a texto.

El modelo resuelve la tarea de detectar y corregir errores ortograficos y gramaticales en maltes, un idioma de bajos recursos donde las herramientas de correccion son escasas. Con 127,48 millones de parametros y una ventana de contexto de 512 tokens, esta disenado para integrarse en correctores ortograficos, editores y pipelines de procesamiento de texto en maltes. Su relevancia actual radica en que forma parte de una iniciativa financiada publicamente (Xjenza Malta y Malta Digital Innovation Authority) para liberar datos y modelos abiertos que permitan construir herramientas de correccion en maltes bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BERTu, BERT multilingue ajustado), etiquetador de tokens con envoltorio text-to-text |
| Parametros totales | 127.480.739 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length=512, truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | maltes (mt) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `MLRS/BERTu`, un BERT multilingue adaptado al maltes, y se ajusta como etiquetador de tokens para la tarea de correccion gramatical y ortografica. Internamente predice etiquetas de edicion por token, pero el repo incluye un `pipeline.py` independiente que envuelve el modelo para ofrecer inferencia de texto a texto, de modo que el usuario recibe directamente la frase corregida. El preprocesado normaliza espacios en blanco y saltos de linea a espacios simples antes de la tokenizacion, y trunca las entradas a 512 tokens.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El proyecto SPELL-MT tiene como objetivo explicito desarrollar y liberar datasets y modelos abiertos para habilitar herramientas de correccion ortografica en maltes, por lo que el ajuste fino se enmarca en esa iniciativa de recursos para una lengua de bajos recursos.

## Capacidades

- Correccion ortografica y gramatical en maltes (grammar error correction).
- Deteccion de errores mediante etiquetado de tokens (token classification).
- Inferencia de texto a texto a traves del envoltorio `pipeline.py` incluido en el repositorio.
- Normalizacion de espacios en blanco y saltos de linea antes de la tokenizacion.
- Procesamiento de entradas de hasta 512 tokens (las entradas mas largas se truncan).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Correccion de textos en maltes en editores y procesadores de texto: el modelo recibe una frase con errores y devuelve la version corregida, integrándose como servicio de sugerencias ortograficas y gramaticales.
- Revision de contenido editorial en maltes: articulos, comunicados o documentacion institucional pueden pasar por el modelo para detectar y corregir erratas antes de publicacion.
- Preprocesado de corpus en maltes: limpieza automatica de textos extraidos de fuentes web o documentos antes de usarlos en tareas de NLP posteriores.
- Sistemas de atencion al ciudadano en maltes: correccion de formularios y mensajes de usuarios para mejorar la calidad de las comunicaciones automaticas.
- Herramientas educativas de aprendizaje de maltes: el modelo puede senalar y corregir errores en ejercicios de estudiantes, sirviendo de apoyo en plataformas de aprendizaje de idiomas.
- Integracion en pipelines de datos: al exponerse como script Python independiente con `GECPipeline`, puede llamarse desde procesos batch para corregir lotes de frases en un flujo de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 127,48 millones de parametros, la inferencia en precision completa (fp32) ronda los 0,5 GB de pesos, y en fp16 aproximadamente 0,25 GB, mas el overhead de activaciones.
- GPU recomendadas: no se especifican; por tamano, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) y tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, dado su tamano reducido.
- Opciones de despliegue: el repositorio proporciona un `pipeline.py` standalone que usa `torch`, `transformers` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Requisitos de entorno: Python 3.10+.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la categoria de correctores gramaticales y ortograficos para maltes, un nicho con pocas alternativas publicas conocidas; no se han encontrado datos de comparacion en la informacion disponible.

## Limitaciones y advertencias

- Entradas truncadas a 512 tokens: los textos mas largos pierden informacion a partir de ese limite.
- Solo soporta maltes (mt); no esta entrenado para otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de etiquetado de edicion, el riesgo de generar texto nuevo es limitado, pero no se han publicado evaluaciones al respecto.
- Licencia MIT: permite uso comercial con atribucion, sin restricciones adicionales documentadas.
- El modelo requiere cargar un script Python externo (`pipeline.py`) desde el repositorio, lo que implica ejecutar codigo descargado del Hub; conviene revisar dicho script antes de usarlo en produccion.
- No se documentan cuantizaciones disponibles ni formatos GGUF, por lo que el despliegue se limita al stack PyTorch/Transformers.
- No se han publicado benchmarks que permitan estimar su precision en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MLRS/spell-mt-unified
- Web del proyecto SPELL-MT: https://nlpgroup.research.um.edu.mt/spell-mt/
