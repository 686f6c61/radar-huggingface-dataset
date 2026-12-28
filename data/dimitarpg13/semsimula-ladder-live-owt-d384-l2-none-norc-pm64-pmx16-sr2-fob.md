# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob

## Resumen
`semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob` (FO-b-PMX) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula, un programa experimental de modelos de lenguaje "conservadores" basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. Este punto concreto entrena el núcleo conservador PMX (64 pozos de memoria en modo Poisson) como un flujo de gradiente de primer orden puro, sin velocidad ni inercia, y lo compara con su gemelo de segundo orden (SR2/PMX) para medir si la dinámica de segundo orden aporta algo cuando existen pozos de memoria.

El modelo se ha entrenado sobre OpenWebText con un presupuesto exacto de 532 480 000 tokens (32 500 pasos × 32 × 512), una dimensión d=384, L=2 y modo "none" en la etiqueta de configuración. Es relevante por su resultado negativo: la perplejidad de validación asentada es 54.02 frente a 54.63 del gemelo de segundo orden (una mejora del 1.1 %, dentro del margen de variación por semilla), mientras que sin pozos de memoria la segunda dinámica sí aportaba un 4.9 %. El autor propone la hipótesis de "sustitución de memoria": los pozos absorben la función que antes cumplía la inercia.

Se trata de un artefacto de investigación reproducible, no de un modelo listo para producción: el repositorio pesa unos 0.3 GB, tiene 870 descargas, no tiene documentación de cuantización ni de formatos de despliegue estándar, y su licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo conservador de lenguaje (parflm) con potencial gaussiano anisotrópico, pozos de memoria en modo Poisson (64), bordes de Riemann-Jacobi y dinámica de primer orden |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; las evaluaciones se hacen con bloque de 512 tokens |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en el repo) |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (library_name: pytorch); tamaño del repo 0.3 GB; no se publican GGUF ni safetensors |

Otros datos de la etiqueta: dimensión d=384, L=2, "none" para recipiente Poisson, "norc", pm64 y pmx16, sr2 (referencia al gemelo de segundo orden), fob (flujo de grano de primer orden). Dataset: Skylion007/openwebtext. Tarea: text-generation.

## Arquitectura y entrenamiento
El modelo pertenece a la línea "SemSimula" (Gen 3), que sustituye el bloque de atención por un sistema físico conservador: un potencial escalar con geometría de Riemann-Jacobi sobre el que se evoluciona el estado mediante integradores tipo BAOAB y campos CoF (corriente/fuerza). La variante PMX añade 64 "pozos" de memoria en modo Poisson (registros de modo Poisson), que actúan como atractores suaves del paisaje energético y se relajan de forma exacta. La configuración "none" indica que no se usa recipiente Poisson adicional; "pmx16" y "sr2" hacen referencia a los hiperparámetros de los pozos y a la arquitectura de referencia de segundo orden.

El entrenamiento es de primer orden puro ("FO-b"): se relajan los pozos y los modos rígidos exactamente sin introducir ninguna variable de velocidad, de modo que la única dinámica es el descenso por el gradiente del potencial escalar. Se usaron exactamente 532 480 000 tokens de OpenWebText (32 500 pasos × 32 × 512), el mismo presupuesto y calendario que el resto de la escalera Gen 3. No se documenta RLHF ni DPO; el objetivo es de modelado autorregresivo con métrica de perplejidad. La comparación entre pares de modelos (segundo orden frente a primer orden) está pre-registrada en el documento `First_vs_Second_Order_Series.md` del repositorio `dimitarpg13/semsimula-paper`, con predicciones explícitas (FBX1, FBX2, FBX3) que el resultado de este modelo incumple.

## Capacidades
- Generación de texto autorregresiva en inglés, con calidad medida en perplejidad sobre OpenWebText (54.02 de validación asentada en bloque de 512).
- Modelo de investigación: sirve para estudiar dinámicas físicas conservadoras (potencial escalar, pozos de memoria, primer vs segundo orden) y la hipótesis de sustitución de memoria.
- Sin bloque de atención: no hay ventana de contexto recuperable en el sentido habitual de un transformer; la longitud de contexto efectiva depende del integrador y no está documentada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think).
- No se documentan capacidades multilingües: solo inglés.
- No hay visión, audio ni otras modalidades.
- El modelo puede usarse para generación condicionada en la pipeline `text-generation` de Hugging Face, pero el autor no proporciona scripts de inferencia listos para producción.

## Casos de uso
- Reproducción de resultados de investigación: cargar el checkpoint y evaluar la perplejidad en el split de validación de OpenWebText con bloque 512 para verificar el valor 54.02 y el diferencial de −1.1 % frente al gemelo de segundo orden PMX.
- Estudio de dinámicas conservadoras: analizar el comportamiento de los pozos de modo Poisson (64) como memoria de primer orden, comparando trayectorias de relajación con y sin pozos.
- Ablación de mecanismos: reutilizar el chequeo como punto de partida para experimentos pre-registrados sobre número de pozos (pm2, pm16, pm64) a igual presupuesto de tokens.
- Benchmarking de arquitecturas no transformer: servir como baseline de perplejidad (54.02) frente a modelos transformer del mismo tamaño (d=384, L=2) entrenados con el mismo presupuesto de 532.5 M de tokens.
- Enseñanza y divulgación de modelos basados en energía: datos cuantitativos claros (54.02 vs 54.63; +4.9 % sin pozos y −1.1 % con pozos) para ilustrar cómo un mecanismo físico puede reemplazar a otro.
- Validación de hipótesis pre-registradas: el propio repositorio incluye el doc de predicciones (FBX1/FBX2/FBX3) y los resultados, útil para entrenar buenas prácticas de registro previo en ML.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | Skylion007/openwebtext (validation, block 512) | Perplejidad asentada (media de las últimas tres evaluaciones de 500 pasos) | 54.02 |

