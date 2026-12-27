# Beer-Gut-Boomer/Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF es una cuantizacion GGUF en formato QLoRA generada por el usuario Beer-Gut-Boomer a partir del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16. El objetivo de este repositorio es ofrecer pesos cuantizados optimizados especificamente para tarjetas NVIDIA con arquitectura Pascal y compute capability 6.1 (familia GTX 10xx), aprovechando instrucciones dp4a para acelerar el calculo entero de 8 bits y empleando imatrix (calibracion por matriz de importancia) para mejorar la calidad de la cuantizacion en ese hardware.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 30B de parametros totales y 3B activos por token, lo que permite un coste de inferencia por token comparable al de un modelo denso de ~3B. Esta cuantizacion es relevante porque acerca un modelo MoE relativamente grande a GPU de consumo con 6-12 GB de VRAM que, de otro modo, quedarian fuera del rango de memoria del BF16 original. El repositorio ocupa 88,1 GB, lo que indica la presencia de multiples variantes de cuantizacion dentro del mismo repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun el modelo base NVIDIA-Nemotron-3.5-Lightning-30B-A3B) |
| Parametros totales | 30B (por nombre del modelo; dato no verificado en la model card) |
| Parametros activos | 3B por token (por nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF QLoRA con imatrix, optimizados para Pascal sm_61 y dp4a (niveles exactos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, una variante MoE de la familia Nemotron de NVIDIA con 30B de parametros totales y 3B activos. La arquitectura MoE reduce el coste computacional por token al activar solo una fraccion de los expertos en cada paso, lo que permite un throughput muy superior a un modelo denso de 30B con una calidad asociada a un modelo de mayor escala. Los detalles exactos de entrenamiento (tokens, composicion del dataset, RLHF/DPO, innovaciones de atencion) no estan documentados en la informacion proporcionada.

La contribucion de este repositorio es la cuantizacion. Se ha realizado con QLoRA y una matriz de importancia (imatrix) para ponderar los errores de cuantizacion segun la sensibilidad de cada capa, y se han generado kernels y pesos adaptados a Pascal sm_61 con soporte de instrucciones dp4a (punto entero de 4x8 bits), que aceleran la inferencia de 8 bits en la GTX 1080, GTX 1070, GTX 1060, etc. El peso original BF16 se cuantiza a GGUF, lo que reduce drasticamente el footprint de memoria pero introduce la perdida de precision habitual de las cuantizaciones enteras.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`): pensado para servirse mediante APIs y servers compatibles con GGUF.
- Ejecucion en GPU Pascal con dp4a para acelerar matmuls enteros.
- Capacidades de razonamiento, codigo, matematicas y tool calling del modelo base: no verificadas en la informacion disponible de este repo, aunque se heredan teoricamente del modelo base.
- Idiomas: no disponibles.

## Casos de uso

- Inferencia local en GPU de gama antigua: un desarrollador con una GTX 1080 Ti (11 GB) o RTX 2060 (6-8 GB) puede cargar variantes cuantizadas de este MoE y ejecutar el modelo en local sin depender de la nube.
- Servidor de chat self-hosted: el modelo puede desplegarse con llama.cpp o servidores compatibles con GGUF y atender peticiones conversacionales de endpoints, aprovechando los tags `conversational` y `endpoints_compatible`.
- Prototipos de agentes y tool calling en entornos con restricciones de VRAM: las variantes mas aggressive de cuantizacion permiten experimentar con razonamiento multi-paso y function calling del modelo base sin una A100/H100.
- Evaluacion de calidad de cuantizacion: util para investigadores que comparan QLoRA+imatrix en Pascal sm_61 frente a cuantizaciones estandar, midiendo la degradacion en tareas de codigo y matematicas.
- Despliegue edge en estaciones de trabajo con RTX 2080 Ti / GTX 1080: el formato GGUF permite usar llamacpp, Ollama o servidores ligeros con poca sobrecarga de memoria.
- Fine-tuning y distillation downstream: al ser un GGUF cuantizado, sirve como referencia de calidad cuantizada mientras que el BF16 original (gated en NVIDIA) se usa para entrenar adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta porque el repositorio contiene multiples variantes GGUF (repo de 88,1 GB) y no se detallan los niveles. Como referencia, un MoE de 30B en Q4/Q5 ronda aproximadamente 17-20 GB en total, pero este dato no esta confirmado en la card; se recomienda consultar los ficheros concretos del repo.
- GPU recomendadas: Pascal sm_61 (GTX 1080 Ti, GTX 1080, GTX 1070, GTX 1060 6 GB) por la optimizacion dp4a. Para las variantes mas grandes sera necesario 11 GB o mas.
- Cabe en consumer GPU: si, al menos las variantes mas agresivas en GTX 10xx; el repo esta disenado precisamente para ese segmento.
- Opciones de despliegue: llama.cpp, Ollama, servers compatibles con GGUF (endpoints compatibles segun tags). No se menciona vLLM/TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repo (Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF) | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Gated en HF | Cuantizacion comunitaria para Pascal sm_61 con dp4a e imatrix |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B / 3B activos | no disponible | OpenMDW 1.1 | Gated en HF | Peso BF16 completo, requiere mucha mas VRAM |
| Cuantizaciones GGUF comunitarias de Nemotron (no Pascal) | 30B / 3B activos | no disponible | OpenMDW 1.1 | no disponible | No se ha verificado disponibilidad ni rendimiento |

## Limitaciones y advertencias

- Modelo gated: requiere aceptar condiciones en Hugging Face para descargar; no es de acceso libre directo.
- Cuantizacion QLoRA/imatrix: implica perdida de precision respecto al BF16; el impacto real en calidad no esta medido en benchmarks publicados.
- Tags/uso del modelo: la identificacion como MoE 30B/3B proviene del nombre; no hay card tecnica detallada que lo verifique.
- Idiomas y contexto: sin datos; no se puede garantizar soporte multilingue ni ventanas largas.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones publicas de fiabilidad.
- Licencia OpenMDW 1.1: es una licencia de pesos abierta, pero conviene revisar sus terminos antes de uso comercial (no se detallan restricciones en la informacion disponible).
- Optimizacion sm_61 especifica: la aceleracion dp4a solo aplica a GPUs Pascal; en otras arquitecturas el rendimiento puede variar.
- Tamano del repo (88,1 GB): la descarga completa es muy pesada; conviene descargar solo el fichero GGUF correspondiente a la VRAM disponible.
- Fecha de creacion reciente (2026-12-21) y pocas descargas (752) y likes (1): adopcion limitada y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
