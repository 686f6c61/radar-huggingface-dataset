# fabiogreter/Qwen3.8-Flash-Next-lily-q4

## Resumen

Qwen3.8-Flash-Next-lily-q4 es una cuantizacion de 4 bits del modelo Qwen/Qwen3.8-Flash-Next realizada por el desarrollador fabiogreter, empaquetada en el formato propietario `qwen4_exp-affine-v1` que consume selvadi, un servidor de inferencia en Metal para Apple Silicon. El modelo mantiene la arquitectura original: un transformer hibrido de 48 capas con atencion completa cada cuarta capa alternada con gated delta net, 512 expertos con 10 activos por token, atencion GQA con 24 cabezas de consulta sobre 2 de clave-valor y un vocabulario de 248 320 tokens.

La cuantizacion es afin por modulo y no uniforme: expertos, atencion y embeddings a 4 bits con grupo de 64, tablas de embedding n-gram a 4 bits con grupo de 32, y un conjunto reducido de modulos criticos (gates MoE, mezclas de hiperconexion, proyecciones del indexador de atencion dispersa) a 8 bits. La torre de vision se conserva en bf16 sin cuantizar (0,9 GB) y la cabeza de prediccion multi-token se conserva cuantizada para habilitar decodificacion especulativa.

Su relevancia es acotada pero concreta: es una de las pocas conversiones publicas que permite ejecutar un modelo de aproximadamente 512 expertos con imagenes y decodificacion especulativa en un solo Mac con 128 GB de memoria unificada, a cambio de quedar atado a un unico runtime no portable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 48 capas, atencion completa cada cuarta capa y gated delta net en las intermedias; MoE con 512 expertos y 10 activos por token; GQA 24 cabezas Q / 2 cabezas KV; hidden size 2560; embedding n-gram aprendido (16 tablas hash, 320 001 536 filas) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; tamano en disco 98 GiB en 56 archivos safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 262 144 posiciones en arquitectura; el servidor se documenta con `--max-seq 131072` y benchmarks hasta 64K |
| Tipos de cuantizacion | Afin de 4 y 8 bits; pesos 4-bit grupo 64, tablas n-gram 4-bit grupo 32, torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors en formato `qwen4_exp-affine-v1` (no portable: solo carga en selvadi) |

## Arquitectura y entrenamiento

La arquitectura es heredada sin cambios del modelo base Qwen/Qwen3.8-Flash-Next. Se trata de un transformer hibrido que combina capas de atencion completa cada cuarta capa con gated delta net en las tres capas restantes, lo que sugiere un diseno orientado a reducir el coste de atencion en contextos largos. El componente MoE tiene 512 expertos con 10 activos por token, una configuracion muy dispersa. La atencion usa 24 cabezas de consulta sobre 2 cabezas de clave-valor con un hidden size de 2560, y la ventana alcanza 262 144 posiciones. Ademas, el modelo incorpora 16 tablas hash de embedding n-gram aprendido con 320 001 536 filas totales, una innovacion poco comun que condiciona tanto la cuantizacion (grupo de 32) como la memoria (32 GB leidos a traves de la cache de paginas).

El entrenamiento no se documenta en la informacion disponible, por lo que no se conoce el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Esta ficha describe la cuantizacion, no el entrenamiento del modelo base.

La innovacion tecnica de esta publicacion es la cuantizacion selectiva: los modulos cuyo redondeo a 4 bits mueve mediblemente la salida se mantienen a 8 bits (gates MoE, gate del experto compartido, mezclas de entrada de hiperconexion, block inject, proyecciones de clave y valor n-gram y la proyeccion del indexador de atencion). La cabeza de prediccion multi-token se conserva y cuantiza para permitir decodificacion especulativa en el runtime. El autor ofrece tambien una variante XL que mantiene atencion, experto compartido, LM head y embedding a 8 bits, con un coste del 2 al 5 % de velocidad de decodificacion con especulacion y del 15 % sin ella.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de hasta 131 072 tokens en la configuracion del servidor.
- Procesamiento de vision: acepta imagenes PNG y JPEG codificadas como data URIs base64, con reescalado a un maximo de 2 megapixeles.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token incluida en el checkpoint, con una tasa de aceptacion de borradores del 63 % en el conjunto de pruebas del autor.
- API compatible con OpenAI (chat completions y completions) expuesta por el servidor selvadi en `127.0.0.1:8000`.
- Batching de hasta cuatro peticiones concurrentes en decodificacion (las peticiones en lote decodifican sin borradores).
- Gestion de sesiones con cache en disco opcional y descarga del modelo por inactividad, segun la documentacion del motor.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no documentadas de forma explicita en la informacion disponible, aunque el autor menciona que la variante XL mejora la fiabilidad en turnos largos de agente.

