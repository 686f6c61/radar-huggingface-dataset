# dimitarpg13/semsimula-ladder-live-owt-d384-l4-none

## Resumen

semsimula-ladder-live-owt-d384-l4-none es un modelo de lenguaje de investigación desarrollado por dimitarpg13 que explora una arquitectura alternativa a los transformers basada en mecánica lagrangiana y potenciales escalares. El modelo pertenece a la familia Fock-PARFLM (Fock-space Potential-Aware Register Field Language Model) y constituye el brazo L=4 de la tercera generación del programa de ablación "ladder study", en el que cada variante aísla un mecanismo concreto sobre un presupuesto de tokens idéntico.

La innovación central de esta generación es el uso de gradientes "vivos" (live gradients): a diferencia de su gemelo de Gen 2, donde las fuentes de los canales Vφ y ξ se detachaban y los tokens anteriores nunca se entrenaban como contexto, aquí el gradiente de la pérdida fluye hacia atrás a través de ambos canales. Según el autor, este único cambio de convención de gradiente reduce la perplejidad un 30,2 % respecto al gemelo de Gen 2.

El modelo tiene 76,8 millones de parámetros, se entrenó sobre OpenWebText con 532.480.000 tokens (32.500 pasos × 32 × 512), usa un tokenizador y lotes de validación idénticos a los del resto de brazos del programa, y alcanza una perplejidad de validación asentada de 50,10 en bloques de 512 tokens. Es un artefacto de investigación, no un modelo listo para producción, y su relevancia radica en documentar de forma pre-registrada cómo convenciones de gradiente y mecanismos de acoplamiento afectan al entrenamiento de arquitecturas sin atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (Potential-Aware Register Field Language Model), no transformer, sin atención, con potencial gaussiano anisotrópico y mecánica lagrangiana; integrador BAOAB con formalismo cFC |
| Parametros totales | 76,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; evaluado y entrenado con bloques de 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (pytorch); no se especifican safetensors ni GGUF |
| Tamano del repositorio | 0,6 GB |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 (32.500 pasos × 32 × 512) |
| Perplejidad de validación | 50,10 (bloque 512, media de las tres últimas evaluaciones de 500 pasos) |

## Arquitectura y entrenamiento

El modelo es un Fock-PARFLM, una arquitectura sin atención en la que la dinámica de los tokens se describe mediante un potencial escalar Vθ(ξ, h) + Vφ y fuerzas que son el gradiente de ese potencial en las coordenadas propias de cada token, con el contexto fijo, más una fuerza de registro a token del llamado "reverse channel". La integración temporal emplea el esquema BAOAB sobre el formalismo cFC (conservative force coupling), con un potencial gaussiano anisotrópico y geometría riemanniana con métrica de Jacobi. La inferencia es de memoria constante, sin matriz de atención cuadrática. El modelo incorpora registros virtuales en un espacio de Fock y un canal inverso (reverse channel); esta variante concreta es el brazo "no-exchange", es decir, con el mecanismo de Fock activado pero sin campo de intercambio.

El entrenamiento se realizó sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens, idéntico al de todos los brazos de Gen 2 y al GPT-2 emparejado por tokens de la comparativa, de modo que las diferencias de perplejidad reflejan diferencias entre modelos y no entre presupuestos. La novedad de Gen 3 es que las rutas de gradiente de Vφ (como fuentes de pares) y de ξ (canales de contexto) están vivas: el gradiente de la pérdida alcanza los tokens anteriores, que ahora se entrenan como contexto. La fuerza se toma respecto a un alias del estado propio del token para evitar fuerzas de reacción. El run se completó en dos sesiones de Colab, reanudado desde el checkpoint del paso 27.000 con estado del optimizador, sin activaciones del watchdog, sin picos de pérdida y con una tasa de recorte de gradiente del 0,5 % (3 de 650 pasos registrados, norma máxima 1,96).

## Capacidades

