# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_e40dc874

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 con 158.906.112 parametros totales y una anchura interna (`d_model`) de 768. Su proposito es la generacion de moleculas representadas como cadenas SMILES, un formato estandar en quimioinformatica para codificar estructuras moleculares como texto, lo que permite aplicar tecnicas de modelado de lenguaje a tareas de diseno molecular.

El checkpoint corresponde a un modelo preentrenado (no afinado para instrucciones) entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Esta caracteristica tecnica es critica: el modelo aplica un multiplicador de lectura de logits `logit_mult = 384 / d_model = 0.5`, por lo que no debe muestrearse directamente con `AutoModelForCausalLM` sin instalar el hook de escalado, ya que la temperatura efectiva de muestreo seria incorrecta.

Su relevancia radica en el uso de muP, una tecnica de escalado de hiperparametros que permite transferir configuraciones de optimizacion entre anchuras de modelo, y en su publicacion con licencia Apache 2.0, lo que facilita su uso en investigacion y en pipelines de generacion molecular sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 158.906.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only con `d_model = 768`, y fue entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, la escala de los logits de salida se ajusta por el factor `384 / d_model`, de modo que para este checkpoint el multiplicador de lectura es 0.5. El autor advierte explicitamente que la carga debe realizarse mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura de muP; cargar el modelo con las clases estandar de transformers produce una temperatura efectiva incorrecta en el muestreo.

El dominio de entrenamiento es quimico: el modelo genera cadenas SMILES, no texto en lenguaje natural. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El identificador del checkpoint incluye el sufijo `gpe_e40dc874`, que sugiere una configuracion o ejecucion de entrenamiento concreta, pero no se proporciona informacion adicional sobre su significado.

## Capacidades

- Generacion de moleculas en formato SMILES como tarea principal.
- Modelado de lenguaje autorregresivo sobre secuencias quimicas.
- Preentrenamiento base: no es un modelo afinado para instrucciones ni para chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el vocabulario esta orientado a SMILES.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, reduciendo el espacio de busqueda antes de simulaciones de docking o sintesis.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (solubilidad, toxicidad, actividad biologica).
- Exploracion de espacio quimico en investigacion academica: al estar preentrenado sobre SMILES, permite estudiar la distribucion aprendida de estructuras y comparar con bases de datos como ChEMBL o ZINC.
- Generacion condicionada mediante fine-tuning: el checkpoint base puede afinarse para tareas como generacion de moleculas con propiedades objetivo (logP, peso molecular, farmacoforos) mediante aprendizaje supervisado o RL.
- Integracion en pipelines de quimica computacional: al cargarse con `load_novomolgen` y exportarse en safetensors, puede incorporarse a flujos de generacion por lotes con validacion posterior mediante RDKit para filtrar SMILES invalidos.
- Estudio de tecnicas de escalado muP: el modelo sirve como caso de referencia para investigar transferencia de hiperparametros entre anchuras en modelos de dominio cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0.64 GB para los pesos (158,9 M de parametros x 4 bytes), mas memoria de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0.32 GB para los pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0.16 GB; en 4 bits: aproximadamente 0.08 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en consumer GPU: si, con margen amplio.
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook de muP); text-generation-inference y endpoints compatibles segun los tags del Hub; llama.cpp, Ollama o vLLM no estan confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 157m (este) | 158,9 M | no disponible | Apache 2.0 | Hugging Face |
| Modelos comparables de generacion molecular | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Riesgo critico de muestreo incorrecto: cargar el modelo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0.5`) produce logits con temperatura efectiva erronea; es obligatorio usar `load_novomolgen`.
- Modelo base preentrenado: no esta afinado para instrucciones, por lo que no responde a prompts conversacionales ni sigue instrucciones.
- Dominio restringido: genera SMILES, no lenguaje natural; no debe esperarse coherencia en texto fuera de ese formato.
- Riesgo de generar SMILES quimicamente invalidos: como todo modelo generativo de secuencias, puede producir cadenas sintacticamente incorrectas o estructuras no sintetizables; se recomienda validacion con RDKit.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat de produccion: el repo ocupa 5.7 GB, muy superior al tamano de los pesos en bf16, lo que sugiere la presencia de artefactos adicionales (posibles checkpoints intermedios u otros ficheros) que deben revisarse antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_e40dc874
