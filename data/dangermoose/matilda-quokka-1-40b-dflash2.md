# dangermoose/Matilda-Quokka-1-40B-DFlash2

## Resumen

Matilda-Quokka-1-40B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa DFlash 2, publicado por el usuario dangermoose en Hugging Face. No es un modelo conversacional por sí mismo: su función es acelerar la inferencia de un modelo objetivo de 40B, en concreto Maincode/Matilda-Quokka-1-40B servido a 5,0 bpw en EXL3 sobre NVIDIA HyperFlare, prediciendo bloques de tokens candidatos que el modelo grande verifica en paralelo.

El modelo tiene 1.924.404.480 parámetros en BF16 (3,58 GiB en un repositorio de 7,7 GB) y emplea DFlash 2 con block_size=8: un token ancla más 7 tokens de borrador paralelos, de modo que cada paso de verificación del objetivo puede emitir entre 1 y 8 tokens. Se entrenó a parámetros completos (81/81 tensores descongelados) sobre trayectorias generadas on-policy a partir del modelo objetivo, con datos de los conjuntos Nemotron-Cascade-2-SFT, Nemotron-Cascade-2-RL y Nemotron-Post-Training-Dataset-v2.

Su relevancia es práctica: según la información del autor, multiplica por entre 1,9x y 4,1x el rendimiento de decodificación del objetivo en configuraciones TP1, TP2 y TP4, manteniendo verificación sin pérdida (topK_KL p50 de 1,54×10⁻⁵) y conservando intacta la capacidad de visión. La licencia Apache 2.0 permite uso comercial, pero su utilidad está condicionada a disponer de la pila de servicio HyperFlare/EXL3 que soporta este protocolo de decodificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 5 capas con ventana deslizante, condicionado a estados ocultos del modelo objetivo (DFlash 2) |
| Parámetros totales | 1.924.404.480 (1,924B) en BF16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones (max_position_embeddings); sliding_window=2048 |
| Tipos de cuantización | BF16 en el repositorio; el modelo objetivo se sirve a 5,0 bpw EXL3 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Detalles arquitectónicos adicionales de la model card: hidden_size=5120, intermediate_size=17408, GQA con 32 cabezas de consulta y 8 de clave/valor, head_dim=128, rope_theta=10.000.000, conv_group_size=16 y conv_kernel_size=2.

## Arquitectura y entrenamiento

DFlash 2 sustituye el bucle autorregresivo de borrador por una única pasada paralela de difusión con bloques enmascarados. En cada paso especulativo, el modelo recibe un bloque de 8 tokens formado por el token ancla comprometido seguido de 7 tokens [MASK] (mask_token_id=248070) y predice los 7 tokens futuros de una sola vez; el modelo objetivo de 40B verifica las 8 posiciones en paralelo y emite entre 1 token (ningún borrador aceptado) y 8 (los 7 borradores más un token bonus del objetivo).

El condicionamiento se realiza tomando los estados ocultos posteriores al bloque de cinco capas del modelo objetivo en las capas (indexación desde cero) [5, 19, 33, 79, 93], que abarcan los dos lados de la frontera de unión model.relay en FP32 de la arquitectura Quokka de 96 capas. Cada estado tiene 5.120 dimensiones, se concatenan en un vector de 25.600 dimensiones, se proyectan a 5.120 mediante fc + hidden_norm y se inyectan como KV de contexto en el transformador bidireccional de 5 capas del borrador. Sobre el bloque de 8 tokens se aplican convoluciones dinámicas agrupadas (profundidad, kernel 2, grupo 16) en cada subcapa de atención y MLP para que las posiciones enmascaradas coordinen localmente sin recursión secuencial.

La proyección final reutiliza la cabeza LM del propio modelo objetivo (vocabulario válido de 248.077 tokens, rellenado a 248.320) para generar logits unarios por posición, y un candidate_selector bilineal de rango 256 (con predecessor_codebook, successor_codebook y hidden_projection) puntúa las transiciones de token sobre la lista corta top-16 (selector_top_k=16) para emitir la cadena de 7 tokens sujeta a verificación sin pérdida.

El entrenamiento fue a parámetros completos: 81 de 81 tensores descongelados y entrenados, sin capas congeladas del donante. Las trayectorias se generaron on-policy directamente desde el objetivo servido a 5,0 bpw EXL3 (T=1,0, top_p=1,0, vocabulario completo de 248.077 tokens, muestreo Gumbel Philox determinista por posición, min_len=128, max_new=2048, EOS en {248044, 248046}, visión activada) sobre un corpus de indicaciones público deduplicado de seis grupos, con plantillas de pensamiento y de chat al 50% y separación estricta de entrenamiento, desarrollo y prueba. Los bancos usados fueron nvidia/Nemotron-Cascade-2-SFT-Data (chat, agente conversacional, seguimiento de instrucciones, matemáticas, ciencia, SWE, agente de terminal y prompts de 16k–64k), nvidia/Nemotron-Cascade-2-RL-data (IF-RL, MOPD, SWE-RL, RL multidominio) y nvidia/Nemotron-Post-Training-Dataset-v2 (v2_chat, v2_code, v2_math, v2_stem). El banco sellado de la pasada A retuvo 157.632.350 tokens en 111.566 trayectorias (152.303.357 de entrenamiento corto en 107.711 trayectorias, 1.548 de entrenamiento largo de 16k–64k, 2.274 de desarrollo corto y 33 de desarrollo largo), excluyendo 2.760 indicaciones de prueba.

