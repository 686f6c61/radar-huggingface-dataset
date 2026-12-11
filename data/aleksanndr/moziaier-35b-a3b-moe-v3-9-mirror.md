# Aleksanndr/MoziAier-35B-A3B-MOE-V3.9-Mirror

## Resumen

MoziAier-35B-A3B-MOE-V3.9-Mirror es un espejo no oficial del modelo MoziAier-35B-V3.9, un LLM multimodal de arquitectura MoE (Mixture of Experts) construido sobre la base Occamy-1.0-35B-A3B, que a su vez emplea la arquitectura Qwen3.6-35B-A3B. El autor original es el equipo MoziAier; este repositorio lo mantiene Aleksanndr para preservar el modelo tras la retirada del repositorio original, en cumplimiento de los terminos de redistribucion originales (uso comercial libre manteniendo README y licencia). El modelo esta orientado a tareas de horizonte largo, trabajo de dominio financiero, vision y tool calling, y se distribuye unicamente en formato GGUF cuantizado con el algoritmo propietario MoziSmartBit.

La propuesta de valor principal de esta version V3.9 es la estabilidad en tareas de multiples pasos sobre un contexto de clase 250K (262.144 tokens), junto con una huella en disco muy reducida: 13,95 GB frente a los 21-22 GB tipicos de una cuantizacion Q4_K_M para el mismo tamano, gracias a la cuantizacion hibrida IQ3_XXS con imatrix de occamy. El modelo declara poder ejecutarse desde 8 GB de VRAM con offload a RAM del sistema, y mantener el contexto completo en 16 GB con unos 15,5 GB residentes.

Es relevante ahora porque combina tres factores poco frecuentes en modelos de su clase: contexto muy largo, capacidades multimodales (lectura de capturas y graficos) y despliegue local en GPUs de consumo, con licencia de uso comercial libre. No obstante, al tratarse de un espejo de archivo sin resultados de benchmarks publicados en la informacion disponible, su evaluacion practica queda en manos del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Occamy-1.0-35B-A3B, arquitectura Qwen3.6-35B-A3B) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (250K) |
| Tipos de cuantizacion | IQ3_XXS hibrida (MoziSmartBit, capas de expertos + imatrix occamy); mmproj en Q8_0 |
| Idiomas soportados | en, zh (heredados de la base Qwen3.6, que declara 201 idiomas y dialectos) |
| Licencia | other (uso comercial libre segun el autor original; conservar README y ficheros de licencia al redistribuir) |
| Formato de pesos | GGUF (llama-cpp); tamano del repo 14,6 GB; fichero principal 13,95 GB; vision 0,61 GB |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE (Mixture of Experts) heredada de Occamy-1.0-35B-A3B, que a su vez sigue el diseno Qwen3.6-35B-A3B. Cuenta con 34.660.610.688 parametros totales, de los cuales no se especifica el numero de parametros activos por token. La capa de vision se entrega como un proyector multimodal independiente (mmproj) en cuantizacion Q8_0 de 0,61 GB, lo que permite cargar o descargar la capacidad visual segun el caso de uso.

El entrenamiento combina la base Occamy-1.0 con la metodologia propia del equipo MoziAier: un marco de razonamiento de siete dimensiones que adapta el esfuerzo de pensamiento a la complejidad de la tarea, y un mecanismo de agente denominado LOOP que permite autocorreccion en trabajos complejos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica mas destacable es la cuantizacion hibrida MoziSmartBit, que aplica IQ3_XXS a las capas de expertos con una imatrix especifica de occamy, logrando una perplejidad de 8,3044 (solo +0,47% respecto a BF16) con una reduccion de tamano de unos 8-9 GB. No dispone de cabezal MTP, por lo que la decodificacion especulativa no esta soportada y debe mantenerse desactivada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento estructurado mediante un marco de siete dimensiones que escala el esfuerzo segun la dificultad de la tarea.
- Ejecucion de tareas de horizonte largo: cadenas de decenas de llamadas a herramientas, analisis de documentos extensos y trabajo de ingenieria multi-fichero sin perder el hilo.
- Tool calling / function calling, con formato gestionado a traves de la plantilla de chat (fichero .jinja separado).
- Comportamiento agentico con mecanismo LOOP de autocorreccion en tareas complejas.
- Vision: lectura de capturas de pantalla locales y graficos mediante el fichero mmproj.
- Capacidades multilingues heredadas de la base Qwen3.6 (201 idiomas y dialectos declarados), con comprension excelente en chino e ingles.
- Orientacion a dominio financiero como area de aplicacion declarada por el autor.

## Casos de uso

