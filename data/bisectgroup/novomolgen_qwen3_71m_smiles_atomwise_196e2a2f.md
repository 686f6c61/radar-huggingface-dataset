# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_196e2a2f

## Resumen

NovoMolGen_qwen3_71m_smiles_atomwise_196e2a2f es un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se construye sobre una arquitectura transformer de tipo Qwen3 con 70.202.240 parametros totales (aproximadamente 71 millones), lo que lo situa en el rango de modelos pequenos especializados en un dominio cientifico concreto.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que permite transferir hiperparametros entre anchuras de red. El checkpoint tiene d_model = 512, por lo que requiere aplicar un multiplicador de lectura de logits de 384/512 = 0.75. El repositorio ocupa 4,2 GB y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia radica en ofrecer un modelo quimico pequeno, ligero y de licencia permisiva para generacion de moleculas, util en pipelines de descubrimiento de farmacos y diseno molecular automatizado donde no se necesita un modelo generalista de gran tamano. El tag "atomwise" sugiere un enfoque de tokenizacion o modelado a nivel de atomo sobre las cadenas SMILES, aunque la model card no detalla la implementacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 70.202.240 (~71M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 512 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura muP | 0.75 (384 / 512) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer autoregresiva de tipo Qwen3 para generacion de texto, aplicada al dominio de la quimica mediante cadenas SMILES. Los metadatos del Hub confirman 70.202.240 parametros y el uso de la libreria transformers. El tag "atomwise" indica un esquema de modelado o tokenizacion a nivel de atomo, aunque la model card no proporciona detalles sobre la tokenizacion concreta ni sobre el vocabulario.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384. Esta parametrizacion escala la tasa de aprendizaje y la inicializacion segun la anchura de la red, permitiendo reutilizar hiperparametros optimizados a una anchura base en modelos de distinta anchura. Para este checkpoint con d_model = 512, los logits deben multiplicarse por 384/512 = 0.75 antes del muestreo; de lo contrario, la temperatura efectiva sera incorrecta. La model card advierte explicitamente de no muestrear directamente con AutoModelForCausalLM sin aplicar este multiplicador, y recomienda cargar mediante load_novomolgen, que instala el hook de escalado de lectura muP automaticamente. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente generacion de moleculas en notacion SMILES.
- Modelado autoregresivo de cadenas SMILES con enfoque atomwise (segun el tag del modelo).
- Compatibilidad con la libreria transformers y con text-generation-inference (tags endpoints_compatible y text-generation-inference).
- Soporte de carga mediante la utilidad load_novomolgen del repositorio del autor, con escalado muP automatico.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles segun la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo esta orientado a un dominio tecnico (SMILES) y no documenta idiomas naturales.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo genera cadenas SMILES validas que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para cribar propiedades como drug-likeness, solubilidad o toxicidad predicha.
- Aumento de datos para entrenamiento de modelos quimicos: al ser un modelo pequeno (71M) y de licencia Apache 2.0, puede usarse para generar grandes volumenes de SMILES sinteticos que amplien datasets escasos de compuestos.
- Exploracion de espacio quimico en diseno de materiales: generacion de estructuras candidatas para polimeros, disolventes o ligandos, con filtrado posterior por simulacion o calculo cuantico.
- Fine-tuning especifico de dominio: su tamano reducido permite reentrenar o ajustar el modelo en un subconjunto de moleculas (por ejemplo, inhibidores de una diana concreta) con recursos modestos.
- Integracion en pipelines de generacion condicionada: al ser un modelo de lenguaje, puede adaptarse mediante prompting o fine-tuning para generar SMILES bajo restricciones (scaffold, subestructuras, propiedades objetivo).
- Prototipado rapido en investigacion academica: el bajo coste computacional y la licencia permisiva facilitan experimentos de generacion molecular en entornos con GPU consumer.
- Servicio de inferencia ligero: compatible con text-generation-inference y endpoints, puede desplegarse como microservicio de generacion de SMILES en una plataforma de quimioinformatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 70,2M de parametros, en precision fp32 los pesos ocupan aproximadamente 280 MB; en fp16/bf16 unos 140 MB; en cuantizacion de 8 bits unos 70 MB y en 4 bits unos 35 MB. El repositorio de 4,2 GB sugiere que incluye multiples artefactos o checkpoints, no solo los pesos del modelo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en fp16; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (carga estandar, aplicando el multiplicador muP), load_novomolgen (recomendado por el autor), text-generation-inference (tag endpoints_compatible). No se documenta soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~71M de parametros especializado en generacion molecular SMILES, categoria en la que existen otros modelos quimicos de tamano similar, pero no se aportan cifras verificables para comparar parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_71m_smiles_atomwise | ~71M | no disponible | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear directamente con AutoModelForCausalLM sin aplicar logit_mult = 384/512 = 0.75 produce una temperatura efectiva incorrecta. Debe usarse load_novomolgen o aplicar el multiplicador manualmente.
- Riesgo de generar SMILES invalidos: como modelo generativo de lenguaje, puede producir cadenas SMILES sintacticamente incorrectas o quimicamente inviables; se requiere validacion con herramientas como RDKit.
- Alucinacion en el dominio quimico: el modelo no garantiza que las moleculas generadas sean sintetizables, estables o seguras; cualquier uso en produccion debe pasar por filtros quimioinformaticos y, en su caso, validacion experimental.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que puede estar sesgado hacia las clases de compuestos presentes en los datos de entrenamiento.
- Longitud de contexto no documentada: se desconoce el maximo de tokens SMILES que el modelo maneja de forma fiable.
- Idiomas: no se documentan capacidades multilingues naturales; el modelo esta orientado a SMILES.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones del repositorio del autor y de las dependencias (load_novomolgen) antes de integrarlo en produccion.
- Repositorio de 4,2 GB para un modelo de 71M: indica artefactos adicionales (posibles checkpoints, tokenizadores u otros ficheros); conviene revisar el contenido antes de descargar en entornos con espacio limitado.
- Descargas y likes muy bajos (3 descargas, 0 likes): modelo poco validado por la comunidad; no hay evidencia publica de evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_196e2a2f
- Repositorio del autor (referenciado en la model card como `src.utils.runtime`): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