## Casos de uso

- Asistente local sobre documentacion tecnica: con 64K de contexto y prefill de 2205 tokens/s, el modelo puede cargar manuales completos o repositorios de documentacion y responder preguntas citando fragmentos, todo en un unico Mac sin conexion a servicios externos.
- Revision de capturas y diagramas de arquitectura junto con codigo: la torre de vision en bf16 permite adjuntar imagenes PNG o JPEG en peticiones de chat y pedir analisis conjuntos de imagen y texto, por ejemplo para revisar diagramas de arquitectura o capturas de error.
- Agente de codigo con contexto de repositorio: los 248 320 tokens de vocabulario y la ventana de 131K cubren archivos grandes y varios ficheros por sesion; el formato OpenAI facilita integrarlo en herramientas de edicion asistida.
- Generacion de texto de larga duracion en local: con 87 tokens/s de decodificacion y 103 con dos borradores en M5 Max, es viable generar articulos, informes o resumenes extensos sin coste por token.
- Prototipado y evaluacion de arquitecturas MoE dispersas: el checkpoint permite estudiar el comportamiento de 512 expertos con 10 activos por token en hardware de consumo de gama alta, con datos de velocidad reproducibles.
- Procesamiento por lotes de hasta cuatro peticiones concurrentes: el servidor admite batching de cuatro peticiones, lo que pasa a ser util para tareas de clasificacion, extraccion o resumen repetitivas ejecutadas en local.
- Investigacion sobre decodificacion especulativa: el checkpoint incorpora la cabeza MTP cuantizada y el conjunto de borradores, lo que permite medir tasas de aceptacion y ganancias de velocidad sobre texto real, como en los benchmarks publicados.

## Benchmarks y rendimiento

El autor publica datos de velocidad medidos sobre una M5 Max con GPU de 40 nucleos y 128 GB de memoria unificada, a traves de la API HTTP, con prompts de documentacion y codigo reales, 256 tokens voraces por ejecucion y medianas de tres repeticiones (fecha 2026-10-07).

| Contexto | Prefill (tok/s) | Decode (tok/s) | Decode con 2 borradores (tok/s) |
|---:|---:|---:|---:|
| 4K | 2 158 | 87 | 103 |
| 16K | 2 208 | 82 | 100 |
| 32K | 2 240 | 85 | 99 |
| 64K | 2 205 | 79 | 99 |

