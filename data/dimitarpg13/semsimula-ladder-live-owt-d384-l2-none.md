# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none

## Resumen

semsimula-ladder-live-owt-d384-l2-none es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del programa SemSimula, una línea de trabajo que explora modelos de lenguaje no transformer basados en mecánica lagrangiana y potenciales escalares. El modelo pertenece a la tercera generación (Gen 3) de una escalera de ablaciones ("ladder study") pre-registrada, y su objetivo no es competir en calidad absoluta sino aislar el efecto de una decisión concreta de diseño: hacer que el gradiente de la pérdida fluya en vivo a través de los canales de contexto (ξ) y de las fuentes de pares (Vφ), en lugar de dejarlos desconectados como en su gemelo de Gen 2.

La arquitectura es deliberadamente no convencional: se describe como Fock-PARFLM, atención libre (attention-free), con inferencia de memoria constante, geometría riemanniana con métrica de Jacobi, potencial gaussiano anisótropo y un integrador BAOAB (variante de dinámica molecular) sobre un esquema "cfc". Tiene 76,8 millones de parámetros, profundidad L=2, dimensión oculta d384 y se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todos los brazos comparables de la escalera.

Su relevancia es metodológica: el autor reporta una perplejidad de validación de 53,12, un 20,7% mejor que la de su gemelo de Gen 2 (66,98) atribuible únicamente a la convención de gradientes, y lo contrasta con un GPT-2 de 33,7M parámetros emparejado en presupuesto (49,81). El modelo está pensado para investigadores que estudian alternativas a la atención y el efecto de mecanismos internos bajo protocolos controlados, no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM, no transformer, attention-free, basada en potencial escalar conservativo y mecánica lagrangiana; integrador BAOAB, métrica de Jacobi (geometría riemanniana), potencial gaussiano anisótropo, espacio de Fock con registros virtuales y canal inverso |
| Parametros totales | 76,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |
| Profundidad | L=2 (2 niveles) |
| Dimensión oculta | d384 |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos × 32 × 512) |
| Dataset | Skylion007/openwebtext |
| Generación | Gen 3 (gradientes en vivo) |

## Arquitectura y entrenamiento

El modelo implementa un esquema que el autor denomina Fock-PARFLM, en el que la fuerza sobre cada token es el gradiente de un potencial escalar Vθ(ξ, h) + Vφ evaluado en las coordenadas del propio token con el contexto fijo, más una fuerza de registro a token procedente del canal inverso. La inferencia es de memoria constante y no utiliza atención. Los canales de contexto ξ y las fuentes de pares Vφ actúan como mecanismos de interacción entre tokens, y el integrador BAOAB (tomado de la dinámica molecular) gobierna la actualización de estados.

La diferencia clave respecto a su gemelo de Gen 2 (dimitarpg13/semsimula-ladder-owt-d384-l2-none) es la convención de retropropagación: en Gen 3 los interruptores `vphi_grad_path='live'` y `xi_grad_path='live'` hacen que el gradiente llegue a los tokens anteriores a través de Vφ y ξ, mientras que en Gen 2 esas fuentes estaban desconectadas y los tokens previos nunca se entrenaban como contexto. El autor verificó que el pase hacia delante es bit-idéntico (máx. |Δlogit| = 0) y que el gradiente hacia tokens anteriores pasa de exactamente cero a no nulo. El entrenamiento usa el mismo corpus, tokenizador, lotes de validación y presupuesto de tokens que todos los brazos de la escalera, de modo que las diferencias de perplejidad reflejan el modelo y no el presupuesto. No se mencionan RLHF ni DPO.

## Capacidades