- Generación de texto autorregresiva en inglés, con perplejidad de validación de 50,10 sobre OpenWebText en bloques de 512 tokens.
- Modelado de lenguaje de contexto largo dentro de la ventana de 512 tokens empleada en entrenamiento y evaluación.
- Inferencia de memoria constante: al no usar atención, el coste de memoria no crece cuadráticamente con la longitud de secuencia.
- Razonamiento y código: no se documentan capacidades específicas ni evaluaciones en estas áreas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; el modelo está entrenado y etiquetado únicamente en inglés.
- Modo "thinking", visión o audio: no disponible.
- Valor como banco de pruebas de investigación: permite estudiar el efecto de convenciones de gradiente y mecanismos de acoplamiento en arquitecturas sin atención bajo presupuesto de tokens controlado.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado frente a los demás brazos del ladder study, todos con el mismo corpus, tokenizador, presupuesto de tokens y lotes de validación, lo que permite aislar el efecto de un mecanismo concreto.
- Estudio de convenciones de gradiente: al ser el gemelo con gradientes vivos de un modelo con fuentes detachadas (run 4, no publicado), permite cuantificar directamente el impacto de entrenar los tokens anteriores como contexto, documentado como una mejora del 30,2 % en perplejidad.
- Experimentos de ablación reproducibles: la ficha incluye pre-registro con banda de perplejidad congelada en el paso 3.000, lo que lo convierte en material útil para metodología de investigación y para replicar el protocolo con otras semillas.
- Docencia y divulgación sobre modelos de energía y mecánica lagrangiana: el modelo ilustra de forma concreta cómo se implementa un LM basado en potenciales escalares, integración BAOAB y geometría riemanniana, con código en PyTorch.
- Evaluación de eficiencia de memoria en inferencia: su naturaleza sin atención y de memoria constante lo hace adecuado para medir el coste de despliegue en secuencias largas frente a transformers de tamaño comparable.
- Base para extensiones del programa de investigación: al ser el brazo L=4 de Gen 3, sirve de punto de partida para brazos posteriores (L mayor, campos de intercambio, variantes de potencial) que el autor publica en la colección de Gen 3.
- Prototipado de generación de texto en inglés a pequeña escala: con 76,8 M de parámetros y pesos de 0,6 GB, puede ejecutarse en entornos modestos para pruebas exploratorias, aunque sin garantías de calidad de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo | Perplejidad asentada (OpenWebText, bloque 512) | Diferencia vs este modelo | Ratio vs GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| **este modelo (L=4, Gen 3)** | **50,10** | — | 1,006× | 76,8 M |
| no-exchange, Fock activado, gradientes vivos (Gen 3, L=2) | 53,12 | −5,7 % | 1,066× | 76,8 M |
| attention_potential, todo vivo (Gen 3, L=2) | 54,21 | −7,6 % | 1,088× | 77,4 M |
| attention_potential con routing endurecido (Gen 3, L=2) | 52,90 | −5,3 % | 1,062× | 77,4 M |
| conservative-only, gradientes vivos (Gen 3, L=2) | 57,76 | −13,3 % | 1,160× | 76,6 M |
| attention_potential, campo de intercambio vivo (Gen 2, L=2) | 61,11 | −18,0 % | 1,227× | 77,4 M |
| brazo attention (Gen 2, L=2) | 63,51 | −21,1 % | 1,275× | 77,4 M |
| brazo no-exchange (Gen 2, L=2) | 66,98 | −25,2 % | 1,345× | 76,8 M |
| run 4, mismo modelo con fuentes detachadas (Gen 2, L=4) | 71,75 | −30,2 % | 1,440× | 76,8 M |
| brazo gpt2-matched (L=8) | 49,81 | +0,6 % | 1,000× | 33,7 M |

