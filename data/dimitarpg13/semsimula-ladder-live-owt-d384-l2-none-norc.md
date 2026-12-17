# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "semsimula" (Generation 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potenciales escalares, sin mecanismo de atención, con inferencia de memoria constante. El modelo tiene 384 dimensiones internas y una profundidad de 2 capas, y se entrenó sobre OpenWebText con un presupuesto de 532.480.000 tokens.

Su relevancia radica en que forma parte de un estudio de ablación ("ladder study") pre-registrado sobre mecanismos de conservación de energía en modelos de lenguaje. Esta variante concreta ("conservative-only, live gradients") demuestra que activar el flujo de gradiente hacia tokens anteriores a través de los canales de contexto Vφ y ξ reduce la perplejidad de validación de 87,93 (su gemelo de Gen 2 con fuentes desacopladas) a 57,76, una mejora del 34,3% solo por la convención de gradiente, sin añadir mecanismos adicionales.

El modelo está orientado exclusivamente a investigación sobre arquitecturas alternativas a la atención, no a despliegue en producción. Solo soporta inglés y su licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar lagrangiano, potencial gaussiano anisotrópico y espacio de Fock (sin mecanismo de Fock activo en esta variante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura no transformer y sin atención, denominada "conservative language model". La fuerza sobre cada token se define como el gradiente de un potencial escalar `Vθ(ξ, h) + Vφ` en las coordenadas propias del token, con el contexto fijado. La dinámica se integra mediante un esquema CfC/BAOAB con potencial gaussiano anisotrópico y geometría riemanniana (geodésicas riemannianas con métrica de Jacobi). Esta variante concreta ("none", "norc") no incluye el mecanismo de registro de Fock ni el campo de intercambio.

La innovación de esta Generation 3 respecto a su gemelo de Gen 2 es que todos los caminos de gradiente aplicables están "vivos": el gradiente de la pérdida alcanza tokens anteriores a través de Vφ (como fuentes de pares) y a través de ξ (canales de contexto). En Gen 2 ambas fuentes estaban desacopladas, por lo que los tokens anteriores nunca se entrenaban como contexto. Se verificó sobre el checkpoint de Gen 2 que el forward pass es bit-idéntico (máx. |Δlogit| = 0) y que el gradiente desde un token hacia tokens anteriores pasa de exactamente 0 a no nulo.

El entrenamiento se realizó sobre el dataset Skylion007/openwebtext con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo que el resto de brazos de la escalera y que el GPT-2 emparejado. No se menciona RLHF ni DPO. El autor declara un pre-registro con banda 60–79 fijada en el paso 3.000; el resultado final (57,76) quedó por debajo de la banda, "un fallo por el lado bueno". La salud del entrenamiento fue buena: 0 watchdog, 0 picos, 0,6% de clip-hit frente al 2,6% del gemelo de Gen 2. El monitor de fugas de causalidad SCAF fue CLEAN en las siete auditorías (perturbación futura exactamente 0, leak tax ≤ 2,8e-4).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con perplejidad de validación medida sobre OpenWebText.
- Inferencia con memoria constante (sin atención, coste de memoria independiente de la longitud de contexto según los tags del modelo).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como punto de referencia reproducible para estudiar si modelos conservativos sin atención pueden competir con transformers en modelado de lenguaje, gracias a su presupuesto de entrenamiento fijado y comparable con el resto de brazos de la escalera.
- Estudios de ablación de mecanismos: permite aislar el efecto de la convención de gradiente (fuentes vivas frente a desacopladas) comparando directamente con su gemelo de Gen 2 (PPL 87,93 frente a 57,76), con forward pass bit-idéntico.
- Validación de esquemas de integración física (CfC/BAOAB) en modelos de lenguaje: útil para investigadores que quieran reproducir o modificar el integrador de dinámica lagrangiana y medir su impacto en la perplejidad.
- Benchmarking de memoria constante en inferencia: al ser attention-free, puede usarse para medir el coste de memoria de secuencias largas frente a transformers de tamaño comparable en entornos de investigación.
- Análisis de causalidad y fugas de información: el modelo incluye un monitor de fugas SCAF verificado, lo que lo hace adecuado como banco de pruebas para metodologías de auditoría de causalidad en modelos de lenguaje.
- Docencia y divulgación sobre modelos basados en energía: su formulación como potencial escalar y fuerza como gradiente lo convierte en un ejemplo didáctico de modelado de lenguaje fuera del paradigma transformer.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`):

| Metrica | Valor |
|---|---|
| Perplejidad de validación en OpenWebText (bloque 512, asentada: media de las tres últimas evaluaciones de 500 pasos) | 57,76 |
| Mejor y final (paso 32.500) | 57,35 |
| Evaluaciones asentadas individuales | 58,39 / 57,54 / 57,35 |
| Perplejidad en el paso 3.000 | 127,73 |

Comparativa declarada por el autor frente a otros brazos de la misma escalera (mismo presupuesto de tokens, corpus y tokenizador):

| Modelo | PPL asentada | Este modelo frente a él | Frente a GPT-2 |
|---|---:|---:|---:|
| Este modelo | 57,76 | — | 1,160× |
| no-exchange, Fock on, L=4, live gradients (Gen 3) | 50,10 | +15,3% | 1,006× |
| no-exchange, Fock on, L=2, live gradients (Gen 3) | 53,12 | +8,7% | 1,066× |
| attention_potential, Fock on, L=2, todo live (Gen 3) | 54,21 | +6,5% | 1,088× |
| attention_potential, live exchange field (Gen 2 probe) | 61,11 | −5,5% | 1,227× |
| brazo attention (Gen 2) | 63,51 | −9,1% | 1,275× |
| brazo no-exchange (Gen 2, Fock on) | 66,98 | −13,8% | 1,345× |
| brazo conservative-only (Gen 2, gemelo con fuentes desacopladas) | 87,93 | −34,3% | 1,765× |
| brazo gpt2-matched | 49,81 | +16,0% | 1,000× |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,6 GB, lo que sugiere pesos de tamaño moderado; el número exacto de parámetros no está disponible.
- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repo (0,6 GB) debería caber holgadamente en GPUs de consumo (por ejemplo, RTX 3060, RTX 4070, RTX 4090), aunque el dato no está confirmado.
- GPUs recomendadas: no disponible. Para entrenamiento o reproducción de la escalera se requeriría hardware de datacenter (A100/H100), pero el autor no lo especifica.
- Opciones de despliegue: la librería declarada es PyTorch; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura no transformer y attention-free, es probable que no sea compatible con los runners estándar sin implementación propia.
- Latencia y throughput: no disponibles. El tag "constant-memory-inference" indica memoria constante respecto a la longitud de secuencia, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | PPL OpenWebText (declarada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gen 3, conservative-only live) | Conservativa sin atención, L=2, d=384 | no disponible | 57,76 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3, Fock on) | Conservativa sin atención, L=2, d=384 | no disponible | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc (Gen 2, gemelo) | Conservativa sin atención, L=2, d=384 | no disponible | 87,93 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | Transformer emparejado por presupuesto | no disponible | 49,81 | no disponible | Hugging Face |

La comparativa directa más informativa es con su gemelo de Gen 2 (mismo forward pass, gradientes desacoplados): la diferencia de 34,3% en perplejidad aísla el efecto de la convención de gradiente. Frente al GPT-2 emparejado por presupuesto, este modelo queda un 16,0% por encima en perplejidad. No hay datos de modelos externos a la familia semsimula en la información disponible.

## Limitaciones y advertencias

- Es un modelo de investigación: no está destinado a producción ni a tareas de usuario final.
- Solo soporta inglés; no hay capacidades multilingües.
- La perplejidad de validación (57,76) es peor que la del GPT-2 emparejado (49,81) y que la de otros brazos con mecanismo de Fock de la misma familia; su interés es experimental, no de rendimiento absoluto.
- El run seguía mejorando al final del entrenamiento (el autor lo indica explícitamente), por lo que la perplejidad reportada no es un óptimo convergido.
- El resultado de benchmark está marcado como `verified: false` en el model-index; son cifras declaradas por el autor, no verificadas de forma independiente.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible; al ser un modelo de modelado de lenguaje sin ajuste de instrucciones, no debe esperarse fiabilidad conversacional.
- La métrica de perplejidad se mide en bloques de 512 tokens; la longitud de contexto máxima no está documentada.
- Compatibilidad de despliegue limitada: al ser una arquitectura no transformer y attention-free, las herramientas estándar de inferencia (vLLM, llama.cpp, TGI) probablemente no lo soportan sin código propio.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor la etiqueta como "research"; conviene revisar los términos de atribución antes de cualquier uso derivado.
- El pre-registro del estudio falló por el lado bueno (resultado mejor de lo esperado), lo que el propio autor señala; no es una advertencia de validez, pero conviene tenerlo en cuenta al interpretar la escalera completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Generation 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo de Gen 2 (conservative-only): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo no-exchange, Fock on, L=2, live gradients: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo no-exchange, Fock on, L=4, live gradients: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Brazo attention_potential, Fock on, L=2, live gradients: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential, live exchange field (Gen 2 probe): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo no-exchange (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
