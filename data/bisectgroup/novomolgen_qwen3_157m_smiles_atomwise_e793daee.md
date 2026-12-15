# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_e793daee

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. El checkpoint concreto, `NovoMolGen_qwen3_157m_smiles_atomwise_e793daee`, tiene 158.240.256 parametros y un ancho de modelo (`d_model`) de 768, y se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con la libreria `transformers`.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que implica que la capa de salida debe escalarse con un multiplicador `logit_mult = 384 / d_model = 0.5` para este checkpoint. Este detalle es critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de muP produce temperaturas efectivas incorrectas. El autor proporciona la funcion `load_novomolgen`, que instala automaticamente el hook de escalado en la lectura de logits.

Su relevancia radica en ser un modelo pequeno (157M) y ligero para generacion molecular, disenado para experimentacion en diseno de moleculas y quimica computacional con requisitos de hardware modestos, y con la particularidad tecnica de requerir el manejo correcto de muP para inferencia fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, `AutoModelForCausalLM`) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion causal de generacion de texto, adaptada al dominio quimico con un vocabulario orientado a tokens SMILES (el nombre del checkpoint indica un esquema `smiles_atomwise`). El ancho del modelo es `d_model = 768` y el total de parametros es de 158.240.256.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Bajo muP, la escala de los logits de salida debe ajustarse proporcionalmente al ancho del modelo: `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, `logit_mult = 0.5`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Generacion de moleculas en notacion SMILES, con tokenizacion atomwise segun indica el nombre del checkpoint.
- Modelado de lenguaje causal para secuencias quimicas (`text-generation`).
- Inferencia bajo muP mediante `load_novomolgen`, que aplica el escalado de logits requerido.
- Compatibilidad con `transformers` y con `text-generation-inference` (segun los tags del Hub).
- No se documentan capacidades de vision, audio, tool calling, agentes, razonamiento multi-paso ni multilingue.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear cadenas SMILES validas como punto de partida para pipelines de filtrado y docking, aprovechando su tamano reducido para generar grandes lotes en una sola GPU.
- Aumento de datos para quimica computacional: generar moleculas sinteticas plausibles para ampliar datasets de entrenamiento de modelos de propiedades o de prediccion de actividad.
- Exploracion de espacio quimico en investigacion academica: con 157M de parametros, es viable ejecutar experimentos de muestreo y analisis de distribucion de SMILES en GPUs de consumo.
- Prototipado de modelos generativos de moleculas: servir como linea base preentrenada sobre la que aplicar fine-tuning con datos propios de una familia quimica concreta.
- Integracion en pipelines de descubrimiento temprano: generar propuestas iniciales que despues se evaluaran con predictores de propiedades (ADMET, solubilidad, toxicidad) en un bucle de filtrado.
- Educacion y demostraciones de muP en modelos de dominio: el checkpoint ilustra el uso practico de maximal-update parameterization y el escalado de logits en inferencia, con un caso reproducible y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158M de parametros, en fp16/bf16 el peso ocupa aproximadamente 0,3 GB; el pico de memoria depende de la longitud de secuencia y del tamano de lote, pero cabe holgadamente en cualquier GPU consumer moderna (8 GB o menos).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien es ejecutable en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor); el tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no se documenta configuracion especifica. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el checkpoint comparte arquitectura con la familia Qwen3, pero su especializacion quimica y su entrenamiento bajo muP lo diferencian de los modelos Qwen3 generalistas; no se dispone de comparativas publicadas con otros modelos de generacion molecular (por ejemplo, modelos basados en SMILES de distinto tamano) en la informacion disponible.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) produce temperaturas efectivas erroneas. Debe usarse `load_novomolgen`.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, la calidad de las moleculas generadas dependera del dataset de entrenamiento, no documentado.
- Riesgo de alucinacion: no se documenta; en generacion molecular, el riesgo se traduce en SMILES sintacticamente invalidos o quimicamente implausibles, que deben filtrarse en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el modelo no es multilingue en el sentido de lenguaje natural, sino que opera sobre notacion SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- Caveats para produccion: el repo ocupa 7,0 GB pese a los 158M de parametros, lo que sugiere artefactos adicionales (checkpoints, optimizador o datos) que deben revisarse antes de desplegar; la model card no documenta el pipeline de tokenizacion ni la configuracion de generacion recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_e793daee
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
