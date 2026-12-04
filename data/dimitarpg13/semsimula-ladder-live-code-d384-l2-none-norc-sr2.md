# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-sr2 es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto Semantic Simulation (SemSimula), una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la atención transformer convencional. El modelo está entrenado sobre código Python (CodeParrot clean) y forma parte de un estudio escalonado (ladder study) pre-registrado que compara dinámicas de primer y segundo orden con presupuesto de tokens emparejado.

El modelo pertenece a la tercera generación del proyecto y actúa como la mitad de segundo orden del par de código: su gemelo de primer orden (FO-b-CODE) se entrena con los mismos datos, semillas y lotes, y la comparación arroja que el segundo orden mejora la perplejidad de validación en un 9,2 % (6,00 frente a 6,55), el margen más amplio observado en cualquier corpus del estudio. Emplea una arquitectura no transformer, libre de atención, con inferencia de memoria constante, y un potencial gaussiano anisotrópico integrado mediante BAOAB sobre geometría riemanniana (métrica de Jacobi).

El modelo tiene 384 dimensiones de estado, dos capas y se entrena exactamente con 315.392.000 tokens en una única sesión. Es relevante como pieza de evidencia empírica en la investigación sobre modelos de energía y dinámicas conservativas, no como modelo de producción: su propósito es aislar el efecto de la dinámica de segundo orden frente a la de primer orden en código, y sirve de línea base para los estudios de dead-wells y de profundidad sobre código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, libre de atención (attention-free), modelo de lenguaje conservativo con potencial escalar y dinámica lagrangiana de segundo orden; integración BAOAB sobre métrica de Jacobi (geometría riemanniana) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sustituye la atención por una dinámica física: un potencial escalar V_θ (gaussiano anisotrópico) define un campo conservativo, y la evolución del estado sigue una dinámica de segundo orden (con velocidad e inercia) integrada numéricamente con el esquema BAOAB. La dimensión de estado es 384, con dos capas (d384-l2), sin canales de contexto adicionales ni pozos de potencial (none-norc). La integración se realiza sobre una variedad riemanniana equipada con la métrica de Jacobi, y el modelo se describe como completamente conservativo (fully-conservative) y perteneciente a un espacio de Fock (parflm).

El entrenamiento usa CodeParrot clean (train/valid) con un split a nivel de fichero, y el código Python se preprocesa escribiendo cada nivel de indentación de cuatro espacios como un tabulador. Se entrena exactamente con 315.392.000 tokens en una sesión única: 19.250 pasos × 32 × 512, con el schedule WSD del ladder durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje suelo (la curva de TinyStories). Ambos gemelos (segundo y primer orden) arrancan desde el paso 0 con semilla 0 sobre los mismos lotes, lo que permite un emparejamiento por paso. No se mencionan RLHF ni DPO; el entrenamiento es de modelado de lenguaje autorregresivo con objetivo de perplejidad.

## Capacidades

- Generación de texto autorregresiva sobre código Python y texto en inglés.
- Modelado de lenguaje con perplejidad de validación de 5,9951 en bloque de 512 (media de las tres últimas evaluaciones de 500 pasos, según el model-index).
- Inferencia con memoria constante (constant-memory-inference), al no requerir caché de atención.
- Captura de dependencias de identificadores a larga distancia: el estudio señala que el modelo de primer orden pierde precisión en identificadores, y más cuanto más atrás está su ocurrencia previa, lo que sugiere que la dinámica de segundo orden ayuda a retener ese contexto.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés (y código fuente, que es en gran medida independiente del idioma natural).

## Casos de uso

