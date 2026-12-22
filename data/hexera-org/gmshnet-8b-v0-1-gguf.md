# hexera-org/GmshNet-8B-v0.1-GGUF

## Resumen

GmshNet-8B-v0.1-GGUF es la version cuantizada en formato GGUF de GmshNet-8B-v0.1, un modelo de 8.489.553.920 parametros desarrollado por hexera-org y afinado a partir de Ministral-3-8B-Reasoning-2512. Su proposito es muy concreto: generar scripts completos de Python para la API de Gmsh 5, la libreria de generacion de mallas para elementos finitos y dinamica de fluidos computacional. El modelo razona la peticion con etiquetas think, expone un plan breve y entrega un unico script que escribe `mesh.msh`; ademas, es capaz de corregir su propio script a partir de los mensajes de error que devuelve Gmsh.

La relevancia de este lanzamiento es practica: se trata de un modelo especializado y pequeno (8B) que resuelve una tarea tecnica de nicho con datos de entrenamiento verificados ejecutando cada respuesta en Gmsh 5. El repositorio GGUF publica 21 variantes de cuantizacion desde f16 (16,99 GB) hasta IQ2_M (3,11 GB), lo que permite desplegarlo desde estaciones de trabajo con GPU de consumo hasta servidores con VRAM limitada, usando llama.cpp o llama-server con plantilla de chat integrada.

