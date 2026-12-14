# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none

## Resumen

`semsimula-ladder-live-owt-d384-l2-none` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del programa "SemSimula", una línea de trabajo que explora arquitecturas de lenguaje no basadas en atención y fundamentadas en mecánica lagrangiana y modelos de energía. Este modelo concreto es el brazo "no-exchange" (sin campo de intercambio) de la generación 3 del estudio "ladder", con profundidad L=2, dimensión oculta de 384 y gradientes vivos en todas las rutas aplicables. No es un transformer: se trata de un modelo de potencial escalar conservativo (Fock-PARFLM) con canales de contexto y registros virtuales.

El modelo resuelve un problema de investigación fundamental: ¿puede un modelo de lenguaje sin atención, con inferencia de memoria constante y basado en dinámica física, competir con arquitecturas convencionales a igual presupuesto de tokens? Con 76,8 millones de parámetros y 532,48 millones de tokens de entrenamiento sobre OpenWebText, alcanza una perplejidad de validación de 53,12 (media de las últimas tres evaluaciones), lo que supone una mejora del 20,7 % respecto a su gemelo de generación 2 con fuentes desacopladas.

Su relevancia es principalmente científica: documenta de forma pre-registrada el efecto de convenciones de gradiente, profundidad y mecanismos de registro sobre la calidad del modelado, con comparaciones controladas a presupuesto de tokens idéntico. No está pensado como modelo de producción, sino como evidencia empírica en el estudio de alternativas a la atención.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (modelo de potencial escalar conservativo, sin atención, con canales de contexto y registros virtuales; dinámica tipo Langevin con integrador BAOAB y potencial gaussiano anisotrópico) |
| Parámetros totales | 76,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo en espacio de Fock (Fock-PARFLM) que sustituye la atención por un potencial escalar Vθ(ξ, h) + Vφ evaluado en las coordenadas de cada token, con el contexto mantenido fijo, más una fuerza de registro a token del canal inverso. Incorpora geometría riemanniana con métrica de Jacobi, un potencial gaussiano anisotrópico y un integrador BAOAB para la dinámica. La inferencia es de memoria constante y libre de atención. El modelo tiene profundidad L=2 y dimensión d=384.

El entrenamiento se realizó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todos los brazos de la generación 2 y al GPT-2 emparejado de la comparativa. La innovación de esta generación 3 es que los gradientes fluyen en vivo por Vφ (como fuentes de pares) y por ξ (canales de contexto), mientras que en la generación 2 ambas fuentes estaban desacopladas y los tokens anteriores nunca se entrenaban como contexto. El recuento de parámetros es idéntico al del gemelo de generación 2; se verificó que el pase hacia delante es bit a bit idéntico (máx. |Δlogit| = 0) y que el gradiente desde un paso de capa hacia tokens anteriores pasa de exactamente 0 a no nulo. El entrenamiento se ejecutó en una única sesión de Colab a 1,64 s/paso, sin activaciones del watchdog ni picos, con un 0,2 % de aciertos de recorte (1 de 650 pasos registrados, norma máxima 1,01). El estudio es pre-registrado: punto 53, banda 50–57, congelado antes de la ejecución.

## Capacidades

