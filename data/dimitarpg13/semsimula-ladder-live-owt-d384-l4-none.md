# dimitarpg13/semsimula-ladder-live-owt-d384-l4-none

## Resumen
`semsimula-ladder-live-owt-d384-l4-none` es un modelo de lenguaje experimental de tipo *energy-based* y mecánica lagrangiana, desarrollado por el usuario `dimitarpg13` dentro del programa de investigación SemSimula (arquitectura Fock-PARFLM, generación 3). No es un transformer: carece de bloque de atención y sustituye el mecanismo habitual por un potencial escalar anisótropo gaussiano, registros virtuales y un canal inverso, integrado numéricamente con los esquemas cFC y BAOAB. Resuelve el problema de investigar mecanismos alternativos de modelado de lenguaje bajo un presupuesto de cómputo y tokens estrictamente igualado.

El modelo tiene 76,8 M de parámetros, profundidad L=4 y ventana de bloques de 512 tokens durante evaluación, y se entrenó sobre OpenWebText hasta 532.480.000 tokens (32.500 pasos de 32 × 512 tokens). Su relevancia ahora es metodológica: con gradientes "live" en los canales Vφ y ξ, alcanza una perplejidad de validación de 50,10, frente a 71,75 de su gemelo de la generación 2 con fuentes desconectadas, y prácticamente empata con un GPT-2 ajustado al mismo presupuesto de tokens (49,81) pese a no igualar el número de parámetros.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM de tipo conservativo (sin bloque de atención, no transformer): potential escalar anisotrópico gaussiano, registros virtuales en espacio de Fock, canal inverso, geometría riemanniana con métrica de Jacobi, integración cFC/BAOAB |
| Parametros totales | 76,8 millones (aprox. 19 M corresponden a la cabeza de salida no atada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque usado en validación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería declarada: pytorch); repositorio de 0,6 GB |

## Arquitectura y entrenamiento
Arquitectura no transformer de tipo *energy-based*: el modelo define un potencial escalar anisótropo gaussiano con un campo de intercambio desactivado ("no exchange field"), un registro virtual por token en espacio de Fock y un canal inverso que aplica fuerza de registro a token. La dinámica se integra con los métodos cFC y BAOAB y se interpreta con geometría riemanniana mediante la métrica de Jacobi. La variante es "Fock-PARFLM with the reverse channel on and no exchange field, L=4", con profundidad L=4.

Se entrenó sobre `Skylion007/openwebtext` con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todos los brazos Gen 2 y al GPT-2 emparejado de su tabla comparativa. La innovación clave de la generación 3 es que las rutas de gradiente están activas (`vphi_grad_path='live'`, `xi_grad_path='live'` en `model_parf_multixi.py`): los tokens previos reciben gradiente a través de Vφ como fuentes de pares y a través de ξ en los canales de contexto, con el forward bit-idéntico al del gemelo Gen 2. El pre-registro se congeló en el paso 3.000 (punto 57, banda 52–63). El entrenamiento registró 0 activaciones de watchdog, 0 picos de gradiente y una tasa de clipping del 0,5 %, repartido en dos sesiones de Colab con reanudación desde el checkpoint de 27.000 pasos. No se documenta RLHF ni DPO.

## Capacidades
- Generación de texto autoregresiva sobre bloques de 512 tokens en inglés.
- Modelado de lenguaje con descomposición en dinámica de partículas conservativa (formulación energética en lugar de softmax clásico de atención).
- Entrenamiento con gradientes propagados a tokens previos a través de canales de contexto y fuentes de pares (generación 3).
- Estructura con registros virtuales y canal inverso, lo que permite estudiar atribución de la información entre tokens.
- Capacidades multilingües: no disponibles (solo inglés).
- Tool calling, agentes, razonamiento multi-paso, visión y audio: no disponibles.

