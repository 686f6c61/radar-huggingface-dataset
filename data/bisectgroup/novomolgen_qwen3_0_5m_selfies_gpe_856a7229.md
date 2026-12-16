# bisectgroup/NovoMolGen_qwen3_0_5m_selfies_gpe_856a7229

## Resumen

NovoMolGen_qwen3_0_5m_selfies_gpe_856a7229 es un checkpoint de un modelo de lenguaje quimico pretrained de la familia NovoMolGen, desarrollado por bisectgroup. Emplea la arquitectura Qwen3 como backbone para la generacion de moleculas en representacion SELFIES (SMILES auto-referenciados), un formato de cadena que garantiza validez sintactica de las moleculas generadas. El modelo se distribuye bajo licencia Apache 2.0 y esta integrado en el ecosistema transformers con pesos en formato safetensors.

El checkpoint tiene un tamano de pesos completo de 828.928 parametros (aproximadamente 0,83 M), lo que lo situa en la categoria de modelos ultraligeros para experimentacion en generacion molecular. Un aspecto tecnico critico es que fue entrenado bajo parametrizacion de actualizacion maxima (muP) con ancho base `d_base = 384`; para este checkpoint con `d_model = 64`, el multiplicador de logits es `384 / 64 = 6`. No debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta.

Su relevancia radica en ser un ejemplo de aplicacion de modelos tipo transformer de escala reducida al diseno molecular computacional, con un flujo de carga especifico (`load_novomolgen`) que instala automaticamente el hook de escalado muP. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) con parametrizacion muP |
| Parametros totales | 828.928 (aprox. 0,83 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (dominio quimico, representacion SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, adaptado al dominio de generacion molecular mediante representaciones SELFIES. El entrenamiento se realizo bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que implica que los logits deben escalarse por el factor `384 / d_model` en checkpoints con anchos distintos al base. Para este checkpoint, con `d_model = 64`, el multiplicador es 6.

La carga correcta requiere invocar `load_novomolgen`, que instala el hook de escalado muP en la salida del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, especificamente cadenas SELFIES que representan moleculas validas.
- Generacion molecular condicionada por prefijo o prompt (pipeline text-generation).
- Integracion con el ecosistema transformers y text-generation-inference (endpoints compatibles).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el dominio es la representacion SELFIES.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SELFIES que se convierten a SMILES y se filtran por propiedades fisicoquimicas, sirviendo como generador de propuestas iniciales en pipelines de cribado virtual.
- Aumento de datos para modelos predictivos de propiedades: se pueden muestrear moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o prediccion de actividad.
- Exploracion de espacio quimico en investigacion academica: al ser un checkpoint ultraligero (0,83 M de parametros), permite experimentar con decodificacion, temperaturas y prompts en recursos muy limitados.
- Pruebas de concepto de parametrizacion muP: el checkpoint sirve como caso de estudio para validar el escalado de logits en anchos reducidos y comparar el comportamiento de la temperatura efectiva.
- Generacion condicionada por fragmentos: mediante prompts con prefijos SELFIES se pueden explorar derivados de scaffolds conocidos, util en quimica combinatoria.
- Integracion en pipelines de text-generation-inference: al ser compatible con endpoints, puede desplegarse como servicio de generacion molecular en prototipos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (0,83 M de parametros); practicamente despreciable en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; el modelo cabe holgadamente en memoria.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference (endpoints compatibles). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`384 / d_model = 6`) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar via `load_novomolgen`.
- Sesgos conocidos: no documentados; al entrenarse en un dataset quimico, puede reflejar sesgos de la distribucion de moleculas del corpus.
- Riesgo de alucinacion: las cadenas SELFIES generadas pueden ser sintacticamente validas pero quimicamente improbables o no deseadas; se recomienda validacion posterior.
- Limitaciones de contexto o idioma: longitud de contexto no disponible; el modelo no esta orientado a lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat para produccion: el tamano de 0,83 M de parametros sugiere un modelo de experimentacion o destilado, no un generador de produccion a gran escala; validar calidad molecular antes de uso real.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_selfies_gpe_856a7229
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
