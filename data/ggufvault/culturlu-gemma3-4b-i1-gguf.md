# ggufvault/CulTURLU-Gemma3-4B-i1-GGUF

## Resumen

CulTURLU-Gemma3-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo CulTURLU-Gemma3-4B, un ajuste fino de google/gemma-3-4b-it orientado a la cultura turca y al bilinguismo turco-ingles. La cuantizacion la ha realizado el usuario ggufvault empleando llama.cpp con un perfil de calibracion iMatrix (corpus bartowski_v6, que mezcla chat multi-turno, tool calling, razonamiento matematico y codigo). El repositorio se publico el 27 de diciembre de 2026 y contiene ficheros IQ4_NL e IQ4_XS de aproximadamente 2,49 GB, pensados para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 3.880.263.168 parametros (aproximadamente 4,30 B segun la model card), deriva de la familia Gemma 3 y conserva la arquitectura Gemma3ForConditionalGeneration, lo que le permite procesar entradas de imagen y texto. Su relevancia radica en dos aspectos: primero, mejora el rendimiento del modelo original en tareas especificas de turco (CulTURLU-Bench pasa de 0,528 a 0,653 y HellaSwag-TR de 0,492 a 0,520) a costa de una ligera perdida en ingles (GSM8K baja de 0,759 a 0,750); segundo, ofrece una distribucion GGUF ligera y lista para consumer GPU con cuantizacion no lineal IQ y proteccion de tensores de salida/embedding en Q8_0.

Al tratarse de un repositorio de cuantizacion y no de un modelo nuevo, la ficha refleja tanto las especificaciones del fichero GGUF como las caracteristicas heredadas del modelo base. No hay descargas ni "likes" registrados en el momento de la consulta, lo que indica que es un lanzamiento reciente y con poca validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForConditionalGeneration (transformer multimodal, familia Gemma 3) |
| Parametros totales | 3.880.263.168 en pesos completos del Hub; 4,30 B segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS, IQ4_NL (este repo i1); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado ggufvault/CulTURLU-Gemma3-4B-GGUF |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |
| Metodo de cuantizacion | IQ no lineal con calibracion iMatrix y proteccion `sota_protect` en tensores de salida/embedding (Q8_0) |
| Corpus de calibracion | bartowski_v6 (Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K, python_code_instructions_18k_alpaca) |
| Plantilla de chat | Gemma (embebida en tokenizer.chat_template, 1.531 caracteres, compatible con --jinja) |
| Tokens de parada | `<end_of_turn>` y `<bos>` |
| Defaults de generacion | top_p=0,95, top_k=64 |
| Tamano del repositorio | 5,1 GB |
| Tamano del fichero IQ4_XS | 2,49 GB (recomendado por el autor) |

## Arquitectura y entrenamiento

El modelo base CulTURLU-Gemma3-4B es un ajuste fino sobre google/gemma-3-4b-it. Hereda la arquitectura de Gemma 3 para generacion condicional (Gemma3ForConditionalGeneration), que combina un cortex textual con mecanismos de atencion y una torre visual para entradas de imagen, lo que se refleja en el pipeline declarado como image-text-to-text en las etiquetas del Hub. Con 4,30 B de parametros y un unico conjunto denso de pesos, no hay expertos dispersos (MoE) ni encaminamiento condicional.

El entrenamiento del ajuste fino se centro en la cultura y la lengua turca. La model card del base no detalla el numero de tokens de entrenamiento ni la composicion del dataset, aunque compara el modelo resultante con gemma-3-4b-it en 10 benchmarks, mostrando mejoras en pruebas especificas de turco. No se documenta el uso de RLHF ni DPO en la informacion disponible.

