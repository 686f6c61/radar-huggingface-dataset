# Khoa1311/Artemis-31B-v1.2-heretic-IQ4_KSS-GGUF

## Resumen
Artemis-31B-v1.2-heretic-IQ4_KSS-GGUF es una cuantizacion de precision mixta en formato GGUF del modelo base coder3101/Artemis-31B-v1.2-heretic, publicada por el usuario Khoa1311. El paquete contiene 30.697.345.596 parametros empaquetados en 14.520,3 MiB distribuidos en 60 capas, con una tasa media de 3,89 bits por peso (rango de 3,30 a 4,01 bpw por capa) y una matriz de importancia (imatrix) generada por bartowski sobre la variante no heretica del modelo.

La ficha del autor identifica la arquitectura subyacente con la etiqueta gemma4, lo que situa el modelo en la familia Gemma de Google, aunque el empaquetado corresponde a un derivado de terceros. El sufijo heretic indica una variante sometida a un procedimiento de alineacion modificado que relaja las restricciones de rechazo, de ahi la etiqueta not-for-all-audiences.

El interes practico del repositorio es acotado: permite ejecutar un modelo de unos 30.700 millones de parametros en hardware de consumo gracias a la compresion a 3,89 bpw, pero solo sobre ik_llama.cpp, ya que emplea tipos de cuantizacion exclusivos de esa bifurcacion que no cargan en llama.cpp principal. El repositorio se creo el 26 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (tag gemma4), 60 capas; detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_KSS, precision mixta a 3,89 bpw de media (3,30-4,01 bpw por capa), con imatrix |
| Idiomas soportados | Ingles (tag en); no disponible para el resto |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (biblioteca ik_llama.cpp), 14.520,3 MiB; repositorio de 16,0 GB |

## Arquitectura y entrenamiento
El modelo deriva de coder3101/Artemis-31B-v1.2-heretic, un fine-tune de la familia Gemma 4 segun los metadatos declarados. La informacion disponible no detalla la arquitectura interna (dimension de atencion, tipo de atencion, mecanismo de RoPE, vocabulario ni preentrenamiento), ni el numero de tokens de entrenamiento, ni si se aplico RLHF, DPO u otra tecnica de alineacion. El origen "coder3101" sugiere una especializacion hacia codigo, aunque no hay documentacion que lo confirme.

La innovacion del repositorio reside en la receta de cuantizacion: un esquema de precision mixta por bloques diseñado para ik_llama.cpp, donde los primeros bloques (blk.3 a blk.7) reciben 3,30-3,70 bpw y las capas medias y profundas (blk.16 a blk.28) se asignan 3,89-4,01 bpw. La matriz de importancia empleada proviene del trabajo de bartowski sobre la variante no heretica, por lo que la calibracion no se adapta a los cambios introducidos en el proceso "heretic". Los tipos IQ4_KSS y asociados son privativos de ik_llama.cpp y provoca una incompatibilidad estricta con llama.cpp principal.

