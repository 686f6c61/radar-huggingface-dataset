# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_10bfc1b1

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_10bfc1b1 es un modelo de lenguaje químico preentrenado de tipo "chemical language model" desarrollado por bisectgroup, orientado a la generación de moléculas representadas en formato SMILES. Está construido sobre una arquitectura transformer de la familia Qwen3 con aproximadamente 158,9 millones de parámetros totales y un ancho de modelo (`d_model`) de 768, lo que lo sitúa en el rango de modelos pequeños optimizados para tareas de dominio específico.

El modelo se entrena bajo parametrización de actualización máxima (muP, maximal-update parameterization) con ancho base `d_base = 384`, una técnica que permite transferir hiperparámetros de forma estable entre distintos anchos de modelo. El checkpoint forma parte de la familia NovoMolGen y se distribuye bajo licencia Apache 2.0 en formato safetensors, con soporte para la librería `transformers` y compatibilidad con text-generation-inference.

Su relevancia radica en que aplica modelos de lenguaje modernos (Qwen3) al dominio de la química computacional, permitiendo generar y explorar moléculas válidas mediante generación de texto autoregresiva sobre cadenas SMILES, un enfoque cada vez más utilizado en descubrimiento de fármacos y diseño molecular generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 158.906.112 (aproximadamente 158,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (modelo de dominio: SMILES químico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con un ancho de modelo `d_model = 768` y aproximadamente 158,9 millones de parámetros. Se entrena bajo parametrización de actualización máxima (muP) con ancho base `d_base = 384`, lo que implica que la capa de lectura (readout) debe escalarse con el multiplicador `logit_mult = 384 / d_model`. Para este checkpoint, `logit_mult = 384 / 768 = 0,5`.

Una innovación técnica destacable es precisamente ese escalado muP del readout: el autor advierte explícitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador, ya que de lo contrario los logits en anchos distintos de 384 tendrían una temperatura efectiva incorrecta. La carga correcta se realiza mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado del readout muP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva especializada en cadenas SMILES (representación lineal de moléculas).
- Generación de moléculas químicamente válidas en el dominio de la química computacional.
- Modelo de dominio específico ("chemical language model") entrenado para tareas de generación molecular.
- Soporte de integración con `transformers` y text-generation-inference (endpoints compatibles).
- Capacidad de muestreo controlado mediante temperatura efectiva correcta al aplicar el escalado muP del readout.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el dominio es SMILES, no lenguaje natural).

## Casos de uso

- Generación de librerías moleculares para cribado virtual: el modelo puede muestrear grandes conjuntos de cadenas SMILES válidas que después se filtran por propiedades fisicoquímicas (peso molecular, logP, reglas de Lipinski) en pipelines de descubrimiento temprano de fármacos.
- Diseño generativo de candidatos en química medicinal: como modelo de lenguaje químico preentrenado, sirve como base para fine-tuning condicionado a propiedades o dianas terapéuticas concretas.
- Aumento de datos en química computacional: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR/QSPR).
- Exploración de espacio químico en investigación: muestrear el espacio latente de SMILES para estudiar la distribución de estructuras generadas y su diversidad estructural.
- Prototipado de modelos de lenguaje para química: al ser un checkpoint pequeño (158,9 M de parámetros) y con licencia Apache 2.0, es adecuado para experimentación académica y validación de técnicas muP en dominios científicos.
- Integración en servicios de generación vía TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generación molecular para aplicaciones internas de laboratorio.
- Base para fine-tuning en tareas específicas: su tamaño reducido permite adaptarlo con recursos modestos a tareas como generación condicionada a scaffolds, reacciones o familias químicas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158,9 M de parámetros en precisión FP16/BF16, los pesos ocupan aproximadamente 0,32 GB; en FP32, unos 0,64 GB. El tamaño del repositorio es de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en precisión completa; el modelo es muy ligero.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs de gama baja o en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen` con el hook muP), text-generation-inference (TGI, según los tags del Hub). No se documenta soporte explícito para llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el checkpoint pertenece a la familia Qwen3 en su variante de ~158,9 M de parámetros, pero no se han publicado datos de rendimiento que permitan una comparación cuantitativa con alternativas de generación molecular (como modelos basados en RNN, VAE o transformers químicos especializados).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_gpe_10bfc1b1 | 158,9 M | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de generación molecular | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo crítico de uso incorrecto: si se carga directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 0,5` para `d_model = 768`), los logits tendrán una temperatura efectiva incorrecta, lo que degrada la calidad del muestreo. Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no documentados; al ser un modelo de dominio químico, puede reflejar sesgos de la distribución de SMILES del dataset de entrenamiento (sobre-representación de ciertas familias moleculares).
- Riesgo de alucinación: como modelo generativo de texto, puede producir cadenas SMILES sintácticamente inválidas o químicamente inestables; se recomienda validación con herramientas de quimioinformática (RDKit, etc.) antes de su uso.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo no está orientado a lenguaje natural multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir el aviso de licencia y la atribución correspondiente.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un checkpoint reciente y poco validado por la comunidad, por lo que conviene evaluar su calidad empíricamente antes de desplegarlo.
- No se documentan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), lo que limita la reproducibilidad y la evaluación de riesgos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_10bfc1b1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
