# islamsidratul/Muse-Glimmer-1.5-30B-GSQ-UPMIX-GGUF

## Resumen

Muse Glimmer 1.5 30B GSQ-UPMIX es una cuantización en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B (meta-models), orientada a ejecutar un modelo de aproximadamente 30.000 millones de parámetros con capacidad de visión y ventanas de contexto de hasta 1.048.576 tokens en una GPU de 16 GB de VRAM. La build emplea cuantización de precisión mixta GSQ (con imatrix y técnicas RCO) desarrollada por ISTA-DASLab sobre la que el autor, islamsidratul, sustituye 207 tensores por versiones de mayor precisión sin degradar ninguno, aprovechando el margen libre de la tarjeta.

El repositorio incluye tres ficheros: el modelo principal en IQ3_S (15,49 GB), un drafter DFlash2 para decodificación especulativa (menos de 1 GB) y el codificador de visión mmproj en Q8_0 (2,06 GB). Con una caché KV cuantizada a 8 bits, el conjunto ocupa aproximadamente 12,79 GB en GPU y 2,69 GB en RAM, con un pico medido de 15.736 MiB de 16.311 MiB disponibles.

Es relevante porque demuestra que un modelo multimodal de 30B con contexto de centenas de miles de tokens puede desplegarse en hardware de consumo (RTX 5060 Ti 16 GB) manteniendo velocidades de 55 tokens por segundo con decodificación especulativa, una combinación hasta ahora limitada a GPUs de centro de datos o a modelos mucho más pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,9B según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); 256k recomendado para 16 GB |
| Tipos de cuantizacion | GSQ-UPMIX IQ3_S (3,86 bits/peso en GPU); drafter Q2_K-selQ4; mmproj Q8_0; caché KV 8-bit (q8_0) o 4-bit |
| Idiomas soportados | Inglés y bengalí (bangla) documentados en pruebas de velocidad; conjunto completo no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, build b13550 o superior) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de meta-models, y esta build es una cuantización posterior (relación `quantized`). La model card no detalla la arquitectura interna (número de capas, configuración de atención, tipo de transformer o posibles componentes híbridos), ni los datos de entrenamiento del modelo original. Sí se documenta que el pipeline es `image-text-to-text`, con un codificador de visión separado en el fichero mmproj.

La innovación técnica de esta build reside en la cuantización. Se parte de la build GSQ-RCO IQ3_S de ISTA-DASLab, que usa imatrix y precisión mixta para asignar distintos niveles de cuantización a cada tensor. El autor reasigna 207 tensores a versiones de mayor precisión dentro del presupuesto de 16 GB, sin reducir ninguno, y añade un drafter DFlash2 de menos de 1 GB que habilita decodificación especulativa en llama.cpp (`--spec-type draft-dflash2`, hasta 7 tokens de borrador). El codificador de visión se mantiene sin cambios y se ejecuta en RAM del sistema (`--no-mmproj-offload`).

## Capacidades

- Generación de texto conversacional en inglés y bengalí.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text) mediante el fichero mmproj.
- Razonamiento y modo de pensamiento: la model card menciona el cómputo de tokens "thinking included" en sus pruebas.
- Long-context: ventanas de hasta 1M de tokens, con 256k validado en pruebas reales (hasta 252k tokens de prompt).
- Decodificación especulativa con DFlash2, especialmente eficaz en código y llamadas a herramientas.
- Compatible con el servidor de llama.cpp con plantilla Jinja (`--jinja`), lo que habilita tool calling y formatos estructurados según la plantilla del modelo base.
- Capacidad multimodal con el codificador de visión en RAM, sin ocupar VRAM.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistente local de programación con contexto de repositorio completo: con 256k tokens de ventana y 69 t/s en código con drafter, el modelo puede mantener en contexto múltiples ficheros y editar código dentro de un bucle de tool calling.
- Análisis de documentos extensos (informes, contratos, expedientes): la ventana de 256k permite procesar decenas de miles de palabras en un solo prompt a velocidades de lectura superiores a 700 t/s, sin recuperación fragmentada.
- Procesamiento de imagen con texto en local: clasificación de capturas, extracción de información de formularios o descripción de diagramas usando el mmproj, útil cuando no se puede enviar contenido a la nube.
- Agentes conversacionales multi-turno para atención al cliente: la ventana larga y el soporte de llamadas a herramientas permiten mantener historiales extensos y consultar APIs externas.
- Asistencia en lengua bengalí: es uno de los pocos modelos cuantizados con soporte documentado de bengalí a 48 t/s, útil para aplicaciones en regiones donde es idioma principal.
- Evaluación e investigación de cuantización: el repositorio publica presupuestos de memoria, curvas de perplejidad y ajustes de llama.cpp reproducibles, útil para estudiar precisión mixta y decodificación especulativa en hardware de consumo.
- Generación acelerada de respuestas en entornos headless: con la GPU dedicada por completo al modelo (sin escritorio), se mantiene un pico estable de 15,7 GB incluso con prompts de 252k tokens.

## Benchmarks y rendimiento

La model card incluye datos de velocidad y perplejidad, pero no benchmarks estandarizados (MMLU, HumanEval, GSM8K) completos en la información disponible. Los datos medidos son:

