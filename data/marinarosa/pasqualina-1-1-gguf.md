# marinarosa/pasqualina-1.1-GGUF

## Resumen

Pasqualina 1.1 GGUF es la distribucion cuantizada en formato GGUF del modelo Pasqualina 1.1, un especialista de 1.080.632.832 parametros (~1,08 B) desarrollado por marinarosa para edicion minima de texto en ingles americano orientada a escritores brasileños que redactan en ingles. No es un asistente conversacional general: su tarea concreta es corregir calcos gramaticales del portugues de Brasil al ingles estadounidense, tanto en frases sueltas como en parrafos de dos a cinco frases, aplicando el menor numero posible de cambios y copiando literalmente las frases ya correctas.

El modelo se basa en una arquitectura `LlamaForCausalLM` derivada de `openbmb/MiniCPM5-1B-Base` y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial. El repositorio GGUF, publicado el 27 de diciembre de 2026 y actualizado el 28 de diciembre de 2026, ocupa 4,8 GB e incluye cuatro variantes cuantizadas (F16, Q8_0, Q5_K_M y Q4_K_M) verificadas frente a la referencia F16 sobre un conjunto de evaluacion congelado de 1.805 elementos. Su relevancia actual reside en que ofrece calidad de edicion medible en un paquete de menos de 1,2 GB que se ejecuta en CPU con `llama.cpp`, sin necesidad de GPU de datacenter.

Los metadatos del Hub indican 1.080 descargas y 0 likes, y una ventana de contexto no declarada en la model card, aunque el ejemplo de uso de la propia tarjeta instancia el modelo con `n_ctx=1024`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only), derivada de openbmb/MiniCPM5-1B-Base |
| Parametros totales | 1.080.632.832 (~1,08 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo oficial usa n_ctx=1024 |
| Tipos de cuantizacion | F16 (2.166,5 MB), Q8_0 (1.153,5 MB), Q5_K_M (786,9 MB), Q4_K_M (688,1 MB) |
| Idiomas soportados | Ingles (en) y portugues (pt), con enfasis en portugues de Brasil a ingles americano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y llama-cpp-python) |
| Tamano del repositorio | 4,8 GB |
| Tarea principal | Edicion minima de texto / correccion gramatical (GEC) y de calcos |
| Temperatura recomendada | 0.0 con repeat_penalty=1.0 |
| Modelo base | marinarosa/pasqualina-1.1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo `LlamaForCausalLM` de aproximadamente 1,08 B de parametros, construido sobre `openbmb/MiniCPM5-1B-Base`. El modelo no incorpora mecanismos MoE, decodificacion especulativa ni atencion lineal segun la informacion disponible: es un decoder-only convencional especializado por fine-tuning. La distribucion publicada en este repositorio es una conversion a GGUF realizada con `llama.cpp` (build b13729), empleando `convert_hf_to_gguf.py` y `llama-quantize`, sin reentrenamiento adicional en la fase de cuantizacion.

Segun la model card, el fine-tuned se llevo a cabo sobre conjuntos de datos estrictamente permisivos para uso comercial y con profesores y criticos sinteticos. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, y no se mencionan fases de RLHF o DPO en esta version; si se indica que la version posterior Pasqualina 1.2 introduce Pedagogical RL, Surprisal-Gated SFT y Off-Policy Weight Grafting, lo que sugiere que 1.1 no los incluye. El comportamiento de "edicion minima" se refuerza mediante un prompt de sistema especifico y, en produccion, mediante guardas deterministas de latencia cero descritas en el repositorio de GitHub (`src/pasqualina/guards.py`), que cubren normalizacion de MAYUSCULAS a nivel de frase, enmascarado de codigo en linea, URL, correo electronico y `@handle`, preservacion de digitos y eliminacion de etiquetas de rol.

## Capacidades

