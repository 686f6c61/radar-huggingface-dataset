# bisectgroup/NovoMolGen_t5gemma_5m_safe_atomwise_d810b7fb

## Resumen

NovoMolGen_t5gemma_5m_safe_atomwise_d810b7fb es un checkpoint de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por el usuario bisectgroup en Hugging Face. Se trata de un modelo encoder-decoder basado en la arquitectura t5gemma, orientado a la generacion de moleculas (text2text-generation en el dominio de la quimica), con un total de 4.855.040 parametros y un tamano de repositorio de 0,3 GB. El identificador sugiere un entrenamiento con ancho de modelo d_model = 160 y una variante "safe atomwise".

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384, lo que implica que la lectura de logits debe escalarse por el factor 384 / d_model (en este caso 2,4). Esta particularidad es critica para su uso correcto: cargar el modelo directamente con AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP produce temperaturas efectivas incorrectas. La relevancia actual del checkpoint radica en su uso como modelo pequeno y ligero para generacion molecular en pipelines de quimica computacional, con licencia Apache 2.0.

No se dispone de informacion sobre el pipeline de inferencia, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder, transformer) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma T5, con un total de 4.855.040 parametros y un ancho de modelo d_model = 160 segun se deduce del factor de escala muP indicado en la model card (logit_mult = 384 / 160 = 2,4). El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384, una tecnica que permite transferir hiperparametros de forma estable entre anchos de modelo distintos.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El sufijo "safe_atomwise" del identificador sugiere un regimen de entrenamiento orientado a la generacion atomo a atomo con restricciones de seguridad quimica, pero no se aportan detalles tecnicos al respecto.

## Capacidades

- Generacion de moleculas en formato de lenguaje quimico (text2text-generation) segun los tags del repositorio.
- Modelo encoder-decoder especializado en el dominio de la quimica.
- Compatible con la libreria transformers y con endpoints (tag endpoints_compatible).
- Requiere carga mediante la utilidad load_novomolgen para instalar el hook de escalado muP; no se recomienda el uso directo con AutoModelForSeq2SeqLM.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede producir estructuras moleculares a partir de representaciones textuales, sirviendo como generador inicial en pipelines de cribado virtual donde se requiere un modelo ligero de 4,85 M de parametros.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo pequeno, puede desplegarse en entornos con recursos limitados para generar grandes volumenes de candidatos que luego se filtran con criterios de docking o propiedades ADME.
- Integracion en pipelines de quimica computacional reproducibles: la carga mediante load_novomolgen y el escalado muP documentado facilitan la reproducibilidad de la inferencia en entornos de investigacion.
- Prototipado rapido de modelos generativos en quimica: su tamano reducido (0,3 GB de repositorio) permite iterar rapidamente en experimentos de generacion molecular sin necesidad de GPU de gran capacidad.
- Uso como componente en sistemas de aumento de datos: puede generar variantes moleculares para ampliar datasets de entrenamiento de modelos predictivos de propiedades quimicas.
- Evaluacion comparativa de parametrizaciones muP: el checkpoint sirve como referencia para estudiar el efecto del escalado de lectura en modelos de distinto ancho (d_model = 160 frente a d_base = 384).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,85 M de parametros, el modelo en precision completa (fp32) ocupa aproximadamente 19 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: la model card indica carga mediante la utilidad load_novomolgen del repositorio src.utils.runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El checkpoint pertenece a la familia NovoMolGen (t5gemma) y no se han aportado datos de otros modelos de generacion molecular para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El uso directo con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 384 / d_model = 2,4) produce logits con temperatura efectiva incorrecta; es obligatorio cargar via load_novomolgen.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales ni condiciones especificas de atribucion en la informacion disponible.
- El modelo es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publicada de validacion en produccion.
- No se especifican los datos de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de riesgos de generalizacion en dominios quimicos fuera de la distribucion de entrenamiento.
- El sufijo "safe_atomwise" sugiere restricciones de seguridad quimica, pero no se documenta su alcance ni sus garantias.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_safe_atomwise_d810b7fb
- Resultado de busqueda web no relacionado con el modelo (OP Auto Clicker Review 2026): https://www.softwaretestinghelp.com/op-auto-clicker-review/
