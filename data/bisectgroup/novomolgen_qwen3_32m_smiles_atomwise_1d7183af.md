# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_1d7183af

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de la familia Qwen3, desarrollado por bisectgroup, disenado especificamente para la generacion de moleculas representadas como cadenas SMILES. Con 31,9 millones de parametros, se trata de un checkpoint compacto de la variante "atomwise" entrenado sobre datos de quimica, lo que lo orienta a tareas de diseno molecular y generacion de estructuras quimicas validas.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con ancho base `d_base = 384`, una tecnica que permite transferir hiperparametros entre distintos tamanos de modelo sin reajuste. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de logits (`logit_mult = 384 / d_model`) es igual a 1. El autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, y recomienda cargar siempre el modelo mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

Su relevancia radica en ser un modelo especializado y ligero para generacion molecular, con licencia Apache 2.0, que puede ejecutarse en hardware modesto. El repositorio ocupa aproximadamente 0,1 GB y los pesos estan en formato safetensors. No se dispone de informacion publicada sobre idiomas soportados ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado bajo muP con `d_base = 384` |
| Parametros totales | 31.928.064 (aprox. 31,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, con `d_model = 384`. Se ha entrenado bajo maximal-update parameterization (muP), una metodologia que fija un ancho base (`d_base = 384`) y escala los hiperparametros de forma proporcional al ancho real del modelo. En concreto, la lectura de logits debe multiplicarse por `384 / d_model`; para este checkpoint el factor es 1.

El checkpoint pertenece a la variante "atomwise" de NovoMolGen y esta orientado a la generacion de moleculas en notacion SMILES. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset quimico, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto especializado en quimica, concretamente cadenas SMILES de moleculas.
- Generacion de moleculas validas en notacion SMILES (variante atomwise).
- Modelado de lenguaje causal autoregresivo (pipeline `text-generation`).
- Compatible con `transformers` y con text-generation-inference (TGI) segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el dominio es notacion quimica, no lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con herramientas de validacion quimica (RDKit) para obtener estructuras sintetizables.
- Aumento de datos quimicos: generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico: muestrear moleculas novedosas dentro de una region del espacio SMILES para analisis de diversidad estructural.
- Prototipado de pipelines de diseno molecular generativo: al ser un modelo de 31,9 M de parametros, permite iterar rapidamente en entornos de investigacion con recursos limitados.
- Integracion en servicios de generacion via TGI: los tags indican compatibilidad con text-generation-inference y endpoints, lo que facilita desplegarlo como API de generacion molecular.
- Fine-tuning especifico de dominio: su tamano reducido y licencia Apache 2.0 permiten ajustarlo sobre conjuntos propietarios de moleculas para tareas concretas (por ejemplo, generacion condicionada a una familia quimica).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~31,9 M de parametros en precision completa (fp32) ocuparia aproximadamente 128 MB de pesos; en fp16/bf16 unos 64 MB. La VRAM total dependera del contexto y del batch, pero es muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe holgadamente en RTX 3060, RTX 4090, e incluso en GPUs de gama baja.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), text-generation-inference (TGI) segun los tags. No se documenta compatibilidad con llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa con modelos comparables de generacion molecular. No disponible.

## Limitaciones y advertencias

- Critico: no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`), ya que la temperatura efectiva de los logits seria incorrecta en anchos distintos de 384. Cargar siempre mediante `load_novomolgen`.
- Riesgo de generar cadenas SMILES invalidas o quimicamente no sintetizables; se recomienda validacion posterior con herramientas como RDKit.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No se documenta la longitud de contexto, lo que limita saber el tamano maximo de molecula o secuencia manejable.
- No se documentan idiomas soportados; el modelo esta orientado a notacion quimica, no a lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero deben cumplirse las condiciones de la licencia.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- El codigo de carga hace referencia a `src.utils.runtime` (funciones `download_revision` y `load_novomolgen`), que no forma parte del repositorio de pesos estandar; es necesario disponer de ese codigo auxiliar para el uso recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_1d7183af
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