La aportacion especifica de este repositorio es la cuantizacion. ggufvault aplico cuantizaciones no lineales IQ (IQ4_XS e IQ4_NL) con llama.cpp y un perfil iMatrix. El corpus de calibracion bartowski_v6 es una mezcla estratificada que incluye conversaciones multi-turno (OpenHermes-2.5), tool calling, razonamiento matematico (GSM8K) y codigo (python_code_instructions_18k_alpaca). Ademas, se protegen los tensores de salida y embedding en Q8_0 para limitar la degradacion en cuantizaciones de solo 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Procesamiento de imagenes junto con texto (heredado del pipeline image-text-to-text del modelo base).
- Razonamiento aritmetico y resolucion de problemas matematicos (GSM8K y GSM8K-TR evaluados en el base).
- Comprension de conocimiento cultural turco, con mejoras medidas en CulTURLU-Bench, TurkishMMLU y MMLU-TR.
- Generation de codigo y scripts, reflejado en el pipeline del base y en el corpus de calibracion (python_code_instructions).
- Soporte de tool calling / function calling reflejado en la calibracion iMatrix y en la plantilla Jinja de chat (Gemma).
- Capacidad de seguir instrucciones, evaluada en la model card con 58 de 60 items frente a 55 de 60 del base original.
- Compatibilidad con motores locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Modo thinking no disponible explicitamente en la informacion proporcionada; las etiquetas think no se mencionan en la model card.

## Casos de uso

- Atencion al cliente en turco: despliegue de un asistente conversacional en Ollama o llama.cpp para soporte en turco con esta cuantizacion IQ4_XS (2,49 GB), que cabe en portatiles con 8 GB de RAM y mantiene el conocimiento cultural especifico medido en CulTURLU-Bench.
- Analisis de imagenes etiquetadas con texto en turco: el pipeline image-text-to-text del base permite clasificar o describir imagenes en aplicaciones de accesibilidad o catalogacion cultural, aunque la cuantizacion IQ4_XS puede degradar la calidad multimodal ligada a la torre visual.
- Generacion de codigo asistida en entornos con poca GPU: la calibracion incluye python_code_instructions_18k_alpaca, por lo que el modelo mantiene un sesgo hacia Python y tool calling; util como autocompletado local en entornos sin conexion.
- Razonamiento matematico en turco: casos escolares o de educacion secundaria en los que el modelo base obtiene 0,498 en GSM8K-TR, suficiente para borradores con revision humana.
- Evaluacion comparativa de cuantizaciones: este repositorio y el otro repo del mismo autor (K-quants Q4_K_M-Q8_0) permiten comparar degradacion IQ frente a K-quants en las mismas tareas turco-ingles al cargar ambos en LM Studio.
- Prototipado de agentes locales con tool calling: el perfil de calibracion cubre function calling y la plantilla Jinja es compatible con --jinja, permitiendo integrar herramientas en llamadas locales.
- Busqueda cultural y Q&A en turco: para aplicaciones de divulgacion cultural donde el sesgo especifico hacia Turquia se demuestra con ventajas de +0,125 en CulTURLU-Bench respecto al Gemma base.

## Benchmarks y rendimiento

Los datos provienen copiados de la model card de ytu-ce-cosmos/CulTURLU-Gemma3-4B (figuras premia de cuantizacion), no de este repositorio GGUF.

| Benchmark | gemma-3-4b-it | CulTURLU-Gemma3-4B |
| --- | ---: | ---: |
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,528 | **0,653** |
| TurkishMMLU (5-shot) | 0,432 | **0,446** |
| MMLU-TR (4-shot) | 0,475 | **0,482** |
| Instruction following (items pasados / 60) | 55 | **58** |
| GSM8K (5-shot) | **0,759** | 0,750 |
| GSM8K-TR (5-shot) | **0,510** | 0,498 |
| ARC-Challenge (25-shot) | **0,608** | 0,590 |
| ARC-TR (25-shot) | **0,494** | 0,468 |
| HellaSwag (10-shot) | 0,756 | **0,764** |
| HellaSwag-TR (10-shot) | 0,492 | **0,520** |

