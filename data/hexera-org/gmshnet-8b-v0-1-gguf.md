# hexera-org/GmshNet-8B-v0.1-GGUF

## Resumen

GmshNet-8B-v0.1-GGUF es la distribucion en formato GGUF de GmshNet-8B-v0.1, un modelo de 8B parametros desarrollado por hexera-org y afinado para generar scripts completos de Python contra la API de Gmsh 5, la libreria de generacion de mallas por elementos finitos. El modelo razona primero la peticion en etiquetas think, devuelve un plan breve y a continuacion un unico script que escribe un fichero `mesh.msh`, ademas de ser capaz de corregir su propio codigo a partir de los mensajes de error de Gmsh.

Es un ajuste fino de Ministral-3-8B-Reasoning-2512 sobre el conjunto de datos GmshNet-SFT-193k, con 8.489.553.920 parametros de pesos completos segun los metadatos del Hub. El repositorio publica 21 ficheros GGUF con cuantizaciones desde f16 (16,99 GB) hasta IQ2_M (3,11 GB), lo que permite desplegarlo desde una GPU de consumo hasta servidores con memoria limitada.

Su relevancia practica es acotada pero clara: cubre un nicho muy especifico de automatizacion CAE (generacion y refinado de mallas para FEA y CFD) donde los modelos generalistas fallan en las llamadas exactas de la API de Gmsh. El modelo es solo en ingles y la licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Ministral-3-8B-Reasoning-2512) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (en el ejemplo de uso se lanza con `-c 32768`) |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion con llama.cpp b13435) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible; el modelo es un ajuste fino de Ministral-3-8B-Reasoning-2512, por lo que hereda la arquitectura de dicho modelo base. El ajuste se realizo sobre el conjunto GmshNet-SFT-193k, un dataset de supervision fina orientado a la generacion de scripts de Gmsh 5.

