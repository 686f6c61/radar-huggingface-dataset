# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_46571ac5

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico para generación de moléculas, desarrollada por bisectgroup sobre la arquitectura t5gemma. Este checkpoint concreto, `NovoMolGen_t5gemma_157m_smiles_atomwise_46571ac5`, es un modelo preentrenado de 156 millones de parámetros que trabaja con representaciones SMILES en modalidad "atomwise" (es decir, tokenización a nivel de átomo en lugar de a nivel de carácter o de subcadena).

El modelo resuelve el problema de generar y manipular estructuras moleculares válidas como texto, una tarea central en diseño de fármacos asistido por ordenador y química generativa. Su relevancia técnica radica en que se entrena bajo maximal-update parameterization (muP), una parametrización que permite transferir hiperparámetros entre anchuras de modelo, lo que implica que la carga del modelo requiere aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / d_model`) para no alterar la temperatura efectiva del muestreo.

El checkpoint tiene un tamaño de repositorio de 9,4 GB y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 con componentes Gemma) |
| Parametros totales | 156.052.992 (aproximadamente 157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio es SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en t5gemma, una arquitectura encoder-decoder derivada de T5 pero con bloques y mecanismos de atención inspirados en Gemma. El checkpoint corresponde a una anchura de modelo `d_model = 768`, lo que, junto con los 156 millones de parámetros, sitúa al modelo en el rango de los 157 M. La tarea declarada es `text2text-generation` aplicada a química molecular, con tokenización atomwise sobre cadenas SMILES.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Esta parametrización implica que los logits brutos deben multiplicarse por `384 / d_model` (en este caso `0.5`) antes del muestreo. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar ese multiplicador, ya que la temperatura efectiva sería incorrecta. Se recomienda cargar el modelo mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado de la lectura muP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en representación SMILES mediante tarea text2text.
- Tokenización atomwise, orientada a preservar la estructura atómica de las cadenas SMILES.
- Modelo preentrenado de base, pensado para fine-tuning posterior en tareas de química generativa.
- Compatible con el ecosistema `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües en lenguaje natural.

## Casos de uso

- Generación de librerías de moléculas candidatas: el modelo puede muestrear cadenas SMILES condicionadas a una entrada textual, útil para explorar el espacio químico en fases tempranas de descubrimiento de fármacos.
- Fine-tuning para diseño de moléculas con propiedades objetivo: al ser un checkpoint preentrenado de 157 M, es viable ajustarlo con datasets etiquetados (logP, solubilidad, afinidad) en una única GPU consumer.
- Filtrado y reparación de SMILES: en pipelines de química computacional, el modelo puede transformar representaciones inválidas o ruidosas en SMILES sintácticamente correctos.
- Aumento de datos en química: generación de variantes estructurales de moléculas existentes para ampliar datasets de entrenamiento de modelos predictivos.
- Prototipado académico de modelos de lenguaje químico: su tamaño reducido y licencia Apache 2.0 lo hacen adecuado para investigación reproducible en entornos con recursos limitados.
- Integración en servicios de generación molecular vía endpoints: al ser compatible con endpoints de Hugging Face, puede desplegarse como API para herramientas de química asistida por ordenador.
- Base para experimentos de escalado con muP: el checkpoint permite estudiar transferencia de hiperparámetros entre anchuras dentro de la familia NovoMolGen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,6 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: `transformers` con la función `load_novomolgen` del repositorio del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían modelos de lenguaje químico como ChemGPT o MolT5, pero no se han aportado datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La carga directa con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` produce logits con temperatura efectiva incorrecta; es obligatorio aplicar el multiplicador muP (`384 / d_model = 0.5` en este checkpoint) o usar `load_novomolgen`.
- Es un checkpoint preentrenado, no ajustado a una tarea concreta; su rendimiento en generación condicionada dependerá del fine-tuning.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio químico entrenado sobre datos no descritos, no puede evaluarse su cobertura del espacio químico.
- Riesgo de alucinación: como todo modelo generativo de SMILES, puede producir cadenas sintácticamente válidas pero químicamente inestables o no sintetizables; se requiere validación con herramientas como RDKit.
- No se especifica la longitud de contexto, lo que limita el diseño de pipelines con moléculas grandes o entradas largas.
- No se documentan idiomas soportados; el modelo no está orientado a lenguaje natural.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y sin garantías.
- El tamaño del repositorio (9,4 GB) es desproporcionado respecto a los 157 M de parámetros, lo que sugiere la presencia de artefactos adicionales no documentados; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_46571ac5
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
