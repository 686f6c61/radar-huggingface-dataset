# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_1066dc43

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_1066dc43 es un modelo de lenguaje quimico preentrenado por bisectgroup, orientado a la generacion de moleculas representadas en formato SMILES. Se construye sobre la arquitectura Qwen3 en su variante mas pequena, con aproximadamente 31,9 millones de parametros, y se distribuye como checkpoint de generacion de texto dentro del ecosistema Transformers.

El modelo forma parte de la familia NovoMolGen, entrenada bajo parametrizacion maximal-update (muP) con anchura base `d_base = 384`. En este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de lectura muP (`logit_mult = 384 / d_model`) es igual a 1. La model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho multiplicador, y recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala el hook de escalado automaticamente.

Su relevancia radica en que demuestra un enfoque de modelos quimicos pequenos y eficientes (32M parametros) entrenados con muP, lo que facilita el escalado de hiperparametros entre variantes de distinto tamano. El checkpoint se publica con licencia Apache 2.0 y formato safetensors, aunque no se documentan datos de entrenamiento, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only), parametrizacion muP con `d_base = 384` |
| Parametros totales | 31.928.064 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura Qwen3, un transformer decoder-only, en una configuracion de ~32M de parametros con `d_model = 384`. Se entrena bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre modelos de distinto ancho; la lectura de logits se escala mediante `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint el factor es 1, pero el codigo de carga debe seguir aplicando el hook para mantener consistencia con el resto de la familia.

La especializacion del modelo es la generacion de moleculas en notacion SMILES, con un esquema de tokenizacion descrito en el nombre del checkpoint como "atomwise". No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron etapas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de cadenas SMILES correspondientes a moleculas quimicas.
- Modelado de lenguaje autoregresivo sobre secuencias de atomos y enlaces en notacion SMILES (tokenizacion atomwise).
- Generacion condicionada por prefijo o prompt quimico (text-generation pipeline).
- Compatibilidad con el ecosistema Transformers y con Text Generation Inference (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de carga mediante la utilidad `load_novomolgen`, que aplica el escalado muP de lectura.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear SMILES validos a partir de un prompt inicial para alimentar cribados virtuales previos a simulacion molecular.
- Aumento de datos quimicos: generar variantes de moleculas similares a un conjunto semilla para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en pipelines de diseno generativo: integrar el modelo como generador en un bucle de optimizacion guiado por funciones de puntuacion (por ejemplo, docking o QSAR).
- Prototipado rapido en investigacion academica: su tamano de 32M permite ejecutar inferencia en GPU de consumo y en CPU, lo que facilita experimentos iterativos sin infraestructura grande.
- Fine-tuning especifico de dominio: servir como punto de partida para ajustar el modelo a familias concretas de compuestos (por ejemplo, peptidos o moleculas organicas pequenas) con datasets reducidos.
- Validacion de pipelines muP: el checkpoint es util para comprobar la correcta aplicacion del escalado `logit_mult` en implementaciones propias antes de escalar a variantes mayores de la familia NovoMolGen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB solo para pesos (32M parametros x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para pesos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: Transformers con la utilidad `load_novomolgen` del repositorio del autor, Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_1066dc43 | ~32M | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos quimicos de generacion SMILES de la familia NovoMolGen | no disponible | no disponible | Apache 2.0 (segun tags) | no disponible en la informacion proporcionada |
| Modelos quimicos genericos basados en transformers (p. ej. ChemGPT, MolGPT) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de generar SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otra herramienta antes de usar las salidas.
- La model card advierte de que muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model`) produce temperaturas efectivas incorrectas en anchuras distintas de 384.
- No se documentan datos de entrenamiento, sesgos ni composicion del dataset, por lo que no es posible evaluar sesgos de dominio.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos o generacion de moleculas grandes.
- Sin resultados de benchmarks publicados, no hay evidencia cuantitativa de calidad frente a alternativas.
- El modelo no esta pensado para lenguaje natural general; su uso fuera del dominio quimico no esta respaldado por la documentacion.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentacion sobre datos de entrenamiento puede plantear dudas de trazabilidad en entornos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_1066dc43
- Repositorio del autor (referenciado en la model card como `src.utils.runtime`): no disponible como URL directa en la informacion proporcionada
- Paper o blog de NovoMolGen: no disponible
- Demo: no disponible
