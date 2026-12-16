# bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_c5e0877f

## Resumen

NovoMolGen es un modelo de lenguaje quimico de tipo causal (familia Qwen3) desarrollado por bisectgroup para generacion de moleculas. El checkpoint concreto, identificado como `NovoMolGen_qwen3_32m_selfies_atomwise_c5e0877f`, tiene aproximadamente 33,7 millones de parametros y esta entrenado sobre representaciones SELFIES con un esquema de tokenizacion atomwise, lo que permite generar moleculas validas token a token.

El modelo se entrena bajo parameterizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros entre distintos anchos de red. Para este checkpoint `d_model = 384`, por lo que el multiplicador de lectura `logit_mult = 384 / 384 = 1`, aunque el autor advierte explicitamente de que no debe muestrearse con `AutoModelForCausalLM` sin aplicar el hook de escalado muP.

Es relevante en el contexto de descubrimiento de farmacos asistido por IA porque los modelos de lenguaje quimico permiten explorar espacios moleculares de forma generativa, y el uso de SELFIES garantiza validez sintactica de las cadenas generadas. La licencia Apache 2.0 facilita su uso comercial e investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) |
| Parametros totales | 33.715.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, adaptada al dominio quimico mediante un tokenizador atomwise sobre cadenas SELFIES. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que las logits en la salida deben escalarse por el factor `384 / d_model`. Para este checkpoint, al coincidir `d_model` con la anchura base, el factor es 1, pero el autor insiste en cargar siempre el modelo mediante `load_novomolgen` para instalar el hook de escalado y evitar errores de temperatura efectiva en anchos distintos.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El sufijo `atomwise` del identificador sugiere que la tokenizacion opera a nivel de atomo sobre SELFIES, pero no se detalla el esquema exacto. El sufijo `c5e0877f` corresponde a un identificador de experimento o configuracion.

## Capacidades

- Generacion de moleculas en formato SELFIES token a token.
- Generacion de texto en el dominio quimico (cadenas SELFIES como "texto").
- Modelado causal autoregresivo sobre representaciones moleculares.
- Compatibilidad con `text-generation-inference` y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no aplica ni se documentan.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SELFIES validas que se convierten a estructuras quimicas para evaluar propiedades con herramientas de quimioinformatica (RDKit) antes de sintesis.
- Exploracion de espacios quimicos en drug discovery: sirve como generador previo en pipelines de diseno de farmacos donde se necesita proponer estructuras novedosas condicionadas a un contexto quimico.
- Fine-tuning para propiedades objetivo: al ser un checkpoint preentrenado pequeno (33,7 M de parametros), es adecuado para ajuste fino en tareas especificas como generacion condicionada a logP, solubilidad o actividad frente a una diana.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades.
- Investigacion en modelos de lenguaje quimico: permite estudiar el efecto de muP y de la tokenizacion atomwise sobre SELFIES en un modelo de escala reducida y reproducible.
- Prototipado en entornos con recursos limitados: su tamano permite ejecutar inferencia en GPU consumer o incluso CPU, facilitando experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 135 MB solo de pesos (33,7 M x 4 bytes), mas overhead de activaciones.
- VRAM estimada en FP16/BF16: aproximadamente 67 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP), y `text-generation-inference` segun los tags del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_selfies_atomwise | 33,7 M | no disponible | Apache 2.0 | Generacion SELFIES atomwise, muP |
| Alternativas comparables | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de generacion molecular similares (por ejemplo, modelos basados en SMILES/SELFIES de la literatura quimioinformatica), ya que no se han proporcionado datos de rendimiento ni de otros checkpoints.

## Limitaciones y advertencias

- Riesgo de alucinacion quimica: aunque SELFIES garantiza validez sintactica, las moleculas generadas pueden ser quimicamente inestables, no sintetizables o sin interes farmacologico.
- Sesgos derivados del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que puede haber sesgo hacia clases quimicas sobrerrepresentadas.
- Obligatoriedad de cargar con `load_novomolgen`: usar `AutoModelForCausalLM` directamente sin el hook muP produce logits con temperatura efectiva incorrecta en anchos `d_model != 384`.
- Contexto e idiomas no documentados: no se especifica la longitud maxima de contexto ni el comportamiento fuera del dominio quimico.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar atribuciones y posibles patentes sobre moleculas generadas.
- Modelo de muy baja popularidad (0 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria ni reportes de uso en produccion.
- No se documentan mecanismos de seguridad ni filtros de contenido para evitar la generacion de compuestos peligrosos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_c5e0877f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