Detalles aportados por la model card: las tres últimas evaluaciones fueron 53.95, 54.16 y 53.96; el mejor valor fue 52.18 en el paso 31 000. El presupuesto de entrenamiento fue exactamente 532 480 000 tokens (32 500 pasos × 32 × 512).

Tabla comparativa del estudio (mismo autor, mismo presupuesto y calendario; datos de la model card):

| Par | Corpus / tokens | Segundo orden | Primer orden | Diferencia |
|---|---:|---:|---:|---:|
| OpenWebText, sin pozos | 532.5 M | 58.32 (SR2) | 61.16 (FO-b-OWT) | +4.9 % |
| TinyStories, entre capas (FO-a) | 315 M | 5.16 (SO-TS) | 5.13 (FO-TS) | −0.6 % |
| OpenWebText, 64 pozos Poisson (este modelo) | 532.5 M | 54.63 (PMX) | 54.02 (FO-b-PMX) | −1.1 % |
| OpenWebText, 16 pozos Poisson | 532.5 M | 54.24 (PMX-K16) | 53.73 (FO-b-PMX-K16) | −0.9 % |
| OpenWebText, 2 pozos Poisson | 532.5 M | 54.71 (PM2-PMX16) | 53.81 (FO-b-PM2-PMX16) | −1.6 % |
| Python code, sin pozos | 315 M | 6.00 (SO-CODE) | 6.55 (FO-b-CODE) | +9.2 % |
| Python code, 2 pozos | 315 M | 5.71 (PM2-CODE) | 5.62 (FO-b-PM2-CODE) | −1.6 % |

No hay resultados de MMLU, HumanEval, GSM8K ni otras tareas de razonamiento o código en la información disponible. La model card declara explícitamente que las predicciones pre-registradas FBX1 (diferencia de al menos 3 % a favor del segundo orden con pozos) fueron un fallo (MISS, −1.1 %) y FBX2 (que la diferencia con pozos superara en 2 puntos a la diferencia sin pozos) también un fallo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa. Con un repo de 0.3 GB en PyTorch y una dimensión d=384, L=2, la huella de pesos es de unos cientos de MB; el estado de los pozos y de los integradores (BAOAB) añade memoria no cuantificada en la model card.
- GPU recomendadas: no se indica ninguna. El tamaño sugiere que debería caber en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) en precisión nativa; no se han publicado pruebas.
- ¿Cabe en GPU consumer? Muy probablemente sí por tamaño (0.3 GB), aunque no está verificado ni se documenta el consumo real durante la generación.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI porque los pesos no están en GGUF/safetensors estándar y la arquitectura no es Transformer. Solo se ofrece library_name: pytorch; se requeriría código propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (OpenWebText, block 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob (este modelo) | no disponible (repo 0.3 GB, d=384, L=2) | no disponible | 54.02 PPL | cc-by-4.0 | Hugging Face, 870 descargas |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2 (gemelo de segundo orden) | no disponible (d=384, L=2) | no disponible | 54.63 PPL | cc-by-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2 (sin pozos, segundo orden) | no disponible (d=384, L=2) | no disponible | 58.32 PPL | cc-by-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob (sin pozos, primer orden) | no disponible (d=384, L=2) | no disponible | 61.16 PPL | cc-by-4.0 | Hugging Face |

No se dispone de comparativas frente a transformers de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias
- Resultado de investigación con perplejidad alta (54.02 en OpenWebText): la calidad de generación de texto libre no está demostrada con muestras, evaluaciones humanas ni benchmarks de tareas.
- Solo inglés y sin ventana de contexto documentada: no es apto para conversaciones multi-turno ni documentos largos sin trabajo de ingeniería previo.
- Sesgos conocidos: no se documentan; el corpus (OpenWebText) arrastra los sesgos habituales de contenido web en inglés.
- Riesgo de alucinación: alto, por diseño experimental y sin alineamiento documentado (no hay RLHF ni DPO).
- Restricciones de licencia: CC-BY-4.0 permite uso comercial, modificación y redistribución con atribución; no hay cláusulas de uso responsable documentadas.
- Producción: no hay soporte de cuantización (GGUF/GPTQ/AWQ), ni recetas de despliegue, ni formatos estándar (safetensors/GGUF); usar vLLM, llama.cpp u Ollama requeriría portar la arquitectura.
- Advertencia metodológica: el propio autor señala que el resultado contradice dos de sus predicciones pre-registradas (FBX1 y FBX2); el diff de −1.1 % vs el gemelo está dentro de la variación esperada entre semillas y no debe interpretarse como superioridad del primer orden.
- El model-index marca las métricas como `verified: false`: los valores son declaraciones del autor, no verificadas de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob
- Gemelo de segundo orden (referencia): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Colección First vs Second Order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (escalera OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
