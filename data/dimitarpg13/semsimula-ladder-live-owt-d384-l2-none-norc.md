# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la familia "semsimula", un programa experimental de modelos conservativos de lenguaje basados en mecánica lagrangiana y potenciales escalares. No es un transformer: no incorpora bloques de atención, y en su lugar formula la generación de texto como la evolución de un sistema físico con potenciales conservativos (Vθ + Vφ) y canales de contexto ξ, integrados numéricamente con esquemas tipo cfc y BAOAB sobre geometría riemanniana.

Esta variante concreta corresponde a la "generación 3" de la escalera experimental (ladder study) y se distingue de su gemelo de generación 2 por un único cambio en la convención del gradiente: todas las rutas de gradiente que aplican están activas ("live gradients"), de modo que la pérdida alcanza a los tokens anteriores a través de Vφ y de ξ, en lugar de desacoplarlos. Entrenado sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), alcanza una perplejidad de validación de 57,76 en bloques de 512 tokens, un 34,3 % mejor que su gemelo de generación 2 (87,93) y por debajo de todas las variantes de generación 2, incluidas las que incorporan el mecanismo de registro de Fock.

Su relevancia es fundamentalmente metodológica: sirve como ablación pre-registrada y reproducible para estudiar hasta qué punto el rendimiento de un modelo de lenguaje sin atención depende de la convención del gradiente y no de la arquitectura del forward pass, con presupuesto de tokens igualado frente a todos los brazos de la escalera y frente a un GPT-2 emparejado. El tamaño del repositorio es de 0,6 GB y la dimensión indicada en el identificador es d384 (dimensión oculta de 384), con L=2 capas y sin mecanismo Fock ("none").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin bloque de atencion; potencial escalar Vθ + Vφ con canales de contexto ξ, formulacion lagrangiana, geometria riemanniana (metrica de Jacobi, geodesicas riemannianas) e integracion cfc/BAOAB |
| Parametros totales | No disponible (dimension oculta d384 y L=2 segun el identificador; recuento exacto no publicado) |
| Parametros activos | No aplica (no es un modelo MoE); no disponible |
| Longitud de contexto | No disponible como ventana de atencion (no hay atencion); evaluado en bloques de 512 tokens y mencionado con presupuesto de bloque 512 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la linea "semsimula" de modelos conservativos de lenguaje. En lugar de un transformer con atencion, cada token se trata como una particula en un espacio de estados cuyo movimiento está gobernado por un potencial escalar conservativo: el potencial Vθ(ξ, h), dependiente del estado del token y de los canales de contexto, más un término de pares Vφ. La fuerza sobre cada token es el gradiente de Vθ(ξ, h) + Vφ en sus propias coordenadas con el contexto fijado, y la dinámica se integra con esquemas de la familia cfc y BAOAB sobre una geometría riemanniana definida por la métrica de Jacobi. El identificador indica d384 (dimensión oculta) y L=2 (dos niveles), con el mecanismo Fock desactivado ("none") y sin "rc" (no-exchange, sin campo de intercambio). No hay mecanismo de atención en ninguna capa.

El cambio respecto a la generación 2 es exclusivamente en la pasada hacia atrás: los caminos de gradiente de Vφ (`vphi_grad_path='live'`) y de ξ (`xi_grad_path='live'`) dejan de desacoplar sus fuentes, de forma que la pérdida llega a los tokens anteriores entrenándolos como contexto. La pasada hacia adelante es idéntica a la del gemelo conservativo de generación 2. El entrenamiento usa el corpus OpenWebText (Skylion007/openwebtext) con exactamente 532.480.000 tokens vistos (32.500 pasos × 32 × 512), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de brazos de la escalera y que el GPT-2 emparejado. No se menciona RLHF ni DPO; el estudio es pre-registrado (punto 67, banda 60–79, congelado en el paso 3.000) y el run registró 0 watchdog, 0 picos y un 0,6 % de clip-hit (4 de 650 pasos registrados, norma máxima 2,19) frente al 2,6 % del gemelo de generación 2.

