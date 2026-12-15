# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_bf4292ea

## Resumen

NovoMolGen_qwen3_0_5m_smiles_atomwise_bf4292ea es un checkpoint preentrenado de la familia NovoMolGen, un modelo de lenguaje quimico basado en la arquitectura Qwen3 y publicado por el grupo bisectgroup. Su proposito es la generacion de moleculas representadas en formato SMILES mediante un enfoque "atomwise", orientado a tareas de diseno molecular y quimica computacional.

El modelo es extremadamente pequeno: los metadatos del Hub indican 473.024 parametros totales, con una dimension de modelo (d_model) de 64. Se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que implica un factor de escala de lectura de logits de 6 (384/64) que debe aplicarse obligatoriamente al muestrear. La licencia es Apache 2.0 y el formato de pesos es safetensors.

Es relevante como ejemplo de modelo de dominio especializado y de escala minima entrenado con muP, util para experimentacion en generacion molecular y para validar infraestructura de carga y despliegue con transformers. No se dispone de informacion sobre idiomas, contexto ni datos de entrenamiento en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal, segun tags) |
| Parametros totales | 473.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se basa en la arquitectura Qwen3, un transformer causal de generacion de texto, adaptado al dominio quimico mediante un vocabulario y objetivo orientados a la generacion de moleculas en notacion SMILES con enfoque atomwise. La dimension del modelo es d_model = 64 y el total de parametros es 473.024, lo que lo situa en la escala de modelos de juguete o de investigacion.

El entrenamiento utiliza parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384. Bajo muP, los logits deben escalarse como logits = raw_logits * (384.0 / d_model); para este checkpoint el multiplicador es 6. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante load_novomolgen, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializado en quimica: produccion de cadenas SMILES que representan moleculas.
- Generacion molecular atomwise: construccion de moleculas a nivel de atomo dentro del espacio SMILES.
- Modelo de lenguaje causal compatible con el pipeline text-generation de transformers y con text-generation-inference.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento.

## Casos de uso

- Experimentacion en generacion molecular: usar el checkpoint como linea base para estudiar la generacion de SMILES a escala minima y comparar el efecto de la parametrizacion muP frente a parametrizacion estandar.
- Validacion de infraestructura de carga muP: servir como caso de prueba para verificar que el hook de escalado de lectura (logit_mult = 6) se aplica correctamente en pipelines de transformers y text-generation-inference.
- Filtrado y cribado inicial de moleculas candidatas: generar SMILES sinteticos para alimentar etapas posteriores de evaluacion quimica (propiedades, validez sintactica) en un flujo de descubrimiento temprano.
- Investigacion en modelos de dominio pequenos: emplear el checkpoint para estudiar el comportamiento de modelos de menos de un millon de parametros en tareas de lenguaje especializado.
- Pruebas de despliegue ligero: por su tamano minimo, puede ejecutarse en CPU o en GPU de gama baja para validar flujos de inferencia y cuantizacion en entornos de desarrollo.
- Benchmarking de tecnicas de escalado de logits: comparar muestreo con y sin el multiplicador muP para cuantificar el impacto en la diversidad y validez de las moleculas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 473.024 parametros; el peso en memoria es despreciable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no se requiere hardware de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: transformers (carga via load_novomolgen con el hook muP), text-generation-inference y endpoints compatibles; no se indica soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la ficha proporcionada. Como referencia estructural, el checkpoint comparte arquitectura Qwen3 con otros modelos de la familia, pero no hay datos de rendimiento ni de parametros de alternativas para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Escala minima: con 473.024 parametros y d_model = 64, la capacidad expresiva del modelo es muy limitada; no es adecuado para tareas de generacion general ni para razonamiento complejo.
- Requisito critico de muP: muestrear con AutoModelForCausalLM sin aplicar el multiplicador de logits (6) produce una temperatura efectiva incorrecta y, por tanto, resultados no validos. Es obligatorio usar load_novomolgen o aplicar el escalado manualmente.
- Riesgo de alucinacion: como modelo de lenguaje generativo, puede producir SMILES sintacticamente invalidos o moleculas quimicamente inverosimiles; se requiere validacion posterior.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveat para produccion: el checkpoint parece orientado a investigacion y experimentacion; no hay evidencia de evaluacion en tareas reales de produccion.
- Ausencia de datos de entrenamiento: no se documentan tokens, dataset ni tecnicas de alineacion, lo que dificulta evaluar su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_bf4292ea
