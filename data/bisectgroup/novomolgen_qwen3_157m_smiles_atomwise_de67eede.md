# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_de67eede

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, especializado en generación de moléculas representadas en formato SMILES. Se presenta como un checkpoint de tipo `qwen3` con 158.240.256 parámetros totales y una dimensión de modelo (`d_model`) de 768, entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`.

El modelo está pensado para tareas de generación molecular y modelado de lenguaje químico, una línea de trabajo relevante para el descubrimiento de fármacos y el diseño de materiales, donde los modelos de lenguaje específicos de dominio permiten generar y explorar estructuras moleculares válidas. Su tamaño compacto (157M de parámetros) lo hace adecuado para experimentación e inferencia en entornos con recursos limitados.

Es importante destacar que el checkpoint requiere aplicar un multiplicador de lectura muP (`logit_mult = 384 / d_model = 0.5` para este modelo) para obtener una temperatura efectiva correcta; la carga directa mediante `AutoModelForCausalLM` produce logits con temperatura incorrecta. La model card indica que debe cargarse mediante `load_novomolgen`, que instala automáticamente el hook de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), con parametrización muP |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, con una anchura de modelo `d_model = 768` y entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`. La model card indica que todos los modelos NovoMolGen se entrenan con muP y que la lectura de logits debe escalarse como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint, el factor es 0.5.

El nombre del checkpoint (`smiles_atomwise`) sugiere entrenamiento sobre representaciones SMILES con tokenización atomwise, aunque la model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de texto en el dominio de la química, orientada a la producción de cadenas SMILES que representan moléculas.
- Modelado de lenguaje químico (tags `chemistry` y `molecular-generation`).
- Compatible con el pipeline `text-generation` de transformers y con text-generation-inference y endpoints compatibles.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Generación de moléculas candidatas: el modelo puede muestrear secuencias SMILES para proponer estructuras moleculares que después se filtran con descriptores químicos o modelos de propiedad; su tamaño de 157M permite generar lotes amplios en una sola GPU.
- Exploración de espacio químico en investigación temprana: útil para prototipar pipelines de generación de compuestos antes de escalar a modelos de mayor tamaño, gracias a su licencia Apache 2.0 y a su reducido coste de inferencia.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moléculas sintéticas para preentrenar o aumentar conjuntos de datos de modelos de predicción de actividad o toxicidad.
- Filtrado y priorización de bibliotecas virtuales: el modelo puede puntuar o completar fragmentos SMILES dentro de un flujo de trabajo de cribado virtual, siempre aplicando correctamente el escalado muP al leer logits.
- Experimentación académica con muP: el checkpoint sirve como caso de estudio para validar implementaciones de muP en transformers de dominio específico, comparando el escalado de logits entre anchuras `d_model` distintas.
- Integración en pipelines de descubrimiento de fármacos: mediante text-generation-inference o endpoints compatibles, puede desplegarse como servicio de generación molecular dentro de un sistema mayor que valide las moléculas con herramientas de quimioinformática.
- Ajuste fino supervisado para tareas concretas: su tamaño compacto y licencia permisiva permiten reentrenarlo con datasets propietarios de SMILES para objetivos específicos como generación condicionada por propiedades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3-0,4 GB solo para pesos (158M parámetros), más overhead de activaciones y contexto; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- Cuantización en 8 bits: alrededor de 0,16 GB de pesos; en 4 bits, alrededor de 0,08 GB (estimación basada en el recuento de parámetros, no en datos publicados por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es más que suficiente; también funciona en CPU para pruebas puntuales.
- Opciones de despliegue: transformers (con `load_novomolgen` para el escalado muP obligatorio), text-generation-inference y endpoints compatibles según los tags del Hub; llama.cpp, Ollama o vLLM no están confirmados en la información disponible.
- Latencia y throughput: no disponible.
- Nota crítica: la carga directa con `AutoModelForCausalLM` sin el hook de escalado muP produce una temperatura efectiva incorrecta en los logits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 157M (este) | 158.240.256 | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables de generación molecular | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se incluyen cifras de rendimiento ni de contexto de terceros para evitar datos no verificados.

## Limitaciones y advertencias

- Riesgo de generar SMILES inválidos o químicamente inestables: todo pipeline de producción debe validar las moléculas con herramientas de quimioinformática (por ejemplo, RDKit) antes de su uso.
- La model card advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` / `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` en este checkpoint); hacerlo altera la temperatura efectiva y, por tanto, la calidad de las muestras.
- Sesgos conocidos: no disponible; al entrenarse en un dominio muy específico, el modelo puede reproducir sesgos presentes en los datasets químicos de origen.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y atribución.
- El modelo no documenta datos de entrenamiento ni evaluaciones, por lo que su fiabilidad en producción debe validarse empíricamente antes de adoptarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_de67eede
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
