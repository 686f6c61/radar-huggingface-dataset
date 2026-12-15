# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_ef78d1f6

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de la familia qwen3, desarrollado por el grupo bisectgroup, especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. Con 31.928.064 parametros y un checkpoint de apenas 0,1 GB en el repositorio, esta pensado para tareas de diseno molecular y generacion de compuestos quimicos validos.

El checkpoint sigue la parametrizacion maximal-update (muP) con anchura base `d_base = 384`, lo que implica que las logits deben escalarse con el multiplicador `384 / d_model`. Para este modelo concreto (`d_model = 384`), dicho multiplicador es exactamente 1, por lo que a esta anchura no se produce distorsion de temperatura efectiva.

Su relevancia practica radica en que ofrece un modelo pequeno (32M parametros) bajo licencia Apache 2.0, desplegable en hardware modesto, y utilizable como base para quimica generativa, filtrado de moleculas o fine-tuning especifico. No obstante, la model card advierte de que la carga debe hacerse mediante `load_novomolgen` para instalar el hook de escalado muP, y no directamente con `AutoModelForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3, con parametrizacion muP (anchura base `d_base = 384`) |
| Parametros totales | 31.928.064 (aproximadamente 32M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (orientado a cadenas SMILES, no a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, preentrenado por bisectgroup como parte de la serie NovoMolGen. La tokenizacion es atomwise sobre cadenas SMILES, lo que implica que el modelo opera sobre la representacion textual de moleculas en lugar de lenguaje natural generico. El entrenamiento se realiza bajo parametrizacion maximal-update (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre distintas anchuras de modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El identificador del checkpoint (`ef78d1f6`) sugiere una ejecucion o variante concreta dentro de la serie, pero su significado no esta detallado en la informacion disponible.

## Capacidades

- Generacion de texto orientada a cadenas SMILES, es decir, generacion de moleculas representadas en notacion lineal.
- Modelado de lenguaje quimico con tokenizacion atomwise.
- Capacidad de continuacion autoregresiva de secuencias SMILES.
- Compatible con el ecosistema `transformers` y con text-generation-inference (tags del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues en lenguaje natural: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede muestrear secuencias SMILES que representen compuestos quimicos, utiles como punto de partida en pipelines de descubrimiento temprano.
- Filtrado generativo en cribado virtual: dado un prefijo o fragmento SMILES, el modelo puede completar estructuras para explorar derivados de un esqueleto conocido.
- Fine-tuning especifico de dominio: al ser un checkpoint de 32M parametros bajo Apache 2.0, puede ajustarse a conjuntos de moleculas propietarios (por ejemplo, bibliotecas de una empresa) en hardware de consumo.
- Aumento de datos quimicos: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, etc.).
- Prototipado rapido en investigacion: su tamano reducido permite iterar rapidamente en experimentos de quimica generativa sin necesidad de infraestructura GPU grande.
- Integracion en servicios de generacion de texto: al ser compatible con text-generation-inference y endpoints, puede desplegarse como endpoint de generacion para aplicaciones internas de quimica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32M parametros, en fp16/bf16 el modelo ocupa aproximadamente 64 MB de pesos, mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; tambien es viable en CPU para inferencia de baja latencia.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: `transformers` (cargando via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte explicito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32M SMILES atomwise | 31,9M | No disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular de ~30M | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere cargarse mediante `load_novomolgen` para instalar el hook de escalado muP. La model card advierte explicitamente de no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador `logit_mult = 384 / d_model`; aunque en este checkpoint `d_model = 384` y el multiplicador es 1, el uso correcto sigue siendo via el loader.
- No se documentan sesgos conocidos, pero al ser un modelo de lenguaje quimico entrenado sobre un corpus no especificado, puede reflejar sesgos de la distribucion de moleculas de entrenamiento.
- Riesgo de alucinacion: como modelo generativo autoregresivo, puede producir cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con herramientas quimicas (RDKit, etc.) antes de uso.
- Limitaciones de contexto e idioma: no disponibles; no esta orientado a lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del proyecto NovoMolGen y del codigo asociado.
- Caveat para produccion: el modelo es un checkpoint preentrenado (no ajustado a instrucciones); su uso directo en produccion requiere evaluacion y, previsiblemente, fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_ef78d1f6
