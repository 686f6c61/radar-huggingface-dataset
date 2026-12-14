# Min275/mRNAgent

## Resumen

mRNAgent<sup>PT</sup> es un checkpoint de preentrenamiento de un modelo de lenguaje de secuencias de ARN desarrollado por Min275 (Zhiming Zhang) como columna vertebral del pipeline de diseno de CDS y UTR denominado mRNAgent. No es un modelo conversacional ni de proposito general: es una red transformer causal de 6 capas, 1.024 dimensiones ocultas y 16 cabezas de atencion, con un vocabulario de solo 127 tokens disenado para representar residuos de aminoacidos, especies y etiquetas estructurales propias del pipeline.

El modelo resuelve un problema concreto de biologia computacional: la generacion condicionada por proteina de secuencias codificantes (CDS) de ARNm, es decir, dado un peptido objetivo y una especie, producir secuencias de nucleotidos que lo codifiquen. La relevancia actual reside en el auge de las terapias de ARNm y en la necesidad de disenar secuencias con buena expresion y estabilidad, tareas que el autor aborda combinando un modelo de lenguaje de ARN con etapas posteriores de refuerzo (PPO) para CDS y UTR.

Con 75.802.751 parametros totales, contexto maximo de 8.192 posiciones y un repo de 0,3 GB, es un modelo compacto pensado para investigación. Su licencia no esta declarada, lo que limita de facto su uso comercial hasta que el autor la explicite. Es importante subrayar que este checkpoint no incluye las politicas PPO ni el modelo de recompensa de UTR: es una pieza intermedia del sistema, no el producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 6 capas con cabeza LM (mrna_lm, codigo custom) |
| Parametros totales | 75.802.751 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 posiciones maximas |
| Tipos de cuantizacion | no disponible (solo pesos SafeTensors en el repo) |
| Idiomas soportados | no disponible (vocabulario de 127 tokens de ARN/proteina, no lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors |
| Capas transformer | 6 |
| Tamano oculto | 1.024 |
| Cabezas de atencion | 16 |
| Tamano de vocabulario | 127 |
| Tamano del repo | 0,3 GB |
| Version de transformers | 4.56.1 (requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal personalizado implementado en `modeling_mrna_lm.py` dentro del propio repositorio, con 6 capas, 1.024 dimensiones ocultas y 16 cabezas de atencion (64 dimensiones por cabeza). El vocabulario de 127 tokens codifica residuos de aminoacidos con el prefijo `A_` (por ejemplo `A_M`), etiquetas de especie como `S_HUMAN`, delimitadores estructurales (`<species>`, `</species>`, `<protein>`, `</protein>`, `<generate_CDS>`, `|`) y tokens de nucleotidos. El modelo se carga mediante `AutoModelForCausalLM` con `trust_remote_code=True`.

El checkpoint se empaqueto para carga con AutoClass anadiendo el `auto_map` y renombrando la etiqueta de configuracion a `mrna_lm`; los pesos SafeTensors y el tokenizer se copiaron sin cambios desde el checkpoint original `ckpt/mRNA_LM`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en esta fase. El autor indica explicitamente que las politicas PPO de CDS y UTR, el modelo de recompensa de UTR y las funciones de sintesis (cap, cola poly(A)) no forman parte de este repositorio.

## Capacidades

- Generacion condicionada por proteina: dado un peptido y una especie, el modelo genera tokens de secuencia CDS mediante decodificacion autorregresiva.
- Modelado de lenguaje de secuencias de ARN con cabeza causal LM estandar.
- Representacion de contexto biologico mediante tokens de especie (por ejemplo `S_HUMAN`) y delimitadores estructurales.
- Soporte de generacion con `model.generate` de Transformers (greedy, sampling) sobre el vocabulario de 127 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM de proposito general.
- No tiene capacidades multilingues de lenguaje natural.
- No dispone de modo thinking, vision ni audio.
- La fidelidad a la proteina no esta garantizada en decodificacion libre: requiere las restricciones de generacion del pipeline mRNAgent.

## Casos de uso

- Investigacion en diseno de CDS: el modelo sirve como base para experimentar con generacion condicionada por proteina en entornos academicos, siempre que se anadan las restricciones del pipeline mRNAgent para preservar la secuencia de aminoacidos.
- Punto de partida para fine-tuning con PPO: investigadores que quieran reproducir o extender las etapas de refuerzo de mRNAgent pueden cargar este checkpoint como inicializacion de la politica CDS.
- Generacion de candidatos de ARNm para validacion experimental: el modelo produce secuencias que, tras las etapas de optimizacion y validacion in vitro, pueden priorizarse para sintesis y ensayo de expresion.
- Estudio de representaciones de ARN: al ser un modelo pequeno (75,8 M parametros) con vocabulario reducido, es util para analizar embeddings de codones y aminoacidos en trabajos de interpretabilidad.
- Prototipado rapido en pipelines bioinformaticos: su tamano permite ejecutarlo en CPU o GPU de gama baja dentro de flujos de generacion masiva de candidatos en laboratorio.
- Docencia en biologia computacional: sirve para ilustrar como se combina un modelo de lenguaje de secuencias con etapas de RL en el diseno de ARNm terapeutico, dado su bajo coste computacional.
- Generacion de UTR como fase posterior: aunque este checkpoint no incluye la politica UTR, es la base sobre la que el pipeline construye el diseno de longitud completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos (75,8 M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,15 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no se requieren GPU de datacenter; A100 o H100 solo serian utiles para generacion masiva en paralelo.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (unica via documentada); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, y el codigo custom y el vocabulario de 127 tokens hacen improbable el soporte directo en esos motores sin adaptacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mRNAgent<sup>PT</sup> | 75,8 M | 8.192 | ARN/proteina condicionado | no disponible | Hugging Face (repo propio) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos directamente comparables de la misma categoria (modelos de lenguaje de ARN condicionados por proteina) con datos verificables de parametros, contexto o rendimiento, por lo que no se ofrece una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no una politica entrenada: no incluye las politicas PPO de CDS ni de UTR, el modelo de recompensa de UTR ni funciones de sintesis como cap o cola poly(A).
- La generacion libre no garantiza que la secuencia codifique la proteina de entrada; la fidelidad depende de las restricciones del pipeline mRNAgent.
- La calidad de generacion, la fidelidad proteica, la expresion y la estabilidad del ARN requieren validacion experimental; el autor lo advierte explicitamente.
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; debe revisarse `modeling_mrna_lm.py` antes de habilitarlo.
- Vocabulario de 127 tokens: no es un modelo de lenguaje natural y no debe usarse fuera del dominio de secuencias de ARN.
- Riesgo de alucinacion biologica: puede generar secuencias sintacticamente validas pero biologicamente inviables o no funcionales.
- Sin datos publicados de sesgos, benchmarks ni evaluacion de robustez.
- Fecha de creacion en el Hub (2026-12-14) y cero descargas/likes: ecosistema practicamente sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Min275/mRNAgent
- Repositorio de codigo y pipeline completo: https://github.com/zhimingzhang275/mRNAgent
- Guia de inicio rapido del pipeline: https://github.com/zhimingzhang275/mRNAgent#quick-start