- Edicion minima de frases en ingles americano: corrige gramatica e idiomatismo con el minimo numero de cambios y devuelve el texto intacto si no requiere modificaciones.
- Edicion de parrafos de 2 a 5 frases, con preservacion del 98,39 % de frases ya limpias y del 100 % en frases hermanas sin errores.
- Correccion de calcos del portugues de Brasil al ingles estadounidense (por ejemplo, "until Friday" por "by Friday").
- Preservacion de fragmentos tecnicos mediante guardas externas: codigo en linea, URL, correos, menciones y digitos.
- Deteccion conservadora de texto ya correcto, orientada a minimizar falsos positivos.
- Generacion de texto autoregresiva en modalidad conversacional (`system:` / `user:`), con etiquetas de fin de turno como `</s>` y `<|im_end|>`.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta disenado como agente.
- Capacidad multimodal (vision, audio): no disponible.

## Casos de uso

- Reescritura de correos profesionales de equipos brasileños hacia clientes angloparlantes: el modelo convierte construcciones como "I intend to deliver the report until Friday" en "by Friday" conservando el resto del parrafo literal, gracias a su modo de edicion minima y a la preservacion del 98,39 % de frases limpias.
- Revision previa al commit en documentacion tecnica bilingue: se integra como paso de preprocesado o de CI que edita parrafos README escritos originalmente en portugues de Brasil y traducidos de forma literal, con las guardas de `guards.py` protegiendo bloques de codigo, URL y correos.
- Localizacion de contenido de marketing y soporte: aplica correcciones de calcos con la misma salvedad de no tocar frases ya naturales, reduciendo el riesgo de reescrituras innecesarias que alteren la voz de marca.
- Despliegue en portatil o estacion de trabajo sin GPU: la cuantizacion Q5_K_M de 786,9 MB permite inferencia en CPU con `llama-cpp-python`, viable para editores que procesan lotes de cientos de frases sin infraestructura dedicada.
- Filtro de calidad en tuberias de anotacion humana: el modelo actua como primera pasada antes de la revision de un editor, y sus falsos positivos sobre texto correcto son medibles (10,67 % en parrafos limpios AmE con Q8_0 y Q5_K_M).
- Sistema de correccion de correos academicos para investigadores brasileños que publican en ingles: los datos de evaluacion por categoria (18 categorias, peor categoria 72,53 F0.5) permiten anticipar el comportamiento en construcciones tipicas de articulos cientificos.
- Generacion de pares de datos de entrenamiento para modelos GEC: usando el prompt de sistema y temperatura 0.0 se obtienen ediciones deterministas reutilizables como etiquetas de referencia en conjuntos sinteticos.

## Benchmarks y rendimiento

La model card publica la evaluacion de las cuantizaciones GGUF frente a la referencia F16 sobre el conjunto congelado Eval Suite v2, en sus 8 particiones y 1.805 elementos, con temperatura 0.0 y repeat_penalty 1.0, envueltas en `guard_edit_v2`.

| Metrica | F16 | Q8_0 | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|
| Paridad total (1.805 elementos) | 100,00 % (ref.) | 97,01 % | 88,86 % | 83,88 % |
| Paridad sin CoEdit (1.320) | 100,00 % | 99,55 % | 96,82 % | 95,08 % |
| PT-BR Sent F0.5 | 86,33 | 86,98 | 87,43 | 86,31 |
| PT-BR Para F0.5 (preservacion) | 88,85 (98,39 %) | 88,85 (98,39 %) | 89,31 (98,39 %) | 88,52 (98,39 %) |
| Hard-Neg Sent / Para FPR | 2,86 % / 0,00 % | 2,86 % / 0,00 % | 4,29 % / 0,00 % | 2,86 % / 0,00 % |
| CoEdit F0.5 | 40,84 | 40,56 | 40,43 | 37,52 |

Resultados adicionales de la referencia FP16 publicados en la model card del modelo base (`marinarosa/pasqualina-1.1`):