El modelo solo declara soporte de ingles (`en`) y licencia Apache 2.0, lo que facilita su integracion en pipelines de preprocesado para simulacion sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral-3-8B-Reasoning-2512; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor indicado en el ejemplo de `llama-server -c 32768`) |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp b13435; checksums en `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ministral-3-8B-Reasoning-2512 orientado a generacion de codigo para la API de Gmsh 5. La model card no detalla la arquitectura interna (numero de capas, cabezas, tipo de atencion ni mecanismos de decodificacion especulativa), por lo que esos datos figuran como no disponibles. Lo que si se documenta es el proceso de entrenamiento: se utilizo el dataset GmshNet-SFT-193k, en el que cada respuesta de entrenamiento fue ejecutada y comprobada en Gmsh 5, lo que introduce una verificacion automatica del codigo generado durante el SFT.

El comportamiento de razonamiento se estructura en dos fases: primero el modelo emite su cadena de pensamiento con etiquetas think (devuelta en el campo `reasoning_content` de la API compatible con OpenAI) y despues produce un plan corto y un script Python. La plantilla de chat embebida en los ficheros GGUF anade automaticamente el system prompt de GmshNet. Las cuantizaciones por debajo de Q8_0 emplean una importance matrix calculada sobre GmshNet-SFT-193k, lo que reduce la perdida de calidad en las llamadas exactas a la API.

## Capacidades

- Generacion de scripts Python completos para la API de Gmsh 5, incluyendo geometria 2D/3D, mallado, refinamiento y grupos fisicos.
- Razonamiento explicito con etiquetas think antes de responder, separado del plan y del script final.
- Autocorreccion: puede reparar su script a partir de los mensajes de error de Gmsh.
- Generacion de codigo orientada a geometria computacional, elementos finitos (FEA) y dinamica de fluidos computacional (CFD).
- Planificacion breve de la solucion antes del codigo (plan + un unico script que escribe `mesh.msh`).
- Conversacion multi-turno con plantilla de chat integrada y salida compatible con la API `/v1/chat/completions`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Generacion automatizada de mallas para simulacion estructural: el modelo recibe una descripcion geometrica (por ejemplo, una placa de 100 x 60 mm con un agujero de radio 10 mm) y devuelve un script que construye la geometria con `occ.addRectangle` y `occ.addDisk`, aplica el corte y refina la malla cerca del agujero mediante campos de distancia. Es adecuado porque las respuestas fueron verificadas ejecutandose en Gmsh 5.
- Preprocesado en pipelines de CFD: para geometrias recurrentes (conductos, perfiles, dominios con obstaculos) se puede pedir un script parametrizado que defina grupos fisicos de contorno y genere `mesh.msh` listo para el solver, reduciendo el trabajo manual de mallado.
- Reparacion de scripts fallidos: dado un script que Gmsh rechaza y el mensaje de error, el modelo puede proponer una version corregida, lo que encaja en un bucle de validacion automatica dentro de un pipeline de CI.
- Asistente interactivo para ingenieros de simulacion: con `llama-server --jinja -c 32768` se expone una API compatible con OpenAI; el campo `reasoning_content` permite auditar el razonamiento del modelo antes de aceptar el script.
- Docencia y prototipado en geometria computacional: el plan intermedio y el razonamiento hacen que la salida sea didactica, util para explicar como se construye una malla refinada o como se identifican curvas de contorno por centro de masas.
- Generacion de casos de test de estres: el modelo puede producir variantes de una geometria base (cambios de dimensiones, radios, densidades de malla) para alimentar baterias de simulacion comparativa.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3/IQ2 permiten ejecutar el modelo en equipos con poca VRAM para tareas de generacion de scripts de baja complejidad, sacrificando precision en las llamadas exactas a la API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que los ficheros mas grandes cometen menos errores en las llamadas exactas a la API que necesita un script, y recomienda Q8_0 o Q6_K.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 17 GB en f16, 9 GB en Q8_0, 7 GB en Q6_K, 5,2 GB en Q4_K_M y entre 3,1 y 4 GB en las cuantizaciones IQ2/IQ3.
- GPU recomendadas: A100, H100 o L40S para Q8_0/f16 con contexto largo; RTX 4090 (24 GB) permite Q8_0 con margen amplio; RTX 3090 (24 GB) equivalente.
- GPU de consumo: cabe en tarjetas de 8-12 GB con Q4_K_M o inferiores (por ejemplo, RTX 3060 12 GB, RTX 4070); con 6 GB es posible usar Q3_K_M o IQ3_M.
- Opciones de despliegue: llama.cpp (`llama-server -m GmshNet-8B-v0.1-Q8_0.gguf --jinja -c 32768`) y cualquier runtime compatible con GGUF; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GmshNet-8B-v0.1-GGUF | 8,49 B | 32.768 tokens | API de Gmsh 5, mallado FEA/CFD | Apache 2.0 | GGUF (21 cuantizaciones) |
| Ministral-3-8B-Reasoning-2512 | 8 B (aprox.) | no disponible | Razonamiento general | no disponible en la informacion | Modelo base en Hugging Face |
| GmshNet-8B-v0.1 | 8,49 B | no disponible | API de Gmsh 5 (pesos originales) | Apache 2.0 | Pesos sin cuantizar |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de GmshNet-8B frente a Ministral-3-8B-Reasoning-2512 u otros modelos de generacion de codigo en tareas de mallado.

## Limitaciones y advertencias

- Solo soporta ingles; las peticiones en castellano pueden degradar la calidad del plan y del script.
- Riesgo de alucinacion en llamadas a la API de Gmsh: la propia model card advierte de que las cuantizaciones pequenas cometen mas errores en las llamadas exactas, por lo que Q8_0 o Q6_K son las opciones recomendadas para produccion.
- El modelo esta especializado exclusivamente en Gmsh 5; fuera de ese dominio su utilidad es limitada.
- No hay datos publicados de sesgos, benchmarks ni evaluaciones independientes.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base (Ministral-3-8B-Reasoning-2512) tiene su propia licencia que conviene verificar antes de desplegar en produccion.
- El contexto maximo documentado es de 32.768 tokens; no hay informacion sobre extensiones de contexto.
- El repositorio ocupa 223,6 GB por incluir todas las cuantizaciones; en despliegues reales solo debe descargarse el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hexera-org/GmshNet-8B-v0.1-GGUF
- Modelo base: https://huggingface.co/hexera-org/GmshNet-8B-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/hexera-org/GmshNet-SFT-193k
- Modelo origen del fine-tuning: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- DOI: 10.57967/hf/9190
