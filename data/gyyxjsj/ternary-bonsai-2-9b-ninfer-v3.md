# GYyxjsj/Ternary-Bonsai-2-9B-NInfer-v3

## Resumen

Ternary-Bonsai-2-9B-NInfer-v3 es un artefacto de contenedor en formato `.ninfer` que empaqueta el modelo vision-lenguaje Bonsai 2 Ternary 9B de PrismML, con pesos de transformer ternarios (aproximadamente 2,16 bits por peso). Lo publica el usuario GYyxjsj como parte del proyecto NInfer-all, un motor de inferencia alternativo. No se ha reentrenado, destilado ni ajustado nada: es una conversion de formato del checkpoint original publicado en GGUF, pensada para que el port de 9B sea reproducible y verificable.

El modelo subyacente emplea una arquitectura hibrida de atencion: 32 capas de las cuales 8 son de atencion completa y 24 son de atencion lineal (GDN), con una capa de atencion completa cada cuatro. El modelo de lenguaje ronda los 8,95 mil millones de parametros y se acompana de una torre de vision de unos 0,46 mil millones, dando un total cercano a 9,4 mil millones. La ventana de contexto alcanza los 262.144 tokens y el vocabulario es de 248.320 entradas con embedding y cabeza LM no atados.

La relevancia de este artefacto es doble: por un lado demuestra que un modelo de 9B con pesos ternarios y capacidades multimodales puede ejecutarse en una GPU de consumo de 8 GB (validado en una RTX 5060 con CUDA 13.5); por otro, documenta con detalle el proceso de conversion y los requisitos exactos del runtime, incluyendo la rotacion Hadamard de 4096 puntos que el motor debe aplicar para no producir salida corrupta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), hibrida: 8 capas de atencion completa + 24 de atencion lineal (GDN) |
| Parametros totales | ~8,95 B (modelo de lenguaje) + ~0,46 B (torre de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria PQ2_0 (~2,16 bits/peso) para el LM; Q8_0 para MTP y torre de vision; mezcla q4/q5/q6/q8/bf16/fp32 en vision y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.ninfer` (NInfer artifact v3); origen GGUF |
| Tamano del repositorio | 3,0 GB |
| Tamano del artefacto | 2,95 GB (`bonsai2_9b_mtp_vision.ninfer`) |
| Capas | 32 (8 atencion completa, 24 atencion lineal) |
| Hidden size | 4096 |
| Intermediate size | 12288 |
| Cabezas de atencion | 16 query / 4 KV, head_dim 256 |
| Cabezas de atencion lineal | 16 key x 128, 32 value x 128, kernel de convolucion 4 |
| RoPE | theta 1e7, partial_rotary_factor 0,25 (64 de 256 dims), mrope_section [11, 11, 10] |
| Vocabulario | 248.320 (embedding y LM head no atados) |
| RMSNorm eps | 1e-6 |
| Componentes del contenedor | text, mtp (capa draft), vision |
| Modelo base | prism-ml/Ternary-Bonsai-2-9B |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con atencion lineal y completa intercaladas: de las 32 capas, 24 usan atencion lineal con estado (GDN, con cabezas key de 16x128 y value de 32x128 y kernel de convolucion 4) y 8 usan atencion completa, insertandose una completa cada cuatro capas. Emplea RoPE con rotacion parcial (solo 64 de las 256 dimensiones por cabeza), theta de 1e7 y seccion mrope [11, 11, 10], lo que sugiere soporte de posiciones multidimensionales para vision. El vocabulario de 248.320 entradas con embedding y cabeza LM separados es coherente con la familia Qwen3.5.

El entrenamiento original corresponde a PrismML y no se detalla en la informacion disponible: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si documenta el artefacto es el proceso de conversion: el convertidor `ninfer-v3` con receta `bonsai2_9b_ternary` importa los pesos ternarios del GGUF como `t2_g128_fp16` (162 tensores), importa la capa MTP como `gguf_q8_0` (5 tensores), cuantiza la torre de vision con `grouped_absmax` en varios formatos (q4_g64, q5_g64, q6_g64, q8_g32 y bf16) y hace `cast_direct` a fp32 de 48 tensores (normas, `ssm_a` y la ruta de estado de atencion lineal). Los pesos ternarios se agrupan de 128 en 128 con una escala fp16 por grupo y se almacenan en dos planos (codigos de 2 bits primero, escalas despues). Ademas, los pesos se guardan rotados con `W · diag(s) · H` en bloques de 4096 puntos, y el runtime aplica la transformacion equivalente a las activaciones.

La innovacion tecnica mas destacable es el uso de una capa MTP (multi-token prediction) como draft layer empaquetada dentro del mismo fichero PQ2_0-MTP, que permite decodificacion especulativa. El artefacto tambien incluye la torre de vision en el mismo contenedor, algo poco habitual en publicaciones de cuantizacion ternaria.

## Capacidades

- Generacion de texto y razonamiento basico, validado con prompts de aritmetica, traduccion y completado de codigo.
- Razonamiento matematico elemental: el ejemplo de validacion resuelve correctamente un problema de velocidad media (60 km en 1,5 h = 40 km/h).
- Generacion de codigo: completa funciones recursivas (fibonacci) de forma correcta.
- Vision y comprension image-text-to-text: el pipeline declarado es `image-text-to-text` e incluye una torre de vision de 0,46 B en Q8_0.
- Decodificacion especulativa mediante la capa MTP draft incluida en el contenedor.
- Traduccion entre idiomas (validado con traduccion ingles-frances).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en GPU de consumo: el artefacto esta validado en una RTX 5060 de 8 GB con CUDA 13.5, lo que permite desplegar un modelo de 9B multimodal en equipos de gama media sin GPU de datacenter. Es adecuado para prototipado local y demostraciones.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir informes, expedientes o bases de codigo completas en una sola pasada y responder preguntas sobre ellos, gracias a la ventana extendida y a la atencion lineal que reduce el coste de memoria en secuencias largas.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, sirve para tareas de captioning, extraccion de informacion de capturas o clasificacion de imagenes acompanadas de instrucciones en lenguaje natural.
- Asistente de codigo local: la validacion muestra completado correcto de funciones; con la capa MTP para decodificacion especulativa, puede integrarse en editores o pipelines de CI/CD para sugerencias y revisiones en entornos sin conexion.
- Traduccion y asistencia multilingue: el ejemplo de validacion confirma traduccion funcional; util para preprocesar contenido en aplicaciones de documentacion o atencion al cliente.
- Reproduccion y auditoria de cuantizacion ternaria: el contenedor incluye un fichero de conversion de 317 KB con procedencia, metodos y fuentes por tensor, lo que lo hace adecuado para investigadores que quieran verificar o replicar el proceso de cuantizacion a 2 bits.
- Despliegue en entornos con restricciones de almacenamiento: el artefacto ocupa 2,95 GB, lo que facilita su distribucion en dispositivos con disco limitado frente a checkpoints en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es cualitativa, con `temperature=0`, sobre este fichero exacto:

| Prompt | Salida |
|---|---|
| `The capital of France is` | ` Paris.` |
| `1 2 3 4 5` | ` 6 7 8 9 10 11` |
| `Water boils at` | ` 100°C at 1 atm.` |
| `If a train travels 60 km in 1.5 hours, its average speed in km/h is` | ` 40.` |
| `Translate 'good morning' into French:` | ` 'bonjour'` |
| `def fibonacci(n): … return` | ` fibonacci(n - 1) + fibonacci(n - 2)` |

No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB de pesos (artefacto de 2,95 GB) mas overhead de runtime y cache KV; el autor indica un minimo practico de 8 GB de GPU NVIDIA.
- GPU recomendadas: RTX 5060 (8 GB, sm_120) validada por el autor con CUDA 13.5; cualquier GPU NVIDIA con 8 GB o mas deberia ser suficiente. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en RTX 5060 de 8 GB.
- Opciones de despliegue: exclusivamente el motor NInfer-all, en la rama `bonsai9b-hadamard-block` del repositorio `GYyxjsj/ninfer-all` (basada en `iamwavecut/ninfer-all` @ `b38f001`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno obligatorias: `NINFER_HADAMARD_BLOCK=4096` (sin ella la salida es corrupta) y `NINFER_FORCE_KV_HEADS=4` (distingue la geometria 16 Q / 4 KV del modelo de 27B).
- Comando de ejemplo: `NINFER_FORCE_KV_HEADS=4 NINFER_HADAMARD_BLOCK=4096 ./ninfer-serve bonsai2_9b_mtp_vision.ninfer --host 127.0.0.1 --port 8080 --device-profile off --spec none --host-cache-mib 1024`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento cuantitativos para comparar. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos de ~9B con cuantizacion agresiva o multimodal):

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B (este artefacto) | ~9,4 B (LM + vision) | 262.144 | Ternaria ~2,16 bits/peso | Apache-2.0 | NInfer-all |
| prism-ml/Ternary-Bonsai-2-9B (original) | ~9,4 B | 262.144 | Ternaria PQ2_0 | Apache-2.0 | GGUF (llama.cpp y afines) |
| Qwen/Qwen3.5-9B (arquitectura base) | ~9 B | no disponible | bf16/fp16 original | Apache-2.0 | Multiples |
| Modelos densos de 9B en Q4_K_M | ~9 B | variable | ~4,5 bits/peso | variable | llama.cpp |

La ventaja principal del artefacto es el tamano reducido (2,95 GB) frente a un checkpoint en bf16 (~18 GB) y su validacion en 8 GB de VRAM. La desventaja es la dependencia de un motor especifico y de una rama concreta del repositorio, ademas de la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Dependencia estricta del runtime: requiere la rama `bonsai9b-hadamard-block` de NInfer-all; el motor estandar en `b38f001` carga el fichero pero produce salida corrupta por usar una rotacion Hadamard de 1024 puntos en lugar de 4096.
- La variable `NINFER_HADAMARD_BLOCK=4096` es obligatoria y no puede inferirse del fichero: el campo `metadata` del contenedor esta vacio, por lo que omitirla devuelve la base de 1024 puntos y corrompe la salida.
- `NINFER_FORCE_KV_HEADS=4` tambien es necesario para distinguir la geometria de este modelo de la del 27B.
- Riesgo de alucinacion: no evaluado; la validacion se limita a seis prompts simples con `temperature=0`, sin pruebas de robustez ni de factualidad en dominios abiertos.
- Sesgos conocidos: no documentados. Al derivar de Qwen3.5-9B, puede heredar los sesgos del modelo base, pero no hay analisis disponible.
- Idiomas soportados: no especificados; la unica evidencia es una traduccion ingles-frances correcta.
- Capacidades de tool calling, agentes y modo thinking: no confirmadas en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del checkpoint de PrismML, ambos tambien Apache-2.0 segun la model card.
- El artefacto no ha sido reentrenado ni ajustado; cualquier limitacion del modelo original se mantiene intacta.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.
- El SHA256 del fichero esta documentado (`f1a3eef9c4bc18b0cec22300439ef82d2f8d30fd5a9043c23bdb0b9da016123f`), lo que permite verificar la integridad de la descarga.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/GYyxjsj/Ternary-Bonsai-2-9B-NInfer-v3
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B
- Pesos GGUF de origen: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Arquitectura base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del motor NInfer-all (rama del port): https://github.com/GYyxjsj/ninfer-all/tree/bonsai9b-hadamard-block
- Repositorio upstream del motor: https://github.com/iamwavecut/ninfer-all