- Analisis de documentos financieros extensos: el modelo puede procesar informes anuales, prospectos o transcripciones de resultados dentro de una unica ventana de 262.144 tokens, evitando la perdida de contexto que sufren los enfoques basados en troceado y recuperacion.
- Agentes de automatizacion con multiples herramientas: su soporte de tool calling y el mecanismo LOOP permiten encadenar decenas de llamadas (consultas a APIs, lectura de ficheros, calculos) manteniendo coherencia en tareas de horizonte largo.
- Ingenieria de software asistida multi-fichero: con contexto de 250K puede cargar un repositorio mediano completo y razonar sobre dependencias entre modulos, util para refactorizaciones o revisiones de codigo que requieren vision global.
- Extraccion de datos de graficos e imagenes: la capa de vision (mmproj Q8_0) permite interpretar capturas de dashboards y graficos financieros para convertirlos en datos estructurados.
- Despliegue local en estaciones de trabajo con GPU de consumo: con 16 GB de VRAM mantiene el modelo completamente residente a ~15,5 GB, lo que habilita prototipos y uso personal sin depender de la nube.
- Atencion al cliente o asistencia interna bilingue (chino/ingles): la herencia de Qwen3.6 aporta comprension solida en ambos idiomas para conversaciones multi-turno con historial largo.
- Procesamiento por lotes en servidor con 24 GB o mas: combinando contexto completo y vision, adecuado para pipelines de analisis documental que requieren ambas capacidades simultaneamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perplejidad de la cuantizacion (PPL 8,3044, +0,47% frente a BF16) y remite a la linea de evaluacion de Occamy-1.0, sin cifras concretas de MMLU, HumanEval, GSM8K u otros conjuntos. No se deben asumir valores no publicados.

## Requisitos de hardware

- VRAM minima: 8 GB, con offload de capas a RAM del sistema; velocidad reducida pero funcional.
- VRAM recomendada: 12 GB para contexto completo de 250K con unos 3,5 GB offloadados a RAM (mas lento); 16 GB para mantener el modelo completamente residente (~15,5 GB); 24 GB o mas para contexto completo mas vision.
- La cache KV debe ser q4_0; con q8_0 el consumo sube lo suficiente como para no caber en una GPU de 16 GB.
- GPUs de consumo viables: RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB), RTX 3060 12 GB (con offload). GPUs de datacenter (A100, H100) sobradas para el modelo, aunque el autor no las menciona.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, Jan. Parametros recomendados: contexto 262144, KV q4_0, flash attention activado, 1 slot paralelo, temperatura 0,6-0,7, top_p 0,9-0,95, top_k 20, repeat_penalty 1,0-1,05, decodificacion especulativa desactivada.
- Es obligatorio configurar explicitamente la plantilla de chat con el fichero .jinja; sin ella llama.cpp puede fallar al arrancar o producir salida malformada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MoziAier-35B-A3B-MOE-V3.9 (este) | ~35B MoE | 262.144 | other (comercial libre) | GGUF IQ3_XXS | Vision, tool calling, agente LOOP |
| Qwen3.6-35B-A3B (base) | ~35B MoE | no disponible | no disponible | safetensors/GGUF | Modelo base del que hereda arquitectura e idiomas |
| Occamy-1.0-35B-A3B (base intermedia) | ~35B MoE | no disponible | no disponible | no disponible | Base directa de V3.9 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia. Alternativas de la misma categoria (MoE ~35B con contexto largo) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Es un espejo no oficial: el repositorio original fue retirado por el creador y este archivo se ofrece "tal cual", sin soporte ni garantias del autor.
- No hay benchmarks publicados en la informacion disponible, por lo que el rendimiento real en tareas concretas no esta verificado de forma independiente.
- La plantilla de chat no se lee de forma fiable desde LM Studio, Ollama o Jan; es imprescindible configurar el fichero .jinja manualmente o la salida puede ser incorrecta.
- La cuantizacion IQ3_XXS introduce una degradacion medible (PPL +0,47% frente a BF16); en tareas sensibles a precision puede ser relevante.
- La decodificacion especulativa no esta soportada (sin cabezal MTP) y debe desactivarse; activarla puede provocar errores.
- La cache KV debe ser q4_0; usar q8_0 rompe el ajuste en GPUs de 16 GB.
- Idiomas declarados en el repo: en y zh; aunque la base Qwen3.6 declara 201 idiomas, no hay garantia de calidad en castellano ni en otras lenguas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de dominio financiero, conviene validar cualquier salida numerica o de recomendacion antes de usarla en produccion.
- Licencia "other": el uso comercial es libre segun el autor original, pero exige conservar README y ficheros de licencia al redistribuir; conviene revisar los terminos completos antes de un despliegue comercial.
- El modelo esta orientado a tareas de horizonte largo y dominio financiero; su comportamiento fuera de ese ambito no esta caracterizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aleksanndr/MoziAier-35B-A3B-MOE-V3.9-Mirror
- Repositorio original referenciado (retirado): https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/tree/main/V3.9
- No se han encontrado en la informacion disponible papers, blogs, repos de codigo ni demos adicionales.
