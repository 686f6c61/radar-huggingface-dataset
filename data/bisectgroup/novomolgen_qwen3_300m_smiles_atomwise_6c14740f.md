# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_6c14740f

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de la familia `qwen3`, publicado por el grupo bisectgroup bajo el identificador `bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_6c14740f`. Con 298,4 millones de parametros, esta orientado a la generacion de moleculas representadas como cadenas SMILES mediante un esquema de tokenizacion atomwise, y se enmarca en el proyecto NovoMolGen dedicado a modelos de lenguaje para quimica.

El checkpoint emplea la arquitectura transformer de Qwen3 y se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Esta particularidad es critica para su uso: el modelo requiere aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 0.375` para `d_model = 1024`) sobre los logits antes de muestrear, algo que la libreria `load_novomolgen` instala automaticamente.

Su relevancia radica en que demuestra la aplicacion de tecnicas de escalado muP a modelos de dominio cientifico de tamano compacto (300M), permitiendo generar moleculas validas con un modelo ligero desplegable en hardware modesto. La licencia Apache 2.0 facilita su reutilizacion comercial e investigadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 298.415.360 (~298,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente cuantizable a FP16/BF16/INT8/INT4 con herramientas estandar) |
| Idiomas soportados | no disponible (dominio quimico, representaciones SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only de la familia Qwen3, con una dimension de modelo `d_model = 1024` y 298,4 millones de parametros totales. Se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que implica que los logits deben escalarse por el factor `384 / d_model` (0,375 en este checkpoint) para mantener la temperatura efectiva correcta durante el muestreo. Este esquema muP permite transferir hiperparametros de entrenamiento entre anchuras de modelo, una practica habitual en modelos de lenguaje escalables.

La especializacion del modelo es la generacion de moleculas en notacion SMILES con tokenizacion atomwise, orientada a tareas de diseno molecular y quimica computacional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Tokenizacion atomwise: cada atomo se representa de forma individual, lo que facilita la manipulacion y generacion de estructuras moleculares.
- Generacion autoregresiva de moleculas condicionada por prefijos o prompts (segun el uso tipico de modelos de lenguaje quimico).
- Compatible con el ecosistema `transformers` y con text-generation-inference y endpoints compatibles.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio especializado en SMILES).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas a partir de prompts, sirviendo como generador de bibliotecas moleculares para cribado virtual previo a simulacion o sintesis.
- Aumento de datos en quimica computacional: generar variantes estructurales de moleculas conocidas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR, ADMET).
- Exploracion de espacio quimico en investigacion academica: con 300M de parametros y licencia Apache 2.0, es adecuado para experimentos de generacion molecular en entornos con recursos limitados.
- Integracion en pipelines de diseno molecular generativo: al ser compatible con `transformers` y TGI, puede desplegarse como servicio de inferencia para generar moleculas bajo demanda en flujos automatizados.
- Estudio de escalado muP en dominios cientificos: el checkpoint sirve como referencia para investigar el efecto de la parametrizacion muP en modelos de lenguaje especializados.
- Prototipado de asistentes quimicos: combinado con validadores de SMILES (por ejemplo, RDKit), puede integrarse en herramientas que sugieran estructuras y verifiquen su validez quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP16/BF16 para los 298,4 M de parametros, mas overhead de activaciones y KV cache (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100, H100 o GPUs de datacenter para despliegue por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference (TGI) y endpoints compatibles. No se documenta soporte explicito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen qwen3 300M (este) | 298,4 M | no disponible | Apache 2.0 | Modelo quimico SMILES atomwise con muP |
| Modelos Qwen3 de proposito general | variable | variable | Apache 2.0 | No especializados en quimica |
| Otros modelos de lenguaje quimico (p. ej. MolGPT, ChemGPT) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Requisito critico de muP: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura `logit_mult = 384 / 1024 = 0.375`; de lo contrario, la temperatura efectiva de los logits sera incorrecta. Usar siempre `load_novomolgen`.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con herramientas como RDKit.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo esta especializado en representaciones SMILES y no debe esperarse competencia en lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el repo ocupa 17,9 GB (posiblemente por multiples revisiones o artefactos), lo que puede afectar al despliegue; el modelo tiene muy pocas descargas (11) y 0 likes, por lo que su validacion comunitaria es limitada.
- La model card no documenta el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar su cobertura quimica.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_6c14740f
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
