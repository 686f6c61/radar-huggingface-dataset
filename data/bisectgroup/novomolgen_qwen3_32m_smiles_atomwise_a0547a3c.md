# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_a0547a3c

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_a0547a3c es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura Qwen3, desarrollado por bisectgroup dentro del proyecto NovoMolGen. Con 31,9 millones de parametros, esta especializado en generacion de moleculas representadas como cadenas SMILES, lo que lo convierte en una herramienta de dominio especifico para quimica computacional y diseno molecular asistido por IA.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_model = 384, un enfoque que permite transferir hiperparametros entre distintos tamanos de modelo. El checkpoint concreto tiene d_model = 384, por lo que el multiplicador de lectura muP es 1, aunque la model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar dicho multiplicador, ya que en anchuras distintas la temperatura efectiva de los logits seria incorrecta.

Su relevancia radica en que ejemplifica el uso de modelos de lenguaje pequenos y especializados en lugar de LLM generalistas para tareas de generacion molecular, con licencia Apache 2.0 y pesos en safetensors compatibles con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 31.928.064 (aprox. 32 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only para generacion de texto, adaptada al dominio quimico mediante un vocabulario orientado a cadenas SMILES. El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que implica que los logits deben escalarse como logits = raw_logits * (384.0 / d_model). Para este checkpoint, con d_model = 384, el factor logit_mult es 1.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si el modelo emplea decodificacion especulativa u otras optimizaciones de inferencia. La carga correcta requiere usar la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP; usar AutoModelForCausalLM directamente sin ese hook produce una temperatura efectiva incorrecta en anchuras distintas a 384.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Generacion de moleculas validas condicionada por prefijos o prompts en formato SMILES.
- Modelado de lenguaje autorregresivo sobre secuencias moleculares (atomwise, segun el nombre del checkpoint).
- Compatibilidad con el ecosistema transformers y text-generation-inference.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el dominio efectivo es notacion SMILES, no lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas a partir de un prompt o prefijo, sirviendo como generador de bibliotecas quimicas para cribado virtual posterior con docking o filtros ADMET.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas en formato SMILES para ampliar datasets de entrenamiento de clasificadores de toxicidad, solubilidad o actividad biologica.
- Exploracion de espacio quimico en diseno de materiales: muestrear estructuras candidatas (polimeros, ligandos, disolventes) como punto de partida para simulaciones DFT o dinamica molecular.
- Optimizacion de moleculas guiada por prefijos: al ser un modelo autorregresivo sobre SMILES, permite fijar fragmentos o scaffolds conocidos y completar el resto de la estructura, util en estrategias de lead optimization.
- Integracion en pipelines de quimica generativa via text-generation-inference: el checkpoint es compatible con TGI y endpoints, lo que facilita desplegarlo como servicio de generacion para herramientas internas de quimica computacional.
- Prototipado rapido en investigacion: con 32 M de parametros, puede ejecutarse en GPU de consumo para experimentos de generacion molecular y comparacion de estrategias de muestreo (temperatura, top-p) sin infraestructura pesada.
- Filtrado y priorizacion de bibliotecas: generar variantes cercanas a compuestos activos conocidos para priorizar sintesis en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 128 MB solo para pesos (32 M parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU moderna.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, asi como en A100 o H100 sin aprovechar su capacidad.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer actual e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (via load_novomolgen con el hook muP), text-generation-inference (tag text-generation-inference), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles. Dado el tamano reducido, se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise | 31,9 M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos quimicos tipo ChemGPT / MolGPT | no disponible en esta ficha | no disponible | SMILES | variable | no disponible |
| LLM generalistas (p. ej. Qwen3 base de 32 M equivalentes) | ~32 M | no disponible | texto general | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas; los modelos citados son referencias de categoria y sus cifras no estan verificadas en este contexto.

## Limitaciones y advertencias

- Riesgo de generar cadenas SMILES sintacticamente invalidas o quimicamente inestables; se recomienda validacion con RDKit u otra herramienta antes de cualquier uso downstream.
- La model card advierte de que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 384 / d_model); hacerlo en anchuras distintas a 384 produce una temperatura efectiva incorrecta.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus quimico, reflejara los sesgos de cobertura del dataset (posible infrarepresentacion de ciertas clases de compuestos).
- Limitaciones de contexto e idioma: no disponibles; el dominio es SMILES, no lenguaje natural.
- Riesgo de alucinacion: en modelos generativos de moleculas, puede producir estructuras plausibles pero inexistentes o no sintetizables; requiere verificacion experimental.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del proyecto NovoMolGen y las dependencias del codigo de carga (src.utils.runtime) no incluidas en el repo del modelo.
- Caveat de produccion: el codigo de ejemplo de la model card importa modulos internos (src.utils.runtime) que no forman parte del repositorio de Hugging Face; es necesario disponer del codigo del proyecto para cargar el modelo correctamente.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_a0547a3c
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
