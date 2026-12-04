# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b (SR2-2B) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto semsimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la arquitectura transformer. El modelo no usa atención: emplea un potencial escalar aprendido con dinámica hamiltoniana/lagrangiana, integrada mediante esquemas numéricos exactos (BAOAB) sobre un espacio de Fock, lo que le permite una inferencia con memoria constante independiente de la longitud de contexto.

Esta variante concreta es la versión "SR2" entrenada con 2.130 millones de tokens de OpenWebText (130.000 pasos), cuatro veces más que la versión original de 0.53B tokens, manteniendo idéntica configuración (d384, 2 capas, sin corrección de radio, potencial gaussiano anisotrópico). Cuenta con 76,57 millones de parámetros, de los cuales 35,43 millones residen en el banco de potencial Vθ de ocho pozos. El objetivo del experimento es medir cómo escala un modelo conservativo con el presupuesto de datos frente a un GPT-2 emparejado.

Es relevante por dos motivos: primero, demuestra que el núcleo conservativo gana más con datos que el transformer de referencia (−16,7% frente a −11,7% de perplejidad al cuadruplicar tokens), estrechando la brecha de 20,6% a 13,8%. Segundo, revela que al entrenar más tiempo el paso por capas deja de aproximarse a un flujo continuo (se aleja 0,92 nats frente a 0,10 nats), un hallazgo que cuestiona la interpretación del modelo como discretización de una ley continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, sin atención), dinámica lagrangiana con potencial escalar, integrador BAOAB sobre espacio de Fock |
| Parametros totales | 76.572.110 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens; inferencia de memoria constante) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo sustituye el bloque transformer por un sistema dinámico conservativo: un potencial escalar Vθ parametrizado por un banco de ocho pozos gaussianos anisotrópicos (35,43M parámetros) que define las fuerzas sobre el estado latente. La evolución se integra con el esquema BAOAB (integrador simpléctico de Langevin), que trata los modos rígidos como osciladores amortiguados exactos. La geometría subyacente es Riemanniana, con métrica de Jacobi y geodésicas, y el estado vive en un espacio de Fock. La inferencia tiene memoria constante, independiente de la longitud de secuencia, al no requerir caché de atención.

El entrenamiento usó 2.129.920.000 tokens (130.000 pasos × 32 × 512), unas 28 tokens por parámetro, extraídos con reemplazo de un pool de 2.0B tokens de OpenWebText (aproximadamente 1,07 pasadas), el mismo pool que el GPT-2 emparejado. El schedule de learning rate es el mismo que en la versión de 0.53B, estirado a la duración mayor. La ejecución se realizó en dos sesiones de Colab sobre una A100 de 80 GB, a ~1,1 s por paso, con reanudación desde el autosave del paso 76.993 restaurando optimizador y sampler; no hubo reinicios por watchdog ni pasos omitidos. La norma global del gradiente superó 1.0 en 355 de 1.593 pasos de fase estable y en 448 de 910 pasos de decaimiento (máximo 15,0). El autor registró predicciones pre-registradas (RT3, DG1, DG2, OC1-OC3) antes de leer los resultados.

## Capacidades

