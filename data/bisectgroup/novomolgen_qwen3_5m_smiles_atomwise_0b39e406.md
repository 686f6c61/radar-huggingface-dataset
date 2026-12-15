# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_0b39e406

## Resumen

NovoMolGen (`bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_0b39e406`) es un checkpoint de modelo de lenguaje químico preentrenado de tipo causal, orientado a la generacion de moleculas representadas en formato SMILES. Lo desarrolla el grupo `bisectgroup` y se distribuye en Hugging Face con licencia Apache 2.0. Emplea una arquitectura derivada de Qwen3 con aproximadamente 4,76 millones de parametros (4.755.840 segun metadatos del Hub), lo que lo situa en la categoria de modelos ultraligeros especializados en un dominio cientifico concreto.

El checkpoint esta entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`. Para este modelo, con `d_model = 192`, el factor de lectura de logits es `logit_mult = 384 / 192 = 2`. Este detalle es critico: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, ya que la temperatura efectiva de los logits seria incorrecta. La model card indica que debe cargarse mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

Su relevancia radica en que ejemplifica una tendencia de modelos de dominio especifico muy pequenos (menos de 5 millones de parametros) entrenados con tecnicas de parametrizacion escalable (muP) para tareas de generacion molecular, lo que permite inferencia en CPU o GPU consumer con huella minima. No obstante, la informacion publica disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen3 (familia `qwen3`) |
| Parametros totales | 4.755.840 (aprox. 4,76 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (modelo de dominio quimico; genera SMILES, no lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamano del repositorio 0,3 GB, libreria `transformers`, pipeline `text-generation`, etiquetas `chemistry`, `molecular-generation`, `mup`, `novomolgen`, `text-generation-inference`, `endpoints_compatible`. Creado el 2026-12-15.

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer causal de la familia Qwen3, con `d_model = 192` y un total de 4.755.840 parametros. El modelo se entrena bajo parametrizacion muP con anchura base `d_base = 384`, lo que implica que la capa de lectura (readout) debe escalarse por `logit_mult = 384 / d_model = 2` para este checkpoint. Este esquema permite reutilizar hiperparametros de entrenamiento (tasa de aprendizaje, inicializacion) a traves de distintos anchos de modelo, facilitando el escalado de checkpoints pequenos a mayores sin reajustar el regimen de optimizacion.

El nombre del checkpoint (`smiles_atomwise`) sugiere un entrenamiento orientado a la generacion token a token de cadenas SMILES con tokenizacion atomwise (es decir, tratando atomos y simbolos quimicos como unidades), aunque la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal. Toda la informacion tecnica publica se limita al aviso sobre el escalado muP y al ejemplo de carga mediante `load_novomolgen`.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan estructuras moleculares.
- Modelado de lenguaje causal autoregresivo sobre secuencias de tokens quimicos.
- Generacion condicionada por prefijo (prompt) de SMILES, util para continuacion o completado de estructuras.
- Compatibilidad con el ecosistema `transformers` y con `text-generation-inference` / endpoints compatibles, segun las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (thinking).
- Capacidades multilingues: no disponibles; el modelo opera sobre notacion SMILES, no sobre lenguaje natural.

## Casos de uso

- Generacion de librerias moleculares virtuales: el modelo puede muestrear cadenas SMILES validas para construir conjuntos de moleculas candidatas en pipelines de cribado virtual, aprovechando su naturaleza autoregresiva sobre notacion quimica.
- Filtrado y priorizacion en descubrimiento de farmacos: integrado como generador de propuestas en un bucle donde un modulo externo evalua propiedades (QED, Lipinski, docking) y realimenta prompts al modelo.
- Aumento de datos para modelos predictivos de propiedades: generar variantes de SMILES de moleculas conocidas para ampliar datasets de entrenamiento de modelos de regresion de propiedades fisicoquimicas.
- Prototipado rapido en entornos con recursos limitados: al tener menos de 5 M de parametros, puede ejecutarse en CPU o en GPU consumer para experimentos de investigacion sin infraestructura dedicada.
- Educacion e investigacion en modelado de lenguaje quimico: servir como punto de partida reproducible (licencia Apache 2.0) para estudiar tokenizacion atomwise y parametrizacion muP en dominios cientificos.
- Integracion en servicios de generacion via TGI: las etiquetas `text-generation-inference` y `endpoints_compatible` indican que puede desplegarse detras de una API compatible con endpoints de generacion de texto, siempre que se aplique correctamente el escalado muP en la carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76 M de parametros en safetensors (repo de 0,3 GB, que incluye posiblemente otros artefactos), la inferencia en precision completa requiere del orden de decenas de MB de pesos; la VRAM efectiva dependera de la longitud de contexto y del tamano de lote, no disponible.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobradamente suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, con margen amplio, dado el reducido numero de parametros.
- Opciones de despliegue: `transformers` con la funcion `load_novomolgen` del repositorio del autor (obligatoria para aplicar el escalado muP); `text-generation-inference` y endpoints compatibles segun las etiquetas del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, este checkpoint pertenece a la categoria de modelos de lenguaje quimico ultraligeros (menos de 10 M de parametros) basados en arquitecturas transformer causales y entrenados con muP; no se han identificado en la informacion disponible alternativas concretas con las que contrastar parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5m smiles atomwise | 4,76 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 2` para `d_model = 192`) produce logits con temperatura efectiva incorrecta. Debe cargarse con `load_novomolgen`.
- Sesgos conocidos: no documentados; al ser un modelo de dominio quimico, heredara los sesgos de su dataset de entrenamiento (no publicado).
- Riesgo de alucinacion: como modelo generativo autoregresivo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con herramientas quimicas (RDKit u similares) antes de cualquier uso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta pensado para lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, la ausencia de documentacion sobre el dataset de entrenamiento impide verificar restricciones derivadas de los datos.
- Caveats para produccion: informacion publica muy escasa (sin benchmarks, sin datos de entrenamiento, sin contexto documentado); el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria. El codigo de carga referenciado (`src.utils.runtime`) no forma parte del repositorio del modelo segun la informacion disponible, por lo que su obtencion y mantenimiento deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_0b39e406
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
