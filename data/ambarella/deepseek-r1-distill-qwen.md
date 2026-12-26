# Ambarella/Deepseek-R1-Distill-Qwen

## Resumen
Ambarella/Deepseek-R1-Distill-Qwen es un paquete de distribucion de los modelos destilados de razonamiento DeepSeek-R1 sobre backbone Qwen (variantes de 1.5B y 7B parametros), publicado por Ambarella para ejecutarse en sus SoC de vision (N1-655 y CV72) mediante el SDK Cooper. No es un entrenamiento propio de Ambarella: el autor referencia explicitamente los pesos originales de deepseek-ai en Hugging Face y el repositorio del proyecto DeepSeek-R1.

El modelo resuelve el problema de llevar razonamiento de tipo cadena de pensamiento (con etiquetas think) a factorias de bajo consumo y computo limitado, reduciendo el coste de inferencia frente al modelo R1 completo mediante destilacion. Su relevancia ahora radica en que permite integrar razonamiento matematico y generacion de codigo en dispositivos de borde (camaras, sistemas embebidos, pasarelas de vision) sin depender de GPUs de datacenter.

El repositorio ocupa 12.2 GB e incluye los pesos y artefactos de despliegue para dos plataformas: N1-655 (variante 7B) y CV72 (variante 1.5B). La model card esta escrita en ingles y no documenta parametros tecnicos detallados como contexto, cuantizacion o licencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen (backbone denso), destilado de DeepSeek-R1 (arquitectura interna no detallada en la model card) |
| Parametros totales | 1.5B (CV72) y 7B (N1-655) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la distribucion incluye artefactos .tar especificos para Cooper SDK, sin detallar precision) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el repo no declara licencia; los pesos originales de deepseek-ai se distribuyen bajo licencia MIT, segun el repositorio oficial de DeepSeek-R1, no confirmado en este repo) |
| Formato de pesos | PyTorch (`library_name: pytorch`); artefactos `n1-655_deepseek_r1_distill_qwen_7B.tar` y `cv72_deepseek_r1_distill_qwen_1.5B.tar` |

## Arquitectura y entrenamiento
La model card describe el modelo como una destilacion de razonamiento derivada de DeepSeek-R1 y adaptada a un backbone Qwen, que conserva capacidad de razonamiento logico reduciendo tamano y coste de inferencia. Se distribuyen dos configuraciones: 7B para el dispositivo N1-655 y 1.5B para el dispositivo CV72. Ambarella no entrena el modelo: apunta al repositorio DeepSeek-R1 y a los pesos originales `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` y `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`.

No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset de destilacion, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal; unicamente se indica compatibilidad con Cooper SDK 3.0.0 y Cooper Foundry 3.0 junto con Shepherd 1.6.14.