| Metrica | Valor |
|---|---|
| Velocidad media de respuesta (RTX 5060 Ti 16 GB, 256k, caché 8-bit) | 55 t/s con drafter, 30 t/s sin drafter |
| Velocidad en código / inglés / bengalí con drafter | 69 / 56 / 48 t/s |
| Velocidad media en el conjunto de pruebas (462.000 tokens generados) | 75 t/s |
| Velocidad de lectura con prompt de 14k / 48k / 252k tokens | 1.085 / 1.018 / 712 t/s |
| Pico de VRAM medido a 256k | 15.736 de 16.311 MiB |
| Tamaño de caché KV | 1,7 GiB (8-bit) / 0,9 GiB (4-bit) a 256k; 6,9 GiB / 3,7 GiB a 1M |

La model card menciona una tabla de perplejidad comparativa (bengalí, código, inglés) cuya parte visible en la información proporcionada queda truncada y no permite reproducir cifras concretas. No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM: 12,79 GB en GPU para el modelo IQ3_S más 1 GB para el drafter; 2,69 GB en RAM para la tabla de tokens y 2,06 GB en RAM para el mmproj. Con caché KV 8-bit a 256k el pico total medido es de 15.736 MiB.
- GPU recomendada: RTX 5060 Ti 16 GB es la tarjeta sobre la que se han publicado las mediciones. Cualquier GPU de 16 GB o más (RTX 4080, RTX 5080, RTX 4090, A100, H100) puede ejecutarlo; con más VRAM se puede ampliar el contexto hasta 1M o usar caché KV de 16 bits.
- GPU de consumo: cabe en una tarjeta de 16 GB, siempre que esté dedicada al modelo (sin monitor ni aceleración por hardware en otras aplicaciones). En tarjetas de 8-12 GB no cabe esta build con contexto largo.
- Ajustes si no cabe: caché KV q8_0/q4_0 ahorra 0,4 GB; q4_0 en ambos ahorra 0,9 GB; reducir contexto a 131.072 ahorra 0,9 GB; omitir el drafter ahorra 1 GB o más.
- Despliegue: llama.cpp (build b13550 o posterior), con `llama-server` y los parámetros publicados; no se documenta compatibilidad verificada con vLLM, TGI u Ollama.
- Latencia y throughput: 55 t/s medios con decodificación especulativa; 75 t/s medios en el conjunto de pruebas agregado; lectura de prompts largos entre 712 y 1.085 t/s según longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B GSQ-UPMIX (esta build) | ~27,9B | 1M (256k en 16 GB) | 55 t/s medios en RTX 5060 Ti 16 GB; perplejidad propia publicada | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.5 30B GSQ-RCO IQ3_S (ISTA-DASLab) | ~27,9B | 1M (según modelo base) | Base de esta build; menor precisión en 207 tensores | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.5 30B (modelo base, meta-models) | ~27,9B | 1M | BF16; requiere mucha más VRAM que esta build | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos de tamaño o tarea similares (por ejemplo, otros modelos multimodales de ~30B en GGUF).

## Limitaciones y advertencias

- Esta build está dimensionada para dedicar toda la GPU de 16 GB al modelo: con un escritorio gráfico o aplicaciones con aceleración por hardware activa no cabe a 256k de contexto; el autor recomienda GPU integrada, segunda GPU o modo headless.
- El pico de memoria se mantuvo estable hasta 252k tokens, pero el contexto de 1M no se ha probado empíricamente en esta build; los valores de 512k y 1M proceden de cálculos de la caché.
- La cuantización IQ3_S a 3,86 bits por peso introduce pérdida de precisión frente al modelo BF16; la model card publica perplejidades comparativas, pero no benchmarks de tareas que permitan cuantificar esa pérdida.
- El drafter de decodificación especulativa puede generar borradores incorrectos; su efecto en precisión final no se cuantifica en la documentación disponible.
- Idiomas documentados: inglés y bengalí. No hay información sobre el conjunto completo de idiomas del modelo base.
- Los detalles de entrenamiento (datos, alineamiento, RLHF/DPO) no están documentados en la información proporcionada, por lo que no se pueden evaluar sesgos ni alucinaciones específicos.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución del modelo base y de la build de cuantización de terceros.
- Requiere llama.cpp build b13550 o superior para el fichero de visión; versiones anteriores pueden no cargar el mmproj.
- El fichero mmproj no aparece en el panel de compatibilidad de hardware de Hugging Face y debe descargarse manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/islamsidratul/Muse-Glimmer-1.5-30B-GSQ-UPMIX-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build GSQ-RCO original: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Fichero del modelo: https://huggingface.co/islamsidratul/Muse-Glimmer-1.5-30B-GSQ-UPMIX-GGUF/resolve/main/Muse-Glimmer-1.5-30B-GSQ-UPMIX-IQ3_S.gguf
- Drafter DFlash2: https://huggingface.co/islamsidratul/Muse-Glimmer-1.5-30B-GSQ-UPMIX-GGUF/resolve/main/dflash-Muse-Glimmer-1.5-30B-Q2_K-selQ4.gguf
- Codificador de visión: https://huggingface.co/islamsidratul/Muse-Glimmer-1.5-30B-GSQ-UPMIX-GGUF/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf
- Papers referenciados en los tags: arXiv:2604.18556 y arXiv:2605.00649
