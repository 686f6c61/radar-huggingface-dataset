# atlasmarkz/ecom-posttrain

## Resumen

`atlasmarkz/ecom-posttrain` es un conjunto de adaptadores LoRA publicados por el usuario atlasmarkz sobre el modelo base `Qwen/Qwen3-1.7B`, orientados a evaluar la relevancia de productos en busquedas de comercio electronico en chino. El modelo recibe una consulta de compra y un titulo de producto (con marca, tienda y atributos opcionales) y devuelve una etiqueta ordinal de cuatro niveles: 3 (totalmente relevante), 2 (parcialmente relevante), 1 (debilmente relevante) y 0 (irrelevante), acompanada en la mayoria de variantes de una justificacion breve de cuatro lineas.

El repositorio incluye varias configuraciones de postentrenamiento (SFT, SFT+DPO, SFT+GRPO) sobre 20.000 filas del conjunto `benchen4395/KuaiSearch`, con resultados medidos sobre las 4.643 filas del split de test. La variante recomendada por el autor es `20k/sft`, que obtiene un Macro-F1 de 0,609, una accuracy de 0,631 y un AUC de 0,831; las etapas posteriores de DPO y GRPO no aportan mejoras consistentes.

Es relevante como ejemplo reproducible de ajuste fino con PEFT para una tarea industrial muy concreta (juicio de relevancia en buscadores de e-commerce) sobre un modelo de 1.700 millones de parametros, con codigo de entrenamiento y datos publicados. El repositorio ocupa 1,0 GB e incluye adaptadores de ejecuciones previas mas pequenas que el autor marca como no aptas para uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B) con adaptadores LoRA (PEFT) |
| Parametros totales | 1.700 millones en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA en formato PEFT) |

## Arquitectura y entrenamiento

Sobre el modelo base `Qwen/Qwen3-1.7B` se entrenan adaptadores LoRA mediante la libreria PEFT. La tarea se formula como clasificacion ordinal con generacion de texto: el prompt define cuatro niveles de relevancia y solicita primero un digito (0-3) y despues la justificacion. En la inferencia de ejemplo se usa `enable_thinking=False` y `max_new_tokens=1` cuando solo interesa la etiqueta.

El entrenamiento principal emplea 20.000 filas derivadas del dataset `benchen4395/KuaiSearch` (busqueda de Kuaishou) y se evalua sobre las 4.643 filas del split de test. El autor compara varias recetas: SFT con solo etiqueta humana, SFT con etiqueta y razonamiento ponderando la etiqueta 33 veces, y etapas posteriores de DPO y GRPO, ademas de una variante con pesos iguales por token. Con un unico seed, la ponderacion de la etiqueta resulta decisiva: `20k/sft` alcanza Macro-F1 0,609 frente a 0,507 de la variante con pesos iguales. Las ejecuciones previas de 2.000 filas incluyen una variante que aprendio de explicaciones generadas por DeepSeek-Flash en lugar de Qwen3.5-4B, y una demo sintetica sobre `Qwen/Qwen2.5-0.5B-Instruct` para redactar textos de producto a partir de 360 productos sinteticos (el autor advierte que inventan precios).

## Capacidades

- Clasificacion de relevancia producto-consulta en cuatro niveles ordinales (0 a 3).
- Generacion de una justificacion breve de cuatro lineas tras la etiqueta en las variantes que no son solo etiqueta.
- Procesamiento de titulos de producto con marca, tienda y atributos en lineas separadas (`品牌：`, `店铺：`, `属性：`).
- Funcionamiento en modo sin razonamiento explicito (`enable_thinking=False`) para obtener solo la etiqueta.
- No se documenta soporte de tool calling, agentes, vision, audio ni capacidades multilingues mas alla del chino.

## Casos de uso