Comparacion en la misma maquina y con los mismos prompts contra el fork de llama.cpp de Unsloth con cuantizacion UD-IQ4_XS y su borrador MTP (medido el 2026-09-17): prefill de 887 a 550 tokens/s y decodificacion de 52 a 27 tokens/s en el mismo rango de contexto.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 128 GB en la configuracion por defecto; el servidor mantiene alrededor de 73 GB de pesos y scratch en memoria de GPU y lee los 32 GB de tablas n-gram a traves de la cache de paginas.
- Chips soportados: M5 o superior (Apple GPU family 10); el servidor se niega a arrancar en M1 a M4.
- Sistema operativo: macOS 26 o superior; el servidor ataca el modelo de comandos de Metal 4 y no compila en versiones anteriores.
- Disco: 106 GB libres minimos, mas espacio adicional si se habilita el tier en disco de la cache de sesiones.
- Formato incompatible con GPU convencionales: los pesos no son legibles por Transformers, vLLM, SGLang, MLX ni llama.cpp. No hay estimacion de VRAM para A100, H100 o RTX 4090 porque el checkpoint no puede cargarse en esos entornos.
- No cabe en GPUs de consumo al uso; requiere el hardware Apple Silicon descrito.
- Opciones de despliegue: exclusivamente el servidor selvadi (Rust, `cargo build --release --locked`), que expone endpoints compatibles con OpenAI.
- Latencia y throughput: 2158 a 2240 tokens/s de prefill y 79 a 87 tokens/s de decodificacion (hasta 103 con dos borradores) segun la tabla de benchmarks anterior, medidos en M5 Max con 40 nucleos de GPU.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Contexto | Formatos de runtime | Licencia | Portabilidad |
|---|---|---|---|---|---|
| fabiogreter/Qwen3.8-Flash-Next-lily-q4 | 4-bit afin (grupo 64 / 32) y 8-bit selectivo | 262 144 en arquitectura, 131 072 en el servidor | Solo selvadi (Metal/Apple Silicon) | qwen-community-1.0 | Nula fuera de selvadi |
| fabiogreter/Qwen3.8-Flash-Next-selvadi-q4-xl | 8-bit en atencion, experto compartido, LM head y embedding; 4-bit en el resto | Igual que la variante estandar | Solo selvadi | qwen-community-1.0 | Nula fuera de selvadi |
| Qwen/Qwen3.8-Flash-Next (modelo base en bf16) | Sin cuantizar | 262 144 | Transformers, vLLM, SGLang, MLX, llama.cpp y selvadi | qwen-community-1.0 | Total |
| Fork de llama.cpp de Unsloth con UD-IQ4_XS y borrador MTP | 4-bit (formato llama.cpp) | No disponible en la informacion | llama.cpp | Depende del modelo base | Alta |

No se dispone de datos de rendimiento de benchmarks de calidad para ninguno de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a formato, contexto y disponibilidad.

## Limitaciones y advertencias

- Los pesos solo cargan en selvadi: el diseno de tensores, los metadatos de cuantizacion y las tablas n-gram empaquetadas son especificos de su cargador. No hay soporte en Transformers, vLLM, SGLang, MLX ni llama.cpp.
- Requisitos de hardware muy restrictivos: M5 o superior con 128 GB de memoria unificada, macOS 26 o posterior y 106 GB de disco libre. No arranca en M1 a M4.
- La salida cuantizada no es bit-identica a la referencia bf16; los empates cercanos en el argmax pueden resolverse de forma distinta.
- En vision, las imagenes se limitan a PNG o JPEG como data URIs base64, escaladas a 2 megapixeles como maximo; no hay video ni descarga de URLs.
- El batching maximo es de cuatro peticiones concurrentes y las peticiones en lote decodifican sin decodificacion especulativa, con la perdida de velocidad correspondiente.
- Licencia qwen-community-1.0 (etiquetada como `other`): es necesario revisar sus terminos antes de cualquier uso comercial, especialmente en lo relativo a restricciones de servicio y atribucion.
- Idiomas soportados no declarados en la informacion disponible; no se puede garantizar cobertura multilingue sin verificacion propia.
- El recuento de parametros no esta verificado en el repositorio, de modo que el numero de parametros totales y activos no puede confirmarse a partir de los datos publicados.
- La comunidad es muy reducida (17 descargas y 2 likes en el momento de la consulta) y la cuantizacion es de un tercero, no del equipo de Qwen: conviene validar la calidad frente al modelo base antes de usarla en produccion.
- No hay benchmarks de calidad publicados que respalden el impacto de esta cuantizacion concreta en tareas de razonamiento o codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fabiogreter/Qwen3.8-Flash-Next-lily-q4
- Variante XL: https://huggingface.co/fabiogreter/Qwen3.8-Flash-Next-selvadi-q4-xl
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor selvadi: https://github.com/fabiogreter/selvadi
- Documento de rendimiento del motor: https://github.com/fabiogreter/selvadi/blob/main/docs/performance.md
- Licencia del checkpoint: https://huggingface.co/fabiogreter/Qwen3.8-Flash-Next-lily-q4/blob/main/LICENSE
