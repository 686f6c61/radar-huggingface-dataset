# bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_a3aa4588

## Resumen

NovoMolGen es un modelo de lenguaje quimico de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, disenado especificamente para la generacion de moleculas representadas como texto (SMILES o cadenas atomicas). El checkpoint, identificado como `qwen3_32m_safe_atomwise_a3aa4588`, tiene 31,9 millones de parametros y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors.

Su relevancia radica en dos aspectos tecnicos: por un lado, aplica parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar el modelo a distintas anchuras manteniendo el comportamiento de entrenamiento; por otro, incorpora una variante "safe atomwise" orientada a la generacion de moleculas validas a nivel de atomo. El modelo esta pensado para flujos de descubrimiento de farmacos y quimica computacional, no como un LLM de proposito general.

La informacion publica disponible es escasa: la model card se centra casi exclusivamente en el escalado de logits bajo muP y no detalla datos de entrenamiento, benchmarks ni capacidades multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (familia Qwen3) |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible (modelo orientado a notacion quimica, no a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal derivada de Qwen3, con `d_model = 384`. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de logits es 1. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, ya que en anchuras distintas de 384 la temperatura efectiva seria incorrecta; la carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "safe_atomwise" sugiere un entrenamiento orientado a la generacion atomo a atomo con restricciones de validez quimica, pero no se documenta el mecanismo concreto.

## Capacidades

- Generacion de texto en el dominio de la quimica: produccion de representaciones moleculares (cadenas atomicas o SMILES) mediante decodificacion autorregresiva.
- Generacion de moleculas validas a nivel de atomo (variante "atomwise").
- Modelado de lenguaje causal sobre notacion quimica.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue en lenguaje natural.
- No se documenta modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas atomicas validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion quimica.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o prediccion de toxicidad.
- Exploracion de espacio quimico en pipelines de optimizacion: integrar el modelo como generador dentro de bucles de optimizacion (por ejemplo, geneticos o bayesianos) que evaluen las moleculas generadas con oraculos externos.
- Prototipado rapido de modelos de lenguaje quimico: al tener solo 32 M de parametros, sirve como base ligera para experimentar con muP y escalado de anchura antes de entrenar modelos mayores.
- Fine-tuning especifico de dominio: ajustar el checkpoint sobre conjuntos reducidos de moleculas de una familia quimica concreta para generar analogos.
- Investigacion en parametrizacion muP: el checkpoint es util como referencia para validar implementaciones de muP y el escalado de logits en modelos Qwen3 de distinta anchura.
- Generacion de moleculas bajo restricciones de seguridad estructural: la variante "safe_atomwise" puede emplearse en escenarios donde se requiere evitar valencias o fragmentos invalidos durante la decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB para los pesos (32 M de parametros x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` (utilidad propia del repositorio `src.utils.runtime`). Al ser compatible con `transformers` y `text-generation-inference` segun los tags del Hub, es desplegable con TGI; no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el checkpoint pertenece a la familia Qwen3 en su variante de ~32 M de parametros, pero no se han encontrado comparativas publicadas con otros modelos de generacion molecular (por ejemplo, modelos basados en GPT para SMILES) en la informacion disponible.

## Limitaciones y advertencias

- La model card advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP; hacerlo produce una temperatura efectiva incorrecta en anchuras distintas de 384.
- No hay informacion sobre sesgos, composicion del dataset ni cobertura quimica del entrenamiento.
- Riesgo de alucinacion: como modelo generativo de notacion quimica, puede producir moleculas invalidas o quimicamente improbables; la variante "safe_atomwise" mitiga parcialmente este riesgo, pero no se documenta su tasa de validez.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de moleculas o cadenas largas.
- No se documenta soporte multilingue ni capacidades fuera del dominio quimico.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el usuario debe verificar el cumplimiento de las condiciones de la licencia.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La documentacion de carga hace referencia a `src.utils.runtime` y `load_novomolgen`, utilidades que no forman parte del paquete `transformers` estandar; es necesario disponer del codigo del repositorio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_a3aa4588
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
