# bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_0f89f5ed

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo `t5gemma` (arquitectura encoder-decoder basada en Gemma) desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. El checkpoint publicado corresponde a la variante de 71M de parametros con tokenizacion "atomwise" y un identificador de run (`0f89f5ed`). Con 75.920.384 parametros en pesos completos y un repositorio de 4,6 GB, es un modelo pequeno disenado para tareas de generacion molecular texto-a-texto.

Su relevancia tecnica radica en que se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model`) en la capa de salida. Para este checkpoint, con `d_model = 512`, el multiplicador es 0,75. Omitir este factor altera la temperatura efectiva de los logits y degrada la calidad del muestreo, por lo que el autor insiste en cargar el modelo mediante `load_novomolgen` en lugar de usar directamente `AutoModelForSeq2SeqLM`.

El modelo se publica bajo licencia Apache 2.0 y es compatible con la libreria `transformers` y con endpoints. No se dispone de informacion sobre el pipeline asignado, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 75.920.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `t5gemma`, una variante encoder-decoder construida sobre los bloques de Gemma, adaptada aqui a la generacion de texto quimico. El checkpoint tiene `d_model = 512` y un total de 75.920.384 parametros. La tokenizacion es de tipo "atomwise", lo que sugiere que el vocabulario se construye a nivel de atomos o fragmentos atomicos en lugar de caracteres individuales de SMILES, aunque no se detalla la composicion exacta del vocabulario.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Bajo esta parametrizacion, la capa de salida debe escalarse con `logits = raw_logits * (384.0 / d_model)`; para este checkpoint el factor es 0,75. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto (text2text-generation).
- Modelado de lenguaje quimico preentrenado orientado a la generacion molecular.
- Tokenizacion atomwise para representar estructuras quimicas.
- Compatibilidad con la libreria `transformers` y con endpoints.
- Soporte de carga mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP en la lectura de logits.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su tokenizacion atomwise para mantener coherencia estructural.
- Aumento de datos quimicos: generar variantes de moleculas existentes para ampliar datasets de entrenamiento de modelos predictivos de propiedades, siempre aplicando el multiplicador muP correcto para controlar la diversidad del muestreo.
- Exploracion de espacio quimico en quimica computacional: muestrear moleculas condicionadas a prefijos o plantillas SMILES para estudiar regiones del espacio quimico poco representadas.
- Filtrado y priorizacion en pipelines de sintesis: generar candidatos y pasarlos a herramientas de validacion (RDKit, prediccion de propiedades) dentro de un flujo automatizado, dado que el modelo es ligero y facil de desplegar.
- Prototipado de modelos de lenguaje quimico: servir como baseline de 71M parametros para comparar tokenizaciones (atomwise frente a caracter) o parametrizaciones (muP frente a estandar) en investigacion.
- Integracion en entornos de bajo recurso: al tratarse de un checkpoint pequeno (75,9M parametros), puede ejecutarse en GPU consumer para experimentos de generacion molecular en laboratorios con recursos limitados.
- Educacion e investigacion reproducible: usar el checkpoint con licencia Apache 2.0 como ejemplo didactico de modelos encoder-decoder aplicados a quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 75,9M parametros en fp32 el peso ocupa aproximadamente 0,3 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El checkpoint es un modelo de lenguaje quimico de 71M parametros basado en t5gemma; no se han publicado datos de rendimiento ni comparativas con alternativas como ChemGPT, MolT5 o modelos similares.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 71M (este) | 75.920.384 | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 0.75` para `d_model = 512`) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen`.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado; en generacion molecular, el modelo puede producir SMILES sintacticamente invalidos o quimicamente improbables, por lo que se recomienda validacion con herramientas quimicas.
- No se especifican limitaciones de contexto ni de idioma; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas.
- No se proporcionan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO), lo que dificulta evaluar cobertura y sesgos del modelo.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-22; se trata de una publicacion reciente sin validacion comunitaria.
- El repositorio ocupa 4,6 GB pese a los 75,9M parametros, lo que sugiere que puede contener artefactos adicionales no detallados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_0f89f5ed
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