| Metrica | FP16 |
|---|---:|
| PT-BR a EN, frases (n=450, 18 categorias) | 86,30 F0.5 (+12,28 frente a v1.0) |
| Macro promedio (18 categorias) | 86,53 |
| Peor categoria | 72,53 (frente a 24,69 en v1.0) |
| PT-BR a EN, parrafos dr 2 a 5 frases (n=90) | 88,75 F0.5 (+8,10 frente a v1.0) |
| Hard-Negative Paragraph FPR (n=25) | 0,00 % (0/25, frente a 12,00 % en v1.0) |
| Hard-Negative Sentence FPR (n=70) | 4,29 % (3/70) |
| Clean AmE Paragraph FPR (n=150) | 13,33 % |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 2,2 GB en F16; 1,15 GB en Q8_0; 0,79 GB en Q5_K_M; 0,69 GB en Q4_K_M. Con `n_ctx=1024` el estado KV es pequeno, del orden de decenas de MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM, como GTX 1650, RTX 3050 o superiores. Las cuantizaciones de 4 y 5 bits caben con holgura en una RTX 4060 de 8 GB y dejan espacio para batching.
- Cabe en GPU consumer: si, sobradamente; tambien en CPU exclusiva, escenario para el que esta optimizado el export GGUF.
- Opciones de despliegue: `llama.cpp` (binario o servidor), `llama-cpp-python` (ejemplo oficial), Ollama mediante importacion de GGUF, y endpoints compatibles con la API de texto generativo (el repositorio esta marcado como `endpoints_compatible`). vLLM y TGI no aparecen como soportados de forma nativa para este formato en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card destaca guardas de "latencia cero" (deterministas, sin coste de inferencia) pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina 1.1 GGUF (Q5_K_M) | 1,08 B | No disponible (ejemplo con n_ctx=1024) | Edicion minima EN, calcos PT-BR | Apache-2.0 | GGUF en HF |
| Pasqualina 1.2 (sucesor) | No disponible | No disponible | Edicion minima EN con Pedagogical RL, Surprisal-Gated SFT y Off-Policy Weight Grafting | No disponible en la informacion | HF y GGUF |
| openbmb/MiniCPM5-1B-Base | ~1 B | No disponible | Modelo base general, sin especializar en GEC | Apache-2.0 | Modelo base en HF |
| Pasqualina 1.0 | No disponible | No disponible | Version anterior de edicion minima PT-BR a EN | No disponible | Referenciado como base de comparacion |

No se dispone de datos de benchmarks de otros modelos GEC comparables en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a las metricas publicadas frente a la propia version 1.0 y a la referencia F16.

## Limitaciones y advertencias

- Sesgo de dominio: esta especializado en calcos del portugues de Brasil hacia ingles americano; su comportamiento en otras combinaciones linguisticas o en inglés britanico no esta evaluado.
- Riesgo de alucinacion contenido pero no nulo: sobre parrafos limpios en ingles americano el FPR es del 10,67 % con Q8_0 y Q5_K_M, y del 13,33 % en FP16, es decir, introduce cambios innecesarios en parte del texto correcto.
- Configuracion obligatoria: con el `repeat_penalty` por defecto de `llama.cpp` (1.1) el modelo reescribe texto limpio; la model card exige repeat_penalty 1.0 y temperatura 0.0.
- Cuantizacion: Q4_K_M pierde 3,3 puntos de F0.5 en parrafos CoEdit largos frente a la referencia; se recomienda Q8_0 o Q5_K_M para produccion.
- Longitud de contexto: no se declara oficialmente; el ejemplo oficial usa 1024 tokens, adecuado para frases y parrafos de 2 a 5 frases pero no para documentos extensos sin troceado previo.
- Dependencia de guardas externas: la preservacion de codigo, URL, correos, menciones y digitos no es una capacidad nativa garantizada, sino que depende de `guards.py` en el repositorio de GitHub.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar las atribuciones indicadas en `ATTRIBUTIONS.md` del proyecto.
- Soporte nativo de tool calling y agentes: no disponible; no debe integrarse en flujos que requieran llamadas a funciones.
- Versionado: la model card advierte de que existe una version 1.2 con mejoras de entrenamiento; evaluar si 1.1 sigue siendo adecuada para despliegues nuevos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/marinarosa/pasqualina-1.1-GGUF
- Modelo base: https://huggingface.co/marinarosa/pasqualina-1.1
- Version posterior: https://huggingface.co/marinarosa/pasqualina-1.2
- GGUF de la version posterior: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Modelo fundacional: openbmb/MiniCPM5-1B-Base
- Repositorio de codigo y guardas: https://github.com/amphetamarina/pasqualina-1/blob/main/src/pasqualina/guards.py
- Archivo de atribuciones: https://github.com/amphetamarina/pasqualina-1/blob/main/ATTRIBUTIONS.md