- Generación de texto autorregresiva en inglés sobre dominio general (OpenWebText).
- Modelado de lenguaje con perplejidad medible y comparable dentro de la escalera de experimentos del proyecto.
- Inferencia con memoria constante: el coste de estado no crece con la longitud de secuencia.
- Integración exacta de modos rígidos mediante osciladores amortiguados (BAOAB), lo que aporta estabilidad numérica en la generación.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Sin capacidades multimodales, de visión ni de audio.
- Sin modo de razonamiento explícito (thinking mode).
- Multilingüismo limitado al inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado frente a GPT-2 emparejado en presupuesto de tokens, útil para estudiar si la dinámica conservativa escala con datos.
- Estudio de escalado con presupuesto de datos: el par SR2 (0.53B) y SR2-2B (2.13B) permite aislar el efecto del volumen de entrenamiento sobre un mismo diseño, algo difícil de encontrar en modelos públicos.
- Experimentos de memoria constante en secuencias largas: al no usar caché de atención, puede emplearse para probar generación sobre contextos extensos donde un transformer agotaría VRAM, aunque la calidad no está validada en esa regime.
- Reproducción de resultados pre-registrados: el modelo y sus notas permiten replicar las llamadas RT3, DG1, DG2 y OC1-OC3, útil para docencia o verificación metodológica.
- Análisis de dinámica latente: los ocho pozos del potencial Vθ y el comportamiento por capas (capa 0 necesita los ocho pozos, capa 1 tres) ofrecen un objeto de estudio para interpretabilidad mecanicista.
- Benchmark de integradores simplécticos en generación de texto: comparar BAOAB frente a otros esquemas numéricos sobre el mismo potencial.
- Prototipado de bajo coste: 76,57M parámetros permiten ejecución en hardware modesto para pruebas de concepto, aunque sin garantías de calidad de producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Tokens | Perplejidad (bloque 512, validación OpenWebText) | Ratio frente a GPT-2 emparejado |
|---|---:|---:|---:|
| SR2-2B (este modelo) | 2,13B | 48,58 | 1,138× |
| SR2 (0,53B) | 0,53B | 58,32 | 1,206× |
| GPT-2 emparejado 2B (G2B) | 2,13B | 42,69 | 1,000× |
| GPT-2 emparejado 0,53B (W2) | 0,53B | 48,37 | 1,000× |

La perplejidad asentada de 48,58 es la media de las tres últimas evaluaciones (48,36; 49,19; 48,21). Mejor valor 47,56 en el paso 126.500; final 48,21. Ganancia por datos: −16,7% frente a SR2, mientras el GPT-2 emparejado gana −11,7%. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 76,57M parámetros en fp32 el peso ocupa ~0,3 GB, más el estado del integrador. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor entrenó en A100 80 GB (dos sesiones de Colab), pero para inferencia basta una RTX 3060, RTX 4090 o similar.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: al ser un modelo PyTorch no estándar (no transformer), no es compatible con vLLM, llama.cpp, Ollama ni TGI sin implementación específica del integrador BAOAB y del potencial. Requiere el código del proyecto semsimula.
- Latencia y throughput: ~1,1 s por paso de entrenamiento en A100 80 GB; no se documenta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-2B (este) | 76,57M | No disponible | 48,58 | CC-BY-4.0 | Hugging Face (PyTorch) |
| SR2 (0,53B) | 76,57M | No disponible | 58,32 | CC-BY-4.0 | Hugging Face (PyTorch) |
| GPT-2 emparejado 2B | 33,7M | 1.024 tokens (estándar GPT-2) | 42,69 | MIT (GPT-2 original) | Hugging Face |
| GPT-2 emparejado 0,53B | 33,7M | 1.024 tokens (estándar GPT-2) | 48,37 | MIT (GPT-2 original) | Hugging Face |

La comparación es de orientación, no de eficiencia like-for-like: el GPT-2 emparejado tiene 33,7M parámetros y ocho capas frente a las dos del modelo conservativo.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso comercial directo, pese a la licencia CC-BY-4.0.
- Solo inglés; sin capacidades multilingües.
- Perplejidad 13,8% peor que el GPT-2 emparejado en el mismo presupuesto de tokens.
- Riesgo de alucinación no evaluado; no se han publicado métricas de fidelidad ni de sesgo.
- El hallazgo de que el paso por capas se aleja del flujo continuo (0,92 nats) sugiere que la interpretación física del modelo se debilita con el entrenamiento; no debe asumirse como discretización exacta de una ley continua.
- Incompatibilidad con el ecosistema estándar de inferencia (vLLM, llama.cpp, Ollama, TGI); requiere código propio.
- El autor reconoce que las predicciones pre-registradas RT3, OC1 y OC2 fallaron, y DG1 fue refutada; el modelo es un experimento con resultados mixtos.
- La norma del gradiente superó 1.0 en una fracción significativa de pasos (máximo 15,0), lo que indica posible inestabilidad en el entrenamiento.
- Sin datos de cuantización ni de formato GGUF/safetensors confirmados; el repo es de 3,1 GB en PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- Modelo SR2 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Notas sobre runs de 2B tokens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Test de flujo por capas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experimentos de refinamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
