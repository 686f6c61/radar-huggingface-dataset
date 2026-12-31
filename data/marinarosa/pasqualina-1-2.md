# marinarosa/pasqualina-1.2

## Resumen
Pasqualina 1.2 es un modelo de correccion gramatical (GEC) de dominio especifico con estrategia de edicion minima, disenado para escritores de ingles como segunda lengua (L2) cuya lengua materna (L1) es el portugues de Brasil. Lo desarrolla el usuario marinarosa y deriva directamente de marinarosa/pasqualina-1.1, que a su vez parte de openbmb/MiniCPM5-1B-Base. Con 1.080.632.832 parametros y licencia Apache-2.0, su objetivo es corregir calcos del portugues, falsos amigos y errores gramaticales en frases sueltas y parrafos cortos (2 a 5 frases), preservando el texto que ya es ingles natural.

La relevancia de la version 1.2 radica en dos problemas concretos detectados en 1.1: los parrafos con multiples errores apilados (resolvia 12 de 20 pares de parrafos "sucio/limpio" con hermanos limpios, un 60,0%) y el texto tecnico real de desarrolladores y academicos brasileiros anteriores a 2022, donde a veces alteraba nombres propios o terminos tecnicos en minuscula. Al analizar las 10.824 filas de entrenamiento Hard-Frontier (332.266 tokens de completado), el autor encontro que solo el 0,41% de los tokens (1.356, cada uno por encima de 6 nats de perplejidad) acumulaba el 35,5% de la perdida de entropia cruzada, una concentracion de 86x.

La version 1.2 introduce enmascaramiento de perdida a nivel de token por sorpresa (relacionado con Rho-1) e interpolacion lineal de pesos (0,60 * nuevo + 0,40 * v1.1, tecnica WiSE-FT) para mitigar esas modas lexicas raras que deformaban los pesos de un modelo de 1B. No se genero nueva informacion sintetica con LLM fronterizos; el entrenamiento se hizo sobre el Corpus v2.1 existente. Existe una version cuantizada en GGUF para CPU y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base MiniCPM5-1B-Base, tag `llama`, `minicpm`) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (1,15 GB, 96,56% de paridad en 2.005 items), Q5_K_M (787 MB), Q4_K_M (688 MB) |
| Idiomas soportados | Ingles (en) y portugues (pt, con foco en pt-BR); objetivo de correccion: ingles americano L2 |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,2 GB) y GGUF en el repositorio derivado pasqualina-1.2-GGUF |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura del checkpoint base MiniCPM5-1B-Base, un transformer denso de 1,08B de parametros etiquetado como `llama` en el Hub. Se afinamiento desde pasqualina-1.1 sobre el Corpus v2.1 (10.824 filas Hard-Frontier y 332.266 tokens de completado), sin sintesis adicional de LLM fronterizos. La innovacion principal es el enmascaramiento de perdida a nivel de token por sorpresa: los tokens de completado con mas de 8 nats de sorpresa bajo el modelo congelado v1.1 se excluyen del objetivo de finetuning. Esta tecnica procede de la linea de trabajo de Rho-1 y elimina los picos aislados que obligaban al modelo a perseguir elecciones lexicas improbables de profesores de mayor tamano.

La segunda tecnica de carga es la interpolacion lineal de pesos al estilo WiSE-FT: los pesos finales combinan el modelo afinado al 60% con los pesos de v1.1 al 40% (`0.60 * new + 0.40 * v1.1`). Los experimentos de ablacion controlada de la Fase 7 indican que estas dos tecnicas (enmascaramiento por sorpresa e interpolacion) son responsables de las mejoras, mientras que una pasada exploratoria de filtrado con un auto-profesor privilegiado (Fase 2) no resulto necesaria. El modelo mantiene el sesgo hacia ediciones minimas: en vez de reescribir, aplica cambios quirurgicos y devuelve intactas las frases ya naturales.

## Capacidades
- Correccion gramatical de edicion minima en ingles americano L2 para hablantes nativos de portugues de Brasil, con correccion de calcos (por ejemplo, "discuss about" a "discuss", "depends of" a "depends on", "help improving" a "help improve").
- Edicion de parrafos cortos de 2 a 5 frases, no solo frases aisladas, manteniendo las frases limpias sin cambios.
- Manejo de falsos amigos dependientes del contexto (por ejemplo, "compromised with" a "committed to", "parents" a "relatives" en el sentido de parentes, y uso de "library" en vez de "bookstore").
- Edicion sensible a dominios tecnicos: respeta nombres propios en portugues y terminos tecnicos en minuscula, como claves o comandos, sin reescribirlos por error.
- Generacion de texto conversacional segun el pipeline declarado (`text-generation`, etiqueta `conversational`).
- Capacidad multilingue limitada a ingles y portugues; no declara soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso
- Revision de articulos academicos de autores brasileiros: el modelo corrige calcos portugueses corrientes ("interested on", "discuss about") en abstracts y secciones tecnicas, y por su sesgo de edicion minima no reescribe el estilo ya natural del autor.
- Mejora de README y documentacion en GitHub: mantiene intactos las notas tecnicas, los comandos y los terminos en minuscula, y corrige las construcciones transferidas del portugues en las explicaciones en prosa sin tocar los bloques tecnicos.
- Entrenamiento y tutorizacion de aprendices L1 portugues: al devolver una version editada minimalmente, el estudiante ve exactamente que cambio y por que, lo que favorece la ensenanza de falsos amigos y preposiciones.
- Correccion en parrafos cortos dentro de editores o formularios: al cubrir de 2 a 5 frases, encaja en campos de texto acotados de wikis, foros tecnicos o plataformas de revision sin la degradacion que sufria 1.1 en parrafos compuestos.
- Despliegue local o en CPU en herramientas de escritorio: con los GGUF cuantizados (Q8_0, Q5_K_M, Q4_K_M), el modelo puede ejecutarse en portatiles o servidores sin GPU, con Q8_0 como opcion practicamente sin perdida de fidelidad (96,56% de paridad en 2.005 items).
- Preprocesado en pipelines de revision editorial: como primera capa barata de limpieza de borradores pt-BR a ingles, el bajo coste de un modelo de 1,08B permite procesar volumen alto antes de pasar a modelos mayores o a revisores humanos.
- Soporte a desarrolladores brasileiros en chats y issues: el modelo detecta calcos apilados como "interested on ... help improving" en mensajes de comunidad sin modificar identificadores ni nombres de proyecto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta una medida interna de comparacion entre 1.1 y 1.2: sobre 20 pares de parrafos con hermanos limpios, v1.1 resolvia 12/20 (60,0%). El resto de la model card se limita a ejemplos cualitativos y a la influencia de la cuantizacion (96,56% de paridad para Q8_0 en 2.005 items). Los benchmarks academicos BEA-19 Dev, CoNLL-14 Test y JFLEG Test son de evaluacion estrictamente reservada y no se usaron filas de ellos en el entrenamiento. Los resultados completos estarian en el repositorio amphetamarina/pasqualina-1, no reproducidos en la model card.

