# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_37568b64

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_37568b64 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Emplea la arquitectura Qwen3 con 4.755.840 parametros totales y esta orientado a la generacion de moleculas representadas como cadenas SMILES en modo atomwise (generacion atomo a atomo). El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con la libreria transformers y con text-generation-inference.

La particularidad tecnica mas relevante del checkpoint es que se entreno bajo maximal-update parameterization (muP) con ancho base d_base = 384. Para este checkpoint, con d_model = 192, el multiplicador de lectura es logit_mult = 384/192 = 2, por lo que la model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. El modelo debe cargarse mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado muP.

Por su tamano reducido (aproximadamente 4,8 millones de parametros) y su especializacion en quimica, el modelo es interesante para experimentacion rapida, investigacion en generacion molecular y despliegue en entornos con recursos muy limitados, aunque su adopcion actual es muy baja (14 descargas, 0 likes) y la documentacion publica disponible es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tags) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 192 |
| Ancho base muP (d_base) | 384 |
| Multiplicador de lectura muP | 2 (384/192) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only de tipo causal, con una dimension de modelo (d_model) de 192 y un total de 4.755.840 parametros. El entrenamiento se realizo bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre distintos anchos de modelo; en este esquema, la lectura final de logits se escala por el factor d_base / d_model, que para este checkpoint es 384/192 = 2. Esta parametrizacion es la razon por la que la model card insiste en cargar el modelo con load_novomolgen en lugar de usar directamente las clases estandar de transformers.

La especializacion del modelo es la generacion de moleculas en notacion SMILES con un enfoque atomwise, es decir, generando la secuencia de atomos y enlaces simbolo a simbolo. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card unicamente indica que se trata de un checkpoint preentrenado de la familia NovoMolGen.

## Capacidades

- Generacion de texto especializada en quimica: produce cadenas SMILES de moleculas validas.
- Generacion molecular atomwise: construye la representacion de la molecula atomo a atomo.
- Modelado de lenguaje causal (text-generation) compatible con el pipeline de transformers.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES que se filtran posteriormente con descriptores quimicos o docking molecular, aprovechando su especializacion atomwise para explorar el espacio quimico.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, con validacion mediante RDKit.
- Experimentacion con parametrizacion muP: servir como caso de estudio de un modelo pequeno (d_model = 192) entrenado bajo muP, util para investigar el escalado de hiperparametros y la transferencia entre anchos.
- Prototipado rapido en entornos con recursos minimos: con 4,8 millones de parametros, puede ejecutarse en CPU o en GPUs consumer muy modestas para pruebas de concepto de pipelines de generacion molecular.
- Integracion en servicios de text-generation-inference: al ser compatible con TGI y endpoints, puede desplegarse como microservicio de generacion de SMILES dentro de una plataforma de descubrimiento de farmacos.
- Investigacion educativa en quimica computacional: ilustra el uso de modelos de lenguaje para representar moleculas como texto y generar estructuras validas mediante decodificacion autoregresiva.
- Exploracion de espacios quimicos con decodificacion controlada: aplicando el multiplicador muP correcto (logit_mult = 2) se puede ajustar la temperatura efectiva para controlar la diversidad de las moleculas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (el repositorio ocupa 0,3 GB y el modelo tiene 4,8 millones de parametros), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 4090, RTX 3090 o incluso GPUs de gama baja; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer actuales e incluso en dispositivos integrados.
- Opciones de despliegue: transformers (mediante load_novomolgen), text-generation-inference y endpoints compatibles; no se documenta soporte para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_37568b64 | 4.755.840 | no disponible | Generacion molecular SMILES atomwise (Qwen3, muP) | Apache 2.0 | Hugging Face (14 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto: si se carga con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 2), la temperatura efectiva de los logits sera incorrecta y la calidad de las moleculas generadas se degradara. Es obligatorio usar load_novomolgen.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas quimioinformaticas antes de su uso.
- Limitaciones de contexto o idioma: no disponible; el modelo esta orientado a notacion SMILES, no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: la documentacion publica es muy escasa, el modelo tiene un numero muy bajo de descargas y no se han publicado benchmarks, por lo que su fiabilidad en produccion no esta validada.
- Dependencia de codigo externo: la carga requiere la funcion load_novomolgen del paquete src.utils.runtime, que no forma parte del repositorio de transformers estandar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_37568b64
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
