# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_670592fc

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_670592fc es un punto de control preentrenado de un modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generación de texto basado en la arquitectura Qwen3, con 4.755.840 parámetros totales (aproximadamente 4,8 millones), especializado en la generación de moléculas representadas como cadenas SMILES mediante tokenización atomwise.

El modelo está entrenado bajo la parametrización de actualización máxima (muP, maximal-update parameterization) con una anchura base de 384, lo que condiciona su uso en inferencia: para este punto de control, con d_model = 192, es obligatorio aplicar un multiplicador de lectura de logits de 384/192 = 2. La librería de carga `load_novomolgen` instala automáticamente ese hook de escalado; muestrear directamente con `AutoModelForCausalLM` produce temperaturas efectivas incorrectas.

Su relevancia radica en que ofrece un modelo compacto y de licencia Apache 2.0 para generación molecular en pipelines de química computacional y descubrimiento de fármacos, con un tamaño de repositorio de 0,3 GB que permite desplegarlo en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen3, con parametrizacion muP (d_base = 384) |
| Parametros totales | 4.755.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio quimico, genera SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 de tipo transformer causal, adaptada a generación de texto sobre representaciones SMILES con tokenización atomwise (un token por átomo o símbolo atómico). El checkpoint tiene 4.755.840 parámetros y una dimensión de modelo d_model = 192.

El entrenamiento se realizó bajo maximal-update parameterization (muP) con anchura base d_base = 384. En este esquema, los logits se escalan como `logits = raw_logits * (384.0 / d_model)`; para d_model = 192, el multiplicador de lectura es 2. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits sería incorrecta en anchuras distintas de 384. La carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado de lectura muP de forma automática.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto especializada en química: produce cadenas SMILES de moléculas válidas mediante tokenización atomwise.
- Generación molecular condicionada por prefijo o prompt, al ser un modelo causal de text-generation.
- Compatible con la librería transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe ni de visión o audio.
- No se ha documentado modo de razonamiento (etiquetas think) ni decodificación especulativa.

## Casos de uso

- Generación de librerías de moléculas para cribado virtual: el modelo puede muestrear grandes conjuntos de SMILES válidos a partir de prompts, útiles como punto de partida para cribado de compuestos en descubrimiento de fármacos.
- Aumento de datos en química computacional: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR, toxicidad, solubilidad).
- Exploración de espacio químico en pipelines de diseño generativo: integrar el modelo como generador previo a un filtro de propiedades calculadas (peso molecular, logP, reglas de Lipinski) para proponer candidatos.
- Prototipado rápido en investigación: al ocupar 0,3 GB y contar con ~4,8 millones de parámetros, permite experimentar con generación molecular en una GPU de consumo o incluso en CPU.
- Fine-tuning específico de dominio: servir como base preentrenada para ajustar a familias concretas de compuestos (por ejemplo, inhibidores de una diana) con datasets pequeños.
- Evaluación comparativa de tokenización atomwise frente a tokenización por caracteres en tareas de generación de SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para ~4,8 millones de parámetros; en fp16/bf16 alrededor de 10 MB de pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060 y GPUs de gama de entrada.
- Cabe holgadamente en GPU de consumo e incluso en CPU.
- Opciones de despliegue: transformers (con `load_novomolgen` para el escalado muP), text-generation-inference (según los tags del repositorio) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_670592fc | 4.755.840 | No disponible | Apache 2.0 | Generacion de SMILES atomwise (Qwen3 + muP) |
| Alternativas de generacion molecular (p. ej. modelos tipo ChemGPT o MolGPT) | No disponible | No disponible | No disponible | Generacion de SMILES |

No se dispone de datos comparativos de rendimiento con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- El uso incorrecto del escalado muP (no aplicar `logit_mult = 384 / d_model = 2`) produce una temperatura efectiva incorrecta y muestras de baja calidad; es obligatorio cargar con `load_novomolgen`.
- Riesgo de generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con RDKit y filtros de propiedades.
- No se documentan sesgos conocidos ni evaluación de toxicidad o sesgo en el espacio químico generado.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita el diseño de prompts largos.
- No se documenta el dataset de entrenamiento ni su composición, lo que dificulta evaluar cobertura química.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del proyecto NovoMolGen.
- El modelo tiene muy pocas descargas (20) y ningún like en el Hub, lo que sugiere poca validación por la comunidad; debe tratarse como un checkpoint de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_670592fc
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
