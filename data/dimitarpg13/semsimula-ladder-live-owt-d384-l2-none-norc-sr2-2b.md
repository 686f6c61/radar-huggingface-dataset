# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b` (SR2-2B) es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, con integración exacta de los modos rígidos como osciladores amortiguados. El modelo tiene 76.572.110 parámetros (35.427.080 de ellos en el banco Vθ de ocho pozos), dos capas y una dimensión de modelo de 384, y se entrenó sobre OpenWebText durante 130.000 pasos, equivalentes a 2,13 mil millones de tokens.

La relevancia de esta ficha es metodológica: SR2-2B es la versión de SR2 entrenada con cuatro veces más tokens (2,13B frente a 0,53B) manteniendo constante todo lo demás, dentro de un estudio de escalera con predicciones pre-registradas. El resultado principal es que el modelo conservativo gana más con datos que su GPT-2 emparejado (−16,7% de perplejidad frente a −11,7%), estrechando la brecha de 20,6% a 13,8%, aunque su paso por capa deja de aproximar un flujo continuo (0,92 nats de desviación frente a 0,10 en la versión de 0,53B). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención (attention-free), basado en potencial escalar, mecánica lagrangiana y geometría riemanniana (métrica de Jacobi); integrador exacto tipo BAOAB con osciladores amortiguados para modos rígidos |
| Parametros totales | 76.572.110 (35.427.080 en el banco Vθ de ocho pozos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería pytorch); tamaño del repositorio 3,1 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de modelos de lenguaje conservativos: en lugar de atención, el estado se propaga mediante un paso de capa derivado de un potencial escalar con dinámica lagrangiana, integrado de forma exacta (esquema BAOAB con integrador exacto para los modos rígidos). La arquitectura incorpora un banco de potencial Vθ con ocho pozos en la capa 0 y tres pozos en la capa 1 tras el entrenamiento, y se apoya en geometría riemanniana (geodésicas y métrica de Jacobi) para definir el flujo entre capas. Según la model card, la inferencia tiene memoria constante, una propiedad derivada de la ausencia de atención.

El entrenamiento se realizó sobre OpenWebText con 130.000 pasos × 32 × 512 = 2.129.920.000 tokens exactos (unos 28 tokens por parámetro), muestreando ventanas aleatorias con reemplazo de un pool de 2,0B tokens de OpenWebText (aproximadamente 1,07 pasadas). El pool se reconstruyó desde el mismo flujo antes de esta ejecución y el fichero de validación es el original de la escalera. Se usaron dos sesiones de Colab sobre una A100 de 80 GB a unos 1,1 s por paso, con reanudación desde el autosave del paso 76.993 restaurando optimizador y muestreador de lotes; las reevaluaciones de los pasos 77.000–78.500 concuerdan con la sesión 1 dentro del 0,3%. No se registraron disparos de watchdog ni pasos omitidos. La norma global del gradiente superó 1,0 en 355 de 1.593 pasos registrados de la fase estable y en 448 de 910 pasos de decaimiento (máximo 15,0).

## Capacidades

- Generación de texto en inglés, con perplejidad de validación de 48,58 en bloques de 512 tokens sobre OpenWebText.
- Modelado de lenguaje autorregresivo sin atención, con memoria constante durante la inferencia.
- Integración exacta de modos rígidos mediante osciladores amortiguados, lo que permite pasos de capa estables sin pasos de tiempo arbitrariamente pequeños.
- Capacidad de estudio de mecanismos: la arquitectura expone el número de pozos por capa (ablation de mecanismo), lo que permite analizar qué componentes sostienen el rendimiento.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de medida controlado para estudiar si los modelos conservativos escalan con datos igual que un transformer emparejado; su valor está en la comparación con el GPT-2 de 2,13B tokens de la misma escalera.
- Estudios de ablación de mecanismos: el banco Vθ con ocho pozos en la capa 0 y tres en la capa 1 permite cuantificar el coste de retirar pozos (por ejemplo, siete pozos en la capa 0 cuestan +60,7% de perplejidad), útil para analizar interpretabilidad estructural.
- Validación de integradores numéricos: al usar un integrador exacto BAOAB con osciladores amortiguados, el modelo es un banco de pruebas para métodos de integración de sistemas rígidos en aprendizaje profundo.
- Análisis de la relación entre profundidad discreta y flujo continuo: el hallazgo de que el paso por capa se aleja 0,92 nats de su ley continua tras 2B tokens lo convierte en un caso de estudio sobre cuándo un modelo discreto deja de aproximar un flujo.
- Experimentos de eficiencia de memoria: la propiedad de memoria constante en inferencia (sin atención) permite medir el coste real de generar secuencias largas en comparación con transformers de tamaño similar.
- Reproducción de estudios pre-registrados: la model card documenta predicciones registradas antes de los resultados (RT3, DG1, DG2, OC1–OC3), lo que permite replicar el protocolo y auditar el sesgo de publicación en investigación de arquitecturas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Modelo | Tokens | Perplejidad asentada (bloque 512, OpenWebText val) | Frente a SR2-2B | Frente al GPT-2 emparejado en su presupuesto |
|---|---:|---:|---:|---:|
| SR2-2B (este modelo) | 2,13B | 48,58 | — | 1,138× |
| SR2 (mismo modelo a 0,53B) | 0,53B | 58,32 | −16,7% | 1,206× |
| GPT-2 emparejado a 2B (G2B) | 2,13B | 42,69 | +13,8% | 1,000× |
| GPT-2 emparejado a 0,53B, mismo schedule (W2) | 0,53B | 48,37 | +0,4% | 1,000× |

