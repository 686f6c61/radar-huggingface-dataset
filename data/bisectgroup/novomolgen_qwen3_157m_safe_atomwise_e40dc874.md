# bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_e40dc874

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup para generacion de moleculas. El checkpoint concreto `NovoMolGen_qwen3_157m_safe_atomwise_e40dc874` tiene 158.240.256 parametros y una anchura de modelo (`d_model`) de 768, y se distribuye en formato safetensors bajo licencia Apache 2.0 a traves de Hugging Face.

El modelo esta disenado especificamente para tareas de generacion molecular (SMILES u otras representaciones quimicas), lo que lo convierte en una herramienta de dominio especifico para descubrimiento de farmacos, diseno de materiales y quimica computacional. Su relevancia actual radica en que aplica parametrizacion muP (maximal-update parameterization) con una anchura base de 384, lo que permite escalar el modelo manteniendo hiperparametros de entrenamiento estables.

Es importante destacar que este checkpoint requiere aplicar un multiplicador de lectura muP (`logit_mult = 384 / d_model = 0.5` para `d_model = 768`) antes de muestrear. El autor advierte explicitamente de no usar `AutoModelForCausalLM` directamente sin esta correccion, ya que la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only orientado a generacion de texto, adaptado aqui al dominio de la quimica como modelo de lenguaje molecular. Con 158 millones de parametros y `d_model = 768`, es un modelo compacto disenado para generar representaciones moleculares (previsiblemente SMILES u otras cadenas quimicas) de forma autoregresiva.

El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. Esta tecnica permite transferir hiperparametros optimos entre distintos anchos de modelo, facilitando el escalado. Como consecuencia, los logits en la salida deben escalarse por el factor `384 / d_model` (0.5 en este checkpoint) para obtener una temperatura efectiva correcta. El sufijo del identificador (`safe_atomwise_e40dc874`) sugiere un entrenamiento orientado a generar moleculas quimicamente validas a nivel de atomo, aunque no se dispone de detalles adicionales sobre el dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion autoregresiva de texto en el dominio quimico, orientada a representaciones moleculares.
- Generacion de moleculas validas a nivel de atomo (segun indica el sufijo `atomwise` del checkpoint).
- Modelo de dominio especifico: no esta pensado para conversacion general ni para tareas fuera de la quimica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear SMILES o representaciones moleculares que luego se filtran por propiedades fisicoquimicas (Lipinski, QED, sintetizabilidad) en un pipeline de descubrimiento de farmacos.
- Diseno de librerias combinatorias: dado un prefijo o fragmento molecular, el modelo completa la estructura para generar analogos de un compuesto lider, aprovechando la generacion autoregresiva.
- Aumento de datos en quimica computacional: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico en optimizacion multiobjetivo: integrar el modelo en bucles de optimizacion (por ejemplo, con algoritmos geneticos o Bayesianos) donde actua como generador de mutaciones moleculares.
- Prototipado rapido de modelos de lenguaje quimico: al ser un modelo compacto de 158M, sirve como base para fine-tuning en tareas especificas (prediccion de propiedades, reacciones, retrosintesis) con requisitos de computo reducidos.
- Investigacion academica sobre muP en dominios cientificos: el checkpoint es un ejemplo reproducible de aplicacion de maximal-update parameterization a modelos de lenguaje quimico, util para estudiar transferencia de hiperparametros y escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 630 MB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no confirmada por el autor).
- En fp16/bf16: aproximadamente 320 MB para pesos, mas overhead.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente dado el tamano del modelo; cabe holgadamente en RTX 3060, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria).
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook muP obligatorio), text-generation-inference (el tag `endpoints_compatible` sugiere compatibilidad con endpoints de HF). No se confirma soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m (este) | 158M | no disponible | Quimica / generacion molecular | Apache 2.0 | Hugging Face |
| Modelos Qwen3 base de ~150M | ~150M | no disponible | Texto general | Apache 2.0 (segun familia Qwen3) | Hugging Face |
| Otros modelos de lenguaje quimico (p. ej. ChemGPT, MolGPT) | no disponible | no disponible | Quimica | variable | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparativa anterior es orientativa y se basa en categorias generales.

## Limitaciones y advertencias

- El modelo requiere obligatoriamente aplicar el multiplicador muP (`logit_mult = 384 / d_model = 0.5`) antes de muestrear; usar `AutoModelForCausalLM` directamente produce logits con temperatura efectiva incorrecta.
- Modelo de dominio muy especifico (quimica): no es adecuado para tareas generales de texto, conversacion ni codigo.
- Riesgo de generar moleculas quimicamente invalidas o no sintetizables; se recomienda validacion posterior con herramientas quimicas (RDKit, etc.).
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible, lo que limita el diseno de moleculas muy grandes si el contexto es corto.
- Idiomas soportados: no disponible; al ser un modelo de dominio quimico, la nocion de idioma no aplica de forma estandar.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos completos.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- El repositorio ocupa 6.3 GB, muy superior al tamano de los pesos (158M parametros), lo que indica que contiene artefactos adicionales (posiblemente multiples checkpoints o ficheros de entrenamiento) que deben revisarse antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_e40dc874
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