## Requisitos de hardware
- Inferencia en bf16/fp16: aproximadamente 2,2 GB de VRAM solo para los pesos, mas el cache de activaciones y KV.
- Con cuantizacion GGUF, la memoria de pesos es de 1,15 GB para Q8_0, 787 MB para Q5_K_M y 688 MB para Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16, como RTX 3060 o RTX 4090; los rangos A100 y H100 hacen innecesario el modelo por tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU actual con 4 GB o mas; en cuantizacion GGUF tambien se ejecuta en CPU sin GPU.
- Opciones de despliegue: llama.cpp, Ollama u otros motores compatibles con GGUF; vLLM y TGI no se citan en la model card, aunque podrian servir para el safetensors, mayormente no disponible como recomendacion oficial.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina 1.2 | 1,08B | no disponible | Mejora sobre 1.1 en catorce casos cualitativos y en el test de pares (base 60,0% en 1.1); sin benchmarks publicados | Apache-2.0 | Hugging Face, GGUF incluido |
| Pasqualina 1.1 | no disponible (predecesor directo) | no disponible | 12/20 pares sucio/limpio; tambien falla en calcos apilados y terminos tecnicos | no disponible | Hugging Face |
| Pasqualina b2-230m | 230M (según nombre) | no disponible | no disponible | solo investigacion ("research-only prototype") | Hugging Face |
| Otros modelos GEC generalistas (p. ej. T5 o mBART para GEC) | no disponible | no disponible | no disponible | varios (MIT, Apache-2.0 u otros) | Hugging Face |

El modelo no tiene comparaciones en la model card y los modelos GEC generalistas son de arquitectura y regimen de datos distintos, por lo que no se puede puntuar su rendimiento relativo sin benchmarks reproducidos.

## Limitaciones y advertencias
- Restriccion al dominio: esta afinado para L1 portugues de Brasil escribiendo ingles L2. No esta pensado para hablantes de otras L1 ni para correccion generalista de ingles.
- Sesgo a la edicion minima: por diseno no reescribe textos, por lo que no mejora la claridad ni el estilo global; solo corrige errores y calcos.
- Tamano reducido: con 1,08B de parametros es mas propenso que un LLM fronterizo a alucinaciones o a corregir sin necesidad. La model card ya documenta fallos de v1.1 (cambio de "library" por "bookstore"), aunque 1.2 los reduce.
- Contexto no publicado: no se indica la longitud de contexto; el propio modelo esta disenado para frases y parrafos de 2 a 5 frases y no se debe asumir capacidad para documentos largos.
- Idiomas: solo se declaran en y pt. No hay evaluacion de otros idiomas.
- Licencia: Apache-2.0 permite uso comercial de los pesos, los datos de entrenamiento y las suites internas; sin embargo, BEA-19 Dev, CoNLL-14 Test y JFLEG Test son exclusivamente de evaluacion, no de entrenamiento, y usarlas de otro modo incumpliria las condiciones indicadas.
- Cuantizacion: Q8_0 tiene un 96,56% de paridad frente al modelo completo en 2.005 items; las cuantizaciones mas agresivas pueden degradar mas la calidad de edicion.
- Reproduccion: los datos de benchmarks externos no figuran en la model card; cualquier cifra propia fuera de los ejemplos carece de base publicada.

## Enlaces
- [marinarosa/pasqualina-1.2 en Hugging Face](https://huggingface.co/marinarosa/pasqualina-1.2)
- [marinarosa/pasqualina-1.2-GGUF](https://huggingface.co/marinarosa/pasqualina-1.2-GGUF)
- [marinarosa/pasqualina-1.1](https://huggingface.co/marinarosa/pasqualina-1.1)
- [marinarosa/pasqualina-1 (v1.0)](https://huggingface.co/marinarosa/pasqualina-1)
- [marinarosa/pasqualina-b2-230m](https://huggingface.co/marinarosa/pasqualina-b2-230m)
- [Repositorio GitHub amphetamarina/pasqualina-1](https://github.com/amphetamarina/pasqualina-1)
- [Paper arXiv:2610.05872](https://arxiv.org/abs/2610.05872)