Detalles de la métrica: la perplejidad asentada de 48,58 es la media de las tres últimas evaluaciones (48,36, 49,19 y 48,21); el mejor valor fue 47,56 en el paso 126.500 y el final 48,21. La ganancia por decaimiento de la tasa de aprendizaje fue de 0,220 nats (error estándar 0,011), frente a 0,368 nats del GPT-2 a 2B. La comparación de parámetros no es homogénea: el GPT-2 emparejado tiene 33,7M de parámetros y ocho capas frente a los dos capas y 76,6M de SR2-2B; el autor indica que las ratios son orientativas y no una comparación de eficiencia equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 76,57M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,3 GB, y el repositorio completo pesa 3,1 GB (incluye checkpoints y artefactos de entrenamiento).
- GPU recomendadas: el entrenamiento se realizó en una A100 de 80 GB (dos sesiones de Colab, ~1,1 s por paso). Para inferencia, el tamaño del modelo permite ejecutarlo en GPUs de consumo, aunque no se publican mediciones específicas.
- Cabe en GPU de consumo: sí, por tamaño de parámetros, pero no hay datos publicados de latencia ni de compatibilidad con runtimes optimizados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es PyTorch, y la arquitectura no transformer y sin atención implica que los motores estándar de inferencia para transformers probablemente no lo soporten sin adaptación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Perplejidad (OpenWebText val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| SR2-2B (este modelo) | 76,57M | 2 | No disponible | 48,58 | CC-BY-4.0 | Hugging Face |
| SR2 (0,53B tokens) | 76,57M | 2 | No disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado a 2B (G2B) | 33,7M | 8 | No disponible | 42,69 | No disponible en esta ficha | Hugging Face (colección del autor) |
| GPT-2 emparejado a 0,53B (W2) | No disponible | No disponible | No disponible | 48,37 | No disponible en esta ficha | Hugging Face (colección del autor) |

La comparativa relevante es interna a la escalera del proyecto: el modelo conservativo queda un 13,8% por encima del GPT-2 emparejado a igual presupuesto de tokens, mientras que a 0,53B la brecha era del 20,6%. No se dispone de comparación con modelos de lenguaje estándar de tamaño similar fuera de esta escalera.

## Limitaciones y advertencias

- Es un modelo de investigación con fines de estudio de mecanismos; no está pensado para uso en producción ni para aplicaciones de cara al usuario.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- La perplejidad de validación (48,58) es peor que la de su GPT-2 emparejado (42,69) con el mismo presupuesto de tokens; la brecha se estrecha con datos pero no se cierra.
- El paso por capa deja de aproximar un flujo continuo tras 2B tokens (0,92 nats de desviación frente a 0,10 a 0,53B), lo que limita la interpretación del modelo como discretización de una dinámica continua.
- La norma del gradiente superó 1,0 en una fracción considerable de pasos (355 de 1.593 en fase estable; 448 de 910 en decaimiento, máximo 15,0), lo que indica inestabilidad de entrenamiento no trivial.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni documentación de seguridad.
- No se documentan mitigaciones de sesgos ni evaluación de alucinación; al entrenarse sobre OpenWebText hereda los sesgos del corpus.
- Las métricas declaradas en la model card están marcadas como no verificadas (`verified: false`).
- No hay soporte documentado de cuantización, tool calling ni integración con motores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- SR2 (versión de 0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección de modelos de 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (escalera de 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del proyecto (Two_Billion_Token_Runs.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Test de flujo por capa (The_Per_Layer_Flow_Test.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experimentos de refinamiento y paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
