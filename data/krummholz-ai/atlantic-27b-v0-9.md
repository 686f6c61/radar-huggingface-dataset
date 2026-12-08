# krummholz-ai/Atlantic-27B-v0.9

## Resumen

Atlantic 27B v0.9 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Krummholz AI, orientado a tareas de lectura de registros, extracción de mediciones y evaluacion de la confianza en la evidencia. Sus dominios centrales son la pesca y la silvicultura, y el modelo esta entrenado para consultar fuentes externas en lugar de responder de memoria. Se construye sobre Qwen/Qwen3.8-27B mediante ajuste supervisado con adaptadores de rango 8 en las redes de lenguaje y vision.

El modelo emplea la arquitectura Qwen3.5 de generacion condicional (identificada en su configuracion), con 27.356.728.560 parametros totales. El checkpoint raiz es un Transformer BF16 autonomo que incluye procesador de imagen, tokenizador, modelo de lenguaje y pesos de vision entrenados. La longitud de contexto no esta especificada en la informacion disponible; el ejemplo de despliegue con llama.cpp usa `-c 8192`.

Es relevante ahora porque ilustra un patron de diseno poco comun: el modelo asume que no sabe y delega en un kit de busqueda de solo lectura (biblioteca Krummholz, Wikipedia, indice de sitios con copias en Internet Archive, calculadora exacta) que el propio modelo no puede configurar. La version v0.9 quedo marcada como obsoleta el 7 de diciembre de 2026, sustituida por Atlantic 27B 1.0, y se mantiene unicamente por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 de generacion condicional (image-text-to-text) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ejemplo de despliegue con 8192 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repo; BF16 en el checkpoint raiz |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y conserva su arquitectura Qwen3.5 de generacion condicional, con torre de vision integrada y procesador de imagen propio. El entrenamiento consistio en recuperar el estado previo de la generacion 3 de Atlantic (verificando modelo y bases originales) y aplicar ajuste supervisado con adaptadores LoRA de rango 8 tanto en la red de lenguaje como en la de vision. El export de release se realizo con PyTorch 2.14.0, Transformers 5.22.2 y PEFT 0.22.0 sobre una H100 en BF16 con SDPA.

El conjunto de entrenamiento cubrio 8.082 ejemplos, de los cuales 2.983 eran presentaciones condicionadas por imagen y 629 tareas de caladeros del area del Golfo de Maine. El procesador conto 8.682.702 tokens totales: 674.415 tokens de salida supervisada y 1.302.820 tokens visuales. Algunos graficos son renderizados de registros con fuente, los datos de radar HF muestran corrientes superficiales historicas y las comparaciones de especies usan capturas de prospeccion observadas. Hay un detalle relevante de gobernanza de datos: Hayven reviso 64 casos a ciegas, esos juicios influyeron en el grader revisado y en los ejemplos para ensenar incertidumbre, y tanto los 64 casos como sus fuentes relacionadas se excluyeron de la epoca de ajuste supervisado. El repositorio incluye un prompt constitucional que describe la identidad del modelo y sus expectativas de uso de evidencia.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento activado por defecto (etiquetas think), tal como se entreno.
- Comprension de imagenes: lectura de registros, hojas de datos, graficos y tablas renderizadas a partir de fuentes.
- Extraccion de mediciones concretas y evaluacion explicita del grado de confianza de la evidencia.
- Uso de herramientas de solo lectura mediante el kit de busqueda: biblioteca Krummholz, Wikipedia, indice de sitios permitidos con copias en Internet Archive, fetch de paginas con cita literal y calculadora exacta.
- Busqueda web opcional mediante clave de API de Brave Search.
- Respuesta abstenida ("no lo se") cuando no dispone de herramientas o evidencia suficiente.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de function calling generico fuera del kit: no documentado.

## Casos de uso

