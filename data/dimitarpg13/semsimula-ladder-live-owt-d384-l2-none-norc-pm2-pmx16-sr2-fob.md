# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia "Semantic Simulation" (semsimula). Se trata de un modelo de tercera generación entrenado como un flujo de gradiente de primer orden verdadero (first-order gradient flow) sobre un potencial conservativo con dos pozos de modo Poisson (PM2) y 16 modos rígidos (PMX16). El modelo forma parte de un estudio emparejado ("ladder study") pre-registrado que compara, con presupuesto de tokens idéntico, dinámicas de primer orden frente a segundo orden.

La relevancia del modelo es metodológica más que de producto: es un experimento controlado que aísla el efecto de la dinámica de segundo orden (velocidad e inercia) en el núcleo conservativo de la arquitectura. El resultado declarado por el autor es que, con dos pozos, el modelo de primer orden (53,81 de perplejidad) supera a su gemelo de segundo orden (54,71), una mejora del −1,6% medida de forma emparejada por paso. Esto cuestiona la necesidad de dinámicas de segundo orden cuando existen pozos de potencial.

Arquitectónicamente es un modelo no-transformer, libre de atención, basado en mecánica lagrangiana, geometría riemanniana y potenciales gaussianos anisótropos, con inferencia de memoria constante. Se entrenó sobre OpenWebText con 532,5 millones de tokens y una dimensión de modelo de 384. La licencia es CC-BY-4.0 y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, libre de atención; modelo de lenguaje conservativo basado en potencial escalar, mecánica lagrangiana, flujo de gradiente de primer orden, pozos de modo Poisson y geometría riemanniana (métrica de Jacobi) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible (pesos en PyTorch; sin GGUF publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoint nativo); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación de la familia semsimula y se describe como un "conservative-language-model": en lugar de atención, la dinámica interna se formula como un sistema físico con un potencial escalar conservativo. La variante concreta combina dos pozos de modo Poisson (PM2), 16 modos rígidos (PMX16), un potencial gaussiano anisótropo y una integración tipo BAOAB sobre una geometría riemanniana definida por la métrica de Jacobi. El modelo se entrena como un flujo de gradiente de primer orden verdadero: el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin variable de velocidad en ningún punto. La inferencia es de memoria constante por construcción, al no requerir caché de atención.

El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 de batch × 512 de bloque), con el mismo calendario y presupuesto que el resto de la escalera Gen 3, partiendo del paso 0 con semilla 0 igual que su gemelo de segundo orden y el par K=16. Al compartir los mismos lotes de entrenamiento y evaluación, las diferencias se miden de forma emparejada (correlación de 0,999 entre los cambios de evaluación paso a paso). El estudio es pre-registrado en el repositorio GitHub del autor. No se indica en la información disponible si hubo RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés sobre dominio general (OpenWebText).
- Modelado de lenguaje a nivel de token con perplejidad competitiva dentro de su familia de experimentos.
- Inferencia de memoria constante, sin caché de atención, adecuada para secuencias largas con recursos acotados.
- Capacidad de ablación controlada: sirve como referencia de primer orden frente a su gemelo de segundo orden para estudiar el efecto de la inercia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Multilingüe: no; solo inglés.
- Capacidades especiales: no se documentan modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar si la dinámica de segundo orden aporta ventaja frente a un flujo de gradiente de primer orden, con presupuesto de tokens y semilla fijados.
- Ablación de mecanismos físicos: al compartir lotes con su gemelo, permite medir de forma emparejada el efecto de los pozos de modo Poisson y de los modos rígidos sobre la perplejidad.
- Estudio de eficiencia de memoria en inferencia: su naturaleza libre de atención y de memoria constante lo hace útil para experimentos donde la ventana de contexto crece y la caché KV sería prohibitiva.
- Reproducción de resultados pre-registrados: investigadores pueden reentrenar o evaluar el checkpoint contra el protocolo publicado (32.500 pasos, 532,5M tokens, bloques de 512) para verificar el −1,6% declarado.
- Docencia y divulgación sobre modelos basados en energía: ilustra de forma concreta cómo un potencial escalar y una integración tipo BAOAB pueden sustituir a la atención en un modelo de lenguaje.
- Generación de texto de dominio general en inglés para experimentos de perplejidad: útil como línea base en comparativas internas de la escalera Gen 3, no como modelo de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad a bloque 512:

| Modelo | Dinámica | Pozos | Perplejidad (validación, bloque 512) |
|---|---|---:|---:|
| semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob (este modelo) | Primer orden | 2 | 53,81 (asentado; media de 53,77, 53,90, 53,76) |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2 (gemelo) | Segundo orden | 2 | 54,71 |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob | Primer orden | 16 | 53,73 |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2 | Segundo orden | 16 | 54,24 |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob | Primer orden | 64 | 54,02 |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2 | Segundo orden | 64 | 54,63 |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob | Primer orden | 0 | 61,16 |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2 | Segundo orden | 0 | 58,32 |

Mejor valor registrado de este modelo: 51,90 en el paso 31.000. Diferencia emparejada por paso frente a su gemelo de segundo orden: −1,63% (dispersión 0,14%). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB, lo que sugiere que el checkpoint completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamaño de repositorio, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargarlo.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio; no confirmado explícitamente.
- Opciones de despliegue: el modelo es PyTorch nativo (library_name: pytorch). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser no-transformer y libre de atención, es poco probable que funcione en los runners estándar sin código específico del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-PMX16) | no disponible | no disponible (bloques de 512) | 53,81 | CC-BY-4.0 | Hugging Face |
| Gemelo de segundo orden (PM2-PMX16-SR2) | no disponible | no disponible | 54,71 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 (mejor conservativo de la escalera) | no disponible | no disponible | 53,73 | CC-BY-4.0 | Hugging Face |
| SR2 sin pozos (segundo orden) | no disponible | no disponible | 58,32 | CC-BY-4.0 | Hugging Face |

La comparación relevante es interna a la familia semsimula, ya que no se dispone de datos de perplejidad de modelos transformer de tamaño comparable en la información proporcionada. No disponible para comparativas externas.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo inglés; sin capacidades multilingües documentadas.
- Entrenado únicamente sobre OpenWebText, por lo que hereda los sesgos y la distribución de ese corpus (texto web en inglés, predominantemente de 2017-2019).
- Riesgo de alucinación no evaluado; no se han publicado métricas de fidelidad o factualidad.
- Longitud de contexto no documentada; el entrenamiento y la evaluación se hicieron con bloques de 512 tokens, por lo que no hay garantías más allá de esa longitud.
- Resultados de perplejidad declarados por el autor y marcados como no verificados (verified: false); la mejora del −1,6% es pequeña y debe interpretarse dentro de un estudio emparejado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación no hay garantías de idoneidad.
- No se documenta soporte para tool calling, agentes, visión ni modo de razonamiento.
- La ausencia de atención y de soporte en runners estándar (vLLM, llama.cpp) implica que el despliegue requiere código específico del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Mejor conservativo de la escalera (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Colección first-vs-second-order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (OpenWebText ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Repositorio GitHub del autor (documento de pre-registro First_vs_Second_Order_Series.md): https://github.com/dimitarpg1