- Investigación sobre arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para medir el efecto de la dinámica de segundo orden frente a la de primer orden en un corpus de código, con todo lo demás fijo (datos, semilla, lotes, presupuesto de tokens).
- Estudio de modelos de energía y dinámicas conservativas: permite reproducir el experimento de ablación de mecanismo dentro del ladder study pre-registrado y verificar el margen del 9,2 % sobre FO-b-CODE.
- Línea base para el estudio de dead-wells: es el modelo de referencia de la colección dead-wells, donde se añade un sexto canal de contexto (XI6-CODE) y se analiza la pérdida de pozos en la capa 1; útil para quienes investigan estabilidad de potenciales aprendidos.
- Punto de partida del estudio de profundidad sobre código: dividido en cuatro capas (L4-CODE) o ocho (L8-CODE) con el mismo tiempo de integración, permite medir la ganancia de profundidad (5,48 y 5,35 de perplejidad respectivamente).
- Modelado de código en entornos de memoria restringida: al ser attention-free y de memoria constante en inferencia, es adecuado para experimentos de generación de código en dispositivos con VRAM muy limitada, aunque sin garantías de calidad de producción.
- Reproducción de experimentos de física informada en NLP: investigadores que estudien integradores simplécticos (BAOAB) o geometría riemanniana aplicada a modelos de lenguaje pueden usar este checkpoint como referencia reproducible con licencia CC BY 4.0.
- Evaluación comparativa de perplejidad en CodeParrot: útil como referencia de perplejidad (5,9951) para modelos pequeños entrenados con presupuesto de 315M tokens sobre el mismo split.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | CodeParrot clean (Python), validation | Perplejidad de validación en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 5,9951 |

Comparación del par de código declarada en la model card (perplejidad asentada):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, sin pozos | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| TinyStories, primer orden real (FO-b), sin pozos | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| Python code, primer orden real (FO-b), sin pozos | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Python code, con 2 pozos modo Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |

Datos adicionales declarados: perplejidad asentada de 6,00 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,87, 6,02, 6,10); mejor valor 5,87 en el paso 18.000. La ventaja emparejada por paso es de +9,1 % a +9,5 % en las últimas siete evaluaciones (pasos 16.000–19.000; correlación entre brazos de 0,996), y FO-b-CODE es peor en el 98 % de 512 ventanas de validación. En el estudio de profundidad, L4-CODE asienta en 5,48 (−8,5 %) y L8-CODE en 5,35 (−10,7 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPUs de consumo, pero no se publican recuentos de parámetros ni requisitos oficiales.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible su ejecución en GPUs consumer (RTX 3060/4090) e incluso en CPU, pero es una inferencia, no un dato del autor.
- ¿Cabe en GPU de consumo? No confirmado oficialmente; el tamaño del repo (0,3 GB) apunta a que sí.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo PyTorch no transformer y libre de atención, es probable que requiera código de inferencia propio del proyecto SemSimula.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot valid, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-code-d384-l2-none-norc-sr2 (este) | no disponible | no disponible (bloques de 512) | 5,9951 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob (FO-b-CODE, gemelo de primer orden) | no disponible | no disponible | 6,55 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2 (PM2-CODE, con pozos) | no disponible | no disponible | 5,71 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-code-d384-l4-none-norc-sr2 (L4-CODE, cuatro capas) | no disponible | no disponible | 5,48 | CC BY 4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de código de propósito general (por ejemplo, variantes de CodeParrot o CodeGen) en la información proporcionada; los únicos comparables documentados son los propios miembros de las colecciones del proyecto.

## Limitaciones y advertencias

- Modelo de investigación: su objetivo es la ablación de mecanismos, no el uso en producción; la model card no documenta robustez, seguridad ni calidad de generación.
- Perplejidad de validación de 6,00 en código, un valor alto para estándares de generación de código de producción, coherente con un modelo de 315M tokens de entrenamiento y dimensiones reducidas (384).
- Contexto limitado a bloques de 512 tokens en entrenamiento; no se documenta ventana de contexto efectiva mayor.
- Solo inglés (y código); sin capacidades multilingües declaradas.
- Riesgo de alucinación no evaluado ni documentado por el autor.
- Sesgos: no se documentan análisis de sesgo; el corpus CodeParrot clean puede arrastrar sesgos del código fuente de GitHub.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías, no se recomienda su despliegue en producción sin validación adicional.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- La arquitectura no transformer y libre de atención implica que las herramientas estándar (vLLM, TGI, llama.cpp) probablemente no lo soportan de forma nativa; requiere infraestructura de inferencia específica del proyecto.
- El estudio dead-wells muestra que variantes de este modelo pueden sufrir pérdida de pozos en la capa 1 (XI6-CODE asienta en 8,55, +43 %), lo que indica sensibilidad a cambios de configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo de primer orden (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Modelo SR2 sobre OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo SO-TS sobre TinyStories: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Modelo PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Modelo L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Modelo L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección dead-wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Nota técnica Dead Wells in the Joint V_theta Bank: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