## Casos de uso
- Investigación en arquitecturas *energy-based* no transformer: el modelo sirve como brazo ablation L=4 con gradientes live, comparable contra los brazos L=2 y Gen 2 bajo el mismo presupuesto de tokens (532,48 M).
- Estudio de formulaciones de atención alternativa: al no incluir bloque de atención y usar potencial escalar Vθ(ξ, h) + Vφ, permite medir empíricamente si la atención es condición necesaria para alcanzar PPL ~50 en OpenWebText.
- Análisis de propagación de gradientes en canales de contexto: la diferencia de 30,2 % de PPL frente al gemelo Gen 2 (71,75) permite estudiar cuantitativamente el efecto de gradientes live en la convención de entrenamiento.
- Reproducción de experimentos pre-registrados: el modelo documenta punto 57, banda 52–63 fijada en el paso 3.000, lo que permite validar protocolos de pre-registro en ML empírico.
- Benchmarking de esquemas de integración numérica (cFC, BAOAB) en dinámica de tokens: la implementación permite comparar esquemas de integración con la misma arquitectura forward.
- Educación y divulgación: como ejemplo didáctico de modelo de lenguaje conservativo con métrica de Jacobi y espacio de Fock, el checkpoint de 0,6 GB cabe en portátiles para inspeccionar pesos y activaciones.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Modelo | PPL (validación, bloque 512) | vs GPT-2 emparejado | Params |
|---|---:|---:|---:|
| Este modelo (L=4, Gen 3, live) | **50,10** | 1,006× | 76,8 M |
| Fock mechanism on, live, L=2 | 53,12 | 1,066× | 76,8 M |
| attention_potential, live, L=2 | 54,21 | 1,088× | 77,4 M |
| attention_potential + routing hardened, L=2 | 52,90 | 1,062× | 77,4 M |
| conservative-only, live, L=2 | 57,76 | 1,160× | 76,6 M |
| attention_potential + live exchange field (Gen 2 probe, L=2) | 61,11 | 1,227× | 77,4 M |
| attention (Gen 2, L=2) | 63,51 | 1,275× | 77,4 M |
| no-exchange (Gen 2, L=2) | 66,98 | 1,345× | 76,8 M |
| run 4, mismo modelo con fuentes desconectadas (Gen 2, L=4) | 71,75 | 1,440× | 76,8 M |
| gpt2-matched (L=8) | 49,81 | 1,000× | 33,7 M |

Métricas detalladas del modelo:
- PPL asentada: media de las últimas tres evaluaciones (50,05; 50,77; 49,48). Mejor valor y final: 49,48 en el paso 32.500, con tendencia a seguir mejorando.
- Coste por paso: 3,12 s/step frente a 1,64 s/step del L=2 live (1,9×).
- Brecha frente a gpt2-matched: 0,29 PPL, por debajo del ruido de evaluación (1–3 PPL entre pasos consecutivos).
- En el paso 3.000: PPL 119,77 frente a 138,94 de run 4 (−13,8 %), dentro de la banda pre-registrada 112–135.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 76,8 M de parámetros en precisión FP32, los pesos ocupan aproximadamente 307 MB; en FP16, unos 154 MB. El tamaño total del repositorio es de 0,6 GB.
- GPU recomendadas: no disponibles en la documentación; el entrenamiento se realizó en dos sesiones de Google Colab, lo que indica que cabe en GPUs de consumo tipo T4/L4.
- Cabe en GPUs de consumo: sí, con una estimación de <1 GB de pesos más activaciones sobre 512 tokens; no hay cifras oficiales de memoria pico.
- Opciones de despliegue: librería declarada pytorch. vLLM, llama.cpp, Ollama y TGI no están documentados y previsiblemente no son compatibles al ser una arquitectura no transformer con dinámica cFC/BAOAB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Params | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| semsimula-ladder-live-owt-d384-l4-none (este) | 76,8 M | 512 | 50,10 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none | 76,8 M | 512 | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | 33,7 M | no disponible | 49,81 | CC-BY-4.0 | Hugging Face |
| run 4 (Gen 2, L=4, no publicado) | 76,8 M | no disponible | 71,75 | no disponible | no publicado |

El autor advierte que la comparación con gpt2-matched no es estricta en parámetros (2,3× de diferencia) ni en baselines: el GPT-2 de referencia tiene el doble de profundidad (L=8) y no está ajustado. No hay un baseline con parámetros emparejados.

## Limitaciones y advertencias
- Modelo estrictamente de investigación: la arquitectura no sigue el formato estándar de transformadores, por lo que el ecosistema de inferencia optimizada (vLLM, TGI, llama.cpp, Ollama) no está soportado.
- Idioma: solo inglés.
- Sesgo y calidad de generación: no disponibles; la PPL de 50,10 en un dominio amplio como OpenWebText no garantiza fluidez conversacional.
- Métricas sin verificación: la model card marca `verified: false`, todas las cifras son declaradas por el autor.
- Un solo seed y baseline GPT-2 no emparejado en parámetros ni ajustado; conclusiones de "paridad" son sensibles al ruido (1–3 PPL entre evaluaciones).
- Pre-registro: la banda pre-registrada era 52–63 y el resultado fue 50,10, "un fallo por el lado bueno"; el registro se congeló en el paso 3.000.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero no hay ningún uso comercial documentado ni validación fuera del dominio OpenWebText.
- Riesgo de alucinación: no evaluado; no hay datos de benchmarks de generación abierta, solo perplejidad.
- Se desconocen cuantizaciones soportadas, tokens máximos de contexto fuera del bloque 512, y comportamiento en inferencia prolongada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Brazo L=2 live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo attention_potential live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con routing hardened: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo conservative-only live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Gen 2 probe con campo de intercambio live: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Gen 2 grief arm attention: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Gen 2 arm no-exchange: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- GPT-2 emparejado en tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
