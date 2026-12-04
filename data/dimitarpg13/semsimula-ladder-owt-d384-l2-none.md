# dimitarpg13/semsimula-ladder-owt-d384-l2-none

## Resumen

SemSimula-ladder-owt-d384-l2-none es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula, una línea de trabajo que explora arquitecturas alternativas al transformer basadas en mecánica lagrangiana y potenciales escalares. Este brazo concreto, denominado "no-exchange", forma parte de la Generación 2 de una escalera de ablación de mecanismos: cinco modelos entrenados con presupuesto de tokens idéntico que se diferencian en exactamente un mecanismo cada uno, de modo que cada diferencia de perplejidad aísla un componente por construcción.

El modelo emplea una arquitectura Fock-PARFLM (sin atención tradicional, con inferencia de memoria constante), un potencial gaussiano anisotrópico y un integrador BAOAB sobre geometría riemanniana con métrica de Jacobi. Se entrenó sobre OpenWebText con d=384 y L=2, consumiendo exactamente 532.480.000 tokens (32.500 pasos × 32 × 512). Su perplejidad de validación asentada es 66,98 en bloques de 512 tokens.

Es relevante ahora como control pareado dentro de un estudio preregistrado de ablación de mecanismos, y también como caso documentado de un problema metodológico: el autor retiró posteriormente las lecturas de esta generación como "precio" de mecanismos concretos, porque las fuentes de los canales de fuerza estaban desconectadas del gradiente (detached). El mismo brazo, reentrenado con gradientes vivos, baja de 66,98 a 53,12 de perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no-transformer, sin atención, modelo conservativo basado en potencial escalar, mecánica lagrangiana) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); repositorio de 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un Fock-PARFLM: un modelo de lenguaje sin atención que representa el estado mediante registros virtuales en un espacio de Fock y aplica dinámica de potencial escalar conservativo, con un potencial gaussiano anisotrópico y un canal inverso (reverse channel). La integración numérica se realiza con el esquema BAOAB sobre una variedad riemanniana dotada de métrica de Jacobi. La inferencia opera con memoria constante, lo que en principio desacopla el coste de memoria de la longitud de secuencia. Este brazo concreto elimina el campo de intercambio (exchange field) respecto a los otros brazos de la escalera.

El entrenamiento usó OpenWebText con el mismo corpus, tokenizador y lotes de validación para todos los brazos, con un presupuesto fijado de 532.480.000 tokens por modelo. Un detalle metodológico crítico: en esta generación las fuentes de los canales de fuerza (potencial y campo de intercambio) se entrenaron con gradiente desconectado (detached), lo que mantiene cada fuerza causal pero impide que el gradiente de la pérdida llegue a tokens anteriores por esos canales. El autor documenta que esto degrada sustancialmente los resultados y ha publicado una Generación 3 con gradientes vivos. No se indica en la información disponible si hubo RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generación de texto autoregresiva en inglés, con pipeline declarado text-generation.
- Modelo de investigación orientado a estudio de mecanismos, no a uso productivo general.
- Inferencia con memoria constante gracias al diseño sin atención.
- Capacidad de operar como control pareado en experimentos de ablación con presupuesto de tokens fijo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de ablación: sirve como brazo de control "sin campo de intercambio" frente a los otros cuatro brazos de la escalera, permitiendo atribuir diferencias de perplejidad a mecanismos concretos bajo presupuesto de tokens idéntico.
- Investigación en arquitecturas sin atención: útil para estudiar el comportamiento de modelos con memoria constante en inferencia frente a transformers de tamaño comparable.
- Estudio de modelos basados en energía y potenciales escalares: permite analizar empíricamente qué ocurre al eliminar el campo de intercambio en un sistema lagrangiano aplicado a lenguaje.
- Docencia y divulgación sobre metodología experimental: el caso ilustra de forma concreta el impacto de desconectar gradientes en canales de fuerza, con cifras antes y después (66,98 frente a 53,12).
- Análisis de estabilidad numérica de integradores: el uso de BAOAB con métrica de Jacobi sobre d=384 y L=2 ofrece un banco de pruebas acotado para estudiar la dinámica del integrador en texto.
- Evaluación comparativa de tokenizadores y corpus: al compartir corpus, tokenizador y lotes de validación con el resto de la escalera, permite aislar efectos de corpus en la perplejidad.
- Referencia para réplica de resultados: con licencia CC-BY-4.0 y pesos PyTorch de 0,6 GB, es viable reproducir las evaluaciones de perplejidad en un entorno de investigación modesto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| Generación de texto | OpenWebText (validation) | Perplejidad en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 66,98 |