Notas del autor: la perplejidad asentada es la media de las tres últimas evaluaciones (50,05; 50,77; 49,48); la mejor y final fue 49,48 en el paso 32.500 y el run seguía mejorando al terminar. La paridad con el GPT-2 emparejado por tokens está dentro del ruido de evaluación (diferencia de 0,29 PPL frente a una oscilación entre evaluaciones de 1–3 PPL), pero el número de parámetros no está emparejado (2,3×, de los cuales unos 19 M corresponden a la cabeza de salida no atada), el baseline no está ajustado y tiene el doble de profundidad (L=8), y se trata de una sola semilla; no se ha ejecutado un baseline con parámetros emparejados. En el paso 3.000 la perplejidad era 119,77 frente a 138,94 del run 4 (−13,8 %). El pre-registro fijó un punto de 57 con banda 52–63; el resultado real de 50,10 quedó por debajo de la banda. El coste por paso es de 3,12 s frente a 1,64 s del modelo L=2.

## Requisitos de hardware

- VRAM estimada para inferencia: con 76,8 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,3 GB; el repositorio completo pesa 0,6 GB. El consumo real de activaciones no está documentado.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM debería poder cargar los pesos; no se han publicado requisitos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), dado el tamaño reducido del modelo.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch con código propio (`model_parf_multixi.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estas herramientas probablemente no lo soporten sin adaptación.
- Latencia y throughput: no disponible; el autor solo reporta el coste de entrenamiento (3,12 s/paso en L=4 frente a 1,64 s/paso en L=2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-live-owt-d384-l4-none | 76,8 M | 512 (entrenamiento/evaluación) | 50,10 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3, L=2) | 76,8 M | 512 | 53,12 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched (L=8) | 33,7 M | 512 | 49,81 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none (Gen 2, L=2) | 76,8 M | 512 | 66,98 | CC BY 4.0 | Hugging Face |

La comparación más informativa es interna al programa: frente a su gemelo de Gen 2 con fuentes detachadas (71,75), este modelo mejora un 30,2 %; frente al brazo L=2 de su misma generación (53,12), mejora un 5,7 % a 1,9× el coste por paso. Frente al GPT-2 emparejado por tokens (49,81) queda un 0,6 % por detrás, dentro del ruido de evaluación, pero con 2,3× más parámetros y una sola semilla. No se dispone de comparaciones con modelos de la misma categoría ajenos al programa de investigación del autor.

## Limitaciones y advertencias

- Es un artefacto de investigación: no está ajustado para producción ni se han publicado evaluaciones en tareas downstream (razonamiento, código, matemáticas, instrucciones).
- Solo inglés; no hay soporte multilingüe documentado.
- Ventana de contexto efectiva limitada a 512 tokens en entrenamiento y evaluación; no se documenta extrapolación a secuencias más largas.
- Riesgo de alucinación: no evaluado; un modelo de 76,8 M de parámetros entrenado con 532 M de tokens tiene una capacidad de conocimiento factual muy limitada.
- Sesgos: no documentados; el corpus OpenWebText hereda los sesgos de los enlaces de Reddit de los que se extrajo.
- Resultados no verificados de forma independiente (`verified: false` en el model-index) y basados en una sola semilla.
- La paridad con GPT-2 no es concluyente: parámetros no emparejados (2,3×), baseline sin ajustar y el doble de profundo, y sin baseline de parámetros emparejados.
- El modelo seguía mejorando al final del entrenamiento; la perplejidad reportada no representa un óptimo convergido.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para ese uso.
- El formato de pesos es PyTorch con código propio; no hay versiones GGUF ni cuantizadas, lo que complica el despliegue con herramientas estándar.
- La arquitectura no es un transformer: las herramientas y optimizaciones habituales (vLLM, TGI, llama.cpp) no son aplicables sin trabajo de adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Brazo L=2 de Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo attention_potential Gen 3 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con routing endurecido Gen 3 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo conservative-only Gen 3 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo attention_potential con campo de intercambio vivo Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention Gen 2 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo no-exchange Gen 2 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo gpt2-matched L=8: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
