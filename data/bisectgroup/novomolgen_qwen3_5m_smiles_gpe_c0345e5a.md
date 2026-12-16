# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_c0345e5a

## Resumen

NovoMolGen_qwen3_5m_smiles_gpe_c0345e5a es un checkpoint de un modelo de lenguaje quimico (chemical language model) preentrenado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 con aproximadamente 4,92 millones de parametros totales (4.922.304 segun los metadatos del Hub) y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se entrena bajo maximal-update parameterization (muP) con una anchura base de 384, lo que introduce una particularidad tecnica importante: la lectura de logits debe escalarse por el factor `logit_mult = 384 / d_model`. En este checkpoint, con `d_model = 192`, dicho factor es 2. Por tanto, no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar la correccion, ya que la temperatura efectiva de los logits seria incorrecta.

Su relevancia radica en ser un modelo pequeno y especializado en generacion molecular, pensado para entornos con recursos muy limitados y para experimentacion en quimica computacional y diseno de farmacos asistido por IA. El repo ocupa aproximadamente 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.922.304 (aprox. 4,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura Qwen3, un transformer decoder-only de tipo causal para generacion de texto, adaptado aqui al dominio de la quimica mediante representaciones SMILES. El modelo tiene una anchura de capa (`d_model`) de 192 y fue entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Esta parametrizacion permite transferir hiperparametros entre anchuras, pero exige aplicar el multiplicador de lectura `logits = raw_logits * (384 / d_model)` en la inferencia; para este checkpoint, `logit_mult = 2`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card insiste en cargar el modelo mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado de logits de muP, en lugar de usar directamente las clases estandar de transformers.

## Capacidades

- Generacion de moleculas en formato SMILES, orientada a diseno y exploracion quimica.
- Generacion de texto autorregresiva de dominio especifico (quimica computacional).
- Modelado de secuencias SMILES como lenguaje quimico.
- Capacidad de muestreo condicionado por prefijo (generacion de moleculas a partir de un contexto o prompt quimico).
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues de lenguaje natural, vision ni audio.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas para proponer estructuras que luego se filtran con criterios de docking o propiedades ADMET.
- Exploracion de espacio quimico en investigacion academica: al ser un modelo de ~5 M de parametros, permite ejecutar experimentos de generacion masiva en una unica GPU consumer.
- Aumento de datos para modelos quimicos: generar variantes SMILES para ampliar datasets de entrenamiento de modelos de propiedades moleculares.
- Prototipado de pipelines de generacion molecular: integrable en scripts de quimica computacional para probar hipotesis de diseno antes de escalar a modelos mayores.
- Fine-tuning especifico de dominio: al ser pequeno y Apache 2.0, sirve como base para ajuste fino en familias quimicas concretas (por ejemplo, inhibidores o compuestos organicos de una clase determinada).
- Educacion y demostraciones: util para ilustrar conceptos de muP, generacion autorregresiva y modelado de lenguajes quimicos con un coste computacional minimo.
- Filtrado y priorizacion de bibliotecas virtuales: generar y comparar SMILES candidatos frente a restricciones sintacticas y de validez quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (modelo de ~4,9 M de parametros, repo de 0,2 GB); en cuantizacion de 8 o 4 bits seria aun menor, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son viables.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: la model card indica cargar mediante `load_novomolgen` con `transformers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos del Hub, pero sin instrucciones especificas.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparativas con otros modelos de generacion molecular (como ChemGPT, MolGPT o modelos basados en Qwen de mayor tamano), por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model = 2`; de lo contrario, la temperatura efectiva de los logits sera incorrecta. Cargar siempre via `load_novomolgen`.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico entrenado sobre un dataset no documentado, puede reflejar sesgos de la distribucion de SMILES utilizada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de cualquier uso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveats para produccion: el modelo es muy pequeno (~5 M de parametros) y no se han publicado benchmarks; su uso en produccion requiere evaluacion propia de calidad y validez quimica de las salidas.
- Dependencia de utilidades externas: la carga requiere el modulo `src.utils.runtime` del proyecto NovoMolGen, no incluido en el repo de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_c0345e5a
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