El comportamiento entrenado incluye un modo de razonamiento explicito delimitado por etiquetas think, seguido de un plan corto y de un script unico de Python que invoca la API de Gmsh y escribe `mesh.msh`. El modelo tambien esta entrenado para reparar su script a partir de los mensajes de error que devuelve Gmsh. Las cuantizaciones por debajo de Q8_0 se generaron con una importance matrix calculada sobre GmshNet-SFT-193k, y el chat template incrustado en los ficheros anade el system prompt de GmshNet. No se indica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de scripts Python completos para la API de Gmsh 5, con salida a `mesh.msh`.
- Razonamiento previo en etiquetas think antes de producir el plan y el codigo.
- Generacion de plan resumido seguido de un unico script ejecutable.
- Autocorreccion del script a partir de los mensajes de error de Gmsh.
- Generacion de mallas 2D y 3D, incluyendo operaciones booleanas, campos de tamano y refinado local (segun el ejemplo de la model card).
- Definicion de grupos fisicos para contornos y superficies.
- Orientacion a geometria computacional, analisis por elementos finitos (FEA) y dinamica de fluidos computacional (CFD).
- Conversacional, con respuesta en `reasoning_content` (razonamiento) y `content` (plan y script).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Generacion automatizada de mallas FEA en pipelines de simulacion: el modelo recibe la descripcion geometrica y devuelve un script de Gmsh que produce `mesh.msh`, eliminando la escritura manual de la API para geometrias parametricas repetitivas.
- Refinado local de malla en zonas criticas: el ejemplo de la model card muestra el refinado alrededor de un taladro para capturar gradientes de tension, con campos de tamano basados en distancia, un patron habitual en pruebas de concentracion de tensiones.
- Reparacion automatica de scripts fallidos: como el modelo corrige su script a partir de los errores de Gmsh, encaja en un bucle de generacion-ejecucion-validacion dentro de un pipeline de CI para simulaciones.
- Preprocesado de CFD: generacion de mallas de dominios fluidos con grupos fisicos para contornos, adecuada para automatizar configuraciones de estudio antes de lanzar el solver.
- Prototipado docente e investigador en metodos numericos: permite obtener un script funcional de Gmsh a partir de una descripcion en texto, util para preparar material de practicas y validar geometrias rapidamente.
- Estandarizacion de plantillas de malla en una organizacion: dado que el modelo sirve un script unico y determinista en su estructura, puede usarse para producir variantes de una plantilla base cambiando dimensiones y grupos fisicos.
- Despliegue local sin conectividad: al distribuirse en GGUF con cuantizaciones desde 3,11 GB, puede ejecutarse en estaciones de trabajo con llama.cpp, util en entornos con datos de geometria sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3,5-4 GB con IQ2_M (3,11 GB de pesos) hasta unos 17-18 GB con f16 (16,99 GB), sumando el espacio de la cache KV.
- Cuantizacion recomendada por el autor: Q8_0 (9,03 GB), con Q6_K (6,97 GB) cuando la memoria es mas ajustada.
- Caben en GPU de consumo las cuantizaciones Q4_K_M (5,20 GB), Q4_K_S (4,95 GB), Q4_0 (4,94 GB), IQ4_NL (4,94 GB) e IQ4_XS (4,70 GB), aptas para tarjetas de 8 GB o superiores.
- En tarjetas de 6-8 GB conviene usar Q3_K_M (4,24 GB) o inferiores, asumiendo mayor tasa de errores en las llamadas exactas de la API, segun advierte el autor.
- GPU de gama profesional (A100, H100 y similares): permiten Q8_0 y f16 sin restricciones de memoria; no se publican cifras de latencia ni throughput para estas tarjetas.
- Opciones de despliegue: llama.cpp (llama-server), con ejemplo oficial `llama-server -m GmshNet-8B-v0.1-Q8_0.gguf --jinja -c 32768`. No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de generacion sugeridos en el ejemplo: `max_tokens` 12000, `temperature` 0.7, `top_p` 0.95.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GmshNet-8B-v0.1-GGUF | 8,49 B | no disponible (ejemplo con 32768) | Generacion de scripts Gmsh 5 para mallas | Apache 2.0 | GGUF, 21 cuantizaciones |
| Ministral-3-8B-Reasoning-2512 (modelo base) | no disponible | no disponible | Razonamiento general | no disponible en la informacion proporcionada | no disponible |
| GmshNet-8B-v0.1 | 8,49 B | no disponible | Generacion de scripts Gmsh 5 (pesos originales) | Apache 2.0 | Repositorio de Hugging Face |

No se dispone en la informacion proporcionada de otros modelos especializados en generacion de mallas Gmsh para establecer una comparativa de rendimiento adicional.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de comportamiento en castellano ni en otros idiomas.
- Las cuantizaciones agresivas (por debajo de Q6_K) degradan la precision de las llamadas a la API de Gmsh, segun advierte el propio autor; Q8_0 o Q6_K son las recomendadas.
- Riesgo de alucinacion en nombres de funciones, firmas y argumentos de la API de Gmsh 5; el modelo puede producir scripts sintacticamente validos que fallen al ejecutarse, por lo que conviene validar siempre con un bucle de ejecucion y comprobacion de errores.
- El modelo base es Ministral-3-8B-Reasoning-2512; el ajuste fino sobre un dominio estrecho como Gmsh puede haber reducido sus capacidades generales de conversacion, hecho no cuantificado en la informacion disponible.
- Longitud de contexto no confirmada por el autor; el valor de 32768 proviene de un ejemplo de lazo de servidor y no de una especificacion oficial.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones heredadas del modelo base Ministral-3-8B-Reasoning-2512.
- El tamano del repositorio (223,6 GB) y el numero de ficheros obligan a descargar selectivamente la cuantizacion deseada.
- No se documenta soporte de tool calling ni de agentes; los flujos agenticos basados en herramientas estandar no estan garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hexera-org/GmshNet-8B-v0.1-GGUF
- Modelo base de pesos originales: https://huggingface.co/hexera-org/GmshNet-8B-v0.1
- Dataset de ajuste fino: https://huggingface.co/datasets/hexera-org/GmshNet-SFT-193k
- Modelo de partida (Ministral): https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- DOI: 10.57967/hf/9190