Comparación dentro de la escalera de ablación (misma generación, mismo presupuesto de 532.480.000 tokens):

| Brazo | Mecanismo eliminado | PPL asentada | Ratio vs GPT-2 |
|---|---|---:|---:|
| GPT-2 baseline emparejado | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial | parte no conservativa del campo | 80,90 | 1,624× |
| Fock-PARFLM, sin campo de intercambio (este modelo) | el campo de intercambio | 66,98 | 1,345× |
| Control solo conservativo | el mecanismo Fock (ruta registro-a-token) | 87,93 | 1,765× |

El autor retira explícitamente dos lecturas de esta tabla: el salto 63,51 → 80,90 ya no se interpreta como precio de la conservatividad, y el salto 66,98 → 87,93 ya no se interpreta como precio del mecanismo Fock, porque las fuentes estaban desconectadas del gradiente. Con gradientes vivos, este mismo brazo alcanza 53,12 de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 0,6 GB, lo que sugiere un modelo pequeño; a falta de recuento de parámetros, no se puede dar una cifra fiable.
- GPU recomendadas: no disponible. Por tamaño del repositorio, cualquier GPU consumer reciente debería poder cargar los pesos en fp32 o fp16.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, pero no confirmado en la información disponible.
- Opciones de despliegue: la librería declarada es PyTorch, por lo que el despliegue requiere cargar los pesos con código propio del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es poco probable que esos motores la soporten sin adaptación.
- Latencia y throughput: no disponibles. El diseño sin atención y de memoria constante podría ofrecer ventajas en secuencias largas, pero no hay mediciones publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-none (este) | no disponible | no disponible | 66,98 (53,12 con gradientes vivos) | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible | no disponible | 49,81 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | no disponible | no disponible | 63,51 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3) | no disponible | no disponible | 53,12 | no disponible | Hugging Face |

La comparación natural es interna a la familia SemSimula, ya que no se han identificado en la información disponible modelos externos equivalentes de arquitectura lagrangiana sin atención y mismo tamaño. La referencia externa más cercana sería GPT-2 en configuración pequeña, pero no se aportan sus parámetros ni su contexto en la documentación.

## Limitaciones y advertencias

- Modelo superado: el propio autor lo marca como Generación 2 de 3, superseded y conservado solo como control pareado. Para uso real recomienda la Generación 3.
- Resultados contaminados por convención de entrenamiento: los canales de fuerza se entrenaron con fuentes desconectadas del gradiente, lo que degrada la perplejidad y hace que las lecturas causales de esta generación estén retiradas por el autor.
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto no documentado: la evaluación se hace a bloques de 512 tokens y no se especifica la ventana máxima efectiva.
- Riesgo de alucinación: no evaluado. Es un modelo de investigación sin alineamiento documentado, por lo que la generación fiable no está garantizada.
- Sesgos: no documentados. Al entrenarse sobre OpenWebText, hereda los sesgos de ese corpus de web filtrada.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías, su idoneidad para producción es cuestionable.
- Ecosistema limitado: al no ser transformer, no hay soporte estándar en motores de inferencia habituales, lo que complica el despliegue y la optimización.
- Sin verificación independiente: la métrica de perplejidad está marcada como no verificada en el model-index.
- Recuento de parámetros no publicado: dificulta planificar recursos de hardware y comparar con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo con campo de intercambio activo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo con campo de intercambio como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Sonda de ruta de gradiente: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Versión con todas las rutas vivas: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Versión live de este brazo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Control solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Versión live del control solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Generación 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre el problema de gradientes: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
