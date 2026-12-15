# kazukazu123123/sixseven

## Resumen

SixSeven es un modelo de lenguaje decoder-only de tipo Llama con 6,7 millones de parámetros y un vocabulario de 67 piezas, publicado por el usuario kazukazu123123 en Hugging Face bajo licencia MIT. No es un modelo entrenado: se trata de un circuito cableado a mano (hand-wired) que, a partir de una frontera de respuesta de dos tokens centinela, genera de forma codiciosa el token ID `4` (la pieza `67`) exactamente 670 veces y después EOS (ID `3`) en la posición 671. No se usó corpus, ni actualizaciones de gradiente, ni fine-tuning; la construcción y la evaluación emplean la semilla 67.

El modelo tiene un único bloque decoder con anchura 1.024, ocho cabezas de consulta, dos cabezas KV, dimensión de cabeza 152, anchura SwiGLU de 1.120, RMSNorm y matrices de embedding y salida no atadas. Su contexto es de 2.048 tokens y se distribuye en cuatro formatos: safetensors F32 para Transformers, GGUF (F16, Q8_0 y Q4_K_M) para llama.cpp y un checkpoint MLX-LM denso en F32.

Es relevante como demostración didáctica de que un transformer puede comportarse como una máquina de estados contable mediante pesos construidos analíticamente, sin entrenamiento. No es un asistente: no responde preguntas ni sigue instrucciones, y su único propósito es emitir la secuencia `67` repetida 670 veces.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (un bloque, anchura 1.024, 8 cabezas Q, 2 cabezas KV, dim. cabeza 152, SwiGLU 1.120, RMSNorm, embeddings no atados) |
| Parámetros totales | 6.700.000 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | F32 (safetensors y MLX), F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (el vocabulario tiene 67 piezas; los caracteres no soportados se mapean a unknown) |
| Licencia | MIT |
| Formato de pesos | safetensors (F32), GGUF (F16, Q8_0, Q4_K_M), MLX-LM (F32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de una sola capa con atención multi-cabeza agrupada (8 cabezas de consulta, 2 de clave/valor), RoPE en un plano sintonizado, normalización RMSNorm y bloque MLP SwiGLU de anchura 1.120. Las matrices de embedding y de salida no comparten pesos. El vocabulario consta de 67 piezas.

No hubo entrenamiento: ni corpus, ni gradientes, ni RLHF/DPO. Los pesos se han cableado manualmente para implementar un circuito contable. Sea `j` el número de tokens `67` ya generados en el contexto; los dos tokens centinela producen claves y valores opuestos y el resto de valores de token son cero. En el plano RoPE sintonizado, la diferencia de puntuación de atención entre centinelas es proporcional a `cos((j + 1/2) × π / (2 × 670))`. El denominador del softmax no puede cambiar de signo, la capa SwiGLU preserva el signo de la suma ponderada resultante y la cabeza LM lo convierte en puntuaciones opuestas para `67` y EOS. El signo cambia por primera vez entre `j = 669` y `j = 670`, con independencia de la longitud del prefijo. Cada matriz forma parte del circuito, con ceros estructurales que separan los canales de rol, contador, lectura y línea base.

La construcción completa tardó 0,373 segundos una vez cargadas las importaciones y se realizó sin entrenamiento.

## Capacidades

- Generación de texto codiciosa de una secuencia fija: emite exactamente 670 tokens `67` (ID `4`) seguidos de EOS (ID `3`), siempre que la entrada se formatee con la frontera de dos centinelas `[1, 2]`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: el vocabulario es de 67 piezas y los caracteres no soportados se convierten en unknown (`0`).
- No dispone de modo de razonamiento, visión, audio ni otras modalidades.
- No responde preguntas ni sigue instrucciones; es una demostración deliberada de un circuito cableado.

## Casos de uso

- Demostración educativa de circuitos en transformers: sirve para ilustrar cómo un bloque decoder con RoPE, atención y SwiGLU puede implementar un contador exacto sin entrenamiento, usando los ceros estructurales como separación de canales.
- Verificación de implementaciones de RoPE y atención: el comportamiento analítico (cambio de signo entre `j = 669` y `j = 670`) permite comprobar que una implementación de llama.cpp, Transformers o MLX-LM reproduce la matemática esperada.
- Pruebas de cuantización: al ser un circuito con ceros estructurales y valores deterministas, los artefactos F16, Q8_0 y Q4_K_M deberían producir la misma secuencia de 671 IDs; es útil como test de regresión de cuantizadores.
- Benchmark de rendimiento de inferencia: con 6,7 millones de parámetros y Q4_K_M ocupando 4,42 MiB, sirve para medir tokens por segundo y latencia de arranque en CPU, GPU o Apple Silicon sin la variabilidad de un modelo entrenado.
- Validación de pipelines de formato de entrada: permite comprobar que un pipeline codifica sin tokens especiales, remapea los IDs `1` y `2` a unknown (`0`) y añade `[1, 2]` una sola vez, con un presupuesto de 1.374 tokens de usuario más los dos centinelas.
- Test de integración de endpoints compatibles: al estar etiquetado como `endpoints_compatible` y `text-generation-inference`, puede usarse para verificar el cableado de un endpoint `/completion` de llama.cpp o de un servidor TGI con un modelo de salida determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí reporta una evaluación funcional: sobre un Intel Core i5-12400 con Windows 11 y solo CPU, cada artefacto produjo la secuencia exacta de 671 IDs en 16 de 16 prompts (extremos de longitud, IDs aleatorios con semilla fija, Unicode, `67` repetido dentro del prompt y texto centinela literal).

| Métrica | Valor |
|---|---|
| Aciertos en la suite de 16 prompts | 16/16 por artefacto |
| Artefacto más rápido | Q4_K_M |
| Tamaño de Q4_K_M | 4,42 MiB |
| Throughput mediano (Q4_K_M, extremo a extremo) | 4.109,4 tokens/s muestreados |
| Build de llama.cpp | 13171 (`88405c1af`) |
| Tiempo de construcción completa | 0,373 s tras las importaciones |
| Rendimiento en Apple Silicon | no medido |

En ese build, el cuantizador Q4_K_M usa Q5_0 para la matriz de salida de atención y Q8_0 para la matriz down del MLP por restricciones de anchura de bloque.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint F32 ocupa aproximadamente 27 MB (6,7 M parámetros × 4 bytes); el repositorio completo mide 0,1 GB. Q4_K_M ocupa 4,42 MiB, por lo que cabe en cualquier GPU consumer y en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; el modelo se ha evaluado en CPU (Intel Core i5-12400). Cualquier GPU con más de 1 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en todas las actuales (RTX 4090, RTX 3060, etc.) y también en iGPU.
- Opciones de despliegue: Transformers (safetensors F32), llama.cpp (GGUF F16, Q8_0, Q4_K_M, endpoint nativo `/completion`), MLX-LM (checkpoint F32 con `generate_step` codicioso) y text-generation-inference por la etiqueta `endpoints_compatible`. Existe un shim opcional para Windows que resuelve una llamada POSIX `resource` en tiempo de importación de MLX-LM; no forma parte del checkpoint.
- Latencia y throughput estimados: 4.109,4 tokens/s medianos extremo a extremo con Q4_K_M en CPU Intel Core i5-12400; Apple Silicon no medido.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la información proporcionada: SixSeven no es un modelo entrenado y su comportamiento (secuencia fija de 670 tokens `67` más EOS) no es equivalente al de modelos de lenguaje de propósito general del mismo tamaño.

## Limitaciones y advertencias

- No es un modelo entrenado ni un asistente: no puede responder preguntas ni seguir instrucciones; su salida es siempre la misma secuencia de 671 IDs si la entrada se formatea correctamente.
- La entrada debe formatearse de forma estricta: codificar sin tokens especiales, remapear cualquier ID `1` o `2` del texto de usuario a unknown (`0`) y añadir `[1, 2]` una sola vez. No se deben usar penalizaciones de repetición, EOS forzado ni un límite de longitud de 670 tokens.
- El prefijo debe caber en 1.374 tokens de usuario más los dos centinelas; el contexto total es de 2.048 tokens. Un prefijo mayor provoca error.
- El vocabulario de 67 piezas implica que muchos caracteres se convierten en unknown (`0`); no hay soporte multilingüe real.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Riesgo de alucinación no aplicable en el sentido habitual, pero cualquier expectativa de comportamiento conversacional es incorrecta: el modelo es una demostración deliberada de un circuito cableado.
- Los resultados de rendimiento se midieron con un build concreto de llama.cpp (13171, `88405c1af`) en CPU Intel; no se ha medido en Apple Silicon y pueden variar con otras versiones o backends.

## Enlaces

- Hugging Face: https://huggingface.co/kazukazu123123/sixseven