- Generación de texto en inglés: modelado autoregresivo de siguiente token sobre corpus de web en inglés.
- Modelado de lenguaje de investigación: métrica principal de perplejidad sobre OpenWebText.
- Inferencia de memoria constante: al ser libre de atención, el coste de memoria no crece con la longitud de contexto de la forma habitual en transformers.
- Canales de contexto y registros virtuales: mecanismo de "Fock space" que permite manipular registros virtuales durante la generación.
- Gradientes vivos en Vφ y ξ: capacidad de entrenamiento con rutas de gradiente completas hacia tokens anteriores.
- No se documentan soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como punto de comparación controlado para estudiar si la atención es imprescindible en modelado de lenguaje, gracias a su presupuesto de tokens idéntico y a su pre-registro.
- Ablación de mecanismos: permite aislar el efecto de los registros virtuales (8,0 % de mejora frente al modelo solo conservativo a igual profundidad y convención) y de la convención de gradiente (20,7 % frente al gemelo de generación 2).
- Estudio de escalado en profundidad: la comparación L=2 frente a L=4 (53,12 frente a 50,10, con coste de 1,9× por paso) ofrece datos limpios sobre el retorno de la profundidad en esta familia de modelos.
- Reproducibilidad de experimentos: el código (`model_parf_multixi.py`), las semillas y las condiciones de ejecución documentadas permiten replicar el entrenamiento en una sola sesión de Colab.
- Enseñanza de modelos basados en energía: útil como ejemplo didáctico de modelos de lenguaje fundamentados en mecánica lagrangiana, potenciales escalares e integradores estocásticos.
- Evaluación de inferencia de memoria constante: escenario de prueba para medir latencia y memoria en despliegues sin atención, aunque sin datos publicados de throughput.
- Línea base para estudios de mecánica estadística del aprendizaje: la monitorización de ω·dt (mediana 3,40) y del reparto de Vφ (|share| < 0,05) permite analizar la dinámica interna del entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | PPL (OpenWebText, bloque 512, asentada) | vs GPT-2 | Parámetros |
|---|---:|---:|---:|
| Este modelo (L=2, Gen 3) | 53,12 | 1,066× | 76,8 M |
| No-exchange, live, L=4 (Gen 3) | 50,10 | 1,006× | 76,8 M |
| Attention_potential, todo live (Gen 3, L=2) | 54,21 | 1,088× | 77,4 M |
| Attention_potential con routing endurecido (Gen 3, L=2) | 52,90 | 1,062× | 77,4 M |
| Conservative-only, live (Gen 3, L=2) | 57,76 | 1,160× | 76,6 M |
| Attention_potential, campo de intercambio live (Gen 2) | 61,11 | 1,227× | 77,4 M |
| Brazo attention (Gen 2, L=2) | 63,51 | 1,275× | 77,4 M |
| No-exchange con fuentes desacopladas (Gen 2, L=2) | 66,98 | 1,345× | 76,8 M |
| GPT-2 emparejado (L=8) | 49,81 | 1,000× | 33,7 M |

Detalles adicionales declarados: la PPL asentada es la media de las últimas tres evaluaciones (53,01; 53,29; 53,07); la mejor fue 51,27 en el paso 31.000 y la final 53,07. En el paso 3.000, 123,59 frente a 140,61 del gemelo de generación 2 (−12,1 %). El criterio pre-registrado era ≤ 137,1. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,6 GB, lo que sugiere que los pesos en precisión completa caben en GPU de consumo.
- GPU recomendadas: no especificadas; el entrenamiento se ejecutó en una única sesión de Colab, lo que indica que el modelo es entrenable e inferible en GPU de consumo.
- GPU de consumo: con 76,8 M de parámetros, es probable que quepa en cualquier GPU con 4 GB o más, aunque no se documenta oficialmente.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch y el código requiere `model_parf_multixi.py`.
- Latencia y throughput: no disponibles. El único dato de coste es 1,64 s/paso durante el entrenamiento en Colab.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (Gen 3, L=2) | 76,8 M | bloque 512 | 53,12 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado (L=8) | 33,7 M | bloque 512 | 49,81 | no disponible | Hugging Face |
| No-exchange live L=4 (Gen 3) | 76,8 M | bloque 512 | 50,10 | CC-BY-4.0 | Hugging Face |
| Conservative-only live (Gen 3, L=2) | 76,6 M | bloque 512 | 57,76 | CC-BY-4.0 | Hugging Face |

La comparativa interna del programa es la más informativa: el GPT-2 emparejado, con menos de la mitad de parámetros, supera ligeramente a este modelo (49,81 frente a 53,12), mientras que la variante L=4 del mismo brazo lo mejora un 5,7 %. No se dispone de comparaciones con modelos de la misma categoría fuera del programa SemSimula.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está diseñado ni validado para uso en producción.
- Solo inglés: no se declaran capacidades multilingües.
- Sin datos de benchmarks estándar: no hay MMLU, HumanEval, GSM8K ni evaluaciones de seguridad; la única métrica es la perplejidad.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño entrenado sobre web, es esperable un comportamiento generativo poco fiable.
- Sesgos: no documentados; OpenWebText hereda los sesgos del contenido web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ha sido validado para ello.
- Dependencia de código específico: requiere el archivo `model_parf_multixi.py` y la configuración del programa; no hay formatos estándar (GGUF, safetensors) declarados.
- Contexto limitado: entrenado con bloques de 512 tokens; no se documenta la longitud de contexto efectiva en inferencia.
- Resultados no verificados: la perplejidad del model-index está marcada como `verified: false`.
- Comparaciones internas: las mejoras porcentuales se refieren a otros brazos del mismo programa, no a modelos externos de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 2 (no-exchange): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Variante L=4 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante attention_potential (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante attention_potential con routing endurecido (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Variante conservative-only (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante attention_potential con campo de intercambio live (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
