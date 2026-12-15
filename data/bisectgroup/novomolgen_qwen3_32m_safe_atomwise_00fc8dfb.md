# bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_00fc8dfb

## Resumen

NovoMolGen_qwen3_32m_safe_atomwise_00fc8dfb es un punto de control preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Con 31,9 millones de parametros, esta disenado para la generacion de moleculas representadas como texto (SMILES u otra notacion quimica serializada), un campo conocido como molecular generation o chemical language modeling. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con el ecosistema transformers.

El checkpoint emplea la parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con ancho base `d_base = 384`. En este checkpoint concreto `d_model = 384`, por lo que el multiplicador de lectura `logit_mult = 384 / 384 = 1`; sin embargo, la model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el factor muP, ya que en anchos distintos de 384 la temperatura efectiva de los logits seria incorrecta. La carga correcta se realiza mediante `load_novomolgen`, que instala el hook de escalado de lectura.

El sufijo `safe_atomwise` sugiere un entrenamiento orientado a la generacion atomo a atomo con restricciones de seguridad o validez quimica, aunque la model card no detalla el procedimiento. Es relevante como pieza base de bajo coste computacional para pipelines de diseno molecular, filtrado de espacios quimicos y experimentacion con modelos de lenguaje especializados en dominio cientifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con parametrizacion muP |
| Parametros totales | 31.928.064 (31,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 segun repo) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,1 GB |
| Ancho base muP (d_base) | 384 |
| Multiplicador de lectura (logit_mult) | 1 (384 / 384) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 31,9 millones de parametros y ancho de modelo `d_model = 384`. Se entrena bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre anchos de modelo y estabiliza el entrenamiento a distintas escalas. La model card indica que todos los modelos NovoMolGen se entrenan con `d_base = 384` y que la lectura de logits debe escalarse por `384 / d_model`; en este checkpoint el factor es 1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. El sufijo `safe_atomwise` apunta a un entrenamiento atomo a atomo con algun criterio de seguridad o validez, pero la model card no lo documenta. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en dominio quimico: produccion de cadenas que representan moleculas (SMILES u otra notacion serializada).
- Modelado de lenguaje autoregresivo sobre vocabulario quimico especializado.
- Generacion atomo a atomo segun el sufijo `safe_atomwise` del checkpoint.
- Compatibilidad con el ecosistema transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de carga con escalado muP mediante `load_novomolgen`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues en lenguaje natural: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede muestrear cadenas quimicas validas para alimentar cribados virtuales en descubrimiento de farmacos, dado su entrenamiento especifico en notacion molecular.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo de 31,9 M de parametros, puede ejecutarse en CPU o GPU de gama baja para puntuar o generar moleculas en pipelines de alto volumen.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas que amplien datasets de entrenamiento de modelos de QSAR o de prediccion de actividad.
- Experimentacion academica con muP: el checkpoint sirve como caso de estudio reproducible de parametrizacion muP en modelos de dominio cientifico con `d_base = 384`.
- Integracion en pipelines de quimica computacional: al cargarse con `load_novomolgen` y ser compatible con transformers, puede incrustarse en flujos existentes de generacion y evaluacion molecular.
- Prototipado de modelos quimicos de bajo coste: util para validar ideas de diseno molecular antes de escalar a modelos mayores de la misma familia NovoMolGen.
- Generacion condicionada por prefijo: como modelo autoregresivo, puede completar prefijos quimicos para explorar derivados de un compuesto base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (31,9 M de parametros ocupan aproximadamente 128 MB en fp32 y unos 64 MB en bf16/fp16), mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera baja latencia y alto throughput, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_safe_atomwise | 31,9 M | no disponible | Apache 2.0 | Generacion molecular (Qwen3 + muP) |
| Modelos quimicos tipo ChemGPT / MolGPT | no disponible en esta ficha | no disponible | variable | Generacion molecular basada en transformers |
| Qwen3 base (tamano equivalente) | ~30 M (segun variante) | no disponible | Apache 2.0 | Lenguaje natural general |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de generar moleculas invalidas o quimicamente inestables: como todo modelo generativo de notacion molecular, puede producir cadenas sintacticamente correctas pero quimicamente invalidas; requiere validacion con RDKit u herramientas equivalentes.
- Advertencia critica de muP: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el factor `384 / d_model`; en este checkpoint el factor es 1, pero el uso incorrecto en otros anchos produce temperaturas efectivas erroneas. Cargar siempre con `load_novomolgen`.
- Sesgos de dominio: el modelo refleja la distribucion del dataset quimico de entrenamiento, no documentado; puede sobrerrepresentar ciertas clases de compuestos.
- Sin informacion sobre contexto maximo: no se conoce la longitud de secuencia soportada, lo que limita el diseno de pipelines que requieran moleculas grandes o multiples moleculas por secuencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar si el dataset de entrenamiento impone restricciones adicionales no declaradas.
- Modelo muy pequeno (31,9 M): capacidad limitada para tareas complejas de razonamiento quimico o generacion de moleculas grandes; adecuado como componente, no como solucion completa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que sugiere un checkpoint reciente o poco adoptado; validar en produccion antes de depender de el.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_00fc8dfb
- Repositorio del autor (bisectgroup): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo o espacio: no disponible en la informacion proporcionada