No se han publicado resultados de benchmarks en la informacion disponible sobre la cuantizacion IQ4_XS o IQ4_NL en si; los datos anteriores corresponden al modelo antes de cuantizar. No hay comparativas de PPL o MMLU post-cuantizacion en el repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para IQ4_XS (2,49 GB de fichero): entorno de 4 GB de RAM/VRAM es suficiente para cargar el modelo; en practica se recomienda 6-8 GB para contexto y estado KV.
- IQ4_NL disponible en el repo con tamano similar (exacto no disponible en la informacion proporcionada).
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM o superior funciona (RTX 3060 6 GB, RTX 3090, RTX 4090); tambien A100 o H100 aunque no son necesarias para 4 B con 4 bits.
- Cabe en consumer GPU: si; con IQ4_XS cabe en RTX 3050 6 GB, GTX 1660 Ti 6 GB, RTX 4090 24 GB y en Apple Silicon con 8 GB unificados.
- Opciones de despliegue: llama.cpp (motor de generacion del repo), Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints_compatible.
- Alternativa de mayor calidad: ggufvault/CulTURLU-Gemma3-4B-GGUF con K-quants Q8_0/Q6_K/Q5_K_M/Q4_K_M (mayor tamano y peso).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Plantilla disponible con --jinja, lo que facilita el despliegue en entornos que esperan plantillas Jinja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en turco | Licencia | Formato |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-4B-i1-GGUF (este repo) | 3,88 B en el Hub / 4,30 B card | no disponible | CulTURLU-Bench 0,653; TurkishMMLU 0,446 | gemma | GGUF IQ4_XS/IQ4_NL |
| ytu-ce-cosmos/CulTURLU-Gemma3-4B | 4,30 B | no disponible | Mismos resultados premia de cuantizacion | gemma | safetensors |
| google/gemma-3-4b-it | 4,30 B aprox. | no disponible | CulTURLU-Bench 0,528; TurkishMMLU 0,432 | gemma | safetensors y GGUF comunitarios |
| CulTURLU-Gemma3-4B-GGUF (K-quants) | 3,88 B / 4,30 B | no disponible | No publicado | gemma | GGUF Q8_0-Q4_K_M |

Como comparativa adicional de la misma categoria (modelos multilingues de ~4 B cuantizados en GGUF para local), no se dispone en la informacion proporcionada de modelos equivalentes con evaluacion en turco; la tabla cubre solo la familia Gemma 3.3 emparentada y las dos variantes GGUF del propio autor.

## Limitaciones y advertencias

- Al ser una cuantizacion IQ4_XS de 4 bits, la calidad puede degradarse respecto al base en tareas sensibles como matematicas (GSM8K), codigo o multimodalidad; no hay evaluacion publicada tras cuantizar.
- No hay datos sobre la calidad del componente de vision tras la cuantizacion; la proteccion solo se aplica a tensores de salida y embedding (Q8_0), no se menciona explicitamente la torre visual.
- Sesgos: hereda los sesgos de Gemma 3 y esta ajustado a contenido cultural turco, lo que puede reducir la cobertura de otros dominios; en los benchmarks, el base pierde en ARC-Challenge (0,608 a 0,590) y ARC-TR (0,494 a 0,468).
- Riesgo de alucinacion en idiomas o contextos no cubiertos; solo se declaran soporte de tr y en.
- Licencia gemma: los Gemma Terms of Use aplican restricciones y obligaciones especificas para uso comercial, incluida la prohibicion de usos no permitidos por la Prohibited Use Policy; revisar antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente sin validacion comunitaria.
- La cuantizacion se hizo con corpus de calibracion mayoritariamente en ingles y codigo; tareas en turco pueden verse mas afectadas que las tareas en ingles por no estar en el corpus de calibracion.
- No se especifica la longitud de contexto soportada tras cuantizacion; asumir el contexto del Gemma 3 base no es seguro sin verificar el campo GGUF.
- El campo `--jinja` y la plantilla de chat (1.531 caracteres) estan copiados del base; conflictos con otros motores que no aplican la plantilla Jinja pueden alterar la salida de las plantillas Gemma.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-i1-GGUF
- Modelo base ajustado: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B
- Modelo original de Gemma 3: https://huggingface.co/google/gemma-3-4b-it
- Version K-quants del mismo autor: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero recomendado IQ4_XS: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-i1-GGUF/resolve/main/CulTURLU-Gemma3-4B.i1-IQ4_XS.gguf
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion bartowski_v6: no disponible como enlace en la informacion proporcionada.
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
