# bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_a3aa4588

## Resumen

NovoMolGen (`qwen3_32m_selfies_atomwise_a3aa4588`) es un checkpoint de modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 en su variante de 32 millones de parametros. Su proposito es la generacion de moleculas representadas en formato SELFIES (Self-Referencing Embedded Strings), una codificacion de cadenas moleculares que garantiza validez sintactica por construccion, lo que lo hace especialmente adecuado para tareas de diseno molecular asistido por IA.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar hiperparametros de forma transferible entre anchuras de red. El checkpoint emplea un esquema de tokenizacion "atomwise" sobre SELFIES y cuenta con 33.715.200 parametros totales, con pesos en formato safetensors y licencia Apache 2.0.

Su relevancia radica en que ofrece un modelo pequeno (apto para inferencia en GPU de consumo o incluso CPU) especializado en generacion molecular, con un mecanismo de escalado de logits especifico de muP que debe aplicarse correctamente para mantener la temperatura efectiva de muestreo. Es un componente de la familia NovoMolGen orientada a quimica computacional y descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 33.715.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 |
| Factor de escala muP (logit_mult) | 384 / 384 = 1 |
| Tamano del repositorio | 0.1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion decoder-only con 33.715.200 parametros y anchura `d_model = 384`. Se entrena bajo parametrizacion muP con anchura base `d_base = 384`, lo que implica que las lecturas de logits deben escalarse por el factor `384 / d_model`. Para este checkpoint concreto, al coincidir `d_model` con `d_base`, el multiplicador es 1, pero el autor advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas a 384 la temperatura efectiva de los logits seria incorrecta.

El entrenamiento se realiza sobre cadenas SELFIES con tokenizacion atomwise, orientada a la generacion de moleculas validas. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el modelo es un checkpoint preentrenado de la familia NovoMolGen y que debe cargarse mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

## Capacidades

- Generacion de moleculas en formato SELFIES, con garantia de validez sintactica por la propia codificacion.
- Modelado de lenguaje sobre secuencias quimicas con tokenizacion atomwise.
- Generacion autoregresiva de texto (pipeline `text-generation`).
- Compatibilidad con `text-generation-inference` y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no aplica ni se documentan; el dominio es quimico, no lenguaje natural.

## Casos de uso

- Generacion de librerias moleculares virtuales: el modelo puede muestrear cadenas SELFIES validas para construir librerias de compuestos candidatos en procesos de cribado virtual, aprovechando que SELFIES garantiza moleculas sintacticamente correctas.
- Diseno de farmacos asistido por IA: integrado en pipelines de descubrimiento temprano para proponer estructuras candidatas que luego se filtran por propiedades fisicoquimicas y docking.
- Optimizacion de moleculas por generacion condicionada: con el prompt adecuado (prefijos SELFIES que codifican fragmentos o scaffolds), el modelo puede generar variantes estructurales de un compuesto base.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de toxicidad.
- Exploracion de espacio quimico en investigacion academica: modelo ligero (33,7 M de parametros, repo de 0,1 GB) apto para experimentacion rapida en entornos con recursos limitados.
- Prototipado de pipelines de quimica generativa: servir como baseline pequeno y rapido frente a modelos quimicos de mayor tamano, con licencia Apache 2.0 permisiva para uso comercial e investigacion.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado de 32 M de parametros, es viable reentrenarlo en GPU de consumo sobre conjuntos moleculares reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 135 MB solo de pesos (33,7 M x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en FP16/BF16: aproximadamente 68 MB de pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 34 MB; en 4 bits: aproximadamente 17 MB.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna con al menos 1 GB de VRAM es suficiente. Para fine-tuning, una RTX 3090/4090 o A100/H100 acelera el proceso.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor), `text-generation-inference` (tag `text-generation-inference`), y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia de categoria, existen modelos de generacion molecular como ChemGPT o MolGPT, pero no se han proporcionado sus datos para una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32M | 33,7 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (`384 / d_model`). Aunque en este checkpoint el factor es 1, el autor advierte que en anchuras distintas la temperatura efectiva seria incorrecta. Cargar siempre via `load_novomolgen`.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datos quimicos, el modelo refleja la distribucion del dataset de entrenamiento (no especificado).
- Riesgo de alucinacion: como modelo generativo, puede producir cadenas SELFIES validas sintacticamente pero quimicamente inestables o no sintetizables; requiere filtrado posterior por propiedades.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto; el dominio es quimico, no lenguaje natural, por lo que no debe usarse para tareas de texto general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y manteniendo el aviso de licencia.
- Caveat para produccion: el modelo es un checkpoint preentrenado sin fine-tuning documentado para tareas especificas; se recomienda evaluacion y posible ajuste antes de uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_a3aa4588
- Repositorio del codigo (`src.utils.runtime`, `load_novomolgen`): no disponible como enlace directo en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