- Lectura de partes de captura y caladeros: el modelo recibe la imagen de la hoja de registro y extrae pesos por lance, contrastando la cifra con la fuente citada antes de responder.
- Auditoria de inventarios forestales: a partir de tablas escaneadas, identifica la medicion solicitada y senala si el dato procede de un registro con fuente o de un grafico renderizado.
- Asistente de investigacion con trazabilidad: con el kit de busqueda activo, cada afirmacion se apoya en una pagina recuperada y citada palabra por palabra, lo que permite auditar la respuesta.
- Control de calidad de datos cientificos: el modo de absto no permite fabricar cifras cuando falta evidencia, util para pipelines donde un dato inventado es peor que un hueco.
- Soporte interno sobre normativa y documentacion tecnica: usando el indice de sitios permitidos y las copias en Internet Archive, responde consultas acotadas a fuentes corporativas sin salir a la web abierta.
- Analisis de corrientes superficiales historicas: interpreta paneles de radar HF y responde preguntas sobre la evolucion temporal representada.
- Despliegue local en estaciones de campo: el GGUF Q4_K_M con llama-server permite ejecutar el modelo en hardware modesto sin dependencia de servicios de pago.

## Benchmarks y rendimiento

La model card describe una evaluacion de 48 casos de desarrollo emparejados, con el mismo prompt, evidencia, imagen y acceso a herramientas para cada modelo, y 96 intentos revisados por evaluadores de IA ciegos contra los registros fuente y los recibos de replay. Sin embargo, no se publican las puntuaciones numericas resultantes.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 55 GB solo para pesos (27.356 millones de parametros a 2 bytes), mas overhead de activaciones, cache KV y torre de vision; en la practica requiere multiples GPU o una GPU de 80 GB con margen ajustado.
- VRAM estimada para GGUF Q4_K_M: en torno a 16-18 GB de pesos, con margen adicional para contexto y vision; el repo completo pesa 92,9 GB, pero la descarga selectiva del GGUF reduce el footprint.
- GPU recomendadas: H100 (usada en el export oficial en BF16 con SDPA), A100 80 GB para BF16, RTX 4090 24 GB para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en configuracion Q4_K_M y con contexto limitado (el ejemplo oficial usa 8192 tokens).
- Opciones de despliegue: llama.cpp / llama-server (soporte oficial en la model card), cualquier servidor con endpoint OpenAI-style `/v1/completions` para el checkpoint BF16, y Transformers con `AutoModelForImageTextToText` y `AutoProcessor`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| Atlantic 27B v0.9 | 27,36 B | no disponible | imagen-texto | apache-2.0 | obsoleto (sustituido por 1.0) |
| Qwen/Qwen3.8-27B (base) | 27 B (aprox.) | no disponible | texto (base del ajuste) | no disponible en esta ficha | activo |
| Atlantic 27B 1.0 | no disponible | no disponible | imagen-texto | no disponible en esta ficha | sucesor oficial |

No se dispone de datos de rendimiento comparativo publicados para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo marcado como deprecated desde el 7 de diciembre de 2026: los archivos se conservan sin cambios por reproducibilidad y no reciben soporte. Para uso nuevo debe considerarse Atlantic 27B 1.0.
- Sin el kit de busqueda configurado, el modelo responde solo aquello de lo que esta seguro y se abstiene en el resto; un chat plano no reproduce el comportamiento de entrenamiento.
- La busqueda web envia la pregunta exacta al servicio de busqueda; para consultas sensibles debe usarse `--no-web-search`.
- El modelo no elige que se busca ni a que sitios se conecta: el indice esta restringido a una lista de permitidos.
- Riesgo de alucinacion: mitigado por diseno (abstencion y citas literales), pero no eliminado, especialmente cuando se desactiva el kit o se fuerza el modo sin herramientas.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus esta fuertemente sesgado hacia pesca y silvicultura del Atlantico noroeste (Golfo de Maine), lo que limita su generalidad fuera de ese dominio.
- Idiomas soportados: no disponibles; no hay garantia documentada de calidad multilingue.
- Longitud de contexto: no declarada; el ejemplo oficial limita a 8192 tokens.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen subyacente puede tener condiciones propias que conviene verificar antes de produccion.
- El repositorio distribuye pesos, no los registros fuente privados usados en entrenamiento, lo que limita la reproducibilidad completa de la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Sucesor: https://huggingface.co/krummholz-ai/Atlantic-27B-1.0
- Pagina del modelo: https://krummholz.ai/llms/atlantic/
- Notas de release: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9/blob/main/RELEASE.md
- Codigo publico: https://github.com/hayvenmjackson/krummholz-llms-alpha/tree/main/releases/atlantic-27b-v0.9
- Guia del kit de busqueda: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9/blob/main/search/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