## Capacidades

- Generación de borradores especulativos en bloques de hasta 7 tokens candidatos por paso de verificación, con hasta 8 tokens emitidos por el objetivo.
- Verificación sin pérdida: según el autor, 0 errores de verificación especulativa y topK_KL p50 de 1,54×10⁻⁵ en 568 posiciones de prefijo coincidentes frente a la decodificación no especulativa M=1.
- Condicionamiento multivía sobre los estados ocultos del objetivo en cinco capas, lo que permite adaptarse a cabeceras y estilos concretos del modelo servido.
- Compatibilidad con rebanadas de visión: el autor informa de 4/4 Vision Gate PASS en TP1, TP2 y TP4 (la visión permanece intacta con visión activada).
- Soporte de plantillas de pensamiento y de chat directo (50/50 en el corpus de entrenamiento).
- Generación de texto (pipeline text-generation), aunque la inferencia está marcada como no soportada de forma directa por el Hub (inference: false).
- Selección de cadena de tokens mediante un selector bilineal entrenado, en lugar de una decodificación autorregresiva clásica.
- No es un modelo generalista: no se documentan capacidades de tool calling, agentes o razonamiento autónomo propias más allá de las que hereda el objetivo al que acompaña.

## Casos de uso

- Aceleración de decodificación de un modelo de 40B en producción: desplegando Matilda-Quokka-1-40B-DFlash2 como borrador junto a Maincode/Matilda-Quokka-1-40B a 5,0 bpw EXL3 en HyperFlare, el escenario de código a C=1 y T=0 pasa de 44,9 tok/s a 177,3 tok/s en TP1 (3,95x) y de 104,4 a 431,5 tok/s en TP4 (4,13x). Es adecuado cuando la latencia perceptible por token es crítica.
- Servicio de chat conversacional con contexto largo: con hasta 262.144 posiciones y sliding_window=2048, el borrador puede actuar sobre sesiones de larga duración; en el escenario agéntico de 200k+8k con C=1 en TP4 se miden 278,8 tok/s (código) y 159,1 tok/s (prosa) con 2,48 s de TTFT.
- Generación de código en asistentes de desarrollo: el patrón de decodificación especulativa beneficia especialmente a salidas muy predecibles como código, donde el autor reporta τ=4,96 a τ=5,16 y hasta 912,5 tok/s en C=8 y 96 tokens en TP4.
- Atención a clientes automatizada de alta concurrencia: con C=4 y C=8 en TP4 se alcanzan 792,0/508,4 y 912,5/581,5 tok/s (código/prosa), lo que permite atender varias peticiones simultáneas por GPU con el objetivo de 40B.
- Asistentes con visión: al mantener la puerta de visión intacta (4/4 PASS en TP1, TP2 y TP4), se puede usar como acelerador en aplicaciones que combinan imágenes y texto sin degradar el comportamiento multimodal del objetivo.
- Investigación sobre decodificación especulativa: el repositorio documenta la configuración completa (capas de sondeo, elevación de 25.600 a 5.120 dimensiones, conv_group_size, selector de rango 256), por lo que sirve como referencia reproducible para estudiar difusión enmascarada aplicada a borradores especulativos.
- Evaluación comparativa de aceptación por temperatura: el autor mide τ=3,15–3,16 a T=1,0 y τ=3,21–3,28 a T=0,0 sobre 18 indicaciones no vistas, útil para calibrar expectativas de rendimiento en producción antes de desplegar.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u similares), porque no es un modelo evaluable de forma independiente sino un borrador acoplado a un objetivo. Los datos publicados son de rendimiento y aceptación especulativa con el objetivo servido a 5,0 bpw EXL3 en NVIDIA Blackwell PRO 6000:

| Config | Baseline C=1 código/prosa (tok/s) | Draft C=1 código (tok/s, multiplicador, τ) | Draft C=1 prosa (tok/s, multiplicador, τ) | C=4 código/prosa (96-tok) | C=8 código/prosa (96-tok) |
|---|---:|---:|---:|---:|---:|
| 1x TP1 | 44,9 / 44,4 | 177,3 (3,95x, τ=4,96) | 88,4 (1,99x, τ=2,46) | 469,5 / 246,3 | 663,0 / 362,3 |
| 2x TP2 | 69,1 / 69,1 | 280,3 (4,06x, τ=4,91) | 135,1 (1,96x, τ=2,37) | 692,9 / 374,1 | 837,0 / 520,9 |
| 4x TP4 | 104,4 / 104,4 | 431,5 (4,13x, τ=5,16) | 198,2 (1,90x, τ=2,34) | 792,0 / 508,4 | 912,5 / 581,5 |

