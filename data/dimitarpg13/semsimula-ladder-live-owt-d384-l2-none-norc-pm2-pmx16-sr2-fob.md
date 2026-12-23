# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto Semantic Simulation (semsimula). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potenciales escalares, sin bloque de atención, entrenado sobre OpenWebText con 532,5 millones de tokens. Su nombre codifica la configuración: dimensión 384, 2 capas, 2 pozos de modo Poisson (PM2), 16 modos PMX, relajación SR2 y flujo de gradiente de primer orden (FO-b).

El modelo forma parte de un estudio escalonado (ladder study) pre-registrado que compara dinámicas de segundo orden (con velocidad e inercia) frente a dinámicas de primer orden (flujo de gradiente puro). Este checkpoint concreto es la variante de primer orden de PM2-PMX16 y alcanza una perplejidad de validación de 53,81 en bloques de 512 tokens, superando ligeramente a su gemelo de segundo orden (54,71) y situándose a la par del mejor modelo conservativo de la serie (FO-b-PMX-K16, 53,73).

Su relevancia es estrictamente científica: sirve como evidencia experimental sobre si la dinámica de segundo orden aporta ventajas en modelos conservativos con pozos de modo Poisson. No está pensado para producción ni para uso comercial general, y su licencia CC-BY-4.0 permite reutilización con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin bloque de atención; potencial gaussiano anisotrópico con pozos de modo Poisson, geometría riemanniana (métrica de Jacobi), integración BAOAB y espacio de Fock |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Semantic Simulation (semsimula), una línea de investigación que sustituye el mecanismo de atención por un sistema dinámico conservativo. La arquitectura emplea un potencial escalar gaussiano anisotrópico, pozos de modo Poisson (2 en esta variante) y 16 modos PMX, con una métrica riemanniana derivada de la métrica de Jacobi y geodesias riemannianas. La integración temporal se realiza mediante el esquema BAOAB (familia de integradores tipo Langevin) y el modelo opera en un espacio de Fock. No contiene bloques de atención ni sigue el paradigma transformer.

En esta variante concreta (sufijo `fob`), el modelo se entrena como un flujo de gradiente de primer orden puro: el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin variable de velocidad en ningún punto. El entrenamiento usa exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el presupuesto y calendario del ladder de generación 3, partiendo del paso 0 con semilla 0, igual que su gemelo de segundo orden y el par K=16. Los runs comparten los mismos lotes de entrenamiento y evaluación, por lo que las diferencias se miden de forma emparejada (correlación de 0,999 entre cambios de evaluación paso a paso). El estudio está pre-registrado en el repositorio `semsimula-paper`.

## Capacidades

- Generación de texto en inglés mediante pipeline `text-generation`.
- Modelado de lenguaje autorregresivo sobre bloques de hasta 512 tokens.
- Evaluación de perplejidad en el conjunto de validación de OpenWebText.
- Capacidad de investigación para ablación de mecanismos: comparación controlada de dinámicas de primer y segundo orden con presupuesto de tokens emparejado.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades especiales más allá de su naturaleza de modelo conservativo basado en física.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo permite estudiar empíricamente si un sistema dinámico conservativo sin atención puede modelar lenguaje con perplejidad competitiva en su escala, sirviendo como punto de comparación frente a transformers de tamaño similar.
- Ablación de dinámica de primer frente a segundo orden: al compartir lotes y semilla con su gemelo `sr2`, se usa para medir de forma emparejada el efecto de eliminar la inercia en el entrenamiento, con una diferencia observada de −1,6 % a favor del primer orden.
- Estudio de pozos de modo Poisson: la variante PM2 (2 pozos) frente a PM16 (16) y PM64 (64) permite analizar cómo el número de pozos afecta a la perplejidad y a la necesidad de dinámica de segundo orden.
- Reproducción de experimentos pre-registrados: el modelo y su configuración documentada sirven para replicar el ladder de generación 3 sobre OpenWebText con el mismo presupuesto de 532,5 millones de tokens.
- Docencia e investigación en modelos basados en energía y física: útil para ilustrar conceptos de potencial escalar, métrica de Jacobi, integradores BAOAB y espacio de Fock aplicados a modelado de lenguaje.
- Evaluación de perplejidad en benchmarks de lenguaje: puede emplearse como referencia de perplejidad (53,81 en bloque 512) para comparar métodos conservativos en el conjunto de validación de OpenWebText.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad de validación en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 53,81 |

Datos adicionales de la model card (declarados por el autor):

| Comparacion | Segundo orden | Primer orden (este modelo) | Diferencia |
|---|---:|---:|---:|
| OpenWebText con 2 pozos Poisson (PM2-PMX16) | 54,71 | 53,81 | −1,6 % |
| OpenWebText con 16 pozos Poisson (PMX-K16) | 54,24 | 53,73 | −0,9 % |
| OpenWebText sin pozos | 58,32 | 61,16 | +4,9 % |

El mejor valor registrado durante el entrenamiento fue 51,90 en el paso 31.000. Las tres últimas evaluaciones asentadas fueron 53,77, 53,90 y 53,76.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,3 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, aunque no se documenta el desglose de parámetros ni el pico de memoria en ejecución.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (0,3 GB) es plausible su ejecución en GPUs consumer como RTX 3090 o RTX 4090, pero el autor no publica requisitos.
- Cabe en GPU consumer: probable por tamaño, sin confirmación documentada.
- Opciones de despliegue: el modelo usa la librería `pytorch`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al no ser un transformer, el soporte en esos motores es improbable sin adaptación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula PM2-PMX16 FO-b (este) | no disponible | 512 | 53,81 | CC-BY-4.0 | Hugging Face |
| semsimula PM2-PMX16 SR2 (gemelo segundo orden) | no disponible | 512 | 54,71 | CC-BY-4.0 | Hugging Face |
| semsimula FO-b-PMX-K16 | no disponible | 512 | 53,73 | CC-BY-4.0 | Hugging Face |
| semsimula PMX (64 pozos) SR2 | no disponible | 512 | 54,63 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con transformers convencionales de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 512 tokens, insuficiente para tareas de contexto largo.
- Sin soporte documentado de tool calling, agentes, visión ni razonamiento multi-paso.
- Riesgo de alucinación no evaluado; no se han publicado métricas de fidelidad ni de seguridad.
- Sesgos: no se documenta análisis de sesgos; al entrenarse sobre OpenWebText, hereda los sesgos del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y su calidad en generación abierta no está caracterizada.
- La perplejidad de 53,81 es elevada en términos absolutos frente a transformers modernos; no debe interpretarse como un modelo competitivo para aplicaciones reales.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- Al no ser un transformer, la integración con ecosistemas estándar (vLLM, TGI, llama.cpp) no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Modelo FO-b-PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