## Capacidades
- Generacion de texto conversacional en ingles, en formato multi-turno (tag conversational).
- Generacion de codigo y asistencia de programacion, coherente con la procedencia "coder3101" del modelo base.
- Razonamiento y resolucion de problemas de tipo general: no confirmado por la documentacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles acreditado; otros idiomas no disponibles.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Asistencia de programacion en local: el modelo se carga mediante ik_llama.cpp y responde a peticiones de autocompletado y explicacion de codigo, aprovechando su procedencia "coder3101" y su tamano de 30,7B en una sola tarjeta consumer grande o en dos medianas.
- Laboratorio de alineacion y seguridad: el sufijo "heretic" permite estudiar el comportamiento de un modelo con restricciones relajadas respecto al base no heretico, comparando respuestas entre ambos checkpoints en pruebas controladas y con filtros de contenido obligatorios.
- Evaluacion de cuantizacion: el repositorio sirve para medir la degradacion de perplejidad y calidad entre un checkpoint solo BPW (3,89 de media, con bloques a 3,30 bpw) y variantes Q4_K_M o Q5_K_M de la misma familia.
- Investigacion en inferencia de bajo presupuesto: con 14.520,3 MiB de pesos, encaja en estaciones de trabajo de 24 GB de VRAM con contexto moderado, ideal para reproducir experimentos academicos sin acceso a GPUs de datacenter.
- Procesamiento de codigo offline en entornos con requisitos de confidencialidad, desplegando el GGUF en un servidor interno aislado sin salida a Internet.
- Referencia para desarrolladores de cuantizacion: la receta por capas documentada en la ficha (de 3,30 a 4,01 bpw) sirve como ejemplo de asignacion de bits guiada por sensibilidad y matriz de importancia.
- Uso educativo en talleres de modelos abiertos, explicando el formato GGUF, la cuantizacion de precision mixta y la dependencia respecto a la bifurcacion de ik_llama.cpp frente a llama.cpp principal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 14.520,3 MiB solo en pesos (unos 14,2 GiB); con KV cache y overhead de ik_llama.cpp, se recomienda como minimo 18-24 GB para contextos cortos y 24-32 GB para contextos largos.
- GPU recomendadas: RTX 3090, RTX 4090 o L40S para contexto medio; A100/H100 si se busca contexto largo o mayor concurrencia.
- Compatibilidad consumer: si, en tarjetas de 24 GB o superior; no es viable en 16 GB ni en 12 GB sin offload a CPU.
- Opciones de despliegue: exclusivamente ik_llama.cpp (los tipos IQ4_KSS y el esquema de precision mixta no son compatibles con llama.cpp principal); no se declara soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-heretic-IQ4_KSS-GGUF (este) | 30,7B | No disponible | GGUF 3,89 bpw, IQ4_KSS, exclusivo ik_llama.cpp | Apache-2.0 | Hugging Face, 0 descargas, publicado 2026-12-26 |
| coder3101/Artemis-31B-v1.2-heretic (modelo base) | Base del anterior | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Cuantizaciones GGUF de llama.cpp (Q4_K_M) de modelos de ~30B | ~30B | Variable | GGUF estandar, compatible con llama.cpp | Segun el modelo base | Ampliamente disponibles |
| Alternativas de 30-34B de la familia Gemma de Google | ~31B | No disponible | safetensors, GGUF de terceros | No especificada para este derivado | Hugging Face |

La comparativa se limita a lo verificable: el punto fuerte de este repositorio es su tamano reducido (14,2 GiB de pesos), mientras que la contrapartida es la dependencia de ik_llama.cpp y la ausencia de documentacion sobre el modelo base.

## Limitaciones y advertencias
- Incompatibilidad con llama.cpp principal: la carga falla en el runtime estandar; solo funciona con ik_llama.cpp.
- La matriz de importancia se calculo sobre la variante no heretica, por lo que la asignacion de bits no esta calibrada especificamente para este checkpoint.
- Etiqueta not-for-all-audiences: el ajuste heretic altera el rechazo del modelo y puede generar contenido sensible; no debe desplegarse en aplicaciones publicas sin filtros y moderacion.
- Posible degradacion por cuantizacion: bloques a 3,30 bpw son agresivos para un modelo de 30,7B; se espera degradacion mayor en codigo y matematicas que en conversacion.
- Cobertura idiomatica limitada: solo ingles confirmado; no se garantiza calidad en castellano.
- Contexto, sesgos, riesgo de alucinacion y evaluaciones de seguridad: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 declarada por el cuantizador, pero no se documenta el regimen licencial del modelo base, por lo que la cadena de licencias deberia verificarse antes de un uso comercial.
- Repositorio sin traccion (0 descargas, 0 "likes") y con fecha de creacion coincidente con el dia de consulta: sin validacion comunitaria.
- Los metadatos del Hub no informan del campo idiomas, pese al tag en de la ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Khoa1311/Artemis-31B-v1.2-heretic-IQ4_KSS-GGUF
- Modelo base: https://huggingface.co/coder3101/Artemis-31B-v1.2-heretic
- Referencia a libreria: ik_llama.cpp (no se ha encontrado enlace directo en la informacion disponible)
- Matriz de importancia de bartowski: no se ha encontrado enlace en la informacion disponible
- Papers, blogs, demos y repositorios adicionales: no disponible