## Capacidades

- Generación de texto en inglés mediante dinámica conservativa, no mediante atención.
- Modelado de lenguaje autorregresivo evaluado por perplejidad en OpenWebText (bloques de 512 tokens).
- Entrenamiento con gradientes vivos en los canales Vφ y ξ, lo que permite refinar toda la pila de forma estable (0,889 nats a 1,5× pasos frente a 2,620 del brazo con mecanismo Fock).
- Capacidad de ablación controlada: misma pasada hacia adelante que su gemelo de generación 2, lo que permite aislar el efecto de la convención del gradiente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: ninguno de visión, audio o modo de pensamiento; las etiquetas destacadas son de investigación (energy-based model, physics-informed, Fock space, Riemannian geodesics).

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como punto de referencia reproducible para medir cuánto del rendimiento de un LM sin atención proviene del forward pass y cuánto de la convención del gradiente, gracias a la comparación directa con su gemelo de generación 2 (57,76 frente a 87,93) bajo presupuesto idéntico.
- Estudios de ablación pre-registrados: el protocolo congelado en el paso 3.000 (banda 60–79) permite validar hipótesis registradas de antemano; es adecuado para equipos que quieran replicar metodología experimental rigurosa.
- Benchmarking de modelos basados en energía: al no usar atención, es útil como línea base para comparar esquemas de integración (cfc, BAOAB), métricas riemannianas y potenciales de pares frente a variantes con mecanismo Fock o campo de intercambio.
- Educación e investigación en física computacional aplicada a IA: la formulación lagrangiana con potencial escalar y geodesicas riemannianas facilita explicar la analogía entre dinámica de partículas y modelado de lenguaje en cursos y artículos.
- Prototipado de generación de texto en inglés a pequeña escala: con 0,6 GB de repositorio, puede ejecutarse en entornos de investigación modestos para generar continuaciones de texto sobre dominios similares a OpenWebText, sin expectativas de calidad de producción.
- Evaluación de estabilidad de entrenamiento: los registros de clip-hit, watchdog y picos permiten usar el modelo como caso de estudio de salud de ejecución en entrenamientos largos con gradientes vivos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados). La metrica es perplejidad de validacion en OpenWebText, bloque 512, "settled" (media de las tres ultimas evaluaciones cada 500 pasos).

| Modelo | Perplejidad (settled) | Diferencia frente a este modelo | Frente a GPT-2 |
|---|---:|---:|---:|
| **Este modelo (Gen 3, conservativo puro, gradientes vivos)** | **57,76** | — | **1,160×** |
| No-exchange, mecanismo Fock activo, L=4, gradientes vivos (Gen 3) | 50,10 | +15,3 % | 1,006× |
| No-exchange, mecanismo Fock activo, L=2, gradientes vivos (Gen 3) | 53,12 | +8,7 % | 1,066× |
| attention_potential, Fock activo, L=2, todo vivo (Gen 3) | 54,21 | +6,5 % | 1,088× |
| attention_potential, campo de intercambio vivo (sonda Gen 2) | 61,11 | −5,5 % | 1,227× |
| Brazo attention (Gen 2) | 63,51 | −9,1 % | 1,275× |
| Brazo no-exchange (Gen 2, Fock activo) | 66,98 | −13,8 % | 1,345× |
| Brazo conservative-only, gemelo Gen 2 (misma pasada adelante, fuentes desacopladas) | 87,93 | −34,3 % | 1,765× |
| Brazo gpt2-matched | 49,81 | +16,0 % | 1,000× |

