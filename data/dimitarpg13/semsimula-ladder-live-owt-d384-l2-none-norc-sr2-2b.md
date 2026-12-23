# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b` (SR2-2B) es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y una dinámica integrada mediante un esquema BAOAB exacto, sin bloques de atención. Pertenece a la tercera generación ("Gen 3") de la escalera experimental del proyecto y constituye la versión entrenada con 2.130 millones de tokens del modelo SR2 original.

El modelo tiene 76,57 millones de parámetros (de los cuales 35,43 millones residen en el banco de potencial Vθ de ocho pozos) y una dimensión de 384 con dos capas. Su relevancia no es de producto, sino científica: sirve como ablación de mecanismo para estudiar si una arquitectura no-transformer, completamente conservativa y con integración exacta de modos rígidos, puede acercarse a un GPT-2 emparejado en presupuesto de tokens y datos. Sobre OpenWebText, alcanza una perplejidad de validación de 48,58 a bloque 512, frente a 42,69 del GPT-2 emparejado a 2B tokens.

La ficha se publica como referencia para investigadores que evalúan arquitecturas alternativas al transformer y necesitan datos reproducibles de una ablación pre-registrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin bloques de atención; potencial escalar lagrangiano con integrador exacto BAOAB y espacio de Fock (etiquetas: parflm, cfc, baoab, jacobi-metric) |
| Parámetros totales | 76.572.110 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; evaluado a bloque 512 |
| Tipos de cuantización | no disponible (pesos en PyTorch; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`), tamaño de repo 3,1 GB |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por una dinámica conservativa: un potencial escalar anisotrópico gaussiano con ocho pozos en la capa 0 y tres en la capa 1, integrado con un esquema BAOAB exacto para los modos rígidos. La geometría se describe mediante geodésicas riemannianas con métrica de Jacobi, y el modelo opera en un espacio de Fock. La etiqueta `fully-conservative` y la ausencia de `attention-block` indican que no hay mecanismo de atención clásico. El paso por capa no es una muestra cercana de un flujo continuo: a 2B tokens el flujo por capa se asienta a 0,92 nats del paso entrenado, frente a 0,10 nats a 0,53B tokens.

El entrenamiento cubre exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512), unas 28 veces el número de parámetros, con ventanas aleatorias con reemplazo de un pool de OpenWebText de 2,0B tokens (aproximadamente 1,07 pasadas). El pool se reconstruyó desde el mismo flujo antes de la ejecución; el fichero de validación es el original de la escalera. Se ejecutó en dos sesiones de Colab sobre una A100 de 80 GB, a ~1,1 s por paso, con reanudación desde el autosave del paso 76.993 restaurando optimizador y sampler. No hubo disparos de watchdog ni pasos omitidos; la norma global del gradiente superó 1,0 en 355 de 1.593 pasos estables y en 448 de 910 pasos de decaimiento (máximo 15,0). El autor registró predicciones pre-registradas (RT3, DG1, DG2, OC1–OC3) antes de leer instantáneas; dos se cumplieron (DG2, OC3) y cuatro fallaron.

## Capacidades

- Generación de texto autoregresiva en inglés, en el pipeline `text-generation`.
- Modelado de lenguaje y evaluación de perplejidad sobre OpenWebText (bloque 512).
- Ablación de mecanismo: sirve para comparar arquitecturas conservativas frente a transformers emparejados en tokens y datos.
- Integración exacta de modos rígidos mediante BAOAB, relevante para estudiar estabilidad numérica de modelos dinámicos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo permite reproducir la comparación SR2-2B frente a un GPT-2 emparejado en presupuesto de tokens (2,13B) y datos (OpenWebText), con perplejidad de validación como métrica.
- Estudio de estabilidad de integradores: el esquema BAOAB exacto y el registro de normas de gradiente y pasos estables permiten analizar el comportamiento numérico de modelos dinámicos en producción experimental.
- Ablación de mecanismo pre-registrada: las predicciones RT3, DG1, DG2 y OC1–OC3 documentadas permiten validar hipótesis sobre el efecto del presupuesto de datos en modelos conservativos.
- Evaluación de perplejidad en bloque 512: útil como referencia para pipelines de evaluación de modelos pequeños en inglés sobre OpenWebText.
- Docencia e investigación sobre modelos basados en energía: el potencial escalar y la métrica de Jacobi ofrecen un caso concreto para explicar modelos conservativos y geometría riemanniana.
- Reproducción de entrenamiento a escala de investigación: 130.000 pasos en A100 80 GB a ~1,1 s/paso con reanudación documentada, útil como protocolo reproducible para experimentos de 2B tokens.
- Análisis de la relación entre paso por capa y flujo continuo: el hallazgo de 0,92 nats frente a 0,10 nats a 0,53B permite estudiar cómo el entrenamiento largo ata el paso a su tamaño de paso.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Tokens | Perplejidad asentada (bloque 512) | Frente a SR2-2B | Frente al GPT-2 emparejado a su presupuesto |
|---|---:|---:|---:|---:|
| SR2-2B (este modelo) | 2,13B | 48,58 | — | 1,138× |
| SR2 (mismo modelo a 0,53B) | 0,53B | 58,32 | −16,7% | 1,206× |
| GPT-2 emparejado a 2B (G2B) | 2,13B | 42,69 | +13,8% | 1,000× |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 48,37 | +0,4% | 1,000× |

Detalles: la perplejidad asentada de 48,58 es la media de las tres últimas evaluaciones (48,36, 49,19, 48,21); mejor valor 47,56 en el paso 126.500; valor final 48,21. La métrica es perplejidad de validación a bloque 512 sobre el fichero de validación propio de la escalera (OpenWebText, split validation). El autor indica que GPT-2 tiene 33,7 millones de parámetros y ocho capas frente a dos, y que las ratios son orientativas, no una comparación de eficiencia homogénea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 76,57 millones de parámetros en PyTorch, el peso en fp32 ronda los 0,3 GB, más overhead de activaciones y del integrador.
- GPU recomendadas: el entrenamiento se realizó en una A100 de 80 GB (~1,1 s/paso). Para inferencia, cualquier GPU con suficiente memoria para los pesos y el estado del integrador; no se documentan requisitos mínimos.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos ni pruebas en RTX 4090 u otras.
- Opciones de despliegue: no disponible; la librería es PyTorch y no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI. El pipeline de Hugging Face es `text-generation`.
- Latencia y throughput: no disponible; solo se conoce el tiempo de entrenamiento (~1,1 s/paso en A100 80 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-2B (este modelo) | 76,57M | no disponible | 48,58 | CC-BY-4.0 | Hugging Face (`dimitarpg13`) |
| SR2 (0,53B) | 76,57M | no disponible | 58,32 | no disponible en la información | Hugging Face (`dimitarpg13`) |
| GPT-2 emparejado a 2B (G2B) | 33,7M | no disponible | 42,69 | no disponible en la información | Hugging Face (`dimitarpg13`) |
| GPT-2 emparejado a 0,53B (W2) | no disponible | no disponible | 48,37 | no disponible en la información | Hugging Face (`dimitarpg13`) |

La comparación es interna a la escalera del proyecto semsimula; no se proporcionan alternativas externas de la misma categoría (modelos conservativos no-transformer). No disponible para modelos comparables fuera del proyecto.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Solo inglés; no se documenta soporte multilingüe.
- Perplejidad de validación 13,8% peor que el GPT-2 emparejado a 2B tokens (48,58 frente a 42,69), por lo que no es competitivo en calidad frente a transformers emparejados.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos conocidos: no documentados; el entrenamiento usa OpenWebText, con los sesgos propios de ese corpus.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no se documentan restricciones adicionales, pero el carácter experimental del modelo desaconseja su uso en producción.
- El paso por capa se aleja del flujo continuo con entrenamiento largo (0,92 nats a 2B frente a 0,10 nats a 0,53B), lo que limita la interpretación del modelo como aproximación de un flujo continuo.
- Cuatro de las seis predicciones pre-registradas fallaron (RT3, DG1, OC1, OC2), lo que indica que las hipótesis del autor sobre el escalado no se cumplieron.
- Norma global de gradiente superior a 1,0 en 355 de 1.593 pasos estables y en 448 de 910 pasos de decaimiento (máximo 15,0), señal de inestabilidad numérica a considerar.
- No se documentan cuantizaciones, formatos GGUF ni soporte en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- SR2 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de ejecución a 2B tokens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experimentos de refinamiento y paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
