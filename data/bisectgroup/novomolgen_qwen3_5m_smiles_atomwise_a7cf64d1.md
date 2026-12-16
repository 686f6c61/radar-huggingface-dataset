# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_a7cf64d1

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_a7cf64d1 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 (transformer decoder-only) y esta entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. El checkpoint concreto tiene 4.755.840 parametros totales y una dimension de modelo `d_model = 192`, lo que lo situa en la categoria de modelos ultraligeros (5M).

El modelo resuelve el problema de generar estructuras moleculares validas en notacion SMILES mediante un modelo de lenguaje causal, una alternativa a los enfoques clasicos de generacion molecular basados en grafos o en RNN. Su relevancia radica en que permite explorar el espacio quimico con un modelo pequeno, desplegable en hardware muy modesto, y con una licencia permisiva Apache 2.0 que facilita su integracion en pipelines de descubrimiento de farmacos y quimica computacional.

La caracteristica tecnica mas importante del checkpoint es la escala de lectura muP: los logits deben multiplicarse por `384 / d_model` (en este caso, 2) para obtener la temperatura efectiva correcta. El autor advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, y proporciona la funcion `load_novomolgen` para instalar el hook de escalado automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (dominio quimico: cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 192 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits muP | 2 (384 / 192) |
| Tamano del repositorio | 0.3 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Qwen3 con 4.755.840 parametros y `d_model = 192`. Se entrena bajo parametrizacion muP con anchura base `d_base = 384`, una tecnica de escalado de hiperparametros que permite transferir ajustes de tasa de aprendizaje y inicializacion entre anchuras de modelo. En muP, la capa de lectura (readout) debe escalarse por `d_base / d_model`; para este checkpoint, `logit_mult = 384 / 192 = 2`. El autor indica que el checkpoint es de tipo "atomwise" y "smiles", lo que sugiere que la tokenizacion y el objetivo de generacion operan sobre notacion SMILES a nivel de atomo, aunque no se detalla la composicion exacta del vocabulario ni del dataset.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La unica innovacion tecnica destacada en la model card es el uso de muP con escalado de lectura obligatorio, que debe aplicarse mediante `load_novomolgen` para evitar temperaturas efectivas incorrectas al muestrear.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES que representan moleculas.
- Generacion molecular atomwise: el checkpoint esta etiquetado como "atomwise", lo que indica generacion a nivel de atomo en la notacion SMILES.
- Modelado de lenguaje causal autoregresivo (pipeline text-generation).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dominio es quimico, no linguistico.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de librerias moleculares para cribado virtual: el modelo puede muestrear cadenas SMILES de forma autoregresiva para producir candidatos que despues se filtran con RDKit por validez y propiedades fisicoquimicas, acelerando la generacion de librerias combinatorias en proyectos de descubrimiento temprano.
- Exploracion de espacio quimico en quimica computacional: al ser un modelo de 5M parametros entrenado con muP, permite generar moleculas novedosas en bucles de optimizacion (por ejemplo, generacion condicionada por prefijos SMILES) sin requerir GPUs de gran memoria.
- Aumento de datos para modelos predictivos de propiedades: las moleculas generadas pueden usarse para preentrenar o aumentar datasets de modelos QSAR/QSPR, aprovechando la licencia Apache 2.0 para uso comercial.
- Prototipado rapido en entornos con recursos limitados: el checkpoint cabe en CPU y en GPUs consumer, lo que lo hace adecuado para pruebas de concepto en laboratorios academicos o startups sin infraestructura de inferencia dedicada.
- Integracion en pipelines de generacion condicionada: al ser un modelo causal sobre SMILES, puede condicionarse con prefijos (scaffolds, fragmentos) para generar analogos de una molecula de referencia, util en quimica medicinal.
- Fine-tuning especifico de dominio: su tamano reducido permite reentrenar o ajustar el modelo sobre conjuntos de moleculas propietarios (por ejemplo, una coleccion interna de compuestos) con coste computacional bajo y sin restricciones de licencia.
- Generacion de moleculas en entornos de investigacion reproducibles: al publicarse en safetensors con licencia Apache 2.0 y libreria transformers, facilita la reproducibilidad de experimentos de generacion molecular en articulos y benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76M parametros, los pesos en fp32 ocupan aproximadamente 19 MB y en fp16 unos 9,5 MB; la VRAM real vendra dominada por el contexto y el overhead del runtime, no por los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` para aplicar el escalado muP), text-generation-inference y endpoints compatibles segun los tags; no se documentan soportes especificos para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_a7cf64d1 | 4,76M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de generacion molecular basados en RNN/LSTM (p. ej. REINVENT) | variable (tipicamente 1-10M) | no aplica | SMILES | variable (a menudo Apache/MIT) | repositorios academicos |
| Modelos quimicos basados en transformers de mayor tamano (p. ej. MolT5, ChemBERTa) | decenas a cientos de millones | variable | SMILES / quimica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` produce logits con temperatura efectiva incorrecta; debe usarse `load_novomolgen`.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede reflejar sesgos del dataset de entrenamiento hacia ciertas clases de moleculas.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de cualquier uso.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el modelo no esta pensado para tareas linguisticas generales.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y no se publican benchmarks ni evaluaciones; debe validarse internamente antes de usarlo en pipelines criticos.
- Dependencia de codigo externo: la carga recomendada hace referencia a `src.utils.runtime` (funciones `download_revision` y `load_novomolgen`), que no forma parte del repositorio del modelo en el Hub y debe obtenerse del repositorio de codigo del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_a7cf64d1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
