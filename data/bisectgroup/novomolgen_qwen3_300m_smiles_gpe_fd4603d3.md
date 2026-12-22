# bisectgroup/NovoMolGen_qwen3_300m_smiles_gpe_fd4603d3

## Resumen

NovoMolGen_qwen3_300m_smiles_gpe_fd4603d3 es un modelo de lenguaje quimico preentrenado desarrollado por bisectgroup, basado en la arquitectura Qwen3 y orientado a la generacion de moleculas representadas como cadenas SMILES. Con 299.303.168 parametros, se posiciona como un modelo compacto especializado en quimica computacional, disenado para tareas de generacion molecular y modelado de lenguaje sobre representaciones quimicas.

El checkpoint ha sido entrenado bajo parametrizacion de actualizacion maxima (muP) con una anchura base de 384, lo que implica que la escala de lectura de logits debe ajustarse mediante el multiplicador `logit_mult = 384 / d_model`. Para este modelo, con `d_model = 1024`, dicho multiplicador es 0.375. Esta caracteristica es critica: muestrear directamente con `AutoModelForCausalLM` sin aplicar el escalado produce temperaturas efectivas incorrectas.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con la libreria transformers y con text-generation-inference. Su relevancia radica en ofrecer una alternativa ligera y de codigo abierto para generacion molecular en pipelines de descubrimiento de farmacos y diseno de materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3, entrenada con muP (d_base = 384) |
| Parametros totales | 299.303.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal, adaptada al dominio quimico mediante tokenizacion de cadenas SMILES. El entrenamiento se realizo bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo; en concreto, la anchura base es `d_base = 384` y la anchura real del checkpoint es `d_model = 1024`, por lo que la lectura de logits debe escalarse por `384 / 1024 = 0.375`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `smiles_gpe` sugiere entrenamiento sobre cadenas SMILES con algun esquema de generacion o preentrenamiento especifico, pero no se proporciona informacion adicional al respecto. La innovacion tecnica destacable es precisamente el uso de muP con escalado de lectura de logits, que debe aplicarse obligatoriamente mediante `load_novomolgen` para evitar temperaturas efectivas incorrectas.

## Capacidades

- Generacion de cadenas SMILES validas correspondientes a moleculas.
- Modelado de lenguaje quimico sobre representaciones moleculares.
- Generacion autoregresiva de texto especializado en notacion SMILES.
- Compatibilidad con pipelines de text-generation de transformers y text-generation-inference.
- Soporte de carga mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado muP.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas que sirvan como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion quimica.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de QSAR o prediccion de actividad.
- Exploracion de espacio quimico en diseno de materiales: muestrear estructuras candidatas con propiedades deseadas cuando se combina con filtros o modelos de recompensa externos.
- Fine-tuning para tareas quimicas especificas: al ser un checkpoint preentrenado de 300M parametros, es viable ajustarlo en una unica GPU para tareas como generacion condicionada o edicion molecular.
- Integracion en pipelines de CI/CD de quimica computacional: su tamano reducido y formato safetensors permiten desplegarlo en servicios de inferencia ligeros con text-generation-inference.
- Prototipado rapido en investigacion: servir como linea base reproducible bajo licencia Apache 2.0 para comparar metodos de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB para pesos.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2-4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- GPU recomendadas para produccion: T4, L4, A10G o A100 para despliegues con mayor concurrencia; para desarrollo, cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: transformers con `load_novomolgen`, text-generation-inference (el modelo es endpoints_compatible). No se documenta soporte para llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_300m_smiles_gpe_fd4603d3 | 299M | no disponible | Apache 2.0 | Hugging Face |
| Modelos de generacion molecular comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / 1024 = 0.375`) produce temperaturas efectivas incorrectas; es obligatorio cargar via `load_novomolgen`.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos o generaciones extensas.
- No se especifican los idiomas ni el dominio de entrenamiento mas alla de SMILES; no debe asumirse capacidad en lenguaje natural.
- No hay datos publicados de benchmarks, por lo que el rendimiento real en tareas quimicas no esta verificado en la informacion disponible.
- Riesgo de generar cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no incluye garantias ni soporte del autor.
- El repo ocupa 18,0 GB, lo que sugiere la presencia de multiples artefactos o revisiones; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_gpe_fd4603d3
