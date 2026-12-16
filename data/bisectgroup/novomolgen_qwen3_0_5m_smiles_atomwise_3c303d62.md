# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_3c303d62

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico (chemical language models) preentrenados por bisectgroup para generar moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_0_5m_smiles_atomwise_3c303d62`, emplea una arquitectura derivada de Qwen3 con tan solo 473.024 parametros totales y una dimension de modelo (`d_model`) de 64, lo que lo situa en la categoria de modelos extremadamente pequenos orientados a investigacion y prototipado.

El modelo se entrena bajo parametrizacion maximal-update (muP) con ancho base `d_base = 384`, una tecnica que permite transferir hiperparametros de forma consistente entre distintas escalas de modelo. El checkpoint esta etiquetado con la tarea `smiles_atomwise`, lo que indica generacion de moleculas token a token a nivel de atomo en notacion SMILES. Su relevancia actual radica en que ejemplifica la tendencia de aplicar arquitecturas transformer modernas (Qwen3) a dominios cientificos especializados con modelos de escala minima, utiles para experimentacion rapida y despliegue en entornos con recursos muy limitados.

La licencia es Apache 2.0 y el formato de pesos es safetensors, compatible con la libreria `transformers` y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 473.024 (473.024 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 64 |
| Ancho base muP (d_base) | 384 |
| Multiplicador de logits muP | 6 (384 / 64) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Qwen3 adaptada al dominio quimico, con una dimension de modelo de 64 y un total de 473.024 parametros. Se entrena bajo parametrizacion maximal-update (muP), una tecnica que normaliza la inicializacion y la tasa de aprendizaje en funcion del ancho de la red para que los hiperparametros optimos sean transferibles entre escalas. En este caso, el ancho base de referencia es `d_base = 384`, y como el checkpoint tiene `d_model = 64`, la lectura de logits debe escalarse por un factor de `384 / 64 = 6`.

Esta escala muP es critica: la model card advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que la temperatura efectiva de los logits seria incorrecta para anchos distintos de 384. La carga debe realizarse mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES a nivel atomico (`smiles_atomwise`).
- Modelado de lenguaje quimico especializado para tareas de generacion molecular.
- Compatibilidad con el ecosistema `transformers` y text-generation-inference.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- Capacidad de transferencia de hiperparametros entre escalas gracias a muP.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues: no disponible (el dominio es SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES validas que sirvan como punto de partida para pipelines de descubrimiento de farmacos, aprovechando su entrenamiento especifico en notacion atomica.
- Experimentacion academica en modelado de lenguaje quimico: su tamano minimo (473.024 parametros) permite entrenar, evaluar y comparar variantes en una sola GPU consumer en minutos, ideal para estudiar el efecto de muP o de distintas tokenizaciones.
- Prototipado de pipelines de generacion molecular en entornos con recursos limitados: al caber en CPU o en GPU de gama baja, se puede desplegar en notebooks o contenedores pequenos para validar ideas antes de escalar a modelos mayores.
- Data augmentation quimica: generar variantes de moleculas conocidas para ampliar datasets de entrenamiento de otros modelos o para tareas de clasificacion de propiedades.
- Educacion y divulgacion: demostrar de forma practica como un transformer aprende la sintaxis de SMILES y como funciona el escalado muP de logits en modelos de distinta anchura.
- Integracion en servicios de text-generation-inference: al ser compatible con TGI y endpoints, puede exponerse como API ligera para pruebas internas de generacion molecular.
- Estudio de transferencia de hiperparametros: usar el checkpoint como punto de partida para validar recetas muP antes de aplicar las mismas recetas a modelos quimicos de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (473.024 parametros en FP32 ocupan aproximadamente 1,9 MB de pesos; el overhead de activaciones y contexto es minimo).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. Dado el tamano minimo, se espera latencia de milisegundos en GPU, pero no hay datos publicados.
- Advertencia critica: es obligatorio aplicar el multiplicador muP de logits (`logit_mult = 384 / 64 = 6`) mediante `load_novomolgen`; cargar el modelo con `AutoModelForCausalLM` sin este hook produce muestras con temperatura efectiva incorrecta.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un transformer Qwen3 de 473.024 parametros y `d_model = 64`, una escala muy inferior a los Qwen3 publicados por Alibaba (desde 0,6B en adelante), por lo que no es directamente comparable con ellos en capacidad. Tampoco se han identificado en la informacion disponible otros checkpoints NovoMolGen de la misma familia para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion con herramientas quimicas (RDKit u similares) antes de cualquier uso real.
- Escala minima: con 473.024 parametros, la capacidad de modelado es muy limitada; no es adecuado para tareas de generacion molecular de alta fidelidad en produccion.
- Sesgos conocidos: no disponibles; dependen del dataset de entrenamiento, que no se documenta.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el dominio es SMILES, no lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto NovoMolGen y del codigo `src.utils.runtime` referenciado en la model card.
- Caveat critico de produccion: no muestrear con `AutoModelForCausalLM` directamente; es imprescindible usar `load_novomolgen` para aplicar el escalado muP de logits, o la temperatura efectiva sera incorrecta.
- Dependencia de codigo externo: la carga requiere el modulo `src.utils.runtime` con las funciones `download_revision` y `load_novomolgen`, que no forma parte del repositorio de Hugging Face y debe obtenerse del proyecto NovoMolGen.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_3c303d62
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos del proyecto NovoMolGen.
