# asahi-jp/MiniCPM5-15B-A2.5B-nf4-cw-ov

## Resumen

MiniCPM5-15B-A2.5B-nf4-cw-ov es una version cuantizada en formato OpenVINO IR del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) con 15.000 millones de parametros totales y 2.500 millones activos por token. La ha publicado el usuario asahi-jp mediante Optimum-Intel y NNCF, aplicando una cuantizacion weight-only en NF4 con granularidad por canal (group_size=-1). El objetivo es permitir la inferencia del modelo base en hardware Intel con aceleracion nativa para NF4, en concreto las CPU Intel Core Ultra 200V (Lunar Lake) o posteriores.

El interes practico de esta ficha esta en el empaquetado, no en el modelo en si: el repositorio ocupa 7,82 GB, lo que reduce de forma notable el peso del checkpoint original, y se distribuye bajo licencia Apache-2.0, igual que el modelo base. Es relevante para desarrolladores que despliegan en equipos con NPU/CPU Intel y quieren evitar GPUs dedicadas, aunque con una advertencia importante: el autor no valido la generacion de este artefacto concreto en local, y en hardware anterior a Lunar Lake la descompresion NF4 cae a software y puede no materializarse el ejecutable compilado en maquinas de 32 GB de RAM.

La ficha se centra en lo que la informacion disponible permite afirmar. Los detalles de arquitectura interna, datos de entrenamiento, benchmarks e idiomas del modelo base no vienen incluidos en la model card de esta cuantizacion, por lo que se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del modelo base |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 channelwise (weight-only, group_size=-1); el autor recomienda variantes INT8 o INT4 para hardware anterior a Lunar Lake |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (compatible con Optimum-Intel); repo de 7,82 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15B parametros totales y 2,5B activos, segun la informacion del repositorio y sus tags (minicpm5_moe, moe). No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, la estrategia de enrutamiento, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de atencion o decodificacion especulativa.

La aportacion tecnica de este repositorio es la cuantizacion: se ha convertido el checkpoint original a OpenVINO IR con Optimum-Intel 2.3.0 y NNCF 3.4.0, aplicando NF4 por canal con group_size=-1 (sin agrupacion, es decir, un parametro de escala por canal). El resultado se ha probado con transformers 5.25.1 y OpenVINO 2026.4.1. La aceleracion de NF4 solo esta disponible en Intel Core Ultra 200V (Lunar Lake) o posterior; en plataformas anteriores la descompresion se hace por software y el autor indica que en una maquina de 32 GB no se pudo materializar el ejecutable compilado de CPU.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation y la plantilla de chat usada en el ejemplo de la model card.
- Razonamiento y codigo: no disponible en la informacion proporcionada; el modelo base no documenta estas capacidades en esta ficha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta relleno).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en equipos Intel con Lunar Lake o posterior: el modelo se puede cargar con OVModelForCausalLM y ejecutar en CPU/NPU con aceleracion NF4 nativa, lo que permite prototipos de generacion de texto sin GPU dedicada.
- Asistentes conversacionales locales en portatiles Intel: con 7,82 GB de checkpoint y 2,5B parametros activos, es viable mantener conversaciones multi-turno en un equipo de gama alta con suficiente RAM, usando la plantilla de chat del tokenizer.
- Pruebas de integracion en pipelines de Optimum-Intel: sirve como artefacto de referencia para validar flujos de cuantizacion NNCF y comparar NF4 frente a INT4/INT8 en el mismo hardware.
- Evaluacion comparativa de cuantizaciones: al existir variantes INT8 e INT4 del mismo modelo base, este repositorio permite medir el impacto de NF4 channelwise en calidad y latencia sobre Lunar Lake.
- Generacion de texto por lotes en entornos de oficina o laboratorio con CPU Intel: util para tareas de resumen o clasificacion donde no se requiere baja latencia y se prefiere evitar GPU.
- Educacion e investigacion: como ejemplo practico de conversion de un MoE de 15B a OpenVINO IR y de las limitaciones de NF4 fuera de hardware compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 7,82 GB; el autor indica que en hardware anterior a Lunar Lake la descompresion por software exige mucha mas RAM en tiempo de compilacion y que en una maquina de 32 GB no se pudo materializar el ejecutable de CPU.
- GPU recomendadas: no aplica de forma directa; el artefacto esta pensado para CPU/NPU Intel. No se documentan requisitos de GPU.
- Compatibilidad consumer: aceleracion NF4 solo en Intel Core Ultra 200V (Lunar Lake) o posterior. En equipos anteriores, usar las variantes INT8 o INT4.
- Opciones de despliegue: Optimum-Intel con OpenVINO (OVModelForCausalLM); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| asahi-jp/MiniCPM5-15B-A2.5B-nf4-cw-ov | 15B totales / 2,5B activos | no disponible | OpenVINO IR NF4 | Apache-2.0 | Cuantizacion NF4 channelwise; requiere Lunar Lake o posterior para aceleracion |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | no disponible | Apache-2.0 | Modelo base sin cuantizar; referencia para comparar calidad |
| Variantes INT8 e INT4 del mismo modelo base | 15B totales / 2,5B activos | no disponible | OpenVINO IR | Apache-2.0 | Recomendadas por el autor para hardware anterior a Lunar Lake |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- El autor no valido la generacion de este artefacto NF4 en local; solo confirma que el IR es estructuralmente identico a la variante INT4-channelwise, que si paso pruebas de generacion.
- La aceleracion NF4 requiere Intel Core Ultra 200V (Lunar Lake) o posterior; en hardware anterior la descompresion es por software y puede fallar la compilacion en equipos con 32 GB de RAM.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- El campo de idiomas no esta relleno, por lo que no se puede confirmar soporte multilingue.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B antes de desplegar en produccion.
- Al ser una cuantizacion NF4 weight-only, es esperable cierta perdida de calidad frente al modelo base, aunque no se aportan metricas que la cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asahi-jp/MiniCPM5-15B-A2.5B-nf4-cw-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Optimum-Intel: https://github.com/huggingface/optimum-intel
