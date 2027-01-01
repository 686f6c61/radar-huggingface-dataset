# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2` (denominado SR2-NP en su model card) es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro de la familia SemSimula, una línea de trabajo que propone modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. El modelo se entrena desde cero sobre OpenWebText con aproximadamente 76,4 millones de parámetros y una longitud de contexto de bloque de 512 tokens, y se distingue por prescindir por completo de la fuerza de pares enrutada (sin red de score, sin enrutado top-k y sin potencial de pares): la única vía de interacción entre tokens son cinco canales de contexto enrutados por contenido (ξ).

Este checkpoint pertenece a la "Generation 3" del programa y funciona como brazo base de un estudio de ablación de mecanismos pre-registrado, destinado a medir qué capacidades se conservan cuando se elimina la fuerza de pares para abaratar la inferencia del núcleo conservativo. Su relevancia actual es principalmente metodológica: muestra que un modelo no transformer, sin bloque de atención y con integración exacta de los modos rígidos como osciladores amortiguados, puede alcanzar una perplejidad de validación cercana a su versión completa con fuerza de pares (58,51 frente a 58,32, una diferencia del 0,3 %). Tiene 708 descargas y 0 likes, y el repositorio ocupa 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula conservativa no transformer, sin bloque de atencion; nucleo lagrangiano con potencial escalar, integracion exacta de modos rigidos (osciladores amortiguados), integrador BAOAB, metricas de Riemann-Jacobi y 5 canales de contexto enrutados por contenido |
| Parametros totales | 76.434.307 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de bloque (dato de evaluacion; no se declara una ventana mayor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | repositorio PyTorch (0,6 GB); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SemSimula de tercera generación: un modelo de lenguaje conservativo formulado como sistema lagrangiano sobre un potencial escalar con geometría riemanniana (geodésicas riemannianas y métrica de Jacobi), donde los modos rígidos se integran de forma exacta como osciladores amortiguados mediante el esquema BAOAB (combinación de integradores de tipo Langevin/cinetic Fokker-Planck, CFC). No contiene bloque de atención ni mecanismo transformer convencional, y en esta variante concreta ("nophi", "none", "norc") se han eliminado la fuerza de pares enrutada V_φ, la red de score, el enrutado top-k y el potencial de pares; la interacción entre tokens se realiza únicamente a través de cinco canales de contexto ξ enrutados por contenido. Los tags de la model card mencionan además espacio de Fock, potencial gaussiano anisotrópico y "no-pair-force" y "multi-channel-xi".

Se entrenó desde cero sobre el dataset Skylion007/openwebtext con el mismo presupuesto de tokens, calendario y semilla que su hermano SR2 (que sí incluye la fuerza de pares). No se indica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. La evaluación corresponde a un estudio pre-registrado de ablación de mecanismos (`ladder-study`), con gradientes en vivo y "matched-token-budget". El mejor valor de perplejidad registrado (56,71) se alcanzó en el paso 31.000, el mismo paso en que SR2 obtuvo 56,49.

## Capacidades

- Generación de texto autoregresiva en inglés sobre bloques de hasta 512 tokens.
- Modelado de lenguaje con perplejidad competitiva frente a su versión con fuerza de pares (diferencia del 0,3 %).
- Memoria de contexto a corto plazo mediante los cinco canales de contexto enrutados por contenido.
- Copia de secuencias aleatorias repetidas con prestación intermedia (aproximadamente 9,0 nats en la segunda copia, frente a 6,2 de la variante SR2-NP-NC-XF y 1,40 nats de coste por token lejano recordado en la variante con lectura de registros de Fock).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: no disponible (declarado solo inglés).
- Capacidades especiales: modelo de investigación orientado a estudios de ablación de mecanismos (sin thinking mode, visión ni audio declarados).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de referencia reproducible para comparar modelos conservativos sin atención frente a transformers estándar, gracias a su configuración pre-registrada y a su presupuesto de tokens emparejado con SR2.
- Ablación de mecanismos de enrutado y pares: al aislar la fuerza de pares, permite medir el coste en perplejidad de eliminar esa vía de interacción (1,8 % frente a eliminar la fuerza en SR2 ya entrenado, y 0,3 % si se entrena sin ella), útil para diseñar arquitecturas más baratas en inferencia.
- Estudio de integradores físicos (BAOAB, modos exactos): plataforma para validar formulaciones lagrangianas y riemannianas de modelos de lenguaje, con métricas de perplejidad bien definidas.
- Benchmarks académicos de generación de texto corto: con bloques de 512 tokens y perplejidad declarada sobre OpenWebText, puede emplearse como baseline en artículos de investigación.
- Prototipado de decodificación y memoria de contexto: la evaluación de copia de secuencias repetidas permite estudiar capacidades de memoria sin atención.
- Generación de texto de bajo coste en entornos de investigación: al no tener bloque de atención ni fuerza de pares, el cálculo por token puede resultar más sencillo de analizar y reproducir en entornos académicos.
- Evaluación educativa: adecuado para demostrar cómo se construye un LM sin atención y cómo se mide su rendimiento con perplejidad.

## Benchmarks y rendimiento

| Modelo | Fuerza de pares | Parametros | PPL en validacion (bloque 512) | Diferencia frente a este modelo | Frente a GPT-2 |
|---|---|---|---|---|---|
| **SR2-NP (este modelo)** | ninguna | 76.434.307 | **58,51** | — | 1,175x |
| SR2 (Gen 3) | entrenado con ella | 76.572.110 | 58,32 | +0,3 % | 1,171x |
| K4-R6 (Gen 3, banco menor) | entrenado con ella | 64.761.802 | 59,61 | -1,8 % | 1,197x |
| Brazo gpt2-matched | no aplica | no disponible | 49,81 | +17,5 % | 1,000x |

Datos adicionales de la model card: la perplejidad "settled" es la media de las tres últimas evaluaciones cada 500 pasos en bloque 512 (58,45 / 58,54 / 58,55); el mejor valor fue 56,71 en el paso 31.000. Este modelo tiene 137.803 parámetros menos que SR2 (la diferencia corresponde a la fuerza de pares, la cabeza de score y su escala por capa). Sobre 16 ventanas de validación de 512 tokens, SR2-NP lee 58,41 en la misma comparación en la que SR2 sin fuerza de pares da 59,36.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,6 GB en el repositorio; con aproximadamente 76,4 M de parámetros en precisión completa (FP32) serían unos 0,3 GB de pesos, por lo que cabe holgadamente en GPUs de consumo de 4-8 GB (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- No se dispone de datos de cuantización (no se declara GGUF, GPTQ ni AWQ), por lo que no hay cifras de VRAM cuantizada.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; también puede ejecutarse en CPU para pruebas de laboratorio.
- Opciones de despliegue: la librería declarada es PyTorch; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI, y dado que no es una arquitectura transformer convencional, su compatibilidad con esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **SR2-NP (este modelo)** | 76,4 M | 512 (bloque de evaluacion) | 58,51 | CC-BY-4.0 | Hugging Face |
| SR2 (Gen 3) | 76,6 M | 512 (bloque de evaluacion) | 58,32 | CC-BY-4.0 | Hugging Face |
| SR2-NP-NC-XF (atencion conservativa) | no disponible | 512 (bloque de evaluacion) | 58,78 | CC-BY-4.0 | Hugging Face |
| SR2-NP-NC-RC (registros Fock) | no disponible | 512 (bloque de evaluacion) | 64,06 | CC-BY-4.0 | Hugging Face |
| K4-R6 | 64,8 M | 512 (bloque de evaluacion) | 59,61 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos externos de la misma categoría fuera de la familia SemSimula. La model card indica que este modelo rinde 1,175 veces la perplejidad de GPT-2 (dato tomado de la tabla del autor).

## Limitaciones y advertencias

- Modelo de investigación (tags `research`, `pre-registered`): no está validado para producción ni se han declarado pruebas de robustez.
- Riesgo de alucinación alto e inquietante: es un LM entrenado desde cero con 76 M de parámetros y no se han publicado evaluaciones de factualidad; no debe usarse en aplicaciones sensibles sin validación externa.
- Solo está entrenado y evaluado en inglés; el soporte de otros idiomas no está disponible.
- La longitud de contexto verificada es de 512 tokens; no se declara ventana superior, lo que limita tareas de contexto largo.
- La arquitectura no es transformer ni contiene bloque de atención: los pilotos estándar de despliegue (vLLM, TGI, llama.cpp) pueden no soportarla.
- El repositorio no declara el formato de pesos (safetensors/GGUF): revise la compatibilidad con el framework PyTorch antes de integrarlo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se declaran condiciones adicionales; verifique el cumplimiento de atribución al redistribuir.
- No se han publicado mediciones de latencia, throughput ni cuantización; las estimaciones de hardware deben considerarse orientativas.
- Los resultados de benchmarks son autor-declarados (`verified: false`); no han sido replicados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (modelo hermano con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- SR2-NC (sin término de contenido en los canales): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- SR2-NP-NC-XF (canales de media móvil con atención conservativa): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2
- SR2-NP-NC-RC (canales de media móvil con ruta de registro): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-nophi-xinc-sr2
- K4-R6: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 de fuerza de pares de campo medio: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Colección de canales de contexto sin término de contenido: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
