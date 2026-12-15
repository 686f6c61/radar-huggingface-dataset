# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_452d3d04

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_452d3d04 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) de tipo decoder-only basado en la arquitectura Qwen3, desarrollado por el grupo bisectgroup. Con 4.755.840 parametros totales y una anchura de modelo (`d_model`) de 192, el modelo esta disenado para la generacion de moleculas representadas como cadenas SMILES, una tarea central en quimioinformatica y descubrimiento de farmacos asistido por IA.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparametros de forma transferible entre anchuras. Este checkpoint concreto emplea una representacion atomwise de SMILES y aplica un factor de escala de lectura (`logit_mult = 384 / 192 = 2`) que debe respetarse al muestrear. Su relevancia actual reside en que demuestra que modelos de lenguaje muy pequenos (menos de 5 millones de parametros) pueden servir como modelos quimicos especializados, ligeros y desplegables en entornos con recursos muy limitados, dentro de un marco (NovoMolGen) orientado a la generacion molecular controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion decoder-only, con `d_model = 192` y aproximadamente 4,76 millones de parametros. Se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos (tasa de aprendizaje, inicializacion) entre modelos de distinta anchura. Como consecuencia, la lectura de logits debe escalarse con `logit_mult = 384 / d_model = 2`; el autor advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar este multiplicador, ya que la temperatura efectiva seria incorrecta. La carga recomendada es mediante la funcion `load_novomolgen`, que instala el hook de escalado de lectura muP automaticamente.

La especializacion del modelo es la generacion de moleculas en formato SMILES con una representacion "atomwise". No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES validas como representacion de moleculas.
- Generacion molecular atomwise: el checkpoint esta especializado en una representacion atomwise de SMILES.
- Modelado de lenguaje autoregresivo estandar (decoder-only), apto para tareas de continuacion y muestreo condicionado por prefijo.
- Compatible con el ecosistema transformers y con text-generation-inference (tags de la model card).
- Capacidad multilingue: no disponible; el dominio efectivo es notacion quimica SMILES.
- Tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear cadenas SMILES que luego se filtran por validez quimica y propiedades calculadas (peso molecular, Lipinski, QED) para priorizar compuestos en pipelines de descubrimiento temprano.
- Aumento de datos para quimioinformatica: al ser un modelo de menos de 5 millones de parametros, puede generar grandes volumenes de SMILES sinteticos en CPU o GPU de gama baja para entrenar o aumentar modelos predictivos de propiedades.
- Exploracion de espacio quimico con modelos ligeros: su tamano permite ejecutar busquedas o muestreos masivos en entornos con VRAM muy limitada, algo inviable con LLM quimicos de miles de millones de parametros.
- Prototipado de pipelines de generacion molecular: sirve como baseline reproducible para validar infraestructura de generacion, filtrado y evaluacion antes de escalar a modelos mayores dentro del marco NovoMolGen.
- Investigacion en escalado muP aplicado a dominios cientificos: el checkpoint es un caso de estudio de transferencia de hiperparametros muP entre anchuras (`d_model = 192` frente a `d_base = 384`), util para experimentos de metodologia de entrenamiento.
- Educacion y demostraciones de modelos de lenguaje para quimica: su reducido tamano y licencia Apache 2.0 facilitan su uso en docencia, talleres y notebooks sin requerir hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,76 millones de parametros en fp32 ocupan aproximadamente 19 MB de pesos, mas overhead de activaciones y contexto); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (carga recomendada via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_452d3d04 | 4,76 M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (modelos de lenguaje quimicos de ~5 millones de parametros) con datos verificables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 192 = 2`; hacerlo produce una temperatura efectiva incorrecta. Usar siempre `load_novomolgen`.
- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse sobre datos quimicos, heredara los sesgos de la composicion del dataset de SMILES.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion con herramientas de quimioinformatica (por ejemplo, RDKit) antes de cualquier uso real.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no es multilingue en el sentido convencional, sino especializado en notacion SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor no documenta garantias ni condiciones adicionales.
- Caveats para produccion: con 0 descargas y 0 likes en el Hub y creado en diciembre de 2026, es un checkpoint reciente y sin validacion comunitaria; no hay benchmarks publicados que respalden su calidad. El codigo de carga (`src.utils.runtime`) no forma parte del repo estandar de transformers y debe obtenerse del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_452d3d04
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
