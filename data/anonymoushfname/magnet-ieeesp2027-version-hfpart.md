# anonymoushfname/magnet-ieeesp2027-version-hfpart

## Resumen

MAGNET es un artefacto de investigacion publicado como pesos de modelo, no un modelo generativo de proposito general. Lo firma el autor anonimo `anonymoushfname` y esta asociado a un articulo enviado a IEEE S&P 2027 centrado en grafos de procedencia (*provenance graphs*) para investigacion de ataques y threat intelligence. El repositorio contiene los checkpoints necesarios para reproducir los experimentos RQ1-RQ4 del articulo, no un unico modelo entrenado de extremo a extremo.

El sistema combina varias piezas: un cross-encoder de texto basado en RoBERTa para el paso 1, una rama de grafo con su banco benigno, un umbral de fusion tardia y un *matcher* de paso 3 implementado como LoRA de rango 64 sobre Qwen/Qwen3.5-4B. Ademas incluye un revisor por pasos (*stepwise reviewer*) tambien como LoRA sobre Qwen3.5-4B y varios baselines (Sentence-BERT y clasificadores de pares sobre BERT, RoBERTa y DeBERTa-v3).

Es relevante para investigadores que quieran auditar o reproducir el articulo: el repositorio separa los pesos usados por defecto (`models/`) de los checkpoints exactos del paper (`paper/`), e indica explicitamente que piezas requieren reentrenamiento (rama de grafo, umbral de fusion y baselines). El tamano del repo es de 8,3 GB y no se declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-componente: cross-encoder de texto (RoBERTa), rama de grafo, fusion tardia con umbral, matcher LoRA sobre Qwen3.5-4B y reviewer LoRA sobre Qwen3.5-4B |
| Parametros totales | no disponible (no se declara el recuento agregado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `state_dict` de PyTorch y LoRA en `lora.pt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (diccionario con `state_dict` de PyTorch y registro de parametros de entrenamiento) y `lora.pt` (state dict LoRA) |

## Arquitectura y entrenamiento

MAGNET no es un transformer unico sino un pipeline por etapas. El paso 1 combina un cross-encoder de texto afinado desde `FacebookAI/roberta-base` con una rama de grafo propia y un banco benigno; ambas ramas se combinan mediante fusion tardia con un umbral seleccionado sobre validacion Silver. El paso 3 es un *matcher* implementado como LoRA de rango 64 sobre `Qwen/Qwen3.5-4B`, compartido por ambas semillas, y existe ademas un *stepwise reviewer* tambien como LoRA sobre Qwen3.5-4B para las filas "with additional stepwise review" de RQ1 y RQ4.

El paso 1 de texto se entreno con las entradas propias del artefacto sobre dos GPU RTX A6000. Los checkpoints del paper se suben sin modificar, mientras que la rama de grafo del paso 1 y el umbral de fusion no se conservaron como checkpoints y deben reentrenarse con `./run.sh train-step1`. Los baselines de RQ3 (Sentence-BERT afinado sobre RoBERTa y BERT) y RQ4 (clasificadores de pares sobre BERT, RoBERTa y DeBERTa-v3 base) se proporcionan solo para inspeccion, ya que las entradas de baseline los reentrenan. No se detallan en la informacion disponible el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Deteccion y puntuacion de relaciones en grafos de procedencia para investigacion de ataques.
- Clasificacion de pares texto-grafo mediante cross-encoder y fusion tardia.
- Emparejamiento (*matching*) de entidades y eventos asistido por un LLM de 4B con adaptador LoRA.
- Revision por pasos de decisiones del matcher mediante un segundo LoRA sobre Qwen3.5-4B.
- Reproduccion de experimentos RQ1-RQ4 con semillas 0 y 1.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reproduccion de resultados academicos: descargar `models/*` y ejecutar `SEEDS=0 ./rq1.sh` permite replicar las tablas de la semilla 0 sin reentrenar, util para revision por pares del articulo IEEE S&P 2027.
- Auditoria de artefactos de seguridad: los checkpoints `paper/` permiten inspeccionar los pesos exactos detras de cada cifra de RQ1-RQ4 y contrastarlos con los resultados publicados.
- Investigacion de ataques con grafos de procedencia: el cross-encoder de texto y la rama de grafo sirven como punto de partida para puntuar relaciones sospechosas en trazas de sistema.
- Desarrollo de matchers asistidos por LLM: el LoRA de rango 64 sobre Qwen3.5-4B puede reutilizarse como referencia para tareas de emparejamiento semantico en dominios de seguridad.
- Evaluacion de baselines: los checkpoints de Sentence-BERT y de clasificadores de pares sobre BERT, RoBERTa y DeBERTa-v3 permiten comparar alternativas en RQ3 y RQ4.
- Extension con reentrenamiento: `./run.sh train-step1` regenera la rama de grafo y el umbral de fusion, lo que facilita adaptar el pipeline a nuevos dominios de threat intelligence.
- Docencia y formacion: el desglose por etapas y semillas hace del repositorio un ejemplo practico de sistema multi-etapa con fusion tardia y adaptadores LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas de RQ1-RQ4 del articulo y al fichero `results/reproduction-seed0.md`, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- El paso 1 de texto se entreno sobre dos GPU NVIDIA RTX A6000, segun la model card.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el entrenamiento documentado usa RTX A6000.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es descargar con `hf download` y ejecutar los scripts `rq1.sh` / `run.sh` del repositorio de codigo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGNET (este repo) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| FacebookAI/roberta-base | ~125 M | 512 tokens | no aplica (modelo base) | MIT | Hugging Face |
| google-bert/bert-base-uncased | ~110 M | 512 tokens | no aplica (modelo base) | Apache 2.0 | Hugging Face |
| microsoft/deberta-v3-base | ~184 M | 512 tokens | no aplica (modelo base) | MIT | Hugging Face |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa con sistemas de investigacion de ataques basados en grafos de procedencia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: es un artefacto de revision con multiples componentes y scripts, no una API lista para produccion.
- La rama de grafo del paso 1 y el umbral de fusion del paper no se conservaron como checkpoints; hay que reentrenarlos.
- Los pesos de texto del paper requieren conversion y re-scoring sobre validacion Silver; ninguna entrada del repositorio lo hace todavia.
- Los baselines de `paper/baselines/` se proporcionan solo para inspeccion y las entradas de baseline los reentrenan.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido.
- No se declaran idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible, aunque los componentes generativos (Qwen3.5-4B con LoRA) son susceptibles a ello.
- El autor es anonimo y el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- Las fechas de creacion y actualizacion (noviembre de 2026) son posteriores a la fecha habitual de publicacion, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anonymoushfname/magnet-ieeesp2027-version-hfpart
- Repositorio de codigo (anonimo): https://anonymous.4open.science/r/magnet-ieeesp2027-version-11CD/
- Modelo base de texto: https://huggingface.co/FacebookAI/roberta-base
- Modelo base alternativo: https://huggingface.co/google-bert/bert-base-uncased
- Modelo base alternativo: https://huggingface.co/microsoft/deberta-v3-base
- Modelo base del matcher: https://huggingface.co/Qwen/Qwen3.5-4B
