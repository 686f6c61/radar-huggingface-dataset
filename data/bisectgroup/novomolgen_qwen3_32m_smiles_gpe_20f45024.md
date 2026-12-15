# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_20f45024

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_20f45024 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo basado en la arquitectura Qwen3 con 32,26 millones de parametros, especializado en generacion de moleculas representadas como cadenas SMILES. El sufijo "gpe" y "20f45024" del identificador sugiere una configuracion experimental concreta dentro de una campana de entrenamiento, aunque la model card no detalla su significado.

El modelo se distribuye en formato transformers/safetensors bajo licencia Apache 2.0 y esta pensado para tareas de generacion molecular en quimica computacional y diseno de farmacos. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que permite escalar el ancho del modelo sin reajustar hiperparametros de entrenamiento.

Un detalle tecnico critico es que el checkpoint debe cargarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP (`logit_mult = 384 / d_model`). En este checkpoint concreto `d_model = 384`, por lo que el multiplicador efectivo es 1, pero usar `AutoModelForCausalLM` directamente en otros anchos produciria temperaturas efectivas incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen3 (familia qwen3) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con un ancho de modelo `d_model = 384`. Se entrena bajo parametrizacion muP con ancho base `d_base = 384`, de modo que la lectura de logits se escala por `384 / d_model`. Para este checkpoint el factor es exactamente 1, pero el mecanismo debe respetarse al cargar el modelo o al transferir pesos a anchos mayores.

El entrenamiento se orienta a generacion de moleculas en notacion SMILES, lo que convierte el problema en modelado de lenguaje sobre un alfabeto quimico especializado. La model card no proporciona el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Modelado autoregresivo de secuencias de caracteres SMILES, apto para muestreo de moleculas novedosas.
- Compatible con el ecosistema transformers y con text-generation-inference (segun los tags del repositorio).
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta capacidad multilingue ni modo de pensamiento (thinking mode).
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo muestrea cadenas SMILES que pueden filtrarse por propiedades fisicoquimicas (peso molecular, logP, reglas de Lipinski) antes de pasar a docking o simulacion.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas en SMILES para ampliar datasets de entrenamiento de modelos QSAR o de prediccion ADMET.
- Exploracion de espacio quimico en diseno de farmacos: muestreo condicionado o no condicionado para proponer scaffolds y analogos estructurales alrededor de series conocidas.
- Filtrado y priorizacion de librerias: generacion masiva de SMILES seguida de validacion con RDKit para descartar cadenas invalidas y quedarse con candidatos sintetizables.
- Prototipado de pipelines de generacion molecular: gracias a su tamano reducido (32M parametros) y licencia Apache 2.0, es adecuado para experimentar en entornos con recursos limitados antes de escalar a modelos mayores.
- Integracion en servicios de generacion via text-generation-inference: el tag `endpoints_compatible` y la libreria transformers permiten desplegarlo detras de una API compatible con TGI para servir generaciones SMILES a otras aplicaciones.
- Investigacion en parametrizacion muP aplicada a dominios cientificos: el checkpoint sirve como referencia reproducible para estudiar el escalado de ancho en modelos de lenguaje quimicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 130 MB solo de pesos, mas overhead de activaciones y KV cache; en la practica cabe con holgura en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 65 MB de pesos; el cuello de botella sera el contexto y el batch, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para GPUs de datacenter.
- Cabe en GPU consumer y tambien en CPU para inferencia de baja latencia con batch pequeno.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (tag `endpoints_compatible`); no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_gpe_20f45024 | 32,26 M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face |
| Qwen3 base (familia) | no disponible | no disponible | texto general | Apache 2.0 (segun familia) | Hugging Face |
| Modelos de generacion molecular tipo ChemGPT / MolGPT | no disponible en esta ficha | no disponible | SMILES | variable | Hugging Face / repos academicos |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; los modelos citados se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Carga obligatoria via `load_novomolgen`: usar `AutoModelForCausalLM` directamente sin el hook de escalado muP produce logits con temperatura efectiva incorrecta en anchos distintos de 384. En este checkpoint concreto el factor es 1, pero el riesgo existe al reutilizar pesos o al cambiar de configuracion.
- Sesgos conocidos: no documentados, pero al entrenarse sobre datasets quimicos puede reflejar sesgos de las bases de datos de origen (sobrerrepresentacion de ciertas familias de compuestos, sesgo hacia moleculas sintetizables o ya patentadas).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otra herramienta antes de cualquier uso en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta orientado a SMILES y no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la ficha, lo que sugiere que es un artefacto de investigacion reciente sin validacion comunitaria; conviene evaluar su calidad con benchmarks propios (validez de SMILES, unicidad, novedad) antes de adoptarlo.
- No se documentan datos de entrenamiento, por lo que no es posible auditar la procedencia de los datos ni el cumplimiento de restricciones sobre conjuntos quimicos con licencias especificas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_20f45024
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) asociados a este checkpoint.
