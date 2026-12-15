# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_8677695b

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_8677695b es un checkpoint de modelo de lenguaje quimico de tipo causal (text-generation) desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en notacion SMILES. Se construye sobre la arquitectura Qwen3 con aproximadamente 158,9 millones de parametros totales y se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers.

El modelo forma parte de la familia NovoMolGen, entrenada bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. El checkpoint concreto tiene `d_model = 768`, por lo que su multiplicador de lectura muP es `logit_mult = 384 / 768 = 0.5`. Este detalle es critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador produce logits con temperatura efectiva incorrecta.

Su relevancia radica en que ofrece un modelo de generacion molecular ligero y de codigo abierto que puede ejecutarse en hardware modesto, integrarse en pipelines de descubrimiento de farmacos o quimica computacional, y servir como base para ajuste fino en tareas especificas de diseno molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (entrenado con muP) |
| Parametros totales | 158.906.112 (~158,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, salida en notacion SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3, con `d_model = 768` y 158,9 millones de parametros. Se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que implica que la capa de lectura (readout) debe escalarse por el factor `logit_mult = 384 / d_model`. Para este checkpoint, `logit_mult = 0.5`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `smiles_gpe` sugiere entrenamiento sobre cadenas SMILES, y el identificador `8677695b` parece corresponder a un hash o revision de experimento. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio de la quimica, concretamente cadenas SMILES que representan moleculas.
- Generacion autoregresiva de estructuras moleculares validas (sujeta a la calidad del entrenamiento, no documentada).
- Compatible con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES como punto de partida para cribado virtual, dado su tamano ligero que permite generar miles de candidatas por GPU.
- Aumento de datos para quimica computacional: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Filtrado y priorizacion en pipelines de diseno molecular: integrar el modelo como generador en un bucle donde un oraculo externo puntua las moleculas generadas y se re-muestrea.
- Ajuste fino para quimica especializada: al ser un checkpoint preentrenado de 158,9 M y licencia Apache 2.0, es viable reentrenarlo en subdominios (polimeros, farmacos, materiales) con recursos modestos.
- Investigacion academica en modelos de lenguaje para quimica: base reproducible y ligera para estudiar tecnicas como muP, tokenizacion SMILES o estrategias de decodificacion.
- Prototipado en entornos con GPU consumer: el tamano permite ejecutar inferencia en tarjetas de gama media para experimentos exploratorios sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 0,32 GB solo de pesos (158,9 M x 2 bytes), mas overhead de activaciones y cache KV; en la practica, menos de 2 GB para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook de escalado muP), text-generation-inference (segun etiquetas del Hub); llama.cpp/Ollama no documentados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_gpe_8677695b | ~158,9 M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos comparables de generacion molecular | no disponible | no disponible | Quimica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre SMILES, puede reflejar sesgos de las bases de datos quimicas utilizadas.
- Riesgo de alucinacion: alto en el sentido de que puede generar cadenas SMILES sintacticamente validas pero quimicamente inestables o no sintetizables; requiere validacion con herramientas como RDKit.
- Limitaciones de contexto o idioma: longitud de contexto no documentada; el modelo esta orientado a notacion SMILES, no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de distribucion de avisos.
- Caveat critico de produccion: es obligatorio cargar el modelo mediante `load_novomolgen` o aplicar manualmente el multiplicador `logit_mult = 0.5`; usar `AutoModelForCausalLM` directamente produce logits con temperatura efectiva incorrecta.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_8677695b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
