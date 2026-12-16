# johnrraymond/NanoJev-HE-Affine-Residual

## Resumen

NanoJev-HE-Affine-Residual (NJHE12A) es un artefacto de investigación publicado por John R. Raymond que implementa una corrección afín residual entrenada sobre el modelo padre NJHE10J2, un modelo afín congelado derivado de Qwen/Qwen3-0.6B. No es un modelo de lenguaje general: está especializado en puntuación de decisiones estratégicas dentro de un entorno de juego, y su rasgo diferencial es que la inferencia puede ejecutarse bajo cifrado homomórfico CKKS mediante OpenFHE, sin multiplicaciones secretas ni capas neuronales nuevas en línea.

El entrenamiento consistió en cuatro campañas de ocho rondas que produjeron 102 comparaciones contrafactuales de acciones, etiquetadas por resultados nativos del juego bajo una política de continuación fija, no por imitación de Qwen. El modelo conserva el embedding de tokens y la proyección públicos de Qwen, y añade una corrección afín compartida fusionada en los tres brazos, preservando los contrastes direccionales existentes.

Su relevancia es acotada pero técnica: demuestra que es posible ajustar un scorer de decisiones y evaluarlo íntegramente bajo CKKS con cero diferencias de acción o trayectoria frente a la evaluación en claro, con un error numérico máximo de aproximadamente 2,38e-8. Es un release exclusivamente de investigación, sin cualificación para producción ni para uso como modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo afín residual sobre proyección y embedding congelados de Qwen/Qwen3-0.6B; sin capas neuronales nuevas en línea |
| Parametros totales | No disponible (6.147 coeficientes de puntuación según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (`model.npz`, `residual.npz`, `base-model.npz`, `source-candidate.npz`) con manifiestos JSON y SHA256 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B como base congelada y de su versión afín NJHE10J2. Sobre esa estructura se aprende una corrección afín compartida ("residual") que se fusiona en los tres brazos del scorer, de modo que los contrastes direccionales preexistentes se mantienen. La card insiste en que no se añaden capas neuronales nuevas ni multiplicaciones secretas en línea, y que el embedding de tokens y la proyección públicos de Qwen siguen siendo necesarios para la inferencia. El circuito afín emplea 6.147 coeficientes de puntuación.

El entrenamiento se realizó mediante cuatro campañas de ocho rondas que generaron 102 comparaciones contrafactuales de acciones, etiquetadas por resultados nativos del juego bajo una política de continuación fija, en lugar de imitación supervisada de Qwen. La evaluación se hizo con dos campañas de seis rondas. No se publican detalles sobre volumen de tokens, composición del dataset, ni uso de RLHF o DPO. La innovación técnica destacable es la integración con cifrado homomórfico CKKS vía OpenFHE, con inferencia cifrada validada en 4.644 lecturas, cero fallbacks en claro, cero diferencias de acción o trayectoria respecto al scoring entrenado en claro y cero cambios de signo numéricos.

## Capacidades

- Puntuación de decisiones estratégicas en un entorno de juego concreto, no generación de lenguaje general.
- Evaluación bajo cifrado homomórfico CKKS mediante un worker OpenFHE compatible con el contrato del release padre.
- Ejecución en claro (`inference.Model(folder)`) para comparación, con verificación de hashes de payload.
- Carga del modelo consolidado sin pickle ni ejecución de código remoto.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el artefacto no es un modelo de lenguaje en el sentido habitual.

## Casos de uso

- Investigación en privacidad de inferencia: el modelo sirve como banco de pruebas para medir el coste y la fidelidad numérica de ejecutar un scorer afín bajo CKKS con OpenFHE, comparando la ruta cifrada con la ruta en claro sobre los mismos pesos.
- Validación de circuitos homomórficos: los 6.147 coeficientes de puntuación y el circuito afín compartido permiten reproducir experimentos de error numérico (máximo observado ~2,38e-8) y de cambio de signo en la decisión.
- Estudio de ajuste residual sobre modelos congelados: la corrección afín compartida fusionada en los tres brazos es un caso concreto para analizar cómo un ajuste de bajo rango altera la utilidad estratégica sin tocar el backbone.
- Evaluación contrafactual de políticas: las 102 comparaciones etiquetadas por resultados nativos del juego permiten reproducir el protocolo de etiquetado y comparar utilidad declarada entre modelo original, entrenado y Qwen nativo.
- Reproducibilidad de releases de investigación: el conjunto de manifiestos SHA256, `release.json` y ficheros NPZ permite auditar la procedencia de pesos y evidencias de evaluación saneadas.
- Benchmarking de latencia cifrada: la card reporta ms por lectura (106,17 original afín, 117,39 entrenado, 75,19 Qwen sin cifrar) como referencia para estudios de amortización temporal por lectura lógica.

## Benchmarks y rendimiento

| Metrica | Afin original | Afin entrenado | Qwen nativo |
|---|---:|---:|---:|
| Utilidad, seed 62029120 | -1,4886 | -0,1301 | -0,4954 |
| Utilidad, seed 62029121 | -3,6254 | -3,4796 | -4,0868 |
| Inferencia ms/lectura, seed cifrado emparejado (Qwen sin cifrar) | 106,17 | 117,39 | 75,19 |

Datos adicionales de la card: 4.644 lecturas cifradas en vivo, cero fallbacks en claro, cero diferencias de acción o trayectoria frente al scoring entrenado en claro, cero cambios de signo numéricos y error máximo aproximado de 2,38e-8. El gameplay bajo HE se evaluó en una sola seed. El slowdown observado del 10,6 % frente al afín cifrado original no se establece como sobrecoste intrínseco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto no es un modelo de lenguaje completo; el repositorio ocupa 0,0 GB y los pesos se distribuyen en ficheros NPZ pequeños.
- GPU recomendadas: no disponibles. La card no especifica requisitos de GPU.
- Cabe en GPU de consumo: no disponible como dato explícito; por el tamaño del repositorio (0,0 GB) y la naturaleza del scorer afín, el cuello de botella previsible es el worker OpenFHE, no la memoria de GPU.
- Opciones de despliegue: `inference.py` (ruta en claro), `live_he.py` con OpenFHE para CKKS, `rewrite.py` y `directional.py` del release padre. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la card reporta ms por lectura lógica de scoring (106,17 / 117,39 / 75,19 según columna). El tiempo de cifrado está amortizado por lectura lógica de scoring, no es latencia de petición aislada. El worker HE local coloca las claves en el mismo entorno; no es una certificación de privacidad distribuida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoJev-HE-Affine-Residual (NJHE12A) | No disponible (6.147 coeficientes de scoring) | No disponible | Utilidad -0,1301 y -3,4796 en dos seeds; ms/lectura 117,39 cifrado | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| NJHE10J2 (afín padre) | No disponible | No disponible | Utilidad -1,4886 y -3,6254; ms/lectura 106,17 cifrado | No disponible en la información | Hugging Face (enlace en la card) |
| Qwen/Qwen3-0.6B (base) | 0,6 B | No disponible en la información | Utilidad -0,4954 y -4,0868; ms/lectura 75,19 sin cifrar | No disponible en la información | Hugging Face |

No se dispone de comparativas con otros modelos de scoring bajo cifrado homomórfico en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: la card lo describe explícitamente como "specialized strategic decision scoring, not a general language model".
- Los resultados son preliminares y no constituyen una cualificación de inteligencia general ni de producción.
- El gameplay bajo HE se evaluó en una sola seed; la generalización entre seeds no está establecida.
- El slowdown del 10,6 % frente al afín cifrado original no se ha demostrado como sobrecoste intrínseco: ambos usan los mismos 6.147 coeficientes y el mismo circuito afín.
- El worker HE local coloca las claves en el mismo entorno; no es una certificación de privacidad distribuida.
- El tiempo de cifrado está amortizado por lectura lógica de scoring, no representa latencia de petición aislada.
- No se publican datos brutos de gameplay, claves, prompts ni logs específicos de máquina.
- Requiere el embedding de tokens y la proyección públicos de Qwen, además de un entorno OpenFHE compatible para la ruta cifrada.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero la card declara el release como "research-only", lo que introduce una restricción de uso declarada por el autor.
- No hay información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni limitaciones de contexto, porque el artefacto no opera como modelo generativo de texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/johnrraymond/NanoJev-HE-Affine-Residual
- Modelo padre NJHE10J2: https://huggingface.co/johnrraymond/NanoJev-HE-Affine
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