- Reranking en buscadores de e-commerce: el adaptador puntua pares consulta-producto y devuelve un nivel de relevancia que puede usarse como senal de ordenacion en la segunda fase del ranking.
- Etiquetado automatico de pares para entrenar modelos de recuperacion: el adaptador puede preanotar grandes volumenes de pares consulta-titulo antes de una revision humana.
- Auditoria de calidad de resultados de busqueda: aplicar el modelo a las consultas principales de un catalogo para detectar consultas con muchos resultados irrelevantes (etiqueta 0) y priorizar correcciones.
- Evaluacion de fichas de producto: comprobar si el titulo y los atributos describen correctamente el producto respecto a las consultas por las que deberia aparecer.
- Filtrado previo en sistemas de recomendacion: descartar candidatos con relevancia baja antes de costosas etapas de personalizacion.
- Analisis de sesgos de catalogo: medir la distribucion de etiquetas por categoria para detectar categorias con cobertura deficiente en el indice.
- Generacion de explicaciones para revisores humanos: las variantes con razonamiento ofrecen una justificacion corta que un anotador puede validar rapidamente.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 4.643 filas del split de test de KuaiSearch (un unico seed de entrenamiento). Macro-F1 promedia las cuatro etiquetas por igual; AUC trata la etiqueta 3 como positiva.

| Carpeta | Entrenamiento | Macro-F1 | Accuracy | AUC |
|---|---|---:|---:|---:|
| `20k/label-only` | Solo etiqueta humana | 0,593 | 0,610 | 0,818 |
| `20k/sft` | Etiqueta y razonamiento, etiqueta contada 33 veces | 0,609 | 0,631 | 0,831 |
| `20k/sft-dpo` | SFT y despues DPO | 0,613 | 0,633 | 0,826 |
| `20k/sft-dpo-grpo` | SFT, DPO y despues GRPO | 0,604 | 0,628 | 0,827 |
| `20k/equal-weights/sft` | Etiqueta y razonamiento, cada token contado una vez | 0,507 | 0,556 | 0,783 |
| `20k/equal-weights/sft-dpo` | SFT y despues DPO | 0,476 | 0,556 | 0,791 |
| `20k/equal-weights/sft-dpo-grpo` | SFT, DPO y despues GRPO | 0,505 | 0,557 | 0,794 |
| `20k/equal-weights/sft-grpo` | GRPO sin DPO | 0,489 | 0,540 | 0,781 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, el modelo base Qwen3-1.7B en fp16 ocupa aproximadamente 3,4 GB de pesos, mas la memoria de activaciones y cache KV; los adaptadores LoRA anaden una cantidad marginal.
- GPU recomendadas: no especificadas por el autor. El ejemplo de la model card usa `dtype=torch.float16` y `device_map="auto"`, lo que permite ejecucion en una unica GPU consumer.
- GPU consumer: cabe previsiblemente en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas mas pequenas si se cuantiza el modelo base (no se documentan cuantizaciones del adaptador).
- Opciones de despliegue: el ejemplo oficial usa `transformers` y `peft`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencias directas del mismo repositorio se pueden considerar las variantes internas de la tabla de benchmarks; respecto a otros modelos de relevancia de busqueda o a tecnicas de reranking supervisado, no hay datos disponibles para comparar.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de busqueda de Kuaishou en chino; no hay evidencia de generalizacion a otros mercados, idiomas o catalogos.
- La entrada se limita a titulos y atributos textuales, sin imagenes; productos cuya relevancia dependa de la apariencia no se evaluan correctamente.
- Algunas etiquetas humanas del conjunto de datos son discutibles, segun el propio autor.
- El modelo puede justificar una etiqueta incorrecta: la explicacion generada no garantiza que el razonamiento sea valido.
- Las variantes de la carpeta `synthetic-demo/` sobre Qwen2.5-0.5B-Instruct inventan precios y no deben usarse en produccion.
- Las carpetas `2k/` se conservan solo como referencia, no para uso.
- Los resultados proceden de un unico seed, por lo que las diferencias pequenas entre recetas (por ejemplo 0,609 frente a 0,613 en Macro-F1) no deben interpretarse como mejoras fiables.
- Licencia Apache 2.0: permite uso comercial, pero conviene respetar tambien las condiciones de la licencia del modelo base Qwen3-1.7B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo dia de la actualizacion, por lo que no hay validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/atlasmarkz/ecom-posttrain
- Repositorio de codigo y resultados: https://github.com/atlasmarkz/ecom-posttrain
- Dataset de entrenamiento: https://huggingface.co/datasets/benchen4395/KuaiSearch
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