## Capacidades
- Razonamiento logico y analisis estructurado, con cadena de pensamiento mediante etiquetas think, heredada del proceso de destilacion de DeepSeek-R1.
- Generacion de codigo y asistencia a programacion.
- Razonamiento matematico (capacidad destacada explicitamente en la model card).
- Analisis y sintesis estructurada de informacion.
- Uso como copiloto de IA empresarial en forma de despliegue compacto.
- Ejecucion en hardware de borde Ambarella (SoC N1-655 y CV72) con Cooper SDK.
- Soporte de tool calling, agentes, multimodalidad o multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de codigo en el borde para revision de fragmentos o generacion de plantillas: la variante 7B esta optimizada para codigo y se distribuye como artefacto listo para N1-655, por lo que puede embeberse en herramientas de desarrollo sobre hardware Ambarella.
- Razonamiento matematico en dispositivos de vision industrial: la variante 1.5B cabe en CV72 y sirve para calculos de inspeccion, dosificacion o medida en camaras inteligentes donde no hay conectividad a la nube.
- Copiloto empresarial embebido en camaras o pasarelas de vision: el modelo puede resolver consultas analiticas en local, reduciendo la exposicion de datos a servicios externos.
- Analisis estructurado de informes o logs en borde: con cadena de razonamiento (etiquetas think) el modelo puede justificar sus decisiones en tareas de clasificacion y priorizacion antes de enviar solo el resultado a la nube.
- Prototipado rapido de aplicaciones de razonamiento con Cooper Foundry 3.0: la integracion documentada con SDK y Foundry permite desplegar sin construir un pipeline custom de compilacion para el SoC.
- Educacion y demostraciones de razonamiento en dispositivos de bajo consumo: la variante 1.5B ofrece un coste de inferencia bajo adecuado para demostraciones en ferias o entornos de laboratorio.
- Filtrado y enriquecimiento de eventos de video en camaras: combinando la cadena de pensamiento del modelo con la salida de detectores de vision, para decidir que clips merecen subirse a un servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; orientativamente (fuera de la informacion proporcionada), un modelo denso de 1.5B suele requerir 3-4 GB en fp16 y un 7B en torno a 14-16 GB en fp16, pero no se confirma por el autor.
- GPU recomendadas: el diseno esta orientado a SoC Ambarella N1-655 (variante 7B) y CV72 (variante 1.5B), no a GPUs de datacenter.
- Cabe en GPU de consumo: no confirmado; los pesos en PyTorch son de 12.2 GB en total para el repositorio, lo que sugiere que la variante 1.5B podria caber en GPUs consumer de 8 GB o mas, pero esto no esta documentado.
- Opciones de despliegue: Cooper SDK 3.0.0 + Shepherd 1.6.14, Cooper Foundry 3.0 + Shepherd 1.6.14; el repositorio declara `library_name: pytorch` pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| Ambarella/Deepseek-R1-Distill-Qwen | 1.5B / 7B | No disponible | No disponible | Repo Hugging Face con artefactos para N1-655 y CV72 | Paquete de despliegue de borde |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible en la informacion | No disponible en la informacion (licencia MIT segun el repo oficial DeepSeek-R1) | Hugging Face | Pesos originales referenciados por Ambarella |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | No disponible en la informacion | No disponible en la informacion | Hugging Face | Pesos originales referenciados por Ambarella |
| DeepSeek-R1 | No disponible en la informacion | No disponible | No disponible | GitHub/Hugging Face | Modelo fuente del que derivan las destilaciones |

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; no hay garantia de comportamiento libre de sesgos en produccion.
- Riesgo de alucinacion: al ser un modelo de razonamiento destilado de 1.5B/7B, la cadena de pensamiento puede contener pasos plausibles pero incorrectos; debe validarse en aplicaciones de calculo o codigo.
- No se especifica la longitud de contexto soportada, lo que impide planificar tareas con documentos largos.
- No se documentan idiomas soportados; no hay garantia de rendimiento en castellano u otros idiomas distintos del ingles.
- La licencia del repositorio no esta declarada; antes de uso comercial es necesario verificar la licencia de los pesos originales de deepseek-ai y las condiciones de Ambarella Cooper.
- El despliegue esta acoplado a Cooper SDK/Foundry y a los SoC N1-655 y CV72; no se garantiza portabilidad fuera de ese stack.
- Los artefactos se distribuyen como ficheros .tar especificos por dispositivo, sin detallar precision de cuantizacion ni requisitos exactos de memoria.
- Repositorio con 47 descargas y 0 likes: validacion comunitaria practicamente inexistente; se recomienda verificar los pesos frente a los originales de deepseek-ai.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Ambarella/Deepseek-R1-Distill-Qwen
- Pesos originales 7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Pesos originales 1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf
- Cooper Shepherd: https://github.com/Ambarella-Inc/cooper-shepherd
- Artefacto N1-655 (7B): https://huggingface.co/Ambarella/Deepseek-R1-Distill-Qwen/blob/main/n1-655_deepseek_r1_distill_qwen_7B.tar
- Artefacto CV72 (1.5B): https://huggingface.co/Ambarella/Deepseek-R1-Distill-Qwen/blob/main/cv72_deepseek_r1_distill_qwen_1.5B.tar