Escenario agéntico de 200k+8k (código/prosa):

| Config | C=1 | C=4 |
|---|---|---|
| 2x TP2 | 168,3 / 106,0 (TTFT 3,41 s) | 210,6 (121,6 por petición) / 239,6 (74,5 por petición) |
| 4x TP4 | 278,8 / 159,1 (TTFT 2,48 s) | 142,9 por petición mediano (2,68x) / 316,3 (1,66x, 95,7 por petición) |

Línea base no especulativa en TP4 con 200k+8k y C=4: 173,4 tok/s (53,4 por petición) en código y 190,9 tok/s (53,3 por petición) en prosa.

Aceptación en vivo con seis grupos mixtos y 18 indicaciones no vistas: τ = 3,16 (104,4 tok/s, d1=75,0%) en TP1 y τ = 3,15 (247,5 tok/s, d1=75,8%) en TP4 a T=1,0; τ = 3,28 (116,5 tok/s en TP1) y τ = 3,21 (267,9 tok/s, 2,57x sobre la base, en TP4) a T=0,0.

## Requisitos de hardware

- VRAM del borrador: 3,58 GiB en BF16 según la model card; el tamaño del repositorio en el Hub es de 7,7 GB.
- Memoria de contexto KV en vivo, reportada para todo el sistema servido: 1,18M en 1x TP1, 3,05M en 2x TP2 y 6,71M en 4x TP4.
- GPU de referencia del autor: NVIDIA Blackwell PRO 6000 con NVIDIA HyperFlare y el objetivo en EXL3 a 5,0 bpw (visión siempre activada).
- Despliegue: la inferencia directa no está soportada en el Hub (inference: false); el protocolo puede requerir ajustes específicos de HyperFlare. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) ni se ha verificado su compatibilidad.
- Latencia y rendimiento: TTFT de 3,41 s (TP2) y 2,48 s (TP4) en el escenario 200k+8k con C=1; rendimientos de 88,4 a 912,5 tok/s según configuración y carga (ver tabla anterior).
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas en tarjetas de consumo como RTX 4090.

## Comparativa con modelos similares

| Modelo | Rol | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Matilda-Quokka-1-40B-DFlash2 | Borrador especulativo DFlash 2 para Maincode/Matilda-Quokka-1-40B | 1,924B (BF16) | 262.144 (max_position_embeddings) | Hasta 4,13x sobre la base a C=1 en TP4 (431,5 tok/s frente a 104,4) | apache-2.0 | Hugging Face, 55 descargas, 0 likes |
| Maincode/Matilda-Quokka-1-40B | Modelo objetivo que acompaña al borrador | 40B (según nombre del repositorio) | no disponible | 44,4–104,4 tok/s a C=1 sin especulación en la línea base del autor | no disponible | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | Segundo modelo base declarado en base_model | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de otros borradores especulativos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es autónomo: sin el modelo objetivo Maincode/Matilda-Quokka-1-40B servido en la pila HyperFlare/EXL3 con el formato de bloques esperado, el modelo no produce salidas útiles.
- La comprobación de inferencia en el Hub está marcada como false, y el autor no ha documentado cómo ejecutarlo fuera de su configuración (los tensores esperan los estados ocultos de las capas [5, 19, 33, 79, 93] del objetivo).
- Los datos de rendimiento proceden de una sola plataforma (Blackwell PRO 6000) y de mediciones del autor; pueden no trasladarse a otras GPU, a otros niveles de cuantización o a versiones distintas del objetivo.
- Las multiplicaciones de rendimiento en prosa con C=1 son notablemente menores (1,90x–1,99x) que en código (3,95x–4,13x) y la aceptación cae de τ≈4,9–5,2 a τ≈2,3–2,5, por lo que no conviene extrapolar el mejor caso.
- Riesgo de alucinación: no disponible como dato específico; al verificar el objetivo cada bloque, los errores se detectarían en la verificación, pero no se han publicado análisis de calidad del texto generado bajo especulación.
- Los idiomas soportados no están documentados; las métricas del autor solo distinguen código frente a prosa.
- Aunque la licencia Apache 2.0 permite uso comercial, el uso práctico puede estar sujeto a las licencias y términos de HyperFlare, EXL3 y del modelo objetivo, que no se detallan aquí.
- El repositorio tiene muy baja adopción (55 descargas, 0 likes, actualizado dos días después de su creación), por lo que conviene validarlo internamente antes de llevarlo a producción.
- Los números de la model card incluyen configuraciones y resultados de pruebas internas del autor; no se han publicado flujos de CI ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-DFlash2
- Modelo objetivo: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Segundo modelo base declarado: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Dataset SFT: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
- Dataset RL: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-RL-data
- Dataset de postentrenamiento v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