Notas adicionales del autor: "settled" es la media de las tres últimas evaluaciones (58,39, 57,54, 57,35); mejor y final 57,35 en el paso 32.500, con mejora aún en curso al final. En el paso 3.000 marcaba 127,73 frente a 158,09 del gemelo de generación 2 (−19,2 %, ocho veces el umbral pre-registrado de ≤ 154,1). La pre-registración apuntaba a 60–79 y el resultado real (57,76) quedó por debajo del margen, en el lado favorable; la pregunta del estudio, situarse por debajo de 66,98 del brazo no-exchange, se respondió afirmativamente. El mecanismo Fock, entrenado también con gradientes vivos, añade un 8,0 % de mejora (53,12 frente a 57,76 a igual profundidad y convención).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0,6 GB en PyTorch, lo que sugiere un modelo de escala pequeña (dimensión oculta 384, 2 niveles), pero no se publican cifras de VRAM ni de cuantizaciones.
- GPU recomendadas: no disponible. No se enumeran GPU de referencia (A100, H100, RTX 4090 u otras).
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño de 0,6 GB del repositorio indica que es plausible, pero no hay datos de despliegue publicados.
- Opciones de despliegue: solo se declara la librería PyTorch y la etiqueta de pipeline text-generation; no se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput estimados: no disponible.
- Nota: la arquitectura requiere un integrador numérico (cfc/BAOAB) sobre la dinámica del potencial, por lo que el coste de inferencia por token no se comporta como el de un transformer estándar; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / bloque | Perplejidad OpenWebText | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| **semsimula-ladder-live-owt-d384-l2-none-norc (este)** | Conservativa, sin atención, L=2, sin Fock | Bloque 512 | 57,76 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| semsimula-ladder-live-owt-d384-l2-none | Conservativa, sin atención, L=2, Fock activo, gradientes vivos | Bloque 512 | 53,12 | No disponible en la información | Hugging Face (dimitarpg13) |
| semsimula-ladder-owt-d384-l2-none-norc (gemelo Gen 2) | Conservativa, misma pasada adelante, fuentes desacopladas | Bloque 512 | 87,93 | No disponible en la información | Hugging Face (dimitarpg13) |
| semsimula-ladder-owt-d384-l2-gpt2-matched | Transformer GPT-2 emparejado en presupuesto | Bloque 512 | 49,81 | No disponible en la información | Hugging Face (dimitarpg13) |

La comparativa se limita a los brazos de la propia escalera semsimula, ya que son los únicos con datos de perplejidad en la información disponible; no se aportan modelos externos equiparables en arquitectura.

## Limitaciones y advertencias

- Es un modelo de investigación, no un modelo listo para producción: las etiquetas incluyen "research" y el rendimiento se documenta únicamente por perplejidad en OpenWebText.
- Sesgos conocidos: no declarados, pero el entrenamiento exclusivo en OpenWebText (corpus en inglés extraído de enlaces de Reddit) implica los sesgos de dominio y de idioma de ese corpus.
- Riesgo de alucinación: no evaluado en la información disponible; no hay resultados de tareas de razonamiento, código o matemáticas.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto: no es una ventana de atención; las evaluaciones se hacen en bloques de 512 tokens y no se documenta comportamiento con secuencias más largas.
- Rendimiento inferior al GPT-2 emparejado (57,76 frente a 49,81, +16,0 %) y a las variantes con mecanismo Fock de generación 3 (50,10 y 53,12); su interés es la ablación controlada, no la calidad máxima.
- El run seguía mejorando en el paso 32.500 y la pre-registración falló por el lado favorable (57,76 frente a la banda 60–79), por lo que la perplejidad final no es un punto convergido.
- Licencia CC-BY-4.0: permite uso comercial con atribución; verificar los términos completos en la model card antes de explotación.
- La métrica declarada en el model-index figura como no verificada ("verified: false").
- El contenido de la model card original está truncado en la información proporcionada, por lo que detalles adicionales de la receta pueden faltar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Gemelo de generación 2 (conservative-only): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- No-exchange, Fock activo, L=4, gradientes vivos (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- No-exchange, Fock activo, L=2, gradientes vivos (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- attention_potential, Fock activo, L=2, todo vivo (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- attention_potential, campo de intercambio vivo (sonda Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo no-exchange (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (gradientes vivos, cfc/BAOAB): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 (fuerza de pares de campo medio): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Variante F3.1-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix
- Variante VF0 (sin fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
