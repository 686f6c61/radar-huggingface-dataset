# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_191529e9

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico de tipo causal (arquitectura Qwen3) desarrollada por bisectgroup, orientada a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_32m_smiles_atomwise_191529e9`, corresponde a la variante de 32 millones de parametros entrenada con tokenizacion atomwise sobre SMILES y publicada bajo licencia Apache 2.0.

El modelo se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite reutilizar hiperparametros de entrenamiento al escalar la anchura del transformer. Para este checkpoint en concreto (`d_model = 384`), el multiplicador de readout muP es `384 / 384 = 1`, por lo que no se aplica correccion adicional sobre los logits.

Es relevante porque proporciona un modelo base pequeno (31,9 millones de parametros, repositorio de 0,1 GB) y ligero, adecuado para experimentacion en generacion molecular, fine-tuning quimico y despliegue en entornos con recursos limitados, con la particularidad de que debe cargarse mediante el cargador especifico `load_novomolgen` para respetar la escala muP del readout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (entrenado bajo muP) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de lenguaje quimico SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint pertenece a la familia NovoMolGen y utiliza una arquitectura transformer causal de tipo Qwen3, con `d_model = 384` y aproximadamente 31,9 millones de parametros. El entrenamiento se ha realizado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, un esquema que permite transferir hiperparametros optimos entre distintas anchuras del modelo. El readout aplica un factor `logit_mult = 384 / d_model`, que para este checkpoint es igual a 1.

La tokenizacion empleada es atomwise sobre cadenas SMILES, segun indica el nombre del checkpoint (`smiles_atomwise`). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente de cadenas SMILES que representan moleculas.
- Modelado de lenguaje causal autoregresivo (pipeline `text-generation`).
- Tokenizacion atomwise de SMILES, adecuada para tareas de generacion molecular a nivel de atomo.
- Compatibilidad con la infraestructura de transformers y con text-generation-inference (`endpoints_compatible`).
- Carga mediante el cargador especifico `load_novomolgen`, que instala el hook de escalado muP del readout.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en representaciones atomicas de moleculas.
- Fine-tuning sobre datasets quimicos propietarios: al ser un checkpoint base de 32 millones de parametros bajo licencia Apache 2.0, es viable reentrenarlo o ajustarlo con datos internos de una organizacion sin restricciones de licencia comercial.
- Filtrado y priorizacion de espacios quimicos: el modelo puede puntuar probabilidades de secuencias SMILES para priorizar candidatos en pipelines de generacion de librerias.
- Experimentacion academica en modelado de lenguaje quimico: su tamano reducido permite iterar rapidamente en investigacion sobre tokenizacion atomwise, muP y escalado de modelos quimicos.
- Despliegue en entornos con recursos limitados: con 0,1 GB de repositorio y 31,9 millones de parametros, puede ejecutarse en CPU o en GPUs de consumo para tareas de generacion de baja latencia.
- Integracion en pipelines de text-generation-inference: el tag `endpoints_compatible` facilita servirlo como endpoint de generacion de texto dentro de infraestructura existente de TGI.
- Generacion condicionada mediante prompting: al ser un modelo causal, puede utilizarse con prefijos SMILES para completar o extender estructuras, siempre que se respete la escala muP del readout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,1 GB en el repositorio; en precision fp32 los 31,9 millones de parametros requieren en torno a 128 MB de pesos, y en fp16/bf16 alrededor de 64 MB, sin contar el overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media-baja como RTX 3060 pueden ejecutar el modelo con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (tag `endpoints_compatible`). No se indica soporte explicito de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de generacion molecular (por ejemplo, variantes de ChemGPT, MolGPT u otros modelos quimicos de tamano similar). La comparativa cuantitativa con alternativas queda, por tanto, no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32m smiles atomwise | 31,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Carga obligatoria con muP: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP (`logit_mult = 384 / d_model`). En este checkpoint el multiplicador es 1, pero el uso correcto requiere cargar mediante `load_novomolgen`, que instala el hook de escalado.
- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse sobre datos quimicos, puede reflejar sesgos del dataset de SMILES utilizado.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de su uso en pipelines reales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta orientado a SMILES y no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere un modelo reciente o poco validado por la comunidad; conviene evaluar su calidad en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_191529e9
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