- Generación de texto autorregresiva en inglés, con pipeline `text-generation`.
- Modelado de lenguaje causal con perplejidad medida sobre OpenWebText (bloques de 512).
- Inferencia de memoria constante gracias a la ausencia de atención y al esquema de registros virtuales.
- Mecanismo de "registros virtuales" y canal inverso que el autor mide como aporte de 8,0% frente a la variante solo conservativa.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre alternativas a la atención: el modelo sirve como brazo de control en estudios que comparan mecanismos de mezcla de información entre tokens sin atención, con presupuesto de tokens fijo y métricas de perplejidad comparables.
- Ablación de convenciones de gradiente: permite medir el efecto aislado de conectar o desconectar los canales de contexto en la retropropagación, ya que existe un gemelo de Gen 2 con pase hacia delante idéntico.
- Estudio de escalado en profundidad: al coexistir con un brazo L=4 del mismo mecanismo y convención, permite comparar el efecto de la profundidad (5,7% de mejora) frente a su coste computacional (1,9× por paso).
- Reproducción de experimentos pre-registrados: el autor publica predicciones congeladas antes de la ejecución (punto 53, banda 50-57) y sus resultados, lo que facilita la verificación independiente de la metodología.
- Docencia e ilustración de modelos físicos: el uso de potenciales escalares, integradores BAOAB y métricas riemannianas lo hace útil como ejemplo didáctico de modelado generativo fuera del paradigma transformer.
- Evaluación de eficiencia en inferencia: su memoria constante y su naturaleza attention-free permiten estudiar el coste de inferencia en secuencias largas sin el crecimiento cuadrático de la atención, aunque la longitud de contexto efectiva no está documentada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Modelo | Perplejidad de validación (OpenWebText, bloque 512) | Parámetros | Relación vs GPT-2 |
|---|---:|---:|---:|
| Este modelo (L=2, Gen 3) | 53,12 | 76,8M | 1,066× |
| no-exchange, live gradients, L=4 (Gen 3) | 50,10 | 76,8M | 1,006× |
| attention_potential, todo en vivo (Gen 3, L=2) | 54,21 | 77,4M | 1,088× |
| attention_potential con routing endurecido (Gen 3, L=2) | 52,90 | 77,4M | 1,062× |
| conservative-only, live gradients (Gen 3, L=2) | 57,76 | 76,6M | 1,160× |
| attention_potential, campo de intercambio en vivo (Gen 2, L=2) | 61,11 | 77,4M | 1,227× |
| brazo attention (Gen 2, L=2) | 63,51 | 77,4M | 1,275× |
| no-exchange con fuentes desconectadas (Gen 2, L=2) | 66,98 | 76,8M | 1,345× |
| gpt2-matched (L=8) | 49,81 | 33,7M | 1,000× |

Notas del autor: la perplejidad "settled" es la media de las tres últimas evaluaciones (53,01; 53,29; 53,07); mejor valor 51,27 en el paso 31.000 y valor final 53,07. En el paso 3.000 el modelo marcaba 123,59 frente a 140,61 de su gemelo de Gen 2 (−12,1%). El pre-registro fijaba un punto de 53 con banda 50-57, y el resultado real (53,12) cae dentro. La comprobación de inercia de Vφ dio −0,0002 (|share| < 0,05) y la mediana de ω·dt fue 3,40, dentro del rango previsto [3,3; 4,2]. Salud del entrenamiento: 0 avisos de watchdog, 0 picos, 0,2% de clips (1 de 650 pasos registrados), 1,64 s/paso en una sesión de Colab.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,8M parámetros, los pesos en FP32 ocupan aproximadamente 0,3 GB, por lo que cabe holgadamente en cualquier GPU de consumo moderna.
- GPU recomendadas: el autor entrenó en una sesión de Colab, lo que sugiere GPUs tipo T4 o equivalentes; para inferencia basta una GPU consumer (RTX 3060 o superior) o incluso CPU.
- Cabe en GPU de consumo: sí, con margen amplio dado el tamaño del modelo.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada, no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; el despliegue requeriría el código del autor (`model_parf_multixi.py`).
- Latencia y throughput: el autor reporta 1,64 s/paso durante el entrenamiento; no se publican cifras de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-live-owt-d384-l2-none | 76,8M | no disponible | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l4-none | 76,8M | no disponible | 50,10 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none (Gen 2) | 76,8M | no disponible | 66,98 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | 33,7M | 512 (entrenamiento) | 49,81 | CC-BY-4.0 | Hugging Face |

La comparación relevante es interna a la escalera SemSimula, ya que no se han identificado modelos públicos de la misma categoría (no transformer, attention-free, basados en potenciales) con métricas directamente comparables. El brazo gpt2-matched sirve como referencia de arquitectura transformer con presupuesto de tokens idéntico.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas de usuario final; su métrica principal es la perplejidad en un único corpus.
- Solo inglés: no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada; el entrenamiento usa bloques de 512 tokens, por lo que la generalización a secuencias más largas no está verificada.
- Riesgo de alucinación: no evaluado; no se publican métricas de fidelidad, veracidad ni seguridad.
- Sesgos: no se documenta ningún análisis de sesgos del corpus OpenWebText ni mitigaciones aplicadas.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines de aplicación.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero la arquitectura personalizada exige el código del autor para ejecutar el modelo, lo que añade una dependencia práctica.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El tamaño de contexto efectivo, la cuantización y el soporte de herramientas de despliegue estándar no están disponibles, lo que dificulta su integración en infraestructuras existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Gemelo de Gen 2 (fuentes desconectadas): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo L=4 de Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Brazo attention_potential Gen 3 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con routing endurecido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo conservative-only Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo attention_potential Gen 2 con campo de intercambio en vivo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
