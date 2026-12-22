# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_d8907361

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_d8907361 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 158.240.256 parametros, especializado en generacion de moleculas representadas como cadenas SMILES mediante un esquema de tokenizacion atomwise. El modelo esta disenado para tareas de quimica computacional, en particular la generacion de estructuras moleculares validas.

El checkpoint se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que la lectura de logits requiere un multiplicador especifico (logit_mult = 384 / d_model = 0.5 para este modelo con d_model = 768). Este detalle tecnico es critico: la model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar el multiplicador de lectura muP, ya que la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado.

El modelo es relevante porque combina una arquitectura transformer moderna (Qwen3) con un esquema de parametrizacion muP pensado para transferencia entre anchuras, aplicado a un dominio cientifico especializado como es la generacion molecular. Su licencia Apache 2.0 facilita el uso comercial y la integracion en pipelines de descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar, configurado con d_model = 768 y 158.240.256 parametros totales. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros entre modelos de distinta anchura y que en este caso exige escalar los logits de salida por el factor 384 / d_model = 0.5 durante la inferencia. La tokenizacion es atomwise sobre cadenas SMILES, lo que significa que la representacion de las moleculas se descompone a nivel de atomo en lugar de a nivel de subcadena.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre si se aplicaron fases de RLHF o DPO. La model card unicamente indica que es un checkpoint preentrenado de la familia NovoMolGen con la variante smiles_atomwise. El identificador del checkpoint incluye un sufijo hash (d8907361) que sugiere una version concreta dentro de una campana de entrenamiento, pero no se documentan los detalles de la misma.

## Capacidades

- Generacion de moleculas en formato SMILES mediante decodificacion autoregresiva.
- Modelado de lenguaje quimico especializado en representaciones atomwise.
- Generacion de texto condicionada a prefijos SMILES (scaffold o fragmentos iniciales).
- Compatibilidad con la libreria transformers y con text-generation-inference (endpoints_compatible).
- Soporte de inferencia en GPU mediante la utilidad load_novomolgen del repositorio del autor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el dominio es exclusivamente quimico.

## Casos de uso

- Generacion de librerias de moleculas para cribado virtual: el modelo puede muestrear cientos de miles de cadenas SMILES validas que luego se filtran por propiedades fisicoquimicas (Lipinski, QED, SA) antes de pasar a docking molecular. Su naturaleza generativa autoregresiva permite controlar la diversidad mediante temperatura y top-p.
- Diseno de moleculas condicionado a un scaffold: dado un prefijo SMILES que representa un nucleo farmacoforico, el modelo completa el resto de la estructura, lo que resulta util en programas de optimizacion de leads donde se quiere preservar un esqueleto comun.
- Data augmentation en quimioinformatica: generar variantes estructurales de moleculas conocidas para ampliar datasets de entrenamiento de modelos predictivos de actividad (QSAR) o de propiedades ADMET.
- Exploracion de espacio quimico en descubrimiento de farmacos: muestrear regiones del espacio SMILES poco representadas en bases de datos publicas como ChEMBL o ZINC, para identificar nuevos puntos de partida quimicos.
- Generacion de moleculas en pipelines de diseno generativo: integrar el modelo como modulo de propuesta dentro de un ciclo de optimizacion (generar, evaluar con un oraculo, reentrenar o filtrar) para tareas de diseno de novo.
- Prototipado de modelos de lenguaje quimico en investigacion: servir como checkpoint base para fine-tuning supervisado en tareas especificas como generacion de moleculas con propiedades objetivo o reacciones quimicas.
- Generacion de datos sinteticos para aumentar la cobertura de espacios quimicos en estudios de toxicologia in silico o de prediccion de solubilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,63 GB solo para pesos (158 M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,32 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,08 GB para pesos.
- El checkpoint cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en fp16.
- Opciones de despliegue: transformers (con load_novomolgen para aplicar el escalado muP), text-generation-inference (el repo esta marcado como endpoints_compatible). No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota importante: el tamano del repositorio es de 9,5 GB, muy superior al tamano de los pesos (0,63 GB en fp32), lo que sugiere que el repo incluye artefactos adicionales (posiblemente checkpoints intermedios, optimizador o datasets); esto debe tenerse en cuenta al planificar el almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de generacion molecular basados en transformers (p. ej. ChemGPT, MolGPT) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa. La comparativa se limita a la categoria (modelos de lenguaje quimico para generacion de moleculas en SMILES) y a la licencia permisiva (Apache 2.0) como principal ventaja diferencial frente a alternativas con licencias mas restrictivas.

## Limitaciones y advertencias

- Escalado muP obligatorio: el modelo debe cargarse con load_novomolgen o aplicar manualmente el multiplicador logit_mult = 384 / 768 = 0.5. Usar AutoModelForCausalLM directamente produce logits con temperatura efectiva incorrecta y, por tanto, muestras de baja calidad o no validas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo entrenado sobre datos quimicos, es previsible que herede los sesgos de las bases de datos de origen (sobrerrepresentacion de moleculas organicas pequenas, farmacos aprobados, etc.), pero no se documenta.
- Riesgo de alucinacion: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validar con RDKit u otra herramienta de quimioinformatica antes de cualquier uso downstream.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que dificulta planificar la generacion de moleculas grandes o el uso con prefijos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveat de produccion: el repo ocupa 9,5 GB frente a los ~0,63 GB de pesos, lo que puede indicar artefactos no necesarios para inferencia; conviene revisar el contenido antes de desplegar. Ademas, el modelo tiene solo 17 descargas y 0 likes, por lo que no hay validacion comunitaria extensa.
- El modelo no documenta soporte multilingue ni capacidades fuera del dominio quimico; no debe usarse como modelo de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_d8907361
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
