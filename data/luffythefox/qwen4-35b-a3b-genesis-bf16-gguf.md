# LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-BF16-GGUF es una reconstruccion numerica del modelo Qwen4-35B-A3B, un transformer multimodal con mezcla de expertos (MoE) publicado originalmente por el equipo Qwen y redistribuido en formato GGUF por unsloth. El autor de esta variante, LuffyTheFox, aplica un procedimiento propio denominado Genesis, descrito como un algoritmo de reconstruccion de datos basado en estadistica matematica que opera directamente sobre los bytes de los tensores sin reentrenar el modelo. Segun la model card, el objetivo es corregir bloques corruptos, desajustes de escala y derivas de media en las distribuciones de pesos para estabilizar las operaciones matriciales durante la inferencia.

El modelo base combina 35 000 millones de parametros totales con 3000 millones activos por token, e incorpora ademas 20 000 millones de parametros en un embedding de n-gramas y 2000 millones en un modulo MTP (multi-token prediction). Su arquitectura hibrida alterna capas de Gated DeltaNet (atencion lineal) con capas de Qwen Sparse Attention, intercalando bloques MoE de 256 expertos. Declara una longitud de contexto nativa de 1 048 576 tokens y capacidades de vision mediante un codificador de imagen separado.

La relevancia de esta ficha es doble: por un lado documenta las especificaciones de una familia de modelos de contexto ultralargo con atencion hibrida; por otro, advierte de que la variante Genesis es una modificacion no oficial cuyos beneficios no estan verificados de forma independiente. El repositorio tiene 886 descargas y 2 likes en el momento de la consulta, y su licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder: capas Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, con MoE en cada bloque |
| Parametros totales | 35B (mas 20B de embedding n-gramas y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1 048 576 tokens (nativa) |
| Tipos de cuantizacion | GGUF en varias cuantizaciones; el autor recomienda MXFP4; el repositorio se distribuye como BF16-GGUF |
| Idiomas soportados | Ingles, chino y multilingue (segun tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base); vision requiere archivo mmproj adicional |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con un diseno hibrido poco habitual. El layout de 40 capas se organiza en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguidos de 1 x (Qwen Sparse Attention -> MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Ademas incluye un residual con puerta de 4 ramas y rango de cuello de botella 256, una embedding de tokens de 248 320 entradas (con padding) y una embedding de n-gramas de 10 millones de bigramas y trigramas en la capa 2. El modulo MTP consta de una capa entrenada con multiples pasos, orientada a decodificacion especulativa.

La model card indica que el modelo paso por preentrenamiento y postentrenamiento, pero no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La variante Genesis no reentrena: aplica una transformacion numerica sobre los pesos para corregir lo que el autor describe como pesos saturados, desajustes de escala entre capas, deriva de media, bloques de ceros no dispersos y espectros de pesos distorsionados. No se aportan metricas, ablaciones ni comparaciones controladas que respalden la eficacia del metodo.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y en modo pensamiento (etiquetas think), con la recomendacion de mantener al menos 128K de contexto para preservar las capacidades de razonamiento.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante el codificador de vision del modelo base; requiere el archivo mmproj junto al GGUF principal.
- Generacion de codigo y matematicas, heredada de las capacidades del Qwen4-35B-A3B base.
- Soporte multilingue declarado para ingles, chino y otros idiomas, aunque la model card no detalla la cobertura real por idioma.
- Seguimiento de instrucciones de sistema: el autor afirma que el algoritmo Genesis mejora la adherencia al system prompt, sin evidencia cuantitativa publicada.
- Decodificacion especulativa mediante el modulo MTP de una capa entrenado con multiples pasos.
- Compatibilidad con llama.cpp, LM Studio, koboldcpp y otros runtimes GGUF; se recomienda el flag --jinja para el chat template.

## Casos de uso

- Analisis de documentos extensos: con 1 048 576 tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion, lo que resulta util para resumenes y extraccion de entidades sobre corpus largos.
- Revision de codigo en repositorios grandes: la ventana de contexto permite cargar varios modulos simultaneamente y detectar inconsistencias entre ellos; el modulo MTP acelera la generacion en pipelines de revision automatizada.
- Asistentes de atencion al cliente con historial largo: conversaciones multi-turno con memoria de cientos de miles de tokens, utiles en soporte tecnico donde el cliente aporta registros y capturas de pantalla que el modelo puede interpretar gracias al codificador de vision.
- Procesamiento de documentos escaneados: combinacion de OCR implicito y razonamiento sobre formularios, facturas o informes con graficos, aprovechando la entrada image-text-to-text.
- Prototipado en GPU de consumo: con cuantizacion MXFP4 y las opciones de offload de expertos MoE a CPU, el autor indica que puede ejecutarse en una RTX 3060 de 12 GB, lo que facilita pruebas locales sin infraestructura de datacenter.
- Investigacion sobre atencion hibrida: la mezcla de Gated DeltaNet y Sparse Attention con contexto de un millon de tokens lo convierte en un banco de pruebas para estudiar eficiencia de atencion lineal frente a atencion dispersa.
- Roleplay y generacion creativa con instrucciones de sistema estables: el autor orienta parte de la model card a este uso y proporciona plantillas de system prompt y parametros de muestreo recomendados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y tampoco se aportan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El autor menciona una configuracion funcional en una RTX 3060 de 12 GB con cuantizacion MXFP4, forzando el maximo de pesos MoE en CPU y un cache de expertos de 4096.
- GPU recomendadas: no disponible. Por el tamano del modelo base (35B totales, 3B activos), una GPU de datacenter como A100 o H100 permitiria mantener mas capas en VRAM, pero no hay datos publicados de rendimiento.
- GPU de consumo: el autor valida explicitamente la RTX 3060 de 12 GB con offload parcial; el repositorio ocupa 0,9 GB, lo que sugiere que distribuye solo una parte de los pesos o una cuantizacion muy agresiva, sin que la model card lo aclare.
- Despliegue: llama.cpp, LM Studio, koboldcpp y otros runtimes compatibles con GGUF. Se recomienda el flag --jinja. No se mencionan vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: no disponible. El unico parametro de rendimiento sugerido es el cache de expertos MoE de 4096 y el seed 42 para reproducibilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis (esta ficha) | 35B (+20B n-gramas, +2B MTP) | 3B | 1 048 576 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base, via unsloth) | 35B | 3B | 1 048 576 | Apache 2.0 | GGUF, safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base del que deriva. No se dispone de datos de rendimiento comparado con otras familias MoE de tamano similar, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El algoritmo Genesis no cuenta con validacion independiente ni con metricas publicadas; sus afirmaciones sobre mejora de adherencia al system prompt deben tratarse como no verificadas.
- La modificacion de pesos sin reentrenamiento puede degradar capacidades del modelo base de forma no detectable sin evaluaciones exhaustivas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- La cobertura multilingue real no esta detallada; los tags solo declaran ingles, chino y multilingue generico.
- El repositorio ocupa 0,9 GB, un tamano muy inferior al esperable para un modelo de 35B en BF16, lo que sugiere que el contenido publicado no incluye todos los pesos o que la nomenclatura BF16-GGUF no refleja el contenido real; conviene verificar los archivos antes de desplegar.
- La vision requiere un archivo mmproj adicional que debe descargarse por separado.
- Aunque la licencia declarada es Apache 2.0, la modificacion de pesos por un tercero plantea dudas sobre la trazabilidad y el soporte; para produccion conviene partir del modelo base oficial.
- El autor recomienda mantener al menos 128K de contexto para preservar el modo pensamiento, lo que implica un coste de memoria considerable en cualquier despliegue.
- La model card incluye direcciones de criptomonedas para donaciones y canales de contacto personales; no constituyen documentacion tecnica y no deben interpretarse como aval del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Modelo base en GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Perfil del redistribuidor base: https://huggingface.co/unsloth
- Plantilla de system prompt basica: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- Plantilla de system prompt profunda: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
