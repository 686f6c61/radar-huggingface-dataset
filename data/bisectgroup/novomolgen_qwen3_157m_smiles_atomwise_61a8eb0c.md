# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_61a8eb0c

## Resumen
NovoMolGen_qwen3_157m_smiles_atomwise_61a8eb0c es un punto de control de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo basado en la arquitectura Qwen3 (transformer decoder-only) con 158.240.256 parametros totales, disenado especificamente para la generacion de moleculas representadas como cadenas SMILES en un esquema de tokenizacion "atomwise". El repositorio pesa 6,3 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve el problema de la generacion de estructuras moleculares validas y quimicamente plausibles mediante un enfoque de modelado de lenguaje autoregresivo sobre secuencias SMILES. Su peculiaridad tecnica principal es que se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura sobre los logits (`logit_mult = 384 / d_model`) durante la inferencia. Para este checkpoint, con `d_model = 768`, el multiplicador es 0,5.

Es relevante ahora porque representa una aproximacion moderna al diseno generativo de moleculas que aprovecha infraestructura de transformers y herramientas de despliegue estandar (text-generation-inference, endpoints compatibles), facilitando su integracion en pipelines de descubrimiento de farmacos y quimica computacional. La fecha de creacion del repositorio es el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico; genera SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits (logit_mult) | 0,5 (384 / 768) |
| Tokenizacion | atomwise sobre SMILES |
| Libreria | transformers |
| Tamano del repositorio | 6,3 GB |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con una dimension de modelo (`d_model`) de 768 y 158.240.256 parametros totales. La tokenizacion es "atomwise" sobre cadenas SMILES, lo que implica que las moleculas se representan como secuencias de texto y el modelo las genera de forma autoregresiva token a token.

El entrenamiento se realizo bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. En este esquema, los logits en la salida deben escalarse por el factor `384 / d_model` para preservar una temperatura efectiva correcta al cambiar la anchura del modelo. Para este checkpoint, con `d_model = 768`, el factor es 0,5. El autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que los logits tendrian una temperatura efectiva incorrecta; en su lugar, debe cargarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion autoregresiva de cadenas SMILES correspondientes a estructuras moleculares.
- Modelado de lenguaje de dominio quimico orientado a la generacion de moleculas.
- Compatibilidad con la libreria transformers y con text-generation-inference.
- Compatibilidad con endpoints estandar de generacion de texto.
- Capacidad de muestreo condicionado por prefijos SMILES (segun el esquema atomwise), aunque no se detalla en la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico, salida en notacion SMILES).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Generacion de bibliotecas de moleculas candidatas: el modelo puede muestrear secuencias SMILES de forma masiva para construir bibliotecas virtuales que alimenten cribados virtuales en descubrimiento de farmacos, aprovechando su entrenamiento especifico en notacion atomwise.
- Optimizacion de leads en quimica medicinal: partiendo de un prefijo SMILES que representa un fragmento o esqueleto conocido, el modelo puede completar la estructura para explorar analogos, siempre que se aplique correctamente el escalado muP de logits.
- Aumento de datos para modelos predictivos: las moleculas generadas pueden usarse como datos sinteticos para entrenar o aumentar modelos de propiedades (ADMET, solubilidad, toxicidad), ampliando la cobertura quimica del conjunto de entrenamiento.
- Integracion en pipelines de generacion condicionada: al ser compatible con transformers y text-generation-inference, el modelo puede desplegarse como servicio de generacion y encadenarse con filtros de validez quimica (por ejemplo, RDKit) para descartar SMILES invalidos antes de pasar a etapas posteriores.
- Exploracion de espacio quimico en investigacion academica: investigadores pueden usar el checkpoint para estudiar la distribucion aprendida de estructuras moleculares y comparar con otros modelos generativos de moleculas bajo la misma tokenizacion atomwise.
- Prototipado rapido de servicios de generacion molecular: al soportar endpoints compatibles con text-generation-inference, puede levantarse un servicio HTTP de generacion de SMILES para demos internas o validacion de conceptos en entornos de quimica computacional.
- Generacion de moleculas con sesgo hacia un esqueleto: mediante prompting con prefijos SMILES se pueden sesgar las muestras hacia familias quimicas concretas, util en proyectos de diseno de analogos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,63 GB solo para pesos (158,24 M de parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica, el repositorio ocupa 6,3 GB, por lo que conviene revisar si incluye pesos duplicados o en varias precisiones.
- VRAM estimada en fp16/bf16: aproximadamente 0,32 GB para pesos, mas overhead; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,08 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por tamano; para despliegue en produccion con batching, una A10, L4 o A100 ofrecen margen sobrado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM libre, dado el reducido tamano del modelo.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` para aplicar el escalado muP), text-generation-inference (el repo declara compatibilidad con endpoints), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion disponible). vLLM no esta confirmado.
- Latencia y throughput estimados: no disponible.
- Advertencia critica de despliegue: no usar `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0,5` para `d_model = 768`); cargar siempre con `load_novomolgen` para instalar el hook de escalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_61a8eb0c | 158,24 M | no disponible | Generacion molecular (SMILES, atomwise) | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no se han identificado en la model card ni en los metadatos del Hub referencias a otros checkpoints de la familia NovoMolGen con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias
- Riesgo de generar SMILES invalidos o quimicamente implausibles: como todo modelo generativo de texto sobre notacion molecular, las muestras deben validarse con herramientas quimicas (por ejemplo, RDKit) antes de su uso.
- Dependencia critica del escalado muP: si se carga el modelo sin aplicar el multiplicador de lectura (`logit_mult = 0,5` para `d_model = 768`), la temperatura efectiva de muestreo sera incorrecta y la calidad de las generaciones se degradara. Es obligatorio usar `load_novomolgen` o replicar el hook manualmente.
- Sesgos conocidos: no disponible; no se documenta la composicion del dataset de entrenamiento ni posibles sesgos hacia ciertas familias quimicas.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto soportada; el modelo esta orientado a notacion SMILES y no se documenta soporte multilingue natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se documentan restricciones adicionales.
- Caveat para produccion: el repositorio tiene un tamano de 6,3 GB para un modelo de 158 M de parametros, lo que sugiere pesos duplicados o en varias precisiones; conviene revisar el contenido del repo antes de desplegar.
- Ausencia de benchmarks publicados: no hay datos de rendimiento que permitan comparar objetivamente con alternativas, por lo que la evaluacion debe hacerse mediante validacion propia en el dominio objetivo.
- Fecha de creacion futura en los metadatos (16 de diciembre de 2026): conviene verificar la procedencia y el estado del repositorio antes de adoptarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_61a8eb0c
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
